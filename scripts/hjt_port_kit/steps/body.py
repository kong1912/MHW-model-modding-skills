"""Step body (from prep.blend): one body mesh + one face mesh (all shape keys kept), helper bones folded, cloth chains named, overlay gaps, optional floor lift. Saves s1a.blend."""
import bpy, bmesh, os, sys, json, math, collections, traceback, mathutils, numpy as np, cfg
W = cfg.W; S_ = cfg.S; V3 = mathutils.Vector
bpy.ops.wm.open_mainfile(filepath=W + '/prep.blend'); exec(open(cfg.K + '/addons.py').read())
def sel(*objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.hide_set(False); o.hide_viewport = False; o.select_set(True)
    bpy.context.view_layer.objects.active = objs[-1]
def step(n, fn):
    try: r = fn(); print('STEP', n, r, flush=True); return r
    except Exception as e: print('STEPERR', n, e, flush=True); traceback.print_exc(); raise
src = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); src.name = 'Ana'; B0 = {b.name: (b.head_local.copy(), b.parent.name if b.parent else None) for b in src.data.bones}
if bpy.context.mode != 'OBJECT': bpy.ops.object.mode_set(mode='OBJECT')
FACE = S_.FACE_OBJECTS; SHORT = lambda n: 'An_' + S_.source_material(n)
meshes = {o.name: o for o in bpy.data.objects if o.type == 'MESH'}
for o in meshes.values():
    if o.data.shape_keys and o.name not in FACE: o.shape_key_clear()
    print('INFO mesh', o.name, o.matrix_world.is_identity, o.parent.name if o.parent else None)
for m in bpy.data.materials: m.name = SHORT(m.name)
for o in meshes.values():
    for i, m in enumerate(o.data.materials):
        if m and '.' in m.name and m.name.split('.')[0] in bpy.data.materials: o.data.materials[i] = bpy.data.materials[m.name.split('.')[0]]
# 1 parent map: every lining / outline vertex remembers its cloth vertex -> weights can be copied again after each change
base = [n for n in meshes if not n.startswith('MHW_Outline_') and not n.endswith('_InnerLining')]
groups = {'AnaFace': [n for n in base if n in FACE], 'AnaBody': [n for n in base if n not in FACE]}; out = {}
for gname, bs in groups.items():
    off, parts, tot = {}, [], 0
    for n in bs: off[n] = tot; tot += len(meshes[n].data.vertices); parts.append((n, n, 0))
    for n in meshes:
        p = n[12:] if n.startswith('MHW_Outline_') else n[:-12] if n.endswith('_InnerLining') else None
        if p in bs: parts.append((n, p, 1 if n.startswith('MHW_Outline_') else 2))
    for n, p, kind in parts:
        me = meshes[n].data; N = len(me.vertices); pi = np.arange(N, dtype=np.int32)
        if kind: at = me.attributes['mhw_parent_vert_idx']; pi = np.empty(N, np.int32); at.data.foreach_get('value', pi); assert pi.min() >= 0 and pi.max() < len(meshes[p].data.vertices), n
        a = me.attributes.new('pid', 'INT', 'POINT'); a.data.foreach_set('value', pi + off[p]); a = me.attributes.new('kind', 'INT', 'POINT'); a.data.foreach_set('value', np.full(N, kind, np.int32))
        a = me.attributes.new('part', 'INT', 'POINT'); a.data.foreach_set('value', np.full(N, list(meshes).index(n), np.int32))
        for uv in me.uv_layers: uv.name = 'UVMap'
        while me.color_attributes: me.color_attributes.remove(me.color_attributes[0])
    order = [meshes[n] for n, p, k in parts]; act = order[0]; sel(*order[1:], act); bpy.ops.object.join(); act.name = act.data.name = gname; out[gname] = act
    pid = np.empty(len(act.data.vertices), np.int32); act.data.attributes['pid'].data.foreach_get('value', pid); knd = np.empty(len(pid), np.int32); act.data.attributes['kind'].data.foreach_get('value', knd)
    mp = np.full(tot, -1, np.int64); mp[pid[knd == 0]] = np.nonzero(knd == 0)[0]; assert (mp >= 0).all(); act.data.attributes['pid'].data.foreach_set('value', mp[pid].astype(np.int32)); print('INFO', gname, len(pid), 'base', tot, 'tris', sum(len(p.vertices) - 2 for p in act.data.polygons), [m.name for m in act.data.materials], 'keys', len(act.data.shape_keys.key_blocks) if act.data.shape_keys else 0)
json.dump(list(meshes), open(W + '/parts.json', 'w')); g, face = out['AnaBody'], out['AnaFace']
for o in list(bpy.data.objects):
    if o not in (src, g, face): bpy.data.objects.remove(o)
for o in (g, face):
    o.parent = None
    for m in list(o.modifiers): o.modifiers.remove(m)
assert src.matrix_world.is_identity and g.matrix_world.is_identity and face.matrix_world.is_identity
# 2 weights as arrays
def getw(o):
    names = [x.name for x in o.vertex_groups]; w = np.zeros((len(o.data.vertices), len(names)), np.float32)
    for v in o.data.vertices:
        for e in v.groups: w[v.index, e.group] = e.weight
    return names, w
def setw(o, names, w):
    o.vertex_groups.clear()
    for j, n in enumerate(names):
        col = w[:, j]; idx = np.nonzero(col > 1e-4)[0]
        if not len(idx): continue
        vg = o.vertex_groups.new(name=n); r = np.round(col[idx], 4)
        for u in np.unique(r): vg.add(idx[r == u].tolist(), float(u), 'REPLACE')
MM = S_.BONES
assert all(k in B0 for k in MM), [k for k in MM if k not in B0]
# 3 cloth chains (her own bones). CH[c] = (kept joints, parent); FOLD = dropped joint -> kept joint that takes its weights
CH = {}; FOLD = {}; SPLIT = {}
def chain(c, full, keep, parent):
    CH[c] = ([full[i] for i in keep], parent); ks = sorted(keep)
    for i, b in enumerate(full):
        if i not in keep: FOLD[b] = full[max(k for k in ks if k <= i)] if i > ks[0] else parent
S_.chains(chain, FOLD, SPLIT)
assert all(b in B0 for v, p in CH.values() for b in v), [b for v, p in CH.values() for b in v if b not in B0]
assert all(b in B0 for b in FOLD), [b for b in FOLD if b not in B0]
print('INFO chains', len(CH), 'joints', sum(len(v) for v, p in CH.values()))
names, w = getw(g); ix = {n: j for j, n in enumerate(names)}; co = np.empty(len(g.data.vertices) * 3, np.float32); g.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
base = np.array([a.value for a in g.data.attributes['kind'].data]) == 0; pid = np.array([a.value for a in g.data.attributes['pid'].data])
w = w[pid]                                              # shells take exactly their cloth's weights
def _res(t):
    while t in FOLD: t = FOLD[t]
    return t
FOLD = {b: _res(t) for b, t in FOLD.items()}
for b, t in FOLD.items():
    if b in ix and t in ix: w[:, ix[t]] += w[:, ix[b]]; w[:, ix[b]] = 0
    elif b in ix: print('WARN fold target missing', b, t)
KB = {b for v, p in CH.values() for b in v}; NAMES = {}; HEAD = {}; W2 = {}
def zz(c, i): return 'zz_%s_%02d' % (c, i + 1)
for c, (bs, p) in CH.items():
    for i, b in enumerate(bs): NAMES[(c, i)] = zz(c, i); HEAD[zz(c, i)] = B0[b][0].copy()
soft = lambda x, a: np.clip(.5 + x / (2 * a), 0, 1)
for c, (bs, p) in CH.items():
    for i, b in enumerate(bs):
        col = w[:, ix[b]] if b in ix else np.zeros(len(w), np.float32)
        W2[zz(c, i)] = col.copy()
def main_of(b):
    while b and b not in MM: b = B0[b][1]
    return b or S_.ROOT
for n, j in ix.items():
    if n in KB or n in FOLD: continue
    for t in SPLIT.get(n) or (main_of(n),): W2[MM[t]] = W2.get(MM[t], 0) + w[:, j] / len(SPLIT.get(n) or (1,))
names0, w0 = names, w
names = list(W2); w = np.stack([W2[n] for n in names], 1); w /= w.sum(1, keepdims=True); ix = {n: j for j, n in enumerate(names)}; print('INFO groups', len(names), 'unweighted', int(np.isnan(w).any(1).sum()))
bad = np.nonzero(np.isnan(w).any(1))[0]
if len(bad): print('DBG', [(int(i), [(names0[j], round(float(w0[i, j]), 3)) for j in np.nonzero(w0[i] > 0)[0]]) for i in bad[:5]])
# 3b see-through cloth that lies exactly on solid cloth (the game would flicker): lift it 0.8 mm per layer, drop its hidden lining / outline there; fur base goes under the fur
from mathutils.bvhtree import BVHTree
me = g.data; kind = np.array([a.value for a in me.attributes['kind'].data]); part = np.array([a.value for a in me.attributes['part'].data]); PN = list(meshes); mn = [m.name for m in me.materials]; GAP = .0008
def level(pn, m):
    return 1 if m == 'An_Alpha' else 0
FL = collections.defaultdict(list)
for p in me.polygons:
    v = p.vertices[0]
    if kind[v] == 0: FL[level(PN[part[v]], mn[p.material_index])].append(p.index)
HID = np.zeros(len(co), bool)
for ps in range(4):
    cv = [V3(c.tolist()) for c in co]; push = np.zeros((len(co), 3)); pn_ = np.zeros(len(co))
    for a in sorted(FL):
        if a in (0,): continue
        under = [0] if a == -1 else [b for b in sorted(FL) if 0 <= b < a]
        for b in under:
            T = BVHTree.FromPolygons(cv, [tuple(me.polygons[i].vertices) for i in FL[b]]); N = [me.polygons[i].normal for i in FL[b]]
            for i in FL[a]:
                p = me.polygons[i]
                for q, vs in [(p.center, ())] + [(cv[v].lerp(p.center, .1), (v,)) for v in p.vertices]:
                    h = T.find_nearest(q, .0006)
                    if h[0] is None or h[1].dot(p.normal) < .9: continue
                    k = GAP * (-1 if a == -1 else 1 if b == 0 else 2)
                    for v in vs:
                        if abs(k) >= pn_[v] - 1e-9:
                            push[v] = push[v] + np.array(h[1]) if abs(abs(k) - pn_[v]) < 1e-9 else np.array(h[1]); pn_[v] = abs(k); HID[v] = b == 0 or HID[v]
    L_ = np.linalg.norm(push, axis=1, keepdims=True); L_[L_ == 0] = 1; push = push / L_ * pn_[:, None]; co = (co + push[pid]).astype(np.float32); print('INFO lifted overlay verts pass', ps, int((pn_[kind == 0] > 0).sum()))
vn = np.empty(len(co) * 3, np.float32); me.vertices.foreach_get('normal', vn); co[kind == 2] += vn.reshape(-1, 3)[kind == 2] * .0003          # linings a hair inside their cloth (they sat on the same spot)
KILLF = [p.index for p in me.polygons if kind[p.vertices[0]] and all(HID[pid[v]] for v in p.vertices)]; print('INFO hidden shell faces to drop', len(KILLF))
# 4 tips: MHW needs one more joint after the last weighted bone, or that bone never swings
def chain_nodes(c): return [HEAD[zz(c, i)] for i in range(len(CH[c][0]))]
TIP = {}
for c, (bs, p) in CH.items():
    H = chain_nodes(c); last = zz(c, len(bs) - 1); own = (w[:, ix[last]] > .4) & base; q = co[own]
    d = (H[-1] - H[-2]).normalized() if len(H) > 1 else None
    if d is None or len(H) == 1:
        m = V3(q.mean(0).tolist()) - H[-1] if len(q) else V3((0, 0, -1)); d = m.normalized() if m.length > 1e-4 else V3((0, 0, -1))
    L = float(np.percentile((q - np.array(H[-1])) @ np.array(d), 95)) if len(q) else .05
    TIP[c] = H[-1] + d * max(.03, min(.40, L)); print('TIP', c, len(bs), 'verts', len(q), 'len', round(L, 3))
# 5 lift trains: same bone lengths, each joint a little flatter than the one above, until the cloth clears the floor
FLOOR = float(os.environ.get('FLOOR', '.02')); POS = co.copy(); MATS = {}
def bend(c, s, pw):
    P = chain_nodes(c) + [TIP[c]]; n = len(P) - 1; Q = [P[0].copy()]; R = []
    for i in range(n):
        d = P[i + 1] - P[i]; L = d.length; h = V3((d.x, d.y, 0)); el = math.atan2(d.z, h.length); k = s * ((i + 1) / n) ** pw; e2 = el * (1 - k); hd = h.normalized() if h.length > 1e-4 else V3((0, 1, 0)); nd = V3((hd.x * math.cos(e2), hd.y * math.cos(e2), math.sin(e2)))
        R.append(d.normalized().rotation_difference(nd)); Q.append(Q[-1] + nd * L)
    return P, Q, R
def apply(BD):
    M = {}
    for c, (s, pw) in BD.items():
        P, Q, R = bend(c, s, pw)
        for i, r in enumerate(R): M[zz(c, i)] = np.array(mathutils.Matrix.Translation(Q[i]) @ r.to_matrix().to_4x4() @ mathutils.Matrix.Translation(-P[i]))
    acc = np.zeros((len(co), 3), np.float64); h = np.c_[co, np.ones(len(co))]; done = np.zeros(len(co))
    for n, m in M.items(): k = w[:, ix[n]].astype(np.float64); acc += k[:, None] * (h @ m[:3].T); done += k
    return acc + (1 - done)[:, None] * co, M
LIFT = list(S_.LIFT); BD = {c: (0., 1.) for c in LIFT}
own = {c: np.stack([w[:, ix[zz(c, i)]] for i in range(len(CH[c][0]))]).sum(0) > .5 for c in LIFT}
for it in range(80):
    P2, M = apply(BD); bad = 0
    for c in LIFT:
        z = (P2[own[c], 2] - (0. if c.startswith('bow') else .15) * np.maximum(0, P2[own[c], 1] - .1)).min()          # the hunter's idle tips the hips ~8 deg back: cloth far behind needs extra room
        if z < FLOOR and BD[c][0] < 1.6: BD[c] = (min(1.6, BD[c][0] + .03), BD[c][1]); bad += 1
    if not bad: break
P2, M = apply(BD); print('LIFT', {c: round(BD[c][0], 2) for c in LIFT if BD[c][0]}, {c: round(float(P2[own[c], 2].min()), 3) for c in LIFT}, 'z', round(float(P2[:, 2].min()), 3), 'y max', round(float(P2[:, 1].max()), 3))
g.data.vertices.foreach_set('co', P2.astype(np.float32).ravel()); g.data.update()
for c in LIFT:
    P, Q, R = bend(c, *BD[c])
    for i in range(len(CH[c][0])): HEAD[zz(c, i)] = Q[i]
    TIP[c] = Q[-1]
setw(g, names, w)
bm = bmesh.new(); bm.from_mesh(g.data); lay = bm.verts.layers.int.new('oid'); 
for v in bm.verts: v[lay] = v.index
bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[i] for i in KILLF], context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.to_mesh(g.data); bm.free()
oid = np.array([a.value for a in g.data.attributes['oid'].data]); inv_ = np.full(len(co), -1); inv_[oid] = np.arange(len(oid)); np_ = inv_[pid[oid]]; assert (np_ >= 0).all(), int((np_ < 0).sum()); g.data.attributes['pid'].data.foreach_set('value', np_.astype(np.int32)); g.data.attributes.remove(g.data.attributes['oid']); print('INFO body after clean', len(g.data.vertices), 'tris', sum(len(p.vertices) - 2 for p in g.data.polygons))
# face: helpers into the head, eyes tagged per side; ALL her own shape keys stay on this mesh
fn, fw = getw(face); fp = np.array([a.value for a in face.data.attributes['pid'].data]); fw = fw[fp]; hd = np.zeros((len(fw), 2), np.float32)
for j, n in enumerate(fn): hd[:, 1 if n == S_.NECK else 0] += fw[:, j]
if S_.EYE_BONES:                                          # irises inside the face mesh: found by the bones that move them
    EI = [j for j, n in enumerate(fn) if n.startswith(S_.EYE_BONES)]; ew = fw[:, EI].sum(1); face.data.materials.append(bpy.data.materials.new('An_Eye')); ei_ = len(face.data.materials) - 1
    for p in face.data.polygons:
        if min(ew[v] for v in p.vertices) > .5: p.material_index = ei_
eye = np.array([(face.data.materials[p.material_index].name == 'An_Eye') for p in face.data.polygons]); es = np.zeros(len(fw), np.int32); part = np.array([a.value for a in face.data.attributes['part'].data])
for p, e in zip(face.data.polygons, eye):
    if e:
        for i in p.vertices: es[i] = 1 if face.data.vertices[i].co.x > 0 else -1
face.data.attributes.new('eyeside', 'INT', 'POINT').data.foreach_set('value', es); setw(face, ['Head', 'Neck'], hd); print('INFO face', len(fw), 'iris', int((es != 0).sum()), 'keys', [k.name for k in face.data.shape_keys.key_blocks])
# 6 rebuild the source skeleton
NEXT = {'Hips': 'Spine', 'Spine': 'Chest', 'Chest': '上半身3', '上半身3': 'Neck', 'Neck': 'Head'}
for s, en in (('L', 'Left'), ('R', 'Right')): NEXT.update({en + ' shoulder': en + ' arm', en + ' arm': en + ' elbow', en + ' elbow': en + ' wrist', en + ' wrist': 'MiddleFinger1_' + s, en + ' leg': en + ' knee', en + ' knee': en + ' ankle', en + ' ankle': en + ' toe'})
sel(src); bpy.ops.object.mode_set(mode='EDIT'); E = src.data.edit_bones
for e in E: e.use_connect = False
par = {n: (lambda q: q)(main_of(B0[n][1]) if n != S_.ROOT else None) for n in MM}
for n in [e.name for e in E if e.name not in MM]: E.remove(E[n])
for n, p in par.items(): E[n].parent = E[p] if p else None
for k, v in MM.items(): E[k].name = v
for c, (bs, p) in CH.items():
    pr = E[MM[p]]; pts = [HEAD[zz(c, i)] for i in range(len(bs))] + [TIP[c]]
    for i in range(len(pts)):
        e = E.new(zz(c, i)); e.head = pts[i]; e.tail = pts[i + 1] if i + 1 < len(pts) else pts[i] + (pts[i] - pts[i - 1]).normalized() * .03; e.parent = pr; e.use_connect = False; pr = e
for e in E:
    c = E.get(NEXT[e.name]) if e.name in NEXT else (e.children[0] if len(e.children) == 1 and not e.name.startswith('zz_') else None)
    if c is not None and (c.head - e.head).length > 1e-4: e.tail = c.head.copy()
    elif not e.name.startswith('zz_') and e.parent: d = e.head - e.parent.head; e.tail = e.head + d.normalized() * max(.02, min(.1, d.length))
    if e.name == 'Head': e.tail = e.head + V3((0, 0, .15))
    e.roll = 0.
bpy.ops.object.mode_set(mode='OBJECT'); print('INFO bones', len(src.data.bones), 'cloth', sum(b.name.startswith('zz_') for b in src.data.bones)); json.dump({'CH': {c: [len(b), MM[p]] for c, (b, p) in CH.items()}}, open(W + '/chains.json', 'w'))
for o in (g, face):
    o.parent = src; md = o.modifiers.new('Armature', 'ARMATURE'); md.object = src
bpy.ops.wm.save_as_mainfile(filepath=W + '/s1a.blend'); print('DONE s1a')
