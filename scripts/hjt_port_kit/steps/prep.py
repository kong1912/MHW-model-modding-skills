"""Step prep: the gacha-setup add-on reads the original model and bakes its pictures -> prep.blend + source_tex/."""
import bpy, addon_utils, os, sys, cfg
for m in ('io_scene_ueformat', 'MHW_Model_Editor-main', 'Modding-Toolkit-main', 'setup_wizard'): print('EN', m, addon_utils.enable(m, default_set=True, persistent=False))
for k in bpy.context.preferences.addons.keys():
    p = bpy.context.preferences.addons[k].preferences
    if 'MHW_Model' in k and p and hasattr(p, 'showConsole'): p.showConsole = False
os.makedirs(cfg.SRC_TEX, exist_ok=True)
print('PREP', bpy.ops.mhw_gacha.run_zzz_mhw_prep('EXEC_DEFAULT', filepath=sys.argv[1], output_textures_dir=cfg.SRC_TEX.rstrip('/'), clear_scene_first=True, bake_root_transforms=True, report_output_path=cfg.W + '/prep_summary.json'))
bpy.ops.wm.save_as_mainfile(filepath=cfg.W + '/prep.blend')
for o in bpy.data.objects:
    if o.type == 'MESH': print('OBJ', o.name, len(o.data.vertices), [m.name for m in o.data.materials], len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0)
