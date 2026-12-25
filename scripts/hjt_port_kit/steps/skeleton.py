"""Step skeleton (from s1a.blend): Toolkit preprocess (arms to T, scale) -> graft onto the hunter skeleton -> leg joints on her joints -> convert. Saves w/s1.blend."""
import bpy, os, json, collections, traceback, mathutils, numpy as np, cfg; V3 = mathutils.Vector
W = cfg.W
bpy.ops.wm.open_mainfile(filepath=W + '/s1a.blend'); exec(open(cfg.K + '/addons.py').read())
def sel(*objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.hide_set(False); o.hide_viewport = False; o.select_set(True)
    bpy.context.view_layer.objects.active = objs[-1]
def step(n, fn):
    try: r = fn(); print('STEP', n, r, flush=True); return r
    except Exception as e: print('STEPERR', n, e, flush=True); traceback.print_exc(); raise
src, g, face = (bpy.data.objects[n] for n in ('Ana', 'AnaBody', 'AnaFace'))
def zs(o): c = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', c); c = c.reshape(-1, 3) @ np.array(o.matrix_world.to_3x3()).T + np.array(o.matrix_world.translation); return c
c0 = zs(g); print('INFO before', c0.min(0).round(3), c0.max(0).round(3))
# tips carry no weight: a trace on the closest cloth vertex keeps them through the graft (folded back in stage 2)
used = {vg.name for vg in g.vertex_groups}; co = c0; free = np.array([a.value for a in g.data.attributes['kind'].data]) == 0; tr = []
for b in src.data.bones:
    if b.name.startswith('zz_') and b.name not in used:
        d = np.linalg.norm(co - np.array(b.head_local), axis=1); d[~free] = 9; i = int(d.argmin()); free[i] = False; g.vertex_groups.new(name=b.name).add([i], .6, 'REPLACE'); tr.append(b.name)
print('INFO tip traces', len(tr))
sel(src); step('preprocess', lambda: bpy.ops.mhwi.preprocess_model())
c1 = zs(g); print('INFO after pre', c1.min(0).round(3), c1.max(0).round(3), 'keys', len(face.data.shape_keys.key_blocks), 'src scale', src.scale[:])
tgt = bpy.data.objects['f_mesh Armature']; before = set(tgt.data.bones.keys()); print('INFO vanilla bones', len(before))
bpy.ops.object.select_all(action='DESELECT'); src.select_set(True); tgt.select_set(True); bpy.context.view_layer.objects.active = tgt
step('graft', lambda: bpy.ops.modder.smart_graft('EXEC_DEFAULT', dissolve_centre=False)); gr = {b.name for b in tgt.data.bones if b.name not in before}; print('INFO grafted', len(gr), 'lost', [b.name for b in src.data.bones if b.name.startswith('zz_') and b.name not in gr], 'extra', [n for n in gr if n not in src.data.bones][:8])
SNAP = [(en + ' ' + j, 'MhBone_%03d' % t, 'MhBone_%03d' % a if a else None) for en, r in (('Left', ((14, 74), (15, 75), (16, 84), (17, 0))), ('Right', ((18, 76), (19, 77), (20, 85), (21, 0)))) for j, (t, a) in zip(('leg', 'knee', 'ankle', 'toe'), r)]
def isp(n): return n.startswith('zz_') or (n.startswith('MhBone_') and int(n[7:]) >= 150 and int(n[7:]) not in range(247, 255))
def prop(b, v):
    for c in b.children:
        if isp(c.name): continue
        if c.use_connect: c.tail += v
        else: c.head += v; c.tail += v
        prop(c, v)
sp = {t: src.matrix_world @ src.data.bones[j].head_local for j, t, a in SNAP}
sel(tgt); bpy.ops.object.mode_set(mode='EDIT'); E = tgt.data.edit_bones; inv = tgt.matrix_world.inverted(); rel = {a: E[a].head - E[t].head for j, t, a in SNAP if a and a in E}; mv = []
for j, t, a in SNAP:
    off = inv @ sp[t] - E[t].head
    if off.length > .001: E[t].head += off; E[t].tail += off; prop(E[t], off); mv.append('%s %.1fcm' % (t[-3:], off.length * 100))
for j, t, a in SNAP:
    if a in rel: d = E[t].head + rel[a] - E[a].head; E[a].head += d; E[a].tail += d
bpy.ops.object.mode_set(mode='OBJECT'); print('INFO leg snap', mv); sel(g, face); step('direct_convert', lambda: bpy.ops.modder.direct_convert())
# high heels: her soles hang 5 cm below the hunter's floor -> thigh + shin a little shorter (foot, shoe and everything above the hip unchanged); pelvis joint back on the centre line
LEGG = ['MhBone_%03d' % i for i in range(14, 22)]; hz = tgt.data.bones['MhBone_014'].head_local.z; az = tgt.data.bones['MhBone_016'].head_local.z; FL = -1.0468
zz_ = [(g.matrix_world @ v.co).z for v in g.data.vertices]; print('INFO az', round(az, 4), 'hz', round(hz, 4), 'mesh z', round(min(zz_), 4), round(max(zz_), 4), 'local', round(min(v.co.z for v in g.data.vertices), 4)); lo = min(zz_); D = FL - lo; sh = lambda z: D * max(0., min(1., (hz - z) / (hz - az))); print('INFO sole', round(lo, 4), 'raise', round(D, 4))
gi = {vg.index for vg in g.vertex_groups if vg.name in LEGG}
for v in g.data.vertices:
    k = min(1., sum(e.weight for e in v.groups if e.group in gi))
    if k > 1e-4: v.co.z += k * sh(v.co.z)
sel(tgt); bpy.ops.object.mode_set(mode='EDIT'); E = tgt.data.edit_bones; hd = {e.name: (e.head.copy(), e.tail.copy()) for e in E if e.name in LEGG + ['MhBone_074', 'MhBone_075', 'MhBone_076', 'MhBone_077', 'MhBone_084', 'MhBone_085']}
for n, (a, b) in hd.items(): E[n].use_connect = False; E[n].head = a + V3((0, 0, sh(a.z))); E[n].tail = b + V3((0, 0, sh(a.z) if n[-2:] in ('16', '17', '20', '21', '84', '85') else sh(b.z)))
e = E['MhBone_013']; dx = -e.head.x; e.use_connect = False; e.head.x += dx; e.tail.x += dx; bpy.ops.object.mode_set(mode='OBJECT')
tb = set(tgt.data.bones.keys())
for o in (g, face):
    gi = {v.index: v.name for v in o.vertex_groups}; c = collections.Counter(gi[e.group] for v in o.data.vertices for e in v.groups if e.weight > .001)
    print('INFO', o.name, 'groups without a bone', {k: x for k, x in c.items() if k not in tb}, 'used', len(c), 'body bones', sorted((k[7:], x) for k, x in c.items() if k.startswith('MhBone')))
h = tgt.data.bones; c1 = zs(g); print('INFO head', [round(x, 3) for x in h['MhBone_004'].head_local], 'hips', [round(x, 3) for x in h['MhBone_013'].head_local], 'range', c1.min(0).round(3), c1.max(0).round(3), 'tgt mw', tgt.matrix_world.translation[:], 'keys', len(face.data.shape_keys.key_blocks))
for j, t, a in SNAP + [('Head', 'MhBone_004', 0), ('Neck', 'MhBone_003', 0), ('Left arm', 'MhBone_006', 0), ('Left elbow', 'MhBone_007', 0), ('Left wrist', 'MhBone_008', 0), ('Hips', 'MhBone_013', 0), ('Chest', 'MhBone_002', 0)]:
    print('JOINT', j, t, [round(x, 3) for x in src.matrix_world @ src.data.bones[j].head_local], [round(x, 3) for x in tgt.matrix_world @ h[t].head_local])
[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'MESH' and o not in (g, face)]          # the hunter's own mesh
bpy.ops.wm.save_as_mainfile(filepath=W + '/s1.blend'); print('DONE s1')
