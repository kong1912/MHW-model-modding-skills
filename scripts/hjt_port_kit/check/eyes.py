"""eyes.py <unzipped mod> <out> : with both eyes fully closed, does any part of the eye still show?
Counts eye points in front of the closed lids for 5 gaze directions x 3 camera sides. Exit 1 if any shows or a blink shape is missing."""
import json, math, sys
import numpy as np
import bpy  # makes mathutils available
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
import unzipped as U
F, pivot = U.Mod(sys.argv[1]).helm(); out = sys.argv[2]; move = lambda m: sum(np.linalg.norm(m['keys'].get(k, m['co'] * 0), axis=1).max() for k in U.WINK)
solid = [m for m in F if 'Ink' not in m['name']]; face = max(solid, key=lambda m: len(m['co'])); irises = [m for m in solid if m is not face and m['eye'].max() > .01]; eyes = [m for m in solid if m is not face and m['name'] in {x['name'] for x in irises}]
bad = [];  rows = []
if not all(any(k in m['keys'] and np.abs(m['keys'][k]).max() > .05 for m in solid) for k in U.WINK): bad.append('a blink shape is missing')
if not irises: bad.append('no iris follows the eye bones')
closed = lambda m: m['co'] + sum(m['keys'].get(k, 0) for k in U.WINK)
lids = BVHTree.FromPolygons(closed(face).tolist(), face['tri'].tolist()); total = sum(len(m['co']) for m in eyes)
for gx, gy in ((0, 0), (20, 0), (-20, 0), (0, 10), (0, -15)):
    R = np.array(Matrix.Rotation(math.radians(gx), 3, 'Y') @ Matrix.Rotation(math.radians(-gy), 3, 'X'))
    for side in (0, .5, -.5):
        view = Vector((side, 0, 1)).normalized(); seen = 0
        for m in eyes:
            for p, w in zip(closed(m), m['eye']):
                c = pivot[315 if p[0] > 0 else 328]; o = Vector(p + w * (R @ (p - c) + c - p)) + view * 1e-3; hidden = False
                for _ in range(20):
                    hit, n, _, _ = lids.ray_cast(o, view)
                    if hit is None: break
                    if n.dot(view) > 0: hidden = True; break
                    o = hit + view * 1e-4
                seen += not hidden
        rows.append((gx, gy, side, seen))
worst = max(r[3] for r in rows)
if worst: bad.append('%d of %d eye points show through the closed lids (worst view)' % (worst, total))
print('CLOSED EYES', 'FAIL: ' + '; '.join(bad) if bad else 'PASS: 0 of %d eye points visible in %d views' % (total, len(rows))); print('gaze x, gaze y, camera side: visible', rows)
sys.exit(bool(bad))
