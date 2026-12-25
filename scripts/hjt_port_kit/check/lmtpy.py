# SPDX-License-Identifier: GPL-3.0-only
# The decoding follows MHW-FreeKinetics (AsteriskAmpersand, Dimcirui, GPL-3.0), so this file is GPL-3.0, not MIT.
"""Reference LMT decoder (all buffer types, Free Kinetics conventions) + mod3 skeleton reader, for checks only."""
import struct, numpy as np

class QV:
    def __init__(s, arr, bits): s.a = [int(x) for x in arr]; s.bpe = bits; s.eb = bits
    def take(s, n):
        val = 0; left = n; ce = 0; cb = min(s.eb, left)
        while left > 0:
            val = (val << cb) | (s.a[ce] & ((1 << cb) - 1)); left -= cb; ce += 1; cb = min(s.bpe, left)
        k = n
        while k > 0:
            c = min(k, s.eb); s.eb -= c; k -= c
            if s.eb == 0: s.a = s.a[1:]; s.eb = s.bpe
            else: s.a[0] >>= c
        return val

def norm(n, off, mm): return lambda v: (v - off) / ((1 << n) - 1 - mm - off)
def sign14(v):
    if v & (1 << 13): return -((((v & 0x3FFF) ^ 0x3FFF) + 1) / 8192)
    return v / 8191
SZ = {1: 12, 2: 16, 3: 16, 4: 8, 5: 4, 6: 8, 7: 4, 11: 4, 12: 4, 13: 4, 14: 6, 15: 5}

def decode_keys(d, bt, bo, bs, ref, bnd):
    """-> list of (delta, vec4 xyzw) ; type 1/2 -> [(0, ref)]"""
    if bt in (1, 2) or not bs: return [(0, np.array(ref + [0.0] * (4 - len(ref)), float))]
    mult = add = None
    if bnd: mult = np.array(struct.unpack_from("<4f", d, bnd)); add = np.array(struct.unpack_from("<4f", d, bnd + 16))
    out = []; sz = SZ[bt]
    for o in range(bo, bo + bs, sz):
        if bt == 3:
            x, y, z, fr = struct.unpack_from("<3fI", d, o); out.append((fr, np.array([x, y, z, 0.0]))); continue
        if bt in (4, 5):
            fmt, n = ("<4H", 16) if bt == 4 else ("<4B", 8)
            v = struct.unpack_from(fmt, d, o); f = norm(n, 8, 7)
            vec = np.array([f(v[0]), f(v[1]), f(v[2]), 0.0]) * mult + add; out.append((v[3], vec)); continue
        if bt == 6:
            q = QV([struct.unpack_from("<Q", d, o)[0]], 64)
            w, z, y, x = (min(1, 2 * sign14(q.take(14))) for _ in range(4)); fr = q.take(8)
            out.append((fr, np.array([x, y, z, w]))); continue
        if bt == 7:
            q = QV([struct.unpack_from("<I", d, o)[0]], 32); f = norm(7, 8, 7)
            w, z, y, x = (f(q.take(7)) for _ in range(4)); fr = q.take(4)
        elif bt in (11, 12, 13):
            q = QV([struct.unpack_from("<I", d, o)[0]], 32); f = norm(14, 8, 7)
            var = {11: 0, 12: 1, 13: 2}[bt]; c = [0.0] * 4
            for i in range(3):
                if i == var: c[i] = f(q.take(14))
            c[3] = f(q.take(14)); fr = q.take(4); x, y, z, w = c
        elif bt == 14:
            q = QV(struct.unpack_from("<3H", d, o), 16); f = norm(11, 8, 7)
            x, y, z, w = (f(q.take(11)) for _ in range(4)); fr = q.take(4)
        elif bt == 15:
            q = QV(struct.unpack_from("<5B", d, o), 8); f = norm(9, 8, 7)
            x, y, z, w = (f(q.take(9)) for _ in range(4)); fr = q.take(4)
        out.append((fr, np.array([x, y, z, w]) * mult + add))
    return out

class LMT:
    def __init__(s, data):
        s.d = d = data; n = struct.unpack_from("<H", d, 6)[0]
        s.offs = [struct.unpack_from("<Q", d, 0x10 + 8 * i)[0] for i in range(n)]
    def entry(s, e):
        d = s.d; o = s.offs[e]
        if not o: return None
        tl, tc, fc, loop = struct.unpack_from("<QIIi", d, o)
        timl = struct.unpack_from("<Q", d, o + 0x58)[0]
        tracks = []
        for i in range(tc):
            a = tl + i * 0x30
            bt, us, jt, x205, bone, w, bs, bo = struct.unpack_from("<BBBBifiq", d, a)
            ref = list(struct.unpack_from("<4f", d, a + 24)); bnd = struct.unpack_from("<q", d, a + 40)[0]
            tracks.append(dict(type=bt, usage=us, bone=bone, keys=decode_keys(d, bt, bo, bs, ref[:4] if bt == 2 else ref[:3], bnd), ref=ref))
        return dict(frames=fc, loop=loop, timl=timl, tracks=tracks, hdr=d[o:o + 0x60])

def sample(keys, f):
    """value at frame f, linear between keys (absolute frames from deltas)"""
    t = 0
    for i, (dl, v) in enumerate(keys):
        if i + 1 == len(keys) or f < t + dl:
            if i + 1 == len(keys) or dl == 0: return v
            k = (f - t) / dl; return v * (1 - k) + keys[i + 1][1] * k
        t += dl
    return keys[-1][1]

def mod3_bones(data):
    nb = struct.unpack_from("<H", data, 6)[0]; bo = struct.unpack_from("<Q", data, 0x30)[0]
    recs = [struct.unpack_from("<HBBff3f", data, bo + 24 * i) for i in range(nb)]
    loc = [np.array(struct.unpack_from("<16f", data, bo + 24 * nb + 64 * i)).reshape(4, 4) for i in range(nb)]
    inv = [np.array(struct.unpack_from("<16f", data, bo + 88 * nb + 64 * i)).reshape(4, 4) for i in range(nb)]
    return [dict(id=r[0], parent=r[1], sym=r[2], loc=l, inv=v) for r, l, v in zip(recs, loc, inv)]
