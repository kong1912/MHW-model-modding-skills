"""Edit only the shape-key block of a helm mod3 (everything before it stays byte for byte).
python fix_closed_eyes.py in.mod3 out.mod3 --codec shape_codec.py [--wink-scale 1.2] [--iris-back 0.3 --iris-mesh 1]
--wink-scale: stronger closed shape. --iris-back: cm the iris moves back as the eye closes, so it stays behind the lid."""
import argparse, importlib.util, io
from types import SimpleNamespace
import numpy as np
import m3
p = argparse.ArgumentParser(); p.add_argument('src'); p.add_argument('dst'); p.add_argument('--codec', required=True)
p.add_argument('--wink-scale', type=float, default=1); p.add_argument('--iris-back', type=float, default=0); p.add_argument('--iris-mesh', type=int, nargs='*', default=[])
a = p.parse_args()
spec = importlib.util.spec_from_file_location('sc', a.codec); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
d = open(a.src, 'rb').read(); h = m3.hdr(d); M = m3.meshes(d, h); at = d.index(C.MAGIC)
R = C.read_block(io.BytesIO(d), at, [m['vc'] for m in M])


def build():
    f = io.BytesIO(); f.write(d[:at]); C.write_block(f, {0: [SimpleNamespace(shapeKeys=R.get(i)) for i in range(len(M))]}); return f.getvalue()


assert build() == d, 'round trip'
SIDE = {'ウィンク２': 1, 'ｳｨﾝｸ２右': -1}
for i, rec in R.items():
    s = M[i]['stride']; q = h['offs'][4] + M[i]['voff'] + s * (M[i]['vsub'] + M[i]['vbase'])
    x = np.frombuffer(d, np.uint8, M[i]['vc'] * s, q).reshape(-1, s)[:, :4].copy().view('<f4')[:, 0]
    for k in rec['keys'][1:]:
        if k['name'] not in SIDE: continue
        if i in a.iris_mesh and a.iris_back:
            assert not len(k['rows']); ids = np.where(x * SIDE[k['name']] > 0)[0]
            r = np.zeros(len(ids), C.ROW); r['index'] = ids; r['delta'][:, 2] = -a.iris_back; k['rows'] = r
        elif len(k['rows']):
            r = k['rows'].copy(); r['delta'] *= a.wink_scale; k['rows'] = r
out = build(); assert out[:at] == d[:at]; C.read_block(io.BytesIO(out), at, [m['vc'] for m in M]); open(a.dst, 'wb').write(out)
print('written', len(d), '->', len(out))
