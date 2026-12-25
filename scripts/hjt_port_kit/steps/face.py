"""Step face (from s2.blend): face -> helm for HelmFace, shapes under the plugin's MMD names, exported by toolkit 2.15.3. Everything 100 % on the head bone, only iris + highlights share the game's eye bones."""
import bpy, bmesh, os, sys, json, shutil, traceback, mathutils, numpy as np
import cfg; W = cfg.W; OUT = W + '/out_helm'; S_ = cfg.S; EYE = S_.EYE_SHARE
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT); bpy.ops.wm.open_mainfile(filepath=W + '/s2.blend'); exec(open(cfg.K + '/addons.py').read())
def sel(*objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = objs[-1]
def step(n, fn):
    try: r = fn(); print('STEP', n, r, flush=True); return r
    except Exception as e: print('STEPERR', n, e, flush=True); traceback.print_exc(); raise
face = bpy.data.objects['AnaFace']; tgt = bpy.data.objects['f_mesh Armature']; mcol = bpy.data.collections['f_mesh.mod3']; me = face.data; NV = len(me.vertices)
hcol = bpy.data.collections.new('f_helm.mod3'); [hcol.__setitem__(k, v) for k, v in mcol.items()]; bpy.context.scene.collection.children.link(hcol); harm = tgt.copy(); harm.data = tgt.data.copy(); harm.name = 'f_helm Armature'; hcol.objects.link(harm)
sel(harm); bpy.ops.object.mode_set(mode='EDIT'); keep = lambda n: n.startswith('MhBone_') and int(n[7:]) < 150; [harm.data.edit_bones.remove(e) for e in list(harm.data.edit_bones) if not keep(e.name)]; bpy.ops.object.mode_set(mode='OBJECT')
sel(harm); step('facial_bones', lambda: bpy.ops.mhwi.add_facial_bones('EXEC_DEFAULT', target_armature=harm.name, reference_character='f_face000.fbx')); hb = harm.data.bones
print('INFO bones', len(hb), 'eye bones', [[round(x * 100, 2) for x in hb[n].head_local] for n in ('MhBone_315', 'MhBone_328', 'MhBone_004')])
# shapes: name the plugin knows <- recipe from her own shapes (side: L = +x). う = small round mouth, built from her narrow line + part of her open mouth
c0 = np.empty(NV * 3); kb = me.shape_keys.key_blocks; kb[0].data.foreach_get('co', c0); c0 = c0.reshape(-1, 3)
def D(n): a = np.empty(NV * 3); kb[n].data.foreach_get('co', a); return a.reshape(-1, 3) - c0
sm = lambda x: np.clip(x / .006 * .5 + .5, 0, 1); left = sm(c0[:, 0])[:, None]; left = left * left * (3 - 2 * left)
def narrow(d, k): t = d.copy(); m = np.linalg.norm(d, axis=1) > 1e-6; t[m, 0] -= (c0[m, 0] + d[m, 0]) * k; return t
_D = D; at = lambda n: np.array([a.value for a in me.attributes[n].data]); pid, kind = at('pid'), at('kind'); ink = kind == 1; dd = np.linalg.norm(c0[pid] - c0, axis=1)[ink]; print('INFO ink -> own skin point, distance cm max %.3f' % (dd.max() * 100), 'base points', bool((kind[pid[ink]] != 1).all()))
def D(n): a = _D(n); a[ink] = a[pid[ink]]; return a          # the outline follows the skin it was made from
WINKS = {'ウィンク２': 1, 'ｳｨﾝｸ２右': -1}; KEYS = S_.face_keys(D, left); KEYS = {n: d * (S_.WINK if n in WINKS else 1) for n, d in KEYS.items()}
bpy.context.view_layer.update()
for n, d in KEYS.items():
    if ('zz ' + n) not in kb: k = face.shape_key_add(name='zz ' + n, from_mix=False); k.data.foreach_set('co', (c0 + d).ravel())
bpy.ops.wm.save_as_mainfile(filepath=W + '/s3_keys_tk.blend')
# smooth rounded face normals: her own game lights the face with a picture, so its raw normals make blotches under a normal light
isl = np.arange(NV)
def find(x):
    while isl[x] != x: isl[x] = isl[isl[x]]; x = isl[x]
    return x
for p in me.polygons:
    for v in p.vertices[1:]: isl[find(v)] = find(p.vertices[0])
root = np.array([find(i) for i in range(NV)]); size = np.bincount(root, minlength=NV)[root]; fm = np.zeros(NV, bool)
for p in me.polygons:
    if me.materials[p.material_index].name == 'An_Face': fm[list(p.vertices)] = True
uvm = np.zeros((NV, 2)); [uvm.__setitem__(l.vertex_index, me.uv_layers.active.data[l.index].uv[:]) for l in me.loops]
mouth = fm & S_.mouth_inside(uvm[:, 0], uvm[:, 1]); skin = fm & ~mouth & (size > 400); white = np.zeros(NV, bool)
on = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get('vector', on); on = on.reshape(-1, 3); vn = np.zeros((NV, 3)); vn[[l.vertex_index for l in me.loops]] = on
q = c0 - (0, -.015, .535); pn = q / (np.array([.088, .095, .11]) ** 2); pn /= np.linalg.norm(pn, axis=1, keepdims=True); ssf = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); k = (skin * ssf(-.035, -.06, c0[:, 1]) * float(os.environ.get('NRM', '.9')))[:, None]
vn = vn * (1 - k) + pn * k; vn /= np.maximum(1e-9, np.linalg.norm(vn, axis=1, keepdims=True)); me.normals_split_custom_set_from_vertices(vn.tolist()); print('INFO rounded normals on', int((k > .5).sum()), 'of', int(fm.sum()), 'mouth inside', int(mouth.sum()), 'eye white', int(white.sum()))
VID = {}
# split into solid face / eyes / outline, no keys (written after the export)
OWN = [k.name for k in kb if not k.name.startswith('zz ')][1:]
[face.shape_key_remove(kb[n]) for n in OWN]; face.show_only_shape_key = False
for k in kb:
    k.value = 0
    if k.name.startswith('zz '): k.name = k.name[3:]
kb[0].name = 'Basis'; print('INFO keys', [k.name for k in me.shape_keys.key_blocks]); mn = [m.name for m in me.materials]; G = {'An_Face': 'Ana_Face', 'An_Eye': 'Ana_Eye', 'An_InkFace': 'Ana_InkFace'}; pol = np.array([p.material_index for p in me.polygons]);
im_ = bpy.data.images.load(cfg.png('Ana_Eye')); es_ = im_.size[0]; EA = np.array(im_.pixels[:], np.float32).reshape(es_, es_, 4)[..., :3] * 255; ei = mn.index('An_Eye'); par_ = np.arange(NV)
def fnd(x):
    while par_[x] != x: par_[x] = par_[par_[x]]; x = par_[x]
    return x
for p in me.polygons:
    if p.material_index == ei:
        for v in p.vertices[1:]: par_[fnd(v)] = fnd(p.vertices[0])
isw = {}
for p in me.polygons:
    if p.material_index != ei: continue
    c = np.array([me.uv_layers[0].uv[i].vector for i in p.loop_indices]).mean(0); r = (np.clip(c, 0, .9999) * es_).astype(int); col = EA[r[1], r[0]]; isw.setdefault(fnd(p.vertices[0]), []).append(col.mean() > 150 and col.max() - col.min() < 40)
WHITE = {k for k, v in isw.items() if np.mean(v) > .6} if S_.SPLIT_WHITES else set(); FW = {p.index for p in me.polygons if p.material_index == ei and fnd(p.vertices[0]) in WHITE}; print('INFO eye islands', len(isw), 'white islands', len(WHITE), 'white faces', len(FW), 'iris faces', sum(len(v) for v in isw.values()) - len(FW))
me.attributes.new('vid', 'INT', 'POINT').data.foreach_set('value', np.arange(NV, dtype=np.int32))
for n in ('Ana_Face', 'Ana_Eye', 'Ana_InkFace'):
    m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; ou = N('ShaderNodeOutputMaterial'); bs = N('ShaderNodeBsdfPrincipled'); ti = N('ShaderNodeTexImage'); ti.image = bpy.data.images.load(cfg.png(n), check_existing=True); L(ti.outputs[0], bs.inputs['Base Color']); L(bs.outputs[0], ou.inputs[0]); bs.inputs['Roughness'].default_value = 1.; m.use_backface_culling = True
for n in ('Ana_Face', 'Ana_Eye', 'Ana_EyeW', 'Ana_InkFace'):
    if n == 'Ana_EyeW' and not FW: continue
    o = face.copy(); o.data = me.copy(); o.name = o.data.name = {'Ana_Face': 'Ana_helm_solid', 'Ana_Eye': 'Ana_helm_eye', 'Ana_EyeW': 'Ana_helm_eyewhite', 'Ana_InkFace': 'Ana_helm_ink'}[n]; hcol.objects.link(o); bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if ('Ana_EyeW' if f.index in FW else G[mn[f.material_index]]) != n], context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.to_mesh(o.data); bm.free(); o.data.materials.clear(); o.data.materials.append(bpy.data.materials['Ana_Eye' if n == 'Ana_EyeW' else n]); o.data.polygons.foreach_set('material_index', np.zeros(len(o.data.polygons), np.int32))
    o.vertex_groups.clear(); h = o.vertex_groups.new(name='MhBone_004'); ids = list(range(len(o.data.vertices)))
    if n == 'Ana_Eye':
        FWD = S_.EYE_FORWARD
        for v in o.data.vertices: v.co.y -= FWD
        if o.data.shape_keys:
            for kb_ in o.data.shape_keys.key_blocks:
                for d_ in kb_.data: d_.co.y -= FWD
    if n == 'Ana_Eye' and S_.IRIS_BACK:                     # the iris moves back while the eye closes, so it stays behind the lid
        for kn, sd in WINKS.items():
            for d_ in o.data.shape_keys.key_blocks[kn].data:
                if d_.co.x * sd > 0: d_.co.y += S_.IRIS_BACK
    if n == 'Ana_Eye' and EYE > 0:
        h.add(ids, 1 - EYE, 'REPLACE'); a = o.vertex_groups.new(name='MhBone_315'); b = o.vertex_groups.new(name='MhBone_328'); x = [v.co.x for v in o.data.vertices]; a.add([i for i in ids if x[i] > 0], EYE, 'REPLACE'); b.add([i for i in ids if x[i] <= 0], EYE, 'REPLACE')
    else: h.add(ids, 1., 'REPLACE')
    VID[o.name] = np.array([a.value for a in o.data.attributes['vid'].data])
    for t in [t.name for t in o.data.attributes if t.name in ('pid', 'kind', 'part', 'eyeside', 'vid', 'mhw_parent_vert_idx', 'mhw_see_through')]: o.data.attributes.remove(o.data.attributes[t])
    o.parent = harm; o.matrix_parent_inverse = harm.matrix_world.inverted()
    for m in o.modifiers:
        if m.type == 'ARMATURE': m.object = harm
    if n == 'Ana_InkFace': o.data['Mod3_Mesh_ShadowFlag'] = 17
    print('INFO', o.name, len(o.data.vertices), 'tris', sum(len(p.vertices) - 2 for p in o.data.polygons))
bpy.data.objects.remove(face); pass
bpy.context.scene['mhwi_natives_root'] = OUT; S = bpy.context.scene.mhwi_mrl3_generator; S.global_use_toon = True; was = {x.name for x in bpy.data.collections}; S.mesh_collection = hcol; S.texture_base_path = cfg.TDIR; step('mrl3_refresh', lambda: bpy.ops.mhwi.mrl3_gen_refresh())
for e in S.material_list: e.use_toon = True; e.skip_textures = True
step('mrl3', lambda: bpy.ops.mhwi.mrl3_gen_process()); mrl = next(x.name for x in bpy.data.collections if x.name not in was and x.get('~TYPE') == 'MHW_MRL3_COLLECTION')
be = next(m for m in list(sys.modules.values()) if getattr(m, '__name__', '').endswith('games.mhwi.batch_export')); be.MOD3_EXPORT_SETTINGS['invisibleMantlesModFix'] = False; sc = bpy.context.scene; AR = cfg.ARMOR
for p in ('body', 'arm', 'wst', 'leg'):
    for e in ('mod3', 'mrl3', 'ctc'):
        try: be.set_binding(sc, AR, p, e, '')
        except Exception as x: print('UNBIND', p, e, x)
    be.set_blank(sc, AR, p, False)
sk = next(m for n, m in sys.modules.items() if n.endswith('core.shapekey_export')); pg = sc.mhw_suite_settings.mhwi_shapekeys; print('INFO modes', sk.available_modes('MHWI')); L_ = sk.library('MHWI'); print('INFO rank new names', L_.rank(list(KEYS))[:3]); print('INFO rank her own names', L_.rank(OWN)[:3])
if os.environ.get('TKMODE'): pg.mode = os.environ['TKMODE']
print('INFO settings', pg.export, pg.mode, pg.key_filter, pg.static_normals); be.set_binding(sc, AR, 'helm', 'mod3', hcol.name); be.set_binding(sc, AR, 'helm', 'mrl3', mrl); step('batch_export', lambda: bpy.ops.mhwi.batch_export())
for r, ds, fs in os.walk(OUT):
    for f in fs: print('FILE', os.path.relpath(os.path.join(r, f), OUT), os.path.getsize(os.path.join(r, f)))
bpy.ops.wm.save_as_mainfile(filepath=W + '/s3_tk.blend'); print('DONE s3')
