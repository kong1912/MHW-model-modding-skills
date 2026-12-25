import struct, sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cfg
def bones(p):
    d = open(p, 'rb').read(); n = struct.unpack_from('<H', d, 6)[0]; bo = struct.unpack_from('<Q', d, 0x30)[0]; ids, par = zip(*[struct.unpack_from('<HB', d, bo + 24 * i) for i in range(n)])
    pos = {ids[i]: tuple(-x for x in struct.unpack_from('<3f', d, bo + 88 * n + 64 * i + 48)) for i in range(n)}; return {ids[i]: (ids[par[i]] if par[i] != 255 else None) for i in range(n)}, pos
def anchor(b, parent):
    while b is not None and b >= 150 and not 247 <= b <= 254: b = parent.get(b)
    return b
def walk(ctc):
    d = ctc; nc, nn = struct.unpack_from('<II', d, 16); no = 80 + 80 * nc; ni = 0
    for c in range(nc):
        n = d[80 + 80 * c]; yield c, 80 + 80 * c, [(no + (ni + j) * 112, struct.unpack_from('<H', d, no + (ni + j) * 112 + 72)[0]) for j in range(n)]; ni += n
if __name__ == '__main__':
    b = os.path.join(cfg.W, 'out', 'nativePC', 'pl', 'f_equip', cfg.ARMOR, 'body', 'mod', 'f_body%s.' % cfg.SFX); par, pos = bones(b + 'mod3'); print('hips', pos[13], 'head', pos[4], 'bones', len(pos))
    for c, o, N in walk(open(b + 'ctc', 'rb').read()):
        ids = [i for _, i in N]; f, l = pos[ids[0]], pos[ids[-1]]; print(c, 'n', len(N), 'anchor', anchor(par[ids[0]], par), ids, 'first', [round(x, 1) for x in f], 'last', [round(x, 1) for x in l])
