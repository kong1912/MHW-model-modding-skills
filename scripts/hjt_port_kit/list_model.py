"""CHAR=<name> python list_model.py : parts, materials, shapes and bones of work/<name>/prep.blend, to fill in a new settings file."""
import bpy, cfg
bpy.ops.wm.open_mainfile(filepath=cfg.W + '/prep.blend'); used = {}
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    print('PART', o.name, len(o.data.vertices), 'materials', [m.name for m in o.data.materials])
    if o.data.shape_keys: print('SHAPES', o.name, [k.name for k in o.data.shape_keys.key_blocks])
    for v in o.data.vertices:
        for g in v.groups: n = o.vertex_groups[g.group].name; used[n] = used.get(n, 0) + 1
for b in next(o for o in bpy.data.objects if o.type == 'ARMATURE').data.bones: print('BONE', b.name, '<', b.parent.name if b.parent else '-', [round(x, 3) for x in b.head_local], 'points', used.get(b.name, 0))
