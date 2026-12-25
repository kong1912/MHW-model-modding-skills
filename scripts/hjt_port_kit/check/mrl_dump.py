import struct
def load(p):
    d = bytearray(open(p, 'rb').read()); nmat, ntex = struct.unpack_from('<II', d, 0x10); toff, moff = struct.unpack_from('<QQ', d, 0x18)
    tex = [d[toff + i * 0x110 + 16:toff + (i + 1) * 0x110].split(b'\0')[0].decode() for i in range(ntex)]
    mats = []
    for i in range(nmat):
        o = moff + i * 0x38; nh = struct.unpack_from('<I', d, o + 4)[0]; bo = struct.unpack_from('<Q', d, o + 0x30)[0]; nres = struct.unpack_from('<H', d, o + 0x16)[0] // 2
        res = [(t & 0xff, h, v) for t, h, v in (struct.unpack_from('<III', d, bo + j * 16) for j in range(nres))]
        mats.append(dict(o=o, hash=nh, bo=bo, nres=nres, res=res))
    return d, tex, mats
