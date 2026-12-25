"""Everything the checks know about a mod, read from the unzipped files only (no build folder, no settings file)."""
import glob, importlib.util, io, json, os, struct, zlib
import numpy as np
import m3, mrl_dump
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MACHINE = json.load(open(KIT + '/machine.json')); ME = MACHINE['machine'] + '/exporter/addons/MHW_Model_Editor'; TOOLS = MACHINE['machine']; GAME = TOOLS + '/game'
CODEC = ME + '/modules/mod3/shape_codec.py'; _s = importlib.util.spec_from_file_location('shape_codec', CODEC); codec = importlib.util.module_from_spec(_s); _s.loader.exec_module(codec)
WINK = ('ウィンク２', 'ｳｨﾝｸ２右')


class Mod:
    def __init__(self, folder):
        self.folder = folder; self.files = {}
        for p in ('body', 'arm', 'wst', 'helm'):
            f = [x for x in glob.glob('%s/nativePC/pl/f_equip/*/%s/mod/f_%s*.mod3' % (folder, p, p))]
            if f: self.files[p] = f[0]
        self.sheer = {}; self.colour = {}
        for p, f in self.files.items():
            if not os.path.exists(f[:-4] + 'mrl3'): continue
            d = open(f, 'rb').read(); names = {zlib.crc32(n.encode()) ^ 0xffffffff: n for n in m3.mats(d, m3.hdr(d))}; b, tex, mats = mrl_dump.load(f[:-4] + 'mrl3')
            for m in mats:
                n = names.get(m['hash'])
                if n is None: continue
                self.sheer[n] = bytes(b[m['o'] + 0x14:m['o'] + 0x16]).hex() == '0111'; t = [tex[v - 1] for _, _, v in m['res'] if 0 < v <= len(tex) and tex[v - 1].endswith('_BML')]
                if t: self.colour[n] = '%s/nativePC/%s.tex' % (folder, t[0].replace('\\', '/'))

    def picture(self, name, out, largest=2048):
        """The material's colour picture, decoded from the .tex in the zip."""
        import texture2ddecoder; from PIL import Image
        t = open(self.colour[name], 'rb').read(); w, h = struct.unpack_from('<II', t, 24); k = 0
        while max(w, h) >> k > largest: k += 1
        off = struct.unpack_from('<Q', t, 184 + 8 * k)[0]; w >>= k; h >>= k; n = ((w + 3) // 4) * ((h + 3) // 4) * 16
        px = np.frombuffer(texture2ddecoder.decode_bc7(t[off:off + n], w, h), np.uint8).reshape(h, w, 4)[:, :, [2, 1, 0, 3]]; f = '%s/_%s.png' % (out, name); Image.fromarray(px, 'RGBA').save(f, compress_level=1); return f

    def helm(self):
        """meshes of the face: points (game axes, cm), triangles, eye-bone weight, shape keys, material name"""
        d = open(self.files['helm'], 'rb').read(); h = m3.hdr(d); names = m3.mats(d, h); M = m3.meshes(d, h); B, _ = m3.bones(d, h); ids = np.array([b['id'] for b in B]); W = {}
        for b in B: W[b['i']] = np.array(b['t']) + (W[b['par']] if b['par'] != 255 else 0)
        pivot = {b['id']: W[b['i']] for b in B if b['id'] in (315, 328)}; at = d.find(b'MHWKEYS\0'); R = codec.read_block(io.BytesIO(d), at, [m['vc'] for m in M]) if at >= 0 else {}; out = []
        for m in M:
            s = m['stride']; v = np.frombuffer(d, np.uint8, m['vc'] * s, h['offs'][4] + m['voff'] + s * (m['vsub'] + m['vbase'])).reshape(-1, s); r = v[:, 24:28].copy().view('<u4')[:, 0]; w = np.stack([(r >> (10 * k)) & 1023 for k in range(3)], 1) / 1023.
            if s == 40: w = np.c_[w, v[:, 28:32] / 1023.]; bi = v[:, 32:40]
            else: bi = v[:, 28:32]
            w = np.c_[w, 1 - w.sum(1)]; eye = sum((w * (ids[np.minimum(bi, len(ids) - 1)] == e)).sum(1) for e in (315, 328))
            rec = R.get(m['i'], {}); keys = {}
            for k in rec['keys'][1:] if isinstance(rec, dict) and rec else rec[1] if rec else ():
                x = np.zeros((m['vc'], 3)); x[k['rows']['index']] = k['rows']['delta']; keys[k['name']] = x
            out.append(dict(i=m['i'], name=names[m['mat']], co=v[:, :12].copy().view('<f4').astype(float), tri=np.frombuffer(d, '<u2', m['fcnt'], h['offs'][5] + 2 * m['fst']).astype(int).reshape(-1, 3) - m['vsub'], eye=eye, keys=keys))
        return out, pivot
