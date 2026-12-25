"""Physics per real material. g gravity, d drag, f follow, p pull to rest, lim bend deg, r joint radius cm, root = first joint limit, tl = last joints limit"""
import struct, math, collections, json, os, chains, cfg
def R(g, d, f, p, lim, r, root=None, oval=0): return dict(g=g, d=d, f=f, p=p, lim=lim, r=r, root=root, oval=oval)
ROLE = [(k, R(*a, **kw)) for k, a, kw in cfg.S.PHYSICS]
OVR = json.loads(os.environ.get('PHYS', '{}'))
for k, v in ROLE: v.update(OVR.get(k, {}))
def role(n): return next(v for k, v in ROLE if n.startswith(k))
def patch(mod3, ctc, ccl, full, names, piece):
    par, pos = chains.bones(mod3); d = bytearray(open(ctc, 'rb').read()); cnt = collections.Counter()
    for c, co, N in chains.walk(d):
        name = names[N[0][1]]; rl = role(name); cnt[name.rsplit('_', 1)[0]] += 1; assert all(role(names[b]) is rl for _, b in N), name
        assert all(math.dist(pos[N[j][1]], pos[N[j + 1][1]]) > 1. for j in range(len(N) - 1)), name
        struct.pack_into('<3f', d, co + 32, 0., rl['g'], 0.); struct.pack_into('<3f', d, co + 48, rl['d'], rl['f'], rl['p'])
        for j, (o, b) in enumerate(N):
            lim = rl['root'] if (j == 0 and rl['root']) else rl['lim']; struct.pack_into('<f', d, o + 80, rl['r']); struct.pack_into('<f', d, o + 84, math.radians(lim))
            if j < rl['oval']: struct.pack_into('<H', d, o + 68, 3); struct.pack_into('<f', d, o + 88, .5)
    open(ctc, 'wb').write(d); print('PHYS', dict(cnt)); nodes = [(pos[b], struct.unpack_from('<f', d, o + 80)[0], names[b]) for c, co, N in chains.walk(d) for j, (o, b) in enumerate(N) if j]
    s = open(full, 'rb').read(); keep = []; log = []; tpl = [bytearray(s[16 + 64 * i:80 + 64 * i]) for i in range(struct.unpack_from('<I', s, 8)[0])]
    for r in tpl:                                            # body capsules clear every moving joint at rest by 0.5 cm
        a, b = struct.unpack_from('<HH', r, 4); cap = r[8] == 1
        if a not in pos or (cap and b not in pos): continue
        A = [pos[a][k] + struct.unpack_from('<3f', r, 16)[k] for k in range(3)]; B = [pos[b][k] + struct.unpack_from('<3f', r, 32)[k] for k in range(3)] if cap else A; rad = struct.unpack_from('<f', r, 44)[0]; ab = [B[k] - A[k] for k in range(3)]; L2 = sum(x * x for x in ab); lim = rad; who = ''
        for P, nr, nm in nodes:
            t = 0. if L2 < 1e-9 else max(0., min(1., sum((P[k] - A[k]) * ab[k] for k in range(3)) / L2)); q = math.dist(P, [A[k] + ab[k] * t for k in range(3)]) - nr - .5
            if q < lim: lim, who = q, nm
        if lim < 1.5: log.append((a, b, round(rad, 1), 'dropped', who)); continue
        if lim < rad: struct.pack_into('<f', r, 44, lim); log.append((a, b, round(rad, 1), round(lim, 1), who))
        keep.append(bytes(r))
    h = bytearray(s[:16]); struct.pack_into('<II', h, 8, len(keep), 64 * len(keep)); open(ccl, 'wb').write(bytes(h) + b''.join(keep)); print('CCL', len(keep), 'of', len(tpl), 'changed', log)
