"""Write every .tex the built mrl3s bind (BML BC7 sRGB 31, NM BC5 26, RMT BC7 30) with full mips, then decode the largest mip and compare with the source."""
import os, sys, glob, struct, shutil, numpy as np, etcpak, cfg, mrl_dump
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
B = cfg.W + '/build/nativePC/'; need = set()
for f in glob.glob(B + '**/*.mrl3', recursive=True): need |= {t for t in mrl_dump.load(f)[1] if t.startswith(cfg.TDIR.replace('/', '\\'))}
os.makedirs(B + cfg.TDIR, exist_ok=True)
P = etcpak.BC7CompressBlockParams(); P.init_linear_weights(); P.m_uber_level = 1
def lin(c): c = c.astype(np.float32) / 255; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def srgb(c): return (np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 1e-9, None) ** (1 / 2.4) - .055) * 255 + .5).clip(0, 255).astype(np.uint8)
half = lambda a: (a[0::2, 0::2] + a[1::2, 0::2] + a[0::2, 1::2] + a[1::2, 1::2]) / 4
def mips(a, kind):
    out = [a]; h, w = a.shape[:2]
    if kind == 'BML': c = lin(a[..., :3]); al = a[..., 3:].astype(np.float32) / 255
    else: c = a.astype(np.float32) / 255
    while min(h, w) > 4:
        h //= 2; w //= 2
        if kind == 'BML':
            wt = al + 1e-3; c = half(c * wt) / half(wt); al = half(al); out.append(np.concatenate([srgb(c), (al * 255 + .5).astype(np.uint8)], -1))
        elif kind == 'NM':
            v = half(c) * 2 - 1; v = v / np.maximum(1e-6, np.sqrt((v[..., :3] ** 2).sum(-1, keepdims=True))); c = (v + 1) / 2; out.append((c * 255 + .5).clip(0, 255).astype(np.uint8))
        else: c = half(c); out.append((c * 255 + .5).astype(np.uint8))
    return out
def head(w, h, n, fmt):
    u = [0] * 46; u[0] = 5784916; u[1] = 16; u[4] = 2; u[5] = n; u[6] = w; u[7] = h; u[8] = 1; u[9] = fmt; u[10] = 1; u[14] = 0xFFFFFFFF; u[17] = int(fmt in (28, 30, 31)); u[22:30] = [0xFFFFFFFF] * 8; u[30] = w
    for i in (31, 34, 37): u[i] = (w << 16) | (w >> 1)
    return struct.pack('<46I', *u)
def enc(m, fmt):
    b = np.ascontiguousarray(m); h, w = b.shape[:2]
    return etcpak.compress_bc5(b.tobytes(), w, h) if fmt == 26 else etcpak.compress_bc7(b.tobytes(), w, h, P)
def src(mat, kind):
    if kind == 'BML': return np.array(Image.open(cfg.png(mat)).convert('RGBA'))
    if kind == 'NM':
        if cfg.MAT[mat][2]: a = np.array(Image.open(cfg.SRC_TEX + cfg.T + cfg.MAT[mat][2] + '.png').convert('RGBA')); return a
        return np.full((16, 16, 4), (128, 128, 255, 255), np.uint8)
    return np.full((16, 16, 4), (230 if mat.startswith(('Ana_Hair', 'Ana_Bangs')) else 255, 0, 0, 255), np.uint8)
def job(t):
    n = t.split('\\')[-1]; dst = B + t.replace('\\', '/') + '.tex'
    if n == 'snow_Col_CMM': shutil.copy(cfg.ME + '/modules/chunk/Assets/default_tex/snow_Col_CMM.tex', dst); return 'copied ' + n
    mat, kind = n.rsplit('_', 1); fmt = {'BML': 31, 'NM': 26, 'RMT': 30}[kind]; a = src(mat, kind); ms = mips(a, kind); h, w = a.shape[:2]; data = [enc(m, fmt) for m in ms]
    off = 184 + 8 * len(ms); tab = b''
    for d in data: tab += struct.pack('<Q', off); off += len(d)
    open(dst, 'wb').write(head(w, h, len(ms), fmt) + tab + b''.join(data))
    raw = open(dst, 'rb').read(); o = struct.unpack_from('<Q', raw, 184)[0]; sz = w * h
    dec = np.array(Image.frombytes('RGB' if fmt == 26 else 'RGBA', (w, h), raw[o:o + sz], 'bcn', (5, 'BC5') if fmt == 26 else (7, 'BC7')))          # Pillow's own decoder = independent check
    ch = [0, 1] if fmt == 26 else [0, 1, 2, 3]; e = np.abs(dec[..., ch].astype(int) - a[..., ch]).mean((0, 1)); return '%-24s %dx%d mips %d err %s' % (n, w, h, len(ms), np.round(e, 2))
with ProcessPoolExecutor(4) as ex:
    for r in ex.map(job, sorted(need)): print(r)
