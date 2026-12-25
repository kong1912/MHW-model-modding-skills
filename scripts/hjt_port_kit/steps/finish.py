"""Step finish, out -> build: glow, flags (solid / see-through / outline), blank leg physics, visibility files, chain values + collision."""
import os, sys, shutil, struct, zlib, json
import cfg, mrl_dump, phys
W = cfg.W; B = W + '/' + os.environ.get('BD', 'build'); shutil.rmtree(B, ignore_errors=True); shutil.copytree(W + '/out', B); shutil.copytree(W + '/out_helm', B, dirs_exist_ok=True) if os.path.isdir(W + '/out_helm') else None; V = os.path.join(cfg.VAN, cfg.ARMOR)
P = lambda p, e: '%s/nativePC/pl/f_equip/%s/%s/mod/f_%s%s.%s' % (B, cfg.ARMOR, p, p, cfg.SFX, e); H = {~zlib.crc32(n.encode()) & 0xffffffff: n for n in cfg.MAT}
PIECES = [p for p in ('body', 'arm', 'wst', 'helm') if os.path.exists(P(p, 'mrl3'))]
for p in PIECES:
    d, tex, mats = mrl_dump.load(P(p, 'mrl3'))
    for m in mats:
        n = H[m['hash']]; g = cfg.MAT[n][3]; cb = m['bo'] + 384; o = m['o']; was = d[o + 0x14:o + 0x16].hex() + d[o + 0x18:o + 0x1c].hex(); struct.pack_into('<3f', d, cb, .3, .3, .3); struct.pack_into('<3f', d, cb + 16, g, g, g)
        fl = ('0111', '80700500') if cfg.MAT[n][4] else ('0011', '80700400') if n.startswith('Ana_Ink') else (d[o + 0x14:o + 0x16].hex(), '80700400')
        d[o + 0x14:o + 0x16] = bytes.fromhex(fl[0]); d[o + 0x18:o + 0x1c] = bytes.fromhex(fl[1]); print('MAT', p, n, was, '->', fl, 'glow', g)
    for i, t in enumerate(tex):
        for a_, b_ in cfg.SHARE.items():
            if t.endswith('\\' + a_ + '_BML') or t.endswith('\\' + a_ + '_NM') or t.endswith('\\' + a_ + '_RMT'):
                nt = t.replace('\\' + a_ + '_', '\\' + b_ + '_').encode(); o_ = struct.unpack_from('<QQ', d, 0x18)[0] + i * 0x110 + 16; d[o_:o_ + 0x100] = nt + b'\0' * (0x100 - len(nt)); print('SHARE', t, '->', nt)
    open(P(p, 'mrl3'), 'wb').write(d)
blank = bytearray(open(P('body', 'ctc'), 'rb').read()[:80]); struct.pack_into('<II', blank, 16, 0, 0); ccl0 = open(W + '/out/nativePC/pl/f_equip/%s/body/mod/f_body%s.ccl' % (cfg.ARMOR, cfg.SFX), 'rb').read(); assert len(ccl0) == 16
for p in ('helm', 'leg'): os.makedirs(os.path.dirname(P(p, 'ctc')), exist_ok=True); open(P(p, 'ctc'), 'wb').write(blank); open(P(p, 'ccl'), 'wb').write(ccl0)
ev = bytearray(open(os.path.join(V, 'helm', 'mod', 'f_helm%s.evhl' % cfg.SFX), 'rb').read()); assert ev[4:8] == b'EVHL'; print('EVHL before', struct.unpack_from('<3f', ev, 0x0C), ev[0x26]); struct.pack_into('<3f', ev, 0x0C, 1., 1., 1.); ev[0x26] = 1; open(P('helm', 'evhl'), 'wb').write(ev)          # HelmFace: helm drawn on the face
for p, e in (('body', 'evbd'), ('arm', 'evam'), ('wst', 'evwt'), ('leg', 'evlg')):
    s = os.path.join(V, p, 'mod', 'f_%s%s.%s' % (p, cfg.SFX, e))
    if os.path.exists(s): shutil.copy(s, P(p, e)); print('VIS', p, e)
names = {int(k): v for k, v in json.load(open(W + '/phys_names.json')).items()}; full = cfg.ME + '/modules/ccl/full_body.ccl'
for p in ('body', 'arm', 'wst'): print('== ', p); phys.patch(P(p, 'mod3'), P(p, 'ctc'), P(p, 'ccl'), full, names, p)
