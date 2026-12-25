# SPDX-License-Identifier: GPL-3.0-only
# The blink maths follow ShapeKeySystem-World 1.1.3 (moon135246, GPL-3.0), so this file is GPL-3.0, not MIT like the rest of the repository.
"""Blender preview of the face plugin's blink on a finished HelmFace zip.

python blink_preview.py <mod folder with nativePC> <out folder> --game <folder> --codec <shape_codec.py>
    [--eye 6] [--percent 100 200 270 450] [--motion 10] [--blink 0 | --frames A B] [--sheet-only]
--game holds pl_face.lmt, face_edit_female.fcp and face_edit_mot_trans_ctrl.fmtc.
Eyes only: gaze, brows and mouth stay still.
"""
import argparse, glob, importlib.util, io, os, struct, subprocess, zlib
import bpy, mathutils
import numpy as np
import texture2ddecoder
from PIL import Image, ImageDraw, ImageFont
import blink_signal as B
import m3
import mrl_dump

p = argparse.ArgumentParser()
p.add_argument('mod'); p.add_argument('out')
p.add_argument('--game', required=True); p.add_argument('--codec', required=True)
p.add_argument('--eye', type=int, default=B.REF_EYE)
p.add_argument('--percent', type=int, nargs='+', default=[100, 200, 270, 450])
p.add_argument('--motion', type=int, default=10)
p.add_argument('--blink', type=int, help='default: the blink nearest to typical for this eye shape')
p.add_argument('--frames', type=int, nargs=2)
p.add_argument('--size', type=int, default=360)
p.add_argument('--side', type=float, default=0, help='turn the camera, .25 = a little from her left')
p.add_argument('--key-scale', type=float, default=1, help='try stronger blink shapes, preview only')
p.add_argument('--sheet-only', action='store_true')
a = p.parse_args()
os.makedirs(a.out, exist_ok=True)

spec = importlib.util.spec_from_file_location('shape_codec', a.codec)
codec = importlib.util.module_from_spec(spec); spec.loader.exec_module(codec)
helm = glob.glob(a.mod + '/nativePC/pl/f_equip/*/helm/mod/*.mod3')[0]
d = open(helm, 'rb').read(); h = m3.hdr(d); names = m3.mats(d, h); meshes = m3.meshes(d, h)


_, textures, bindings = mrl_dump.load(helm[:-4] + 'mrl3')
bindings = {x['hash']: x['res'] for x in bindings}


def texture(material):
    res = bindings[zlib.crc32(material.encode()) ^ 0xffffffff]
    f = f'{a.mod}/nativePC/' + next(textures[v - 1] for t, _, v in res if 0 < v <= len(textures) and textures[v - 1].endswith('_BML')).replace('\\', '/') + '.tex'
    t = open(f, 'rb').read(); w, hh = struct.unpack_from('<II', t, 24); off = struct.unpack_from('<Q', t, 184)[0]
    size = ((w + 3) // 4) * ((hh + 3) // 4) * 16
    px = np.frombuffer(texture2ddecoder.decode_bc7(t[off:off + size], w, hh), np.uint8).reshape(hh, w, 4)[:, :, [2, 1, 0]]
    out = f'{a.out}/_{material}.png'; Image.fromarray(px).save(out); return out


def material(name):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
    tex = t.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(os.path.abspath(texture(name)))
    em = t.nodes.new('ShaderNodeEmission'); cl = t.nodes.new('ShaderNodeBsdfTransparent')
    geo = t.nodes.new('ShaderNodeNewGeometry'); mix = t.nodes.new('ShaderNodeMixShader'); o = t.nodes.new('ShaderNodeOutputMaterial')
    for x, y in ((tex.outputs[0], em.inputs[0]), (geo.outputs['Backfacing'], mix.inputs[0]), (em.outputs[0], mix.inputs[1]),
                 (cl.outputs[0], mix.inputs[2]), (mix.outputs[0], o.inputs[0])): t.links.new(x, y)
    return m


for o in list(bpy.data.objects): bpy.data.objects.remove(o)
to_blender = lambda v: np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1)
block = d.index(b'MHWKEYS\0')
records = codec.read_block(io.BytesIO(d), block, [m['vc'] for m in meshes])
objects, rest, delta = [], [], []
for m in meshes:
    s = m['stride']; at = h['offs'][4] + m['voff'] + s * (m['vsub'] + m['vbase'])
    v = np.frombuffer(d, np.uint8, m['vc'] * s, at).reshape(-1, s)
    pos = to_blender(v[:, :12].copy().view('<f4').astype(np.float64)); uv = v[:, 20:24].copy().view('<f2').astype(float)
    tri = np.frombuffer(d, '<u2', m['fcnt'], h['offs'][5] + 2 * m['fst']).astype(int).reshape(-1, 3) - m['vsub']
    assert tri.min() == 0 and tri.max() == m['vc'] - 1, ('faces', m['i'], tri.min(), tri.max(), m)
    me = bpy.data.meshes.new(names[m['mat']]); me.from_pydata(pos.tolist(), [], tri.tolist())
    layer = me.uv_layers.new(); loops = np.array([l.vertex_index for l in me.loops])
    layer.data.foreach_set('uv', np.stack([uv[loops, 0], 1 - uv[loops, 1]], 1).ravel())
    me.materials.append(material(names[m['mat']]))
    ob = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(ob)
    rec = records.get(m['i'], {}); keys = rec['keys'][1:] if isinstance(rec, dict) else rec[1]
    ks = {}
    for k in keys:
        r = k['rows']; x = np.zeros_like(pos); x[r['index']] = to_blender(np.asarray(r['delta'], float)); ks[k['name']] = x * (a.key_scale if k['name'] in ('ウィンク２', 'ｳｨﾝｸ２右') else 1)
    objects.append(ob); rest.append(pos); delta.append(ks)
print('KEYS', sorted({k for x in delta for k in x}))

# Aim the camera at whatever the two blink keys move, so any character fits.
moved = np.concatenate([r[(np.abs(x.get('ウィンク２', 0 * r)) + np.abs(x.get('ｳｨﾝｸ２右', 0 * r))).max(1) > .05] for r, x in zip(rest, delta)])
lo, hi = moved.min(0), moved.max(0); mid = (lo + hi) / 2
sc = bpy.context.scene; cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = (hi[0] - lo[0]) * 1.25; cam.data.clip_end = 1000
look = mathutils.Vector((a.side, -1, 0)).normalized()
cam.location = mathutils.Vector((mid[0], mid[1], mid[2])) + look * 100; cam.rotation_euler = (-look).to_track_quat('-Z', 'Y').to_euler()
world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (.62, .66, .7, 1)
W, H = a.size, a.size * 5 // 8
sc.render.engine = 'CYCLES'; sc.cycles.samples = 8; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0
sc.cycles.transparent_max_bounces = 24; sc.render.resolution_x, sc.render.resolution_y = W, H
sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.use_persistent_data = True
sc.render.threads_mode = 'FIXED'; sc.render.threads = max(1, (os.cpu_count() or 1))
cache = {}


def face(weights):
    q = tuple((k, round(float(v) * 50) / 50) for k, v in weights.items())
    if q not in cache:
        for ob, r, x in zip(objects, rest, delta):
            co = r + sum((w * x[k] for k, w in q if w and k in x), np.zeros_like(r))
            ob.data.vertices.foreach_set('co', co.ravel()); ob.data.update()
        sc.render.filepath = os.path.abspath(f'{a.out}/_frame.png'); bpy.ops.render.render(write_still=True)
        cache[q] = Image.open(sc.render.filepath).convert('RGB').copy()
    return cache[q].copy()


game = B.Game(*(f'{a.game}/{n}' for n in ('pl_face.lmt', 'face_edit_female.fcp', 'face_edit_mot_trans_ctrl.fmtc')))
raw, cheeks = game.motion(a.motion); lids = game.lids(raw, a.eye)
found = B.blinks(game, raw)
peaks = B.blink_peaks(game, a.eye); own = B.close_signal(lids)
if a.blink is None: a.blink = int(np.argmin([abs(own[:, i:j].max(1).min() - np.median(peaks)) for i, j in found]))
A, Z = a.frames or (max(0, found[a.blink][0] - 12), found[a.blink][1] + 12)
tracks = {q: B.eye_keys(lids, cheeks, q) for q in a.percent}
closed = {q: np.minimum(t['ウィンク２'], t['ｳｨﾝｸ２右']) for q, t in tracks.items()}
print('blinks in motion', a.motion, found, 'showing', A, Z)
for q in a.percent:
    done = B.strength(peaks, q)
    print(f'{q}%: this blink closes {closed[q][A:Z].max():.0%}; of {len(peaks)} idle blinks, {np.mean(done >= .95):.0%} close fully')
font = ImageFont.load_default(16)


def label(im, text):
    x = Image.new('RGB', (W, H + 26), 'white'); x.paste(im, (0, 26)); ImageDraw.Draw(x).text((6, 3), text, 'black', font); return x


def row(tiles):
    x = Image.new('RGB', (sum(t.width for t in tiles), tiles[0].height)); at = 0
    for t in tiles: x.paste(t, (at, 0)); at += t.width
    return x


tiles = [label(face({}), 'eyes open')]
for q in a.percent:
    f = A + int(np.argmax(closed[q][A:Z])); tiles.append(label(face({k: v[f] for k, v in tracks[q].items()}), f'{q}%: closes {closed[q][f]:.0%}'))
row(tiles).save(f'{a.out}/peak.png')
if not a.sheet_only:
    import imageio_ffmpeg
    size = (W * len(a.percent), H + 26)
    ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % size,
                           '-r', '20', '-i', '-', '-vf', 'pad=ceil(iw/2)*2:ceil(ih/2)*2', '-pix_fmt', 'yuv420p', '-crf', '18', f'{a.out}/blink.mp4'], stdin=subprocess.PIPE)
    for f in range(A, Z):
        ff.stdin.write(row([label(face({k: v[f] for k, v in tracks[q].items()}), f'{q}%: {closed[q][f]:.0%} closed') for q in a.percent]).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
print('renders', len(cache))
