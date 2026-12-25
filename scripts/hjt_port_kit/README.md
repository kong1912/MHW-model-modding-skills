# HJT port kit: game model -> hunter armor, with one settings file per character

Takes a character downloaded from HJT Studio to a finished HelmFace + PartPhysics mod `.zip`, with a shape-key face for the ShapeKeySystem-World plugin, and then checks that zip. Runs without a Blender window (Python with `bpy` 5.3.1) on Linux or WSL.

It contains scripts and settings only. **You supply** the model pack and your own unpacked game files; never commit either.

## Rules
1. **Never copy the scripts for a character.** Everything about a character is in `chars/<name>.py`. If a step cannot do something a character needs, add a setting for it and run the older characters again.
2. **Only show pictures made by `final_check.sh`, run on the exact zip you deliver.** The md5 on the sheet must be the md5 of the installed file. A blink fault once shipped because the pictures came from the build folder of an earlier build.
3. PASS covers only what can be measured. Still look at every picture on the sheet, and say what is imperfect.

## Use
```bash
bash setup.sh ~/hjt_tools <UNPACKED_CHUNKS>        # once: tools at fixed versions + links to your game files
bash build.sh sparxie /path/to/unpacked/Sparxie    # model folder -> zip -> final check
bash build.sh sparxie x face                       # again from one step (the second argument is only read by prep)
bash final_check.sh "some mod.zip" ./check_out     # any finished HelmFace zip, no settings needed
python3 check/compare_zips.py old.zip new.zip      # which files inside differ
```
A build takes about 3 minutes on 4 CPU cores, the check another 3 to 5.

Steps: `prep` (gacha-setup-mhw) -> `pictures` -> `body` (join, cloth chains) -> `skeleton` (hunter bones, legs, floor) -> `pieces` (split, physics ids, export) -> `face` (helm + shape keys) -> `finish` (glow, flags, physics values, collision, `.evhl`) -> `textures` -> `pack` -> final check. Logs and work files are in `<tools>/work/<name>/`.

**New character:** copy the settings file of a character from the same game and run `build.sh`. `prep` does not depend on the settings; when a later step stops, `CHAR=<name> python list_model.py` (with `BLENDER_USER_RESOURCES=<tools>/addons_home` and the tools' Python) lists parts, materials, shapes and bones to fill in. This part is hand work.

## Final check
Unpacks the zip into an empty folder and reads nothing else:

| Check | How |
|---|---|
| Mod rules | [`mod_verify.py --strict-evhl`](../mod_verify.py) |
| Root bone | `rootcheck.py`: no face point may have weight on bone id 0 |
| Closed eyes | `eyes.py`: both blink shapes at full, 5 gaze directions x 3 camera sides; FAIL if one eye point shows in front of the lids |
| Pictures | standing, 18 face shapes, real blink at Blink strength 100 / 270 / 450 %, gaze, idle / run / turn / roll with physics; textures decoded from the `.tex` files in the zip |

Output: `final_check.jpg` (name, md5 and verdict on top) and `final_check.txt`. Exit code `0` PASS, `1` FAIL, `3` INCOMPLETE (a check was skipped because game files are missing).

Not measured, only visible in the pictures: cloth through skin, colours, expression strength. Blender light is not the game's light, and the physics solver is an approximation ([preview limits](../../skills/mhw-toolchain/reference/preview-limits.md)).

Game files it reads from `<tools>/game/`: `pl_face.lmt`, `face_edit_female.fcp`, `face_edit_mot_trans_ctrl.fmtc` (linked by `setup.sh`), and optionally `motions.json` with real hunter motions, made with `pp_lmt_dump.py` from [mhw-physics-preview](https://github.com/kong1912/mhw-physics-preview) (clips `1,129,140,204`). Without `motions.json` it uses that tool's built-in stand-in motion.

## Tested
Sparxie (Honkai: Star Rail) and Chisa (Wuthering Waves), both on `pl126_0000`: rebuilt from the original packs, all models, textures and physics came out the same as in the delivered zips (only the save time inside `.mod3` / `.mrl3` and rounding of at most `0.00001 cm` in the blink shapes differ). The two older faces with the eye fault FAIL the closed-eye check, the fixed ones PASS `[measured]`. Sparxie's face and full blink are `[confirmed in game]`; Chisa's fixed blink is `[untested]` in game. Other games and slots were not tried with this kit.

## Notes
- "id properties not supported" lines in `pieces.log` are display-only (the exporter draws limit cones that `bpy` 5.3 refuses); nothing is missing in the files.
- Material names keep the prefix `Ana_` from the first character built with these scripts.
- `check/fix_closed_eyes.py` repairs the blink shapes of a finished helm `.mod3` without a rebuild (see [shape-key faces](../../skills/mhw-faces/reference/shape-key-faces.md) §4).
- `check/blink_signal.py`, `check/blink_preview.py` and `check/lmtpy.py` are GPL-3.0 (they follow the plugin's blink maths and MHW-FreeKinetics' decoding); everything else is MIT.
