"""pictures.py <unzipped mod> <out> faces|gaze|views|motion : pictures made only from the files in the zip."""
import json, math, os, struct, sys
import bpy, mathutils
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import unzipped as U
folder, out, what = sys.argv[1:4]; sys.argv = sys.argv[:1]; exec(open(U.KIT + '/addons.py').read()); V = mathutils.Vector; sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
mod = U.Mod(folder); arms = {}; tmp = '%s/_%s' % (out, what); os.makedirs(tmp, exist_ok=True)
for p, f in mod.files.items():
    was = set(bpy.data.objects); bpy.ops.mhw_mod3.import_mhw_mod3(files=[{'name': os.path.basename(f)}], directory=os.path.dirname(f) + '/', loadMaterials=False); arms[p] = next(o for o in bpy.data.objects if o not in was and o.type == 'ARMATURE')
owner = lambda o: next(p for p, a in arms.items() if o.parent == a or any(m.type == 'ARMATURE' and m.object == a for m in o.modifiers))
MESH = {o: owner(o) for o in bpy.data.objects if o.type == 'MESH'}; NAMES = sorted(mod.colour, key=len, reverse=True)


def material(k):
    m = bpy.data.materials.get('R_' + k)
    if m: return m
    m = bpy.data.materials.new('R_' + k); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; t = N('ShaderNodeTexImage'); t.image = bpy.data.images.load(mod.picture(k, tmp)); t.image.alpha_mode = 'CHANNEL_PACKED'
    e = N('ShaderNodeEmission'); b = N('ShaderNodeBsdfDiffuse'); mx = N('ShaderNodeMixShader'); mx.inputs[0].default_value = .4; L(t.outputs[0], e.inputs[0]); L(t.outputs[0], b.inputs[0]); L(e.outputs[0], mx.inputs[1]); L(b.outputs[0], mx.inputs[2]); last = mx.outputs[0]

    def cut(fac, hide):
        y = N('ShaderNodeMixShader'); T = N('ShaderNodeBsdfTransparent'); L(fac, y.inputs[0]); L(last if hide else T.outputs[0], y.inputs[1]); L(T.outputs[0] if hide else last, y.inputs[2]); return y.outputs[0]
    if mod.sheer[k]: last = cut(t.outputs[1], False)
    last = cut(N('ShaderNodeNewGeometry').outputs['Backfacing'], True); o = N('ShaderNodeOutputMaterial'); L(last, o.inputs[0]); return m          # the game hides back faces too


for o in MESH:
    o.visible_shadow = False; o.visible_diffuse = 'Ink' not in o.name; slots = o.material_slots
    if not slots: o.data.materials.append(None); slots = o.material_slots
    for s in slots: n = s.material.name if s.material else o.name; s.material = material(next(k for k in NAMES if k in n))
    if o.data.shape_keys: o.shape_key_clear()
sc.render.engine = 'CYCLES'; sc.cycles.samples = 6 if what == 'motion' else 8; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 1; sc.cycles.transparent_max_bounces = 48; sc.view_settings.view_transform = 'Standard'; sc.render.use_persistent_data = True; sc.render.image_settings.compression = 5
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.65, .7, .7, 1); l = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); l.data.energy = 2; l.rotation_euler = (.8, .3, .5); sc.collection.objects.link(l)
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.clip_start = .01; TILES = []
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
except OSError: font = ImageFont.load_default(17)


def shot(label, target, az, el, size, res):
    a, e = math.radians(az), math.radians(el); d = V((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); cam.location = target + d * 8; cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); cam.data.ortho_scale = size; sc.render.resolution_x = sc.render.resolution_y = res; sc.render.filepath = tmp + '/_shot.png'; bpy.ops.render.render(write_still=True)
    im = Image.open(sc.render.filepath).convert('RGB'); x = Image.new('RGB', (res, res + 26), 'white'); x.paste(im, (0, 26)); ImageDraw.Draw(x).text((6, 3), label, 'black', font); TILES.append(x)


def sheet(cols):
    a, b = TILES[0].size; s = Image.new('RGB', (cols * a, -(-len(TILES) // cols) * b), 'white'); [s.paste(t, (i % cols * a, i // cols * b)) for i, t in enumerate(TILES)]; s.save('%s/%s.png' % (out, what), compress_level=3)


if what in ('faces', 'gaze'):
    F, _ = mod.helm(); H = [o for o, p in MESH.items() if p == 'helm']; flip = lambda c: np.stack([c[:, 0], -c[:, 2], c[:, 1]], 1) / 100; OB = []
    for m in F:          # match each face mesh of the file with its imported object, and prove that the point order is the same
        c = [o for o in H if len(o.data.vertices) == len(m['co']) and np.abs(np.array([v.co[:] for v in o.data.vertices]) - flip(m['co'])).max() < 1e-4]; assert len(c) >= 1, m['name']; H.remove(c[0]); OB.append((c[0], m))
    lid = max((m for _, m in OB if 'Ink' not in m['name']), key=lambda m: len(m['co'])); mv = np.abs(lid['keys'][U.WINK[0]] + lid['keys'][U.WINK[1]]).max(1) > .05; e = flip(lid['co'])[mv]; eye = V((0, float(e[:, 1].mean()), float((e[:, 2].min() + e[:, 2].max()) / 2))); mouth = eye - V((0, 0, .025))
    A = arms['helm']; BB = '+'.join(U.WINK)

    def pose(keys='', gaze=(0, 0)):
        for o, m in OB:
            c = m['co'].copy()
            for k in filter(None, keys.split('+')):
                n, _, q = k.partition('='); c += m['keys'].get(n, 0 * c) * float(q or 1)
            o.data.vertices.foreach_set('co', flip(c).astype(np.float32).ravel()); o.data.update()
        for bn in ('MhBone_315', 'MhBone_328'):
            pb = A.pose.bones[bn]; M = pb.bone.matrix_local; T = mathutils.Matrix.Translation(M.to_translation()); pb.matrix = T @ mathutils.Matrix.Rotation(math.radians(gaze[0]), 4, 'Z') @ mathutils.Matrix.Rotation(math.radians(gaze[1]), 4, 'X') @ T.inverted() @ M
        bpy.context.view_layer.update()
    if what == 'faces':
        for lab, az, k in (('rest', 0, ''), ('both eyes closed', 0, BB), ('closed, from the side', 35, BB), ('wink left', 0, U.WINK[0]), ('surprised', 0, 'びっくり'), ('half closed', 0, 'じと目'), ('lower lid up', 0, '下瞼上げ'), ('angry', 0, '怒り+じと目=.5+口角下げ左+口角下げ右'), ('sad', 0, '困る+口角下げ左+口角下げ右'),
                           ('brows up', 0, '上'), ('brows down', 0, '下'), ('smile', 0, '口角上げ左+口角上げ右'), ('mouth: ah', 0, 'あ'), ('ah, from the side', 35, 'あ'), ('mouth: oo', 0, 'う'), ('mouth wide', 0, '口横広げ'), ('mouth narrow', 0, '口横狭く'), ('laugh', 0, BB + '+あ+口角上げ左+口角上げ右')): pose(k); shot(lab, mouth, az, 2, .19, 300)
        sheet(6)
    else:
        for lab, az, g in (('ahead', 0, (0, 0)), ('left', 0, (20, 0)), ('right', 0, (-20, 0)), ('up', 0, (0, 15)), ('down', 0, (0, -15)), ('ahead, side', 30, (0, 0)), ('left, side', 30, (20, 0)), ('right, side', 30, (-20, 0))): pose('', g); shot('look ' + lab, eye, az, 0, .17, 360)
        sheet(4)
else:
    A = arms['body']; FLOOR = -1.0468; me = bpy.data.meshes.new('floor'); me.from_pydata([(-9, -9, FLOOR), (9, -9, FLOOR), (9, 9, FLOOR), (-9, 9, FLOOR)], [], [(0, 1, 2, 3)]); fo = bpy.data.objects.new('floor', me); sc.collection.objects.link(fo); m = bpy.data.materials.new('floor'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.35, .33, .3, 1); me.materials.append(m)
    if what == 'views':
        for lab, az, el, z, s in (('front', 0, 4, -.05, 2.2), ('side', 90, 4, -.05, 2.2), ('back', 180, 6, -.05, 2.2), ('head', 25, 4, .58, .55), ('head, back', 180, 4, .5, .8), ('waist', 20, -5, -.1, .9)): shot(lab, V((0, 0, z)), az, el, s, 620)
        sheet(3)
    else:
        sys.path.insert(0, U.TOOLS + '/physics/blender_addon'); import mhw_physics_preview as M; M.register(); cv = lambda o: V((o[0], -o[2], o[1])) / 100
        for p in ('body', 'arm', 'wst'):
            f = mod.files.get(p, '')[:-4]
            if not f or not os.path.exists(f + 'ctc'): continue
            A0 = arms[p]; sc.mhw_ctc_toolpanel.importCTCArmature = A0; bpy.ops.mhw_ctc.import_mhw_ctc(files=[{'name': os.path.basename(f) + 'ctc'}], directory=os.path.dirname(f) + '/', loadCCL=False); cd = open(f + 'ccl', 'rb').read(); bon = {int(b.name[7:]): b for b in A0.data.bones if b.name.startswith('MhBone_')}
            for i in range(struct.unpack_from('<I', cd, 8)[0]):          # body collision shapes as point clouds, the form the preview add-on reads
                o_ = 16 + 64 * i; a, b = struct.unpack_from('<HH', cd, o_ + 4); cap = cd[o_ + 8] == 1; r = struct.unpack_from('<f', cd, o_ + 44)[0] / 100
                P = A0.matrix_world @ bon[a].head_local + cv(struct.unpack_from('<3f', cd, o_ + 16)); Q = (A0.matrix_world @ bon[b].head_local + cv(struct.unpack_from('<3f', cd, o_ + 32))) if cap else P.copy(); ax = Q - P; Ln = ax.length; ax = ax.normalized() if Ln > 1e-6 else V((0, 0, 1)); u = ax.orthogonal().normalized(); w_ = ax.cross(u); S = [j * math.pi / 6 for j in range(12)]
                pt = [P + ax * (Ln * k / 6) + (u * math.cos(t) + w_ * math.sin(t)) * r for k in range(7) for t in S] if Ln > 1e-6 else [P + V((math.cos(t) * math.sin(q), math.sin(t) * math.sin(q), math.cos(q))) * r for t in S for q in [k * math.pi / 6 for k in range(7)]]
                me = bpy.data.meshes.new('ccl'); me.from_pydata(pt, [], []); co = bpy.data.objects.new('CCL_%s_%s_%02d_B%d' % (p, 'Capsule' if Ln > 1e-6 else 'Sphere', i, a), me); sc.collection.objects.link(co); co.hide_render = True
        st = sc.mhw_physics_preview; real = os.path.exists(U.GAME + '/motions.json'); st.motion = 'REAL' if real else 'ROUTINE'; st.motions_path = U.GAME + '/motions.json' if real else ''; st.use_ccl = True; print('BAKE', M.bake(bpy.context)); print(st.report[:1500]); print('FRAMES', st.frames)
        for o in bpy.data.objects:
            if o not in MESH and o is not fo and o not in (l, cam): o.hide_render = True
        pb = A.pose.bones['MhBone_013']; low = {}; roll = {}
        for f in range(0, st.frames, 12):
            sc.frame_set(sc.frame_start + f)
            L_ = roll if 309 <= f <= 370 else low
            for p in ('body', 'arm', 'wst'):
                for b in arms[p].pose.bones if p in arms else ():
                    i = int(b.name[7:]) if b.name.startswith('MhBone_') else 0
                    if 150 <= i < 247 or 400 <= i < 460: L_[p, i] = min(L_.get((p, i), 9), (arms[p].matrix_world @ b.head).z - FLOOR)
        x, y = (min(((round(z * 100), k) for k, z in q.items()), default='none') for q in (low, roll)); print('LOWEST cloth joint above the floor, cm: idle/run/turn', x, 'roll', y) if real else print('LOWEST not measured: built-in stand-in motion, no motions.json')
        for lab, f, az in [('stand-in motion', i * st.frames // 10, 20 if i % 2 else 145) for i in range(10)] if not real else (('idle', 40, 20), ('idle, back', 40, 160), ('run', 100, 90), ('run, back', 118, 145), ('turn', 235, 20), ('roll', 318, 60), ('roll', 330, 60), ('roll', 342, 60), ('after the roll', 380, 145), ('end', 485, 20)):
            if f >= st.frames: continue
            sc.frame_set(sc.frame_start + f); hip = A.matrix_world @ pb.head; fw = (A.matrix_world.to_3x3() @ (pb.matrix.to_3x3() @ pb.bone.matrix_local.to_3x3().inverted())) @ V((0, -1, 0)); yaw = math.degrees(math.atan2(fw.x, -fw.y)); shot('%s (frame %d)' % (lab, f), V((hip.x, hip.y, -.05)), az + yaw, 6, 2.5, 420)
        sheet(5)
print('PICTURES DONE', what)
