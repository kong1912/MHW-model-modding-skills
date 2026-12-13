---
name: mhw-troubleshooting
description: Diagnose faults reported in Monster Hunter World Iceborne character, outfit, or VFX mods (eyes not blinking, dots/speckles, holes, wrong brightness, outline desync or cracks, stiff skirts, chest clipping, strands stuck or stretched, slot relocation bleed, missing effects, or game/Blender crashes). Use BEFORE building any fix to identify the root cause from evidence and avoid known wrong guesses.
---

# MHW Troubleshooting

Goal: isolate the real cause from evidence **before** building a fix. Most wasted test iterations come from guess-fixes (e.g., tweaking eyelid weights when the face expression pack is disabled, or testing seven bang tweaks before dumping vertex weight slots).

Full symptom catalogue: [reference/symptoms.md](reference/symptoms.md) (face/eyes, textures/materials/outlines, physics/skirts/chest, body shape, effects, install/slot-relocation/tools, crashes, and upstream findings from `cece8258/mhwi-modding (MIT)`).
Topic deep-dives: `mhw-faces`, `mhw-textures-paint`, `mhw-physics`, `mhw-effects`, `mhw-file-formats`, `mhw-toolchain`, `mhw-removable-outfits`.
Process (backup, review, install, report): `mhw-mod-workflow`.
Portable validator: [mod_verify.py](../../scripts/mod_verify.py) (binary headers, CTC/CCL lengths, cross-piece bone ID collisions, MRL3 texture resolution, EVHL scale).

Evidence tags: `[confirmed in game]` = verified live in MHW Iceborne; `[measured]` = verified in files, renders, or simulator; `[untested]` = wiki, other mods, or theory.
Placeholders: `<MHW_DIR>` = game folder, `<WORKSPACE>` = local working folder, `<UNPACKED_CHUNKS>` = unpacked vanilla game chunks, `<MODS_CACHE>` = mod manager cache.

## Diagnostic Method (Follow in Order)

1. **Check active mods first** `[confirmed in game]`. Confirm what is installed in `<MHW_DIR>/nativePC`: anime face expression pack (`nativePC/pl/common/face_mot/pl_face.lmt`), PartPhysics, HelmFace, competing versions of the same slot, or leftover test files. Run only one character per target armour slot at a time.
2. **Verify the game actually loaded the new build** `[measured]`. Run [mod_verify.py](../../scripts/mod_verify.py) on the zip and hash deployed files in `<MHW_DIR>/nativePC` against the archive. Overwriting a zip in place does nothing until the mod manager re-deploys it and the game restarts; files removed from a rebuilt zip often stay behind as leftovers.
3. **Collect primary evidence**: inspect the in-game screenshot/clip frame by frame (crop and zoom), pull clean vanilla files from `<UNPACKED_CHUNKS>`, and compare against a **working reference build**.
4. **Diff field by field against the working reference** `[measured]`: file list, byte diffs, MRL3 flags/CB values, vertex weight slots, physics bone IDs, CTC/CCL parameters, custom normals/tangents, texture alpha/mips/format, and `.evhl` bytes. Always align meshes (scale + offset) before comparing vertex positions.
5. **Build a calibrated discriminator before editing** `[measured]`. Test the measurement on a known answer first—an uncalibrated metric or a check covering 0 items is not a pass. Proven discriminators:
   - **Solid-colour diagnostic textures**: point each material at a distinct flat colour so the fault's colour directly identifies the offending mesh `[confirmed in game]`.
   - **Per-chain colour textures**: isolate which physics chain layer pokes through `[measured]`.
   - **Decisive extreme-value probe**: set a parameter so extreme (e.g., `colRadius = 4.0`) that it *must* visibly react if the mechanism is alive; zero reaction proves the mechanism is inactive (from `cece8258/mhwi-modding (MIT)`) `[untested]`.
6. **When offline preview fails to reproduce the fault, pose to match the clip** `[measured]`: pose the exported mesh to match the exact failing video frame, verify the render shows the bug, then test candidate fixes on that pose. Offline physics simulators have known mismatches (follow vector, loop length, branch chains, CTC rest frames)—see `mhw-physics`.
7. **Suspect your own pipeline steps first** `[confirmed in game]`. If two fixes in a row produce no change, the hypothesis is wrong: diff against the last working build or test a clean restore. Never deform an author's fitted shapes to chase a weight or normal bug.
8. **One change per test**: diff every rebuilt binary against the previous working build and state exactly what changed. Treat any unverified diagnosis as a **candidate cause** until confirmed in game.

## Top Issues Quick Lookup (Full Table in [reference/symptoms.md](reference/symptoms.md))

| # | Symptom | Real Cause | How to Confirm | Fix | Common Wrong Guesses | Tag |
|---|---|---|---|---|---|---|
| 1 | Anime eyes barely close; sleep gesture half-open | Face pack (`pl_face.lmt`) not installed or disabled | Check `<MHW_DIR>/nativePC/pl/common/face_mot/pl_face.lmt` | Enable the face expression pack; do not distort character weights | Iris overlay flag, 2x lid weights, physics/face ID overlap | `[confirmed in game]` |
| 2 | White dot on one iris, switches eyes with camera angle | Face mesh sclera (eye-white) pokes through bowl-shaped iris when eyes turn | Solid-colour diagnostic textures; measure poke vs. eye turn angle | Push only eye-white sclera vertices back (`+Y` Blender ~`3.0 mm` / safe margin); keep normals | Highlight mesh, metallic iris RMT, shine mesh | `[confirmed in game]` |
| 3 | Speckles on eyes, mouth, or cloth without DLSS/TAA | Soft alpha (`1–254`) rendered as alpha-test dither (+ poor BC7 edges) | Count `1..254` alpha texels per material | Eyes: format 9 (RGBA8) + hard alpha at `0.5` on every mip; bake soft skin shade opaque | Hard-cutting soft skin shade (causes patchy blotches) | `[confirmed in game]` |
| 4 | Holes / see-through on main cloth or face | Main cloth using overlay flag `00700406`, or uniform-alpha shadow overlays over solid skin | Compare MRL3 header flags vs. working build | Set main cloth to solid `80700400`; hide/remove uniform-alpha overlays | Trusting Blender viewport (cannot reproduce MHW flag) | `[measured]` |
| 5 | New texture ~2x too bright in game | TexConv `-f BC7_UNORM_SRGB` run without `-srgb` (double gamma) | Decode `.tex` mip0 to PNG and compare mean RGB with source | Pass `-srgb` (`format 31`, header `u32@17 = 1`); always decode-check | Adjusting material brightness first | `[confirmed in game]` |
| 6 | 3D outline desyncs / floats off skirt or hair in motion | Outline shell lacks identical vertex weights or hybrid skirt blending as main cloth | Compare vertex groups/weights between cloth and outline shell | Copy exact weights and apply identical hybrid skirt blending to both meshes | Thickening outline or tweaking CTC | `[confirmed in game]` |
| 7 | 3D outline cracks at seams or darkens eyes/mouth | Extruded along split normals, or eyelid/eye-socket/mouth/finger verts not excluded | Inspect seam vertices and excluded face zones | Extrude along position-welded smooth area-weighted normals; exclude eyes/lids/mouth/fingers | Increasing offset or changing outline shader | `[confirmed in game]` |
| 8 | Skirt looks stiff after anti-poke-through fix | Thigh-follow weight too high (`0.75/0.50`) + high damping (`0.30`) | Dump thigh vs. physics weights and CTC damping | Capcom hybrid skirt: `0.48 -> 0.25` front/side hem, `0.05` back hem + backward-offset thigh CCL + pendulum (`g=-300, d=0.22, sp=0.03, lim=80 deg`) | Raising gravity or shrinking thigh CCL | `[confirmed in game]` |
| 9 | Long 5-node floor coat sways forever after dodge roll | Mini-skirt damping/spring (`0.22/0.04`) underdamped for 5-node length | Inspect CTC chain damping/spring/limit | Use `g=-200, d=0.28, sp=0.06, lim=66 deg` (front apron: `g=-180, d=0.30, sp=0.08, lim=62 deg`) | Locking bottom nodes | `[confirmed in game]` |
| 10 | Chest jiggle looks muted/stiff despite low damping | `trans > 0` (e.g., `+0.50`) cancels bounce inertia | Dump chest CTC `transForce` | Set `g=0, trans=0.0, d=0.14, sp=0.06, lim=17 deg` | Lowering damping further while keeping `trans > 0` | `[confirmed in game]` |
| 11 | Removable chest armour clips into bouncing chest | Armour piece lacks mirrored chest physics bone or matching CTC values | Compare bone positions and CTC across `body` and removable piece | Mirror exact chest physics bone coordinates and identical CTC parameters for 100% phase lock | Pushing armour geometry outward | `[confirmed in game]` |
| 12 | Vanilla physics bleed or shrunken face after slot relocation | Missing blank `.ctc`/`.ccl` on pieces vanilla owns, or un-neutralized `.evhl` | Run [mod_verify.py](../../scripts/mod_verify.py); inspect `.evhl` `0x0C`/`0x26` | Ship blank 80B `.ctc` + 16B `.ccl` on all 5 pieces; neutralize `.evhl` (`0x0C=(1,1,1)`, `0x26=1`) via [slot_relocate.py](../../scripts/slot_relocate.py) | Only renaming `.mod3`/`.mrl3` | `[confirmed in game]` |
| 13 | Hair strand stuck to arm / cuffs pulled to head | Cross-piece PartPhysics ID (`300+`) collision, or binding bones by ID across pieces | Run [mod_verify.py](../../scripts/mod_verify.py) bone-ID collision check | Renumber conflicting piece (incl. face `.mod3`); never match `MhBone_NNN` blindly across pieces | Blaming PartPhysics plugin | `[confirmed in game]` |
| 14 | Broken MMD/PMX import has stretched eyes or floating legs | Unapplied `matrix_world` transform, broken bone hierarchy, or non-rigid face subtree shift | Compare facial bone offsets vs. `pl_face.lmt` rest offsets and root Z | Bake world transforms before edits; translate `MhBone_004` + full facial subtree rigidly together; ground root height | Re-rigging eyes manually | `[confirmed in game]` |
| 15 | Old look/effect persists after rebuild | Mod manager kept deleted files in `<MHW_DIR>/nativePC`, or zip not re-deployed | Hash `<MHW_DIR>/nativePC` against zip | Back up and delete leftovers; re-deploy mod and restart game | Debugging before verifying deployed hashes | `[confirmed in game]` |

## Crash First Checks & Add-on Pitfalls

- **Game crashes ~14 s after title screen with swapped animation**: replaced Palico dance `.lmt` entries -> bisect by removing `.lmt` first `[confirmed in game]`.
- **Game crashes with custom SharpPluginLoader plugin**: virtual RTTI query (`GetDti()`/`Is()`) on raw memory -> check Windows Event Viewer `.NET Runtime` stack; use safe memory reads + path-text validation `[confirmed in game]`.
- **Game crashes on load after editing `.mrl3`**: corrupt `.mrl3` binary -> validate structure with [mod_verify.py](../../scripts/mod_verify.py) or restore clean backup (`cece8258/mhwi-modding (MIT)`) `[untested]`.
- **Headless Blender crash `AttributeError: 'NoneType' object has no attribute 'use_nodes'` on `scene.world`**: empty homefile blend has `scene.world is None` -> create a world (`bpy.data.worlds.new("World")`, assign to `scene.world`) before setting `use_nodes = True` `[measured]`.
- **General Blender crashes**: zero-area all-index-0 hidden meshes on import; running multiple Blender GPU instances concurrently (Vulkan `DEVICE_LOST`) `[measured]`; two vertex-group rebuild scripts run back-to-back or mutating vertex groups in Edit/Pose mode (`cece8258/mhwi-modding (MIT)`) `[untested]`.
- **Source-verified add-on crash & operator guides** (jump directly to code-verified fixes):
  - **[MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md)**: `showConsole = False` (`wm.console_toggle` on every I/O op), `.tex` operators (`mhw_tex.convert_mhw_tex_dds_files` / `convert_tex_directory`) crashing in `blender -b`, export validation `cursor_warp` dialog in `-b`, Blender 5.3 `normals_split_custom_set_from_vertices` crash on slim `.mod3`, `obj.evaluated_get(dg)` shape-key override, `InvisibleMantlesModEmiFix` slot-0 injection, ignored `useBackfaceCulling` import flag.
  - **[MHW Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)**: pass `'EXEC_DEFAULT'` on dialog ops (`mhwi.auto_create_chains`, `mhwi.add_facial_bones`, `mhwi.split_physics_bones`, `mhwi.set_mesh_display_condition`) in `-b`; `POSE` mode + `chain_role = "head"` on `mhwi.auto_create_chains`; non-PartPhysics `MhBone_150..199` cap (ID `200` inactive); `NormalMap.B = 0` EFX mask rule; probe ops via `'export_mhw_mod3' in dir(bpy.ops.mhw_mod3)` (never `hasattr`).
  - **[MHW EFX Editor](../mhw-toolchain/reference/addons/mhw-efx-editor.md)**: `popup_menu` crash in `-b` on `efx.export_efx` validation errors or dangling refs after deleting vanilla entries (use `efx.eof_toggle_entry` / `resize = 0`, or call `blender_efx.io_tree.export_efx_tree` directly); `recalc_timl_length=False` & `auto_sort_attributes=False`; `EFXFieldItem` backing slots (`byte1_value`/`int3_value`/`float6_value`); simulator `brightness = 0` / colour pad `0` invisibility.
  - **[MHW Anim Tools](../mhw-toolchain/reference/addons/mhw-anim-tools.md)**: Blender `4.5 LTS` target; SHA256 source-identity guard blocking `mhw_anim_tools.export_source_lmt` if source `.lmt` changed on disk; `q14` 255-frame-delta limit; bake constraints/drivers before `analyze_export_action`.
  - **[MHW Free Kinetics](../mhw-toolchain/reference/addons/mhw-freekinetics.md)**: Blender `4.3 LTS / 4.4` only (**Blender 5.0+ incompatible** — `action.fcurves` removed); pass `'EXEC_DEFAULT'` to `freehk.recalculate_ik_bones` / `rescale_animation`; use `freehk.export_selected_to_file` instead of `freehk.export` in `-b` (no `space_data.node_tree`); `uint8` 255-frame-delta limit (`freehk.resample_action`).

## Known Open / Unproven Causes (Do Not Claim Solved)

- Whether the engine ignores a CTC chain's first-joint angular limit (suspected after two root-limit edits had no effect, not conclusively isolated).
- Offline physics preview mismatches: hinge axis orientation, branch-chain parenting, CTC rest-frame snapping, and sub-1% weight truncation are not faithfully emulated in stock preview scripts.
- Very short skirts with narrow thigh bumpers can still exhibit occasional idle pops depending on base geometry and animation extremes.
