import bpy, addon_utils
for m in ('MHW_Model_Editor-main', 'Modding-Toolkit-main'):
    try: print('EN', m, addon_utils.enable(m, default_set=True, persistent=False))
    except Exception as e: print('EN ERR', m, e)
for k in bpy.context.preferences.addons.keys():
    p = bpy.context.preferences.addons[k].preferences
    if "MHW_Model" in k and p: p.showConsole = False
