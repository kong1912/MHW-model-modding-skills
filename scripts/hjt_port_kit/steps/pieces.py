"""Step pieces (from s1.blend): body (torso, clothes) / arm (everything on the head) / wst (the chains named in WAIST) / face kept apart, thigh-follow skirt,
unique physics ids, chains, tinted outlines, MRL3, export to w/out (never the game)."""
import bpy, bmesh, os, sys, json, collections, traceback, mathutils, shutil, numpy as np
import cfg; W = cfg.W; OUT = W + '/out'; V3 = mathutils.Vector
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
bpy.ops.wm.open_mainfile(filepath=W + '/s1.blend'); exec(open(cfg.K + '/addons.py').read())
for k in bpy.context.preferences.addons.keys():
    if 'Modding' in k: bpy.context.preferences.addons[k].preferences.mhwi_physics_unlocked = True
def sel(*objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = objs[-1]
def step(n, fn):
    try: r = fn(); print('STEP', n, r, flush=True); return r
    except Exception as e: print('STEPERR', n, e, flush=True); traceback.print_exc(); raise
def mode(o, m):
    sel(o)
    if bpy.context.mode != m: bpy.ops.object.mode_set(mode=m)
g = bpy.data.objects['AnaBody']; face = bpy.data.objects['AnaFace']; src = bpy.data.objects['Ana']; tgt = bpy.data.objects['f_mesh Armature']; mcol = bpy.data.collections['f_mesh.mod3']; CH = json.load(open(W + '/chains.json'))['CH']; PN = json.load(open(W + '/parts.json'))
for o in (g, face):
    mw = o.matrix_world.copy(); print('INFO mw', [round(x, 5) for r in mw for x in r]); o.parent = None; o.data.transform(mw, shape_keys=True); o.matrix_world = mathutils.Matrix(); o.parent = tgt; o.matrix_parent_inverse = tgt.matrix_world.inverted()
    for m in o.modifiers:
        if m.type == 'ARMATURE': m.object = tgt
    for c in list(o.users_collection): c.objects.unlink(o)
mcol.objects.link(g); src.hide_set(True); me = g.data; NV = len(me.vertices)
fcol = bpy.data.collections.new('AnaFaceWork'); bpy.context.scene.collection.children.link(fcol); fcol.objects.link(face)
at = lambda n: np.array([a.value for a in me.attributes[n].data])
pid, kind, part = at('pid'), at('kind'), at('part'); co = np.empty(NV * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); base = kind == 0
# weights as a table; tip traces out (exact: the trace only scaled the others down)
names = [x.name for x in g.vertex_groups]; w = np.zeros((NV, len(names)), np.float32)
for v in me.vertices:
    for e in v.groups: w[v.index, e.group] = e.weight
ix = {n: j for j, n in enumerate(names)}; tips = {'zz_%s_%02d' % (c, n + 1) for c, (n, p) in CH.items()}
for n in names:
    if n in tips or n.endswith('_End'): w[:, ix[n]] = 0
w /= w.sum(1, keepdims=True); w = w[pid]; assert not np.isnan(w).any()
extra = [b.name for b in tgt.data.bones if b.name.endswith('_End')]; mode(tgt, 'EDIT'); [tgt.data.edit_bones.remove(tgt.data.edit_bones[n]) for n in extra]; bpy.ops.object.mode_set(mode='OBJECT')
miss = [n for n in tips if n not in tgt.data.bones]; assert not miss, miss
chain_of = lambda n: n[3:].rsplit('_', 1)[0] if n.startswith('zz_') else None; CW = {c: w[:, [j for n, j in ix.items() if chain_of(n) == c]].sum(1) for c in CH}
mhb = lambda *i: sum(w[:, ix['MhBone_%03d' % k]] for k in i if 'MhBone_%03d' % k in ix)
# game materials per face; dress faces with see-through picture go to the see-through material; no outline there
mn = [m.name for m in me.materials]; G = list(cfg.MAT); of = {s: G.index(k) for k, v in cfg.MAT.items() for s in v[0]}
uv = me.uv_layers[0].uv; IMG = {}
for k_, f_ in cfg.SKINSRC.items():
    im = bpy.data.images.load(cfg.SRC_TEX + cfg.T + f_ + '.png'); sz = (im.size[1], im.size[0]); IMG[k_] = (np.array(im.pixels[:], np.float32).reshape(sz[0], sz[1], 4)[..., :3] * 255, sz)
def skin(p, n):
    A, sz = IMG[n]; q = np.array([uv[i].vector for i in p.loop_indices]); r = np.array([q.mean(0)] + [q.mean(0) * .4 + x * .6 for x in q]); r = r % 1; c = A[(r[:, 1] * (sz[0] - 1)).astype(int), (r[:, 0] * (sz[1] - 1)).astype(int)]
    R, G, B = c[:, 0], c[:, 1], c[:, 2]; ok = (R > 170) & (R - G > 8) & (R - G < 70) & (R - B > 15) & (R - B < 95) & (G > B - 6)
    return ok.mean() > .6
gm = np.empty(len(me.polygons), int); fb = [None] * len(me.polygons)
def amin(p):
    q = np.array([uv[i].vector for i in p.loop_indices]); r = [q.mean(0)] + [q[a] * (1 - t) + q[(a + 1) % len(q)] * t for a in range(len(q)) for t in (0, .33, .66)] + [q.mean(0) * .5 + x * .5 for x in q]; r = (np.array(r) % 1 * 1023).astype(int); return A[r[:, 1], r[:, 0]].min()
key = lambda vs: tuple(sorted(int(pid[v]) for v in vs)); basef = {}
for p in me.polygons:
    n = mn[p.material_index]
    if n == 'An_Ink': continue
    m = of[n]
    if n in IMG and skin(p, n): m = G.index('Ana_Skin' + n[3:])
    gm[p.index] = m
    if base[p.vertices[0]]: basef[key(p.vertices)] = m
drop = set(); cnt = collections.Counter()
for p in me.polygons:
    if mn[p.material_index] == 'An_Ink':
        m = basef.get(key(p.vertices)); assert m is not None
        if cfg.MAT[G[m]][4]: drop.add(p.index); cnt['ink on see-through dropped'] += 1
        else: gm[p.index] = G.index(cfg.INK[G[m]])
    elif mn[p.material_index] == 'An_Lining' and cfg.MAT[G[basef.get(key(p.vertices), 0)]][4]: gm[p.index] = basef[key(p.vertices)]; cnt['lining of see-through'] += 1
print('INFO', dict(cnt), {G[i]: int(n) for i, n in collections.Counter(gm[[p.index for p in me.polygons if p.index not in drop]].tolist()).items()})
# pieces by island (an island never tears)
par = np.arange(NV)
def find(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for p in me.polygons:
    v = p.vertices; r = find(v[0])
    for u in v[1:]: par[find(u)] = r
isl = np.array([find(i) for i in range(NV)]); isl = isl[pid]; HEADC = [c for c in CH if CH[c][1] == 'Head']; CAPEC = [c for c in CH if c.startswith(cfg.S.WAIST)]
sc = np.stack([mhb(4) + sum(CW[c] for c in HEADC), sum(CW[c] for c in CAPEC), np.zeros(NV, np.float32), np.zeros(NV, np.float32)], 1)
u, inv = np.unique(isl, return_inverse=True); n_ = np.bincount(inv, weights=base); m_ = np.stack([np.bincount(inv, weights=sc[:, j] * base) for j in range(4)], 1) / np.maximum(n_, 1)[:, None]
pc = np.where((m_[:, 0] > .5) , 1, np.where(m_[:, 1] > .3, 2, 0)); piece = pc[inv]
mix = [(int(n_[i]), m_[i].round(2).tolist(), PN[part[u[i]]]) for i in range(len(u)) if .03 < m_[i, 0] < .97 and n_[i] > 30]; print('INFO islands', len(u), 'verts per piece', np.bincount(piece), 'mixed head', mix[:12])
for c in CH:                                             # a chain lives in one piece only; strays go to the joint it hangs from
    home = 1 if c in HEADC else 2 if c in CAPEC else 0; s = (piece != home) & (CW[c] > 0)
    if s.any():
        J = [j for n, j in ix.items() if chain_of(n) == c]; pn = tgt.data.bones['zz_%s_01' % c].parent.name; mv = w[np.ix_(s, J)].sum(1); print('INFO stray', c, int(s.sum()), 'max', round(float(mv.max()), 2)); w[np.ix_(s, J)] = 0; w[s, ix[pn]] += mv
# skirt: thigh follow, 0 at the waist -> .48 just under the hip joint -> .25 hem at the front / sides, .05 at the back; centre strip goes to the hips
SK = [c for c in CH if c.startswith('sk')]; J = [j for n, j in ix.items() if chain_of(n) in SK]; sw = w[:, J].sum(1); hz = tgt.data.bones['MhBone_014'].head_local.z; ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
z, y, x = co[:, 2], co[:, 1], co[:, 0]; up = 1 - ss(hz - .08, hz + .10, z); t = np.clip((hz - .02 - z) / .85, 0, 1) ** .7; bk = ss(.02, .10, y); k = ((.48 - .23 * t) * (1 - bk) + (.48 * (1 - np.minimum(1, t * 3)) + .05 * np.minimum(1, t * 3)) * bk * .5 + 0) * up * np.minimum(1, sw / .35); k[sw < .05] = 0
mv = w[:, J].sum(1) * k; w[:, J] *= (1 - k)[:, None]; leg = ss(.03, .10, np.abs(x)); w[:, ix['MhBone_013']] += mv * (1 - leg)
for b, s in (('MhBone_014', x > 0), ('MhBone_018', x <= 0)): w[:, ix[b]] += mv * leg * s
w = w[pid]; print('INFO skirt verts', int((sw > .05).sum()), 'follow max', round(float(k.max()), 2))
lim = np.sort(w, 1)[:, -8:-7]; w[w < np.maximum(lim, 4e-3)] = 0; w /= w.sum(1, keepdims=True); assert not (w[:, ix['MhBone_000']].any() if 'MhBone_000' in ix else 0)
# materials
for n in G:
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; ou = N('ShaderNodeOutputMaterial'); bs = N('ShaderNodeBsdfPrincipled'); ti = N('ShaderNodeTexImage'); ti.image = bpy.data.images.load(cfg.png(n), check_existing=True); L(ti.outputs[0], bs.inputs['Base Color']); L(bs.outputs[0], ou.inputs[0]); bs.inputs['Roughness'].default_value = 1.; bs.inputs['Metallic'].default_value = 0.; m.use_backface_culling = True
me.materials.clear(); [me.materials.append(bpy.data.materials[n]) for n in G]; me.polygons.foreach_set('material_index', gm.astype(np.int32)); g.vertex_groups.clear()
me.attributes.new('vid', 'INT', 'POINT').data.foreach_set('value', np.arange(NV, dtype=np.int32)); INKI = {G.index(v) for v in cfg.INK.values()}; SHI = {i for i, n in enumerate(G) if cfg.MAT[n][4]}
# split
def cut(name, pcs, col, arm, layer):
    o = g.copy(); o.data = me.copy(); o.name = o.data.name = name; col.objects.link(o); bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); ok = {'solid': lambda m: m not in INKI and m not in SHI, 'ink': lambda m: m in INKI, 'sheer': lambda m: m in SHI}[layer]
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.index in drop or piece[f.verts[0].index] != pcs or not ok(f.material_index)], context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.to_mesh(o.data); bm.free()
    if not len(o.data.vertices): bpy.data.objects.remove(o); print('INFO', name, 'empty'); return None
    vid = np.array([a.value for a in o.data.attributes['vid'].data], dtype=np.int64); W_ = w[vid]
    for j, n in enumerate(names):
        c_ = W_[:, j]; idx = np.nonzero(c_ > 0)[0]
        if len(idx):
            vg = o.vertex_groups.new(name=n); r = np.round(c_[idx], 4)
            for q in np.unique(r): vg.add(idx[r == q].tolist(), float(q), 'REPLACE')
    for a in ('pid', 'kind', 'part', 'vid', 'mhw_parent_vert_idx', 'mhw_see_through'):
        if a in o.data.attributes: o.data.attributes.remove(o.data.attributes[a])
    o.parent = arm
    for m in o.modifiers:
        if m.type == 'ARMATURE': m.object = arm
    sel(o); bpy.ops.object.material_slot_remove_unused()
    if layer != 'solid': o.data['Mod3_Mesh_ShadowFlag'] = 17
    print('INFO', name, len(o.data.vertices), 'tris', sum(len(p.vertices) - 2 for p in o.data.polygons), [m.name for m in o.data.materials], 'groups', len(o.vertex_groups)); return o
COL = {'body': mcol}; ARM = {'body': tgt}
for p in ('arm', 'wst'):
    c = bpy.data.collections.new('f_mesh_%s.mod3' % p)
    for a, b in mcol.items(): c[a] = b
    bpy.context.scene.collection.children.link(c); ar = tgt.copy(); ar.data = tgt.data.copy(); ar.name = 'f_mesh Armature_' + p; c.objects.link(ar); COL[p] = c; ARM[p] = ar
MESH = {p: [x for x in (cut('Ana_%s_%s' % (p, l), i, COL[p], ARM[p], l) for l in ('solid', 'ink', 'sheer')) if x] for i, p in enumerate(('body', 'arm', 'wst'))}
bpy.data.objects.remove(g)
# one id per joint over all pieces, clear of 0-149, 200, 245-255 and the face rig (300-399, 460+)
SAFE = [i for i in range(150, 460) if i != 200 and not 245 <= i <= 255 and not 300 <= i <= 399]; at_ = 0; NAMES = {}
for p in ('body', 'wst', 'arm'):
    a = ARM[p]; mine = [c for c in CH if (c in HEADC) == (p == 'arm') and (c in CAPEC) == (p == 'wst')]; keep = [b.name for b in a.data.bones if chain_of(b.name) in mine]
    mode(a, 'EDIT'); [a.data.edit_bones.remove(e) for e in list(a.data.edit_bones) if e.name.startswith('zz_') and e.name not in keep]; bpy.ops.object.mode_set(mode='OBJECT')
    ids = SAFE[at_:at_ + len(keep)]; at_ += len(keep); assert len(ids) == len(keep)
    for n, i in zip(keep, ids):
        nn = 'MhBone_%03d' % i; a.data.bones[n].name = nn; NAMES[i] = n[3:]
        for o in MESH[p]:
            if o.vertex_groups.get(n): o.vertex_groups[n].name = nn
    for o in MESH[p]: bad = [v.name for v in o.vertex_groups if v.name not in a.data.bones]; assert not bad, (o.name, bad)
    print('INFO', p, 'physics joints', len(keep), 'ids', ids[0], ids[-1], 'bones', len(a.data.bones)); assert len(a.data.bones) <= 255
json.dump(NAMES, open(W + '/phys_names.json', 'w'), indent=0)
ctc = {}
for p in ('body', 'arm', 'wst'):
    was = {x.name for x in bpy.data.collections}; mode(ARM[p], 'POSE'); step('chains_' + p, lambda: bpy.ops.mhwi.auto_create_chains('EXEC_DEFAULT', has_no_markers=True, auto_refresh=True, auto_create_collection=True, collection_name='f_' + p))
    bpy.ops.object.mode_set(mode='OBJECT'); new = [x for x in bpy.data.collections if x.name not in was and 'CTC' in str(x.get('~TYPE', ''))]; ctc[p] = ([x for x in new if x.name.endswith('.ctc')] or new or [None])[0]
bpy.context.scene['mhwi_natives_root'] = OUT; S = bpy.context.scene.mhwi_mrl3_generator; S.global_use_toon = True; mrl = {}
for p in ('body', 'arm', 'wst'):
    was = {x.name for x in bpy.data.collections}; S.mesh_collection = COL[p]; S.texture_base_path = cfg.TDIR; step('mrl3_refresh_' + p, lambda: bpy.ops.mhwi.mrl3_gen_refresh())
    for e in S.material_list: e.use_toon = True; e.skip_textures = True
    step('mrl3_' + p, lambda: bpy.ops.mhwi.mrl3_gen_process()); mrl[p] = next((x.name for x in bpy.data.collections if x.name not in was and x.get('~TYPE') == 'MHW_MRL3_COLLECTION'), None)
st = bpy.context.scene.mhw_suite_settings; st.mhwi_gender = 'F'
for tab, at2 in (('MR', 'mhwi_selected_mr_armor'), ('HR', 'mhwi_selected_hr_armor'), ('LR', 'mhwi_selected_lr_armor')):
    try: st.mhwi_rank_tab = tab; setattr(st, at2, cfg.ARMOR); print('INFO rank', tab); break
    except TypeError: pass
be = next(m for m in list(sys.modules.values()) if getattr(m, '__name__', '').endswith('games.mhwi.batch_export')); be.MOD3_EXPORT_SETTINGS['invisibleMantlesModFix'] = False; sc_ = bpy.context.scene; AR = cfg.ARMOR
for p in ('body', 'arm', 'wst'):
    be.set_binding(sc_, AR, p, 'mod3', COL[p].name); be.set_binding(sc_, AR, p, 'mrl3', mrl[p])
    if ctc.get(p): be.set_binding(sc_, AR, p, 'ctc', ctc[p].name)
for p in ('leg',): be.set_blank(sc_, AR, p, True)
step('batch_export', lambda: bpy.ops.mhwi.batch_export())
for r, ds, fs in os.walk(os.path.join(OUT, 'nativePC')):
    for f in fs: print('FILE', os.path.relpath(os.path.join(r, f), OUT), os.path.getsize(os.path.join(r, f)))
bpy.ops.wm.save_as_mainfile(filepath=W + '/s2.blend'); print('DONE s2')
