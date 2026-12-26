# MHW Modding Toolkit (Blender Addon Guide)

Complete source-verified reference for **Modding Toolkit** (`modding_toolkit`), Dimcirui's multi-game Capcom modding suite for Blender with deep Monster Hunter World: Iceborne (MHWI) rigging, physics budgeting/splitting, CTC chain automation, facial bone grafting, MRL3/texture generation, and batch import/export support.

## 1. Metadata and Scope

| Field | Value |
|---|---|
| **Addon Name (`bl_info`)** | `Modding Toolkit` (package `modding_toolkit`) |
| **Author** | **Dimcirui** |
| **Version** | `2.10.0` (full source read); `2.15.2` changes & live checks in [Section 6](#6-changes-up-to-2152-2026-12); `2.15.3` face shape keys in [Section 7](#7-face-shape-keys-in-2153) |
| **Canonical Repository** | `https://github.com/Dimcirui/Modding-Toolkit` |
| **License** | **GNU GPL v3.0** (source `.py` & author JSON presets); bundled Capcom reference skeletons/blank templates under `assets/` are excluded (`NOTICE.md`); bundles MIT `texconv.dll` (`matyalatte/Texconv-Custom-DLL`) and `GDeflateWrapper.dll` |
| **UI Locations** | `3D View > Sidebar > MOD Toolkit` (`MHW_PT_main`, `MHW_PT_personal_tools`, `MHW_PT_preset_editor_top`), `Image Editor > Sidebar > MOD Toolkit` (`MT_PT_TexConvert`), `Shader Node Editor > Sidebar > MOD Toolkit` (`NODE_PT_mtk_packed_shader`) |
| **Supported Blender Versions** | `"blender": (3, 0, 0)` minimum; officially targets **Blender 4.x (recommended 4.3+)** and supports **Blender 5.x** (handles 5.x `PoseBone.select` and lazy image loading). Packed shader node group requires Blender `>= 4.0`. |
| **MHWI Companion Dependency** | **MHW Model Editor** (`https://github.com/chikichikibangbang/MHW_Model_Editor`) — required by `mhwi.auto_create_chains`, `mhwi.batch_import`, `mhwi.batch_export`, and `mhwi.mrl3_*` `.tex` export. |
| **Supported Games** | Deep modules: **MHWI**, **MHRS**, **MHWS**, **RE4R**, **RE9** (+ Onimusha). Basic skeleton tools: SF6, DMC5, HD2. Source presets include MMD, VRChat, Arknights: Endfield, Granblue Fantasy, and custom JSONs. |

## 2. MHWI-Specific Feature Breakdown (`games/mhwi/`)

### A. One-Click Import, Alignment, and Facial Rigging (`games/mhwi/operators.py`)
- **One-Click Model Preprocess (`mhwi.preprocess_model`)** `[confirmed in game]`:
  - Auto-detects MMD or VRChat source rig preset.
  - For MMD sources, converts A-pose -> T-pose via `modder.mmd_a_to_tpose()`.
  - Imports the official bundled 86-bone `assets/mhwi/body/f_mesh.mod3` (`male=False`) or `m_mesh.mod3` (`male=True`) — preserving mandatory IK/grounding bones `MhBone_247..254`.
  - Temporarily lifts the reference armature by `SOLE_OFFSET_Z = 1.0468 m` so both rigs stand on `Z = 0`, scales source by arm-height ratio, aligns Y offset, runs `modder.universal_snap()`, and shifts both rigs back down to MHW pelvis origin (`sole Z = -1.0468 m`).
- **Align Non-Physics Bones (`mhwi.align_non_physics`)**: Name-matches two armatures while skipping MHWI physics bone IDs `150–245`.
- **Add Facial Bones (`mhwi.add_facial_bones`)**: Grafts the complete vanilla MHWI facial hierarchy from bundled `assets/reference_skeletons/mhwi/f_face000.fbx` or `m_face000.fbx` onto `MhBone_004` (supports both `MhBone_` and legacy `bonefunction_` prefixes). Aligns only the spine-to-head ancestor chain with `POS_ONLY` so local facial bone offsets are preserved intact.
- **Endfield Face Rename (`mhwi.endfield_face_rename`)**: Renames/merges Arknights: Endfield face vertex groups to MHWI IDs via `assets/facial_maps/endfield_to_mhwi.json`.
- **Set Mesh Display Condition (`mhwi.set_mesh_display_condition`)**: Encodes `.mod3` visibility group IDs (`0, 1, 2, 30–35`, or custom `0..65535`) by renaming selected meshes to `Group_<g>_Sub_<n>__<material>`.

### B. Physics Bone Budgeting, Splitting, and CTC Chain Automation (`games/mhwi/operators.py`, `core/mhwi_physics_budget.py`)
- **MHWI Bone-Budget Rules (`core/mhwi_physics_budget.py`)**:
  - Every `.mod3` has a hard **255-bone** cap (`255 - base_bones` available for physics).
  - **Without PartPhysics unlock plugin**: only `body` can use `300–511`; `arm` / `wst` / `leg` execute physics **only on `150–199`** (`50` non-tail slots), with non-physics chain-end tail bones placed in `200–245` and `260–299` (`86` tail slots, skipping `247–254` IK bones).
  - **With PartPhysics unlock enabled** (`mhwi_physics_unlocked` in addon preferences): all 4 pieces (`body`, `arm`, `wst`, `leg`) use `300–511` up to 255 bones each (`helm` is excluded as HelmFace has no physics).
- **Split & Renumber Physics Bones (`mhwi.split_physics_bones`)**:
  - Groups weight-coupled physics subtrees (`group_roots`, default coupling threshold `0.10`) so splitting never tears a shared cloth panel.
  - Packs subtrees across `body`/`arm`/`wst`/`leg`, duplicates armatures into separate `.mod3` collections (avoiding `MoreThanOneArmature`), splits/moves meshes by dominant face slot, folds foreign boundary weights onto anchors, and executes collision-free two-pass renumbering (`__tmp_phys_i__` -> `MhBone_NNN`, syncing both Armature-bound and unbound child mesh vertex groups).
- **Auto-Create CTC Chains (`mhwi.auto_create_chains`)** `[confirmed in game]`:
  - Requires **Pose Mode** and **MHW Model Editor** (`bpy.ops.mhw_ctc.create_chain_from_bone`).
  - Reads `chain_role` bone markers (`head`, `branch_head`, `main_continue`, `no_chain`); optionally runs bone-color auto-refresh (`auto_refresh=True`), creates a new CTC collection + header (`auto_create_collection=True`, `collection_name=...`), or straightens bone orientation (`straighten_orientation=True`).
  - Uses `core/fork_resolver.py` to split branching trees into linear CTC chains, temporarily detaches non-chain children during creation, reattaches them in `finally`, and runs chain alignment/coloring once at the end.

### C. MHWI Batch Import/Export (`games/mhwi/batch_import.py`, `batch_export.py`)
- **Batch Importer (`mhwi.batch_import_dialog`, `mhwi.scan_import_folder`, `mhwi.batch_import`)**: Scans a mod folder, groups armor/weapon pieces, and imports `.mod3`/`.mrl3`/`.ctc` via MHW Model Editor.
- **Batch Exporter (`mhwi.batch_export_dialog`, `mhwi.batch_export`)**:
  - Supports **HR / MR / SP armor sets** (`assets/mhwi/armor_sets/mhwi_armor_sets.json`) and **weapon sets** (`assets/mhwi/weapon_sets/mhwi_weapon_sets.json`), gender `F` / `M` / `BOTH`.
  - Exports `.mod3`, `.mrl3`, `.ctc` (optional `.ccl` via `mhwi.toggle_ccl`), optional blank `.mod3`/`.evhl` substitution (`mhwi.toggle_blank`), and optional watermark EFX (`mhwi.watermark_toggle`).
  - Default MOD3 export flags set by batch exporter: `autoSolveRepeatedUVs=True`, `preserveSharpEdges=True`, `useBlenderMaterialName=False`, `invisibleMantlesModFix=True`, `exportAllLODs=False`.

### D. MRL3 Generator & Texture Processor (`games/mhwi/mrl3_generator.py`, `mrl3_tex_processor.py`, `mrl3_coef_rules.py`)
- **MRL3 Generator (`mhwi.mrl3_generator_dialog`, `mhwi.mrl3_gen_refresh`, `mhwi.mrl3_gen_process`)**:
  - Analyses Blender materials (or packed shaders) on a `.mod3` collection, selects presets (`assets/mhwi/mrl3_presets/Standard.json` or MHW Model Editor presets), bakes/converts textures, and creates a populated `.mrl3` collection.
  - Supports `use_toon` (sets `EmissiveMap` path equal to `AlbedoMap` for anime glow) and automatic albedo-alpha probing (`_ALPHA_WHITE_EPS = 0.99` on a `128 px` probe copy).
  - **Automatic Transparency Fixup (`mrl3_coef_rules.py`)**: On `PL_Mt` and `Npc_Mt` materials where the generated albedo contains real non-white alpha, automatically upgrades `surfaceCoef` to `(1, 17)` and `alphaCoef` to `(128, 112, 5, 0)` (verified in game).
- **MRL3 + Tex Processor (`mhwi.mrl3_tex_processor_dialog`, `mhwi.mrl3_tex_refresh`, `mhwi.mrl3_tex_process`)**:
  - Per-slot modes: **PBR Compose**, **Direct**, **Default Null Texture**, or **Skip**, persisted per collection.
  - MHWI slot mapping & channel packing:
    - `AlbedoMap` (`_BML`, sRGB): `R/G/B = color`, `A = alpha`
    - `NormalMap` (`_NM`, linear): `R/G = normal X/Y` (with optional per-material GL->DX green flip), **`B = 0`** (deliberately kept black — in MHWI `PL_Mt`, `NormalMap.B` is the EFX rim/emissive mask, NOT normal Z!), `A = 1.0`
    - `RMTMap` (`_RMT`, linear): `R = roughness`, `G = metallic`, `B = translucency`, `A = 1.0`
    - `EmissiveMap` (`_EMI`, sRGB): `R/G/B = emissive`, `A = 1.0`
    - Plus `ColorMaskMap` (`_MSK`), `FxMap` (`_FX`), `FurVelocityMap` (`_FVEL`).
  - Converts via bundled `assets/bin/texconv/texconv.dll` -> MHW Model Editor's `convertDDSFileToTex`.

## 3. Universal Core Tools (`core/`)

### A. X -> Y Skeleton & Physics Conversion (`core/standard_ops.py`, `bone_ops.py`, `editor_ops.py`, `pose_ops.py`)
- **Preset-driven X -> Y pipeline**: Fuzzy bone-name matching (`_`, `.`, space normalized).
  - `modder.normalize_deform_weights` (run first to prevent Auto-Normalize ghost-weight blowup)
  - `modder.universal_snap` (`0. Armature Snap` — `POS_ONLY` / `POS_ROLL` / `FULL` modes, or `same_kind_align` without presets)
  - `modder.apply_standard_x` (`1. Standardize Rename X` — merges auxiliary/corrective bones unless `ignore_aux_bones=False`)
  - `modder.apply_standard_y` (`2. Convert to Game Name Y`) or `modder.direct_convert` (`One-Click Convert X -> Y`)
  - `modder.smart_graft` (`3. Graft Physics Bones (+End Bone)`, with `dissolve_centre=True`, `decimate=False`)
  - Non-physics cleanup: `modder.merge_physics_weights`, `modder.remove_non_base_bones`, `modder.rename_bones_to_target`.
  - Chain-role color tagging (4-color system): `modder.refresh_physics_bone_colors`, `modder.mark_as_main_continue`, `modder.clear_chain_role`, `modder.merge_into_parent`, `modder.set_bone_visibility`.
- **General Bone Tools (`mhw.general_tools(action=...)`)**:
  - `ROLL_ZERO`, `ADD_TAIL`, `MIRROR_X`, `SIMPLIFY_CHAIN` (pairs bones per chain, preserving unweighted tail bone), `MERGE_TO_ACTIVE`, `MERGE_CHAINS`, `ALIGN_POS`, `ALIGN_POS_ROLL`, `ALIGN_FULL`.
- **Pose Tools (`core/pose_ops.py`)**: `modder.mmd_a_to_tpose`, `modder.ree_to_tpose`, and JSON-persisted Pose Transform Recorder (`modder.record_transform`, `apply_transform_forward`, `apply_transform_inverse`).
- **Visual Preset Editor (`core/editor_ops.py`)**: `modder.init_editor`, `pick_bone`, `clear_slot`, `mirror_mapping`, `save_x_preset`, `load_x_preset`, `delete_x_preset`, `convert_preset`.

### B. Mesh, Face, Normal, Outline, Texture, and Porting Tools (`core/mesh_ops.py`, `tex_convert_base.py`, `shader_ops.py`, `*_port_ops.py`)
- **Shape Keys & Face Weights**: `mhw.sk_to_weights` (generic shape key -> vertex weight conversion with threshold, smoothing, seam sync, and axis filter), `mhw.mmd_face_weights` (MMD blink/mouth morphs -> target game face weights).
- **Normals & Geometry**:
  - `mhw.cylindrical_face_normals` (`axis`, `origin`, `only_selected`, `smooth_boundary`, `strength`) — builds stylized anime flat/cylindrical face normals.
  - `mhw.reset_face_normals` (`weld_distance`, `angle_limit`, `shade_smooth`) — resets smooth normals and welds split UV/material seams.
  - `mhw.fix_shape_key_normals`, `mhw.transfer_normals`, `mhw.safe_apply_transform`, `mhw.apply_modifiers_keep_shape_keys`, `mhw.separate_by_materials` (`rename`, `prune_keys`, `prune_groups`, `clean_suffix`, `merge_same_texture`), `mhw.create_outline` (`vertex_group_name`, `thickness=0.001`), `mhw.merge_renamed_vgroups`, `mhw.clear_empty_vgroups`.
- **Standalone Texture & Shader Tools**: `mt.tex_convert_dialog` (Image Editor DDS/`.tex` converter with power-of-2 check), drag-and-drop `mt.tex_drop_to_dds` / `mt.tex_drop_to_png`, and packed PBR shader node group `mtk.add_packed_shader` / `mtk.convert_to_packed_shader` (Blender `>= 4.0`).
- **Cross-Game Porting & Pre-Export Validation**: `mhwi.port_to_mhws`, `mhwi.port_physics_to_mhws`, `mhwi.port_mrl3_to_mdf2`, `mhwi.batch_port_mhrs`, `modder.port_mesh_cross_game`, `modder.convert_chain_cross_game`, `modder.port_mdf_material_cross_game`, and `modder.pre_export_check` (plus `modder.pec_*` auto-fixers).

## 4. Key `bpy.ops.*` Operators for Headless Scripting (`blender -b`)

| Operator ID | Parameters / Context | Headless Usage Notes |
|---|---|---|
| `bpy.ops.mhwi.preprocess_model(male=False)` | Active object = imported MMD or VRChat `ARMATURE` | Imports bundled `f_mesh.mod3`/`m_mesh.mod3` (with `MhBone_247..254`), converts MMD A->T pose, scales, snaps, and grounds to `Z = -1.0468 m`. |
| `bpy.ops.mhwi.auto_create_chains('EXEC_DEFAULT', ...)` | `has_no_markers=False`, `auto_refresh=True`, `auto_create_collection=True`, `collection_name="f_body053_0000"`, `straighten_orientation=False` | **Must be in `POSE` mode** with `armature.pose.bones[head]["chain_role"] = "head"` set on each chain root; requires MHW Model Editor installed. |
| `bpy.ops.mhwi.add_facial_bones('EXEC_DEFAULT', target_armature=..., reference_character='f_face000.fbx')` | `target_armature` (object name), `reference_character` (`f_face000.fbx` or `m_face000.fbx`) | Pass `'EXEC_DEFAULT'` to skip dialog; preserves local facial offsets relative to `MhBone_004`. |
| `bpy.ops.mhwi.split_physics_bones('EXEC_DEFAULT', target='BODY')` | `target='BODY'|'PART'`; respects addon pref `mhwi_physics_unlocked` | Active object = `ARMATURE`; handles 255-bone split + collision-free two-pass `MhBone_NNN` renumbering. |
| `bpy.ops.mhwi.set_mesh_display_condition('EXEC_DEFAULT', preset='0')` | `preset` (`'0','1','2','30'..'35','-1'`) or `preset='-1', group_id=N` | Selected objects = `MESH`; renames to `Group_<g>_Sub_<n>__<mat>`. |
| `bpy.ops.mhwi.align_non_physics()` | 2 selected `ARMATURE`s (active = target) | Aligns all bones except MHWI physics IDs `150–245`. |
| `bpy.ops.modder.normalize_deform_weights()` | Active `ARMATURE` | Normalizes weights on all attached/child meshes (even meshes with empty Armature modifiers). |
| `bpy.ops.mhw.general_tools(action=...)` | `action='ROLL_ZERO'|'ADD_TAIL'|'MIRROR_X'|'SIMPLIFY_CHAIN'|'MERGE_TO_ACTIVE'|'MERGE_CHAINS'|'ALIGN_POS'|'ALIGN_POS_ROLL'|'ALIGN_FULL'` | Edit/Pose mode depending on action; active object = `ARMATURE`. |
| `bpy.ops.mhw.separate_by_materials(...)` | `rename=True`, `prune_keys=True`, `prune_groups=True`, `clean_suffix=True`, `merge_same_texture=False` | Selected `MESH` objects; cleans unused shape keys and vertex groups. |
| `bpy.ops.mhw.cylindrical_face_normals(...)` / `reset_face_normals(...)` | `axis`, `origin`, `only_selected`, `smooth_boundary`, `strength` / `weld_distance`, `angle_limit`, `shade_smooth` | Headless toon-face normal generation or UV-seam normal welding. |

## 5. Known Limitations, Version Constraints, and Pitfalls

1. **Companion Addon Probing (`core/compat.py`)**: Never test for MHW Model Editor with `hasattr(bpy.ops.mhw_mod3, 'export_mhw_mod3')` — Blender's `bpy.ops` proxy creates attributes lazily and always returns `True`. Check `'export_mhw_mod3' in dir(bpy.ops.mhw_mod3)` instead.
2. **`mhwi.preprocess_model` Source Presets & World Transforms**: Only accepts MMD or VRChat skeletons (cancels on Unreal/FBX rigs). After preprocessing, always bake `obj.matrix_world` into vertices and shape keys before performing manual vertex edits (such as sclera push or HelmFace alignment).
3. **`mhwi.auto_create_chains` Mode & Branching Caveat**: Requires `POSE` mode and `'EXEC_DEFAULT'` in headless scripts; if a physics bone tree forks, `fork_resolver` temporarily detaches non-chain children so `create_chain_from_bone` sees linear chains, then reattaches them. Mark `chain_role = "head"` on every intended chain root explicitly in automated pipelines.
4. **MHWI Physics Bone Range Without PartPhysics**: Without the PartPhysics unlock plugin enabled, active physics on `arm`/`wst`/`leg` works **only on `MhBone_150..199`** (50 bones max — ID `200` has no live physics in vanilla!). Always toggle `mhwi_physics_unlocked` in addon preferences if shipping a PartPhysics mod using `300–511` across pieces.
5. **MHWI `NormalMap.B` Is NOT Normal Z**: In MHWI's `PL_Mt` shader, the blue channel of `_NM` drives EFX rim/emissive masks (`PlEmissive`). Leaving non-zero data in `NormalMap.B` causes unintended full-body EFX glow; Modding Toolkit's MRL3 processor intentionally forces `B = 0`.
6. **Blender 4.x vs 5.x API Quirks Handled in Code**:
   - **Blender 5.x bone selection**: `PoseBone.select` replaced `Bone.select` (`mhwi.auto_create_chains` checks `hasattr(head_pb, 'select')`).
   - **Blender 5.x lazy image load**: `bpy.data.images.load()` keeps `has_data == False` until `.size` is accessed.
   - **Blender < 4.0**: Packed shader UI (`mtk.*`) is automatically disabled (`HAS_NODE_PANELS` / `HAS_NODE_INTERFACE` gate).
7. **Dialog Operators in Headless Mode**: `mhwi.auto_create_chains`, `mhwi.add_facial_bones`, `mhwi.split_physics_bones`, and `mhwi.set_mesh_display_condition` all implement `invoke()` popups — always pass `'EXEC_DEFAULT'` when scripting under `blender -b`.

## 6. Changes up to 2.15.2 (2026-12)

Checked against the `2.15.2` release (GitHub `main`, 2026-12-19) and live-tested on an MHWI character build (`pl029_0101` Death Garon α+ HelmFace). The MHWI section is otherwise unchanged since `2.10`. Tags: `[confirmed in game]` = verified live in MHW: Iceborne; `[measured]` = seen in source or binary output; `[untested]` = not yet tried on an MHW build.

| Change | What it means for MHW work | Tag |
|---|---|---|
| **Simplify Chains** (`mhw.general_tools(action='SIMPLIFY_CHAIN')`) keeps weight gradients | Pairs bones along each chain and merges their weights without flattening the soft falloff; unweighted tail bones are skipped | `[untested]` |
| **Split Chain** (`mhw.general_tools(action='SPLIT_CHAIN')`, added 12-09) | Active chain = the one to remove; select exactly two other chain heads. Its weights are split 50/50 onto those two chains bone by bone (overflow to the last bone), then the active chain is deleted. Useful for removing a middle skirt/hair chain without leaving a hole | `[measured]` source, `[untested]` in game |
| **DDS sRGB brightness fix** | Converted `_BML` colour textures export cleanly as BC7 sRGB (`fmt=31`) and `_NM`/`_RMT` as BC7 linear (`fmt=30`); character brightness looked clean in game | `[confirmed in game]` (character models) |
| **Mip chains stop at 8 px** | Converter ends mips at `8×8` (`2048→9 mips`, `1024→8`, `512→7`). Character armor/face textures looked clean in game; keep **full** mip chains (vanilla `.tex` template) for MHW VFX `.tex` files until tested on effects | `[confirmed in game]` (characters), `[untested]` (VFX) |
| **Non-ASCII name cleanup** | New panel lists and renames non-ASCII bone and vertex-group names (common in MMD sources) | `[untested]` on MHW |
| **One A-to-T-Pose button** (`2.14.1` no-middle-finger fix) | One button levels the arms into a T-pose for any source (MMD A-pose or REE) | `[untested]` on MHW |
| **MRL3 Generator material ticks (`generate`) + slug-collision fix** | **Bug in `2.15.2` on MHWI:** calling `mrl3_gen_process` a second time with only a subset of materials ticked (`generate = True`) **appended** a duplicate `Mrl3 Material NN` object instead of replacing the existing one, causing MHW Model Editor export to fail with `Multiple Same Materials`. Delete the old material object first or regenerate into a fresh `.mrl3` collection | `[measured]` |
| **VRChat / Unity source resolver (`2.15.1`–`2.15.2`)** | Reads Unity project roots (`Assets`, skipping `Library`), honours `.prefab` material overrides, suggests nearby `.unitypackage`/folders by GUID, and reconnects single-match missing images by filename. Useful as a Blender import-prep step for VRChat avatars before running the MHWI pipeline | `[untested]` on MHW |

**Not for MHW:** Quick Make, PhysBones/rigid bodies to chains, Fit Colliders, the new pose/pre-export checks and lilToon are **Wilds/RE only** in `2.15.2`.

## 7. Face Shape Keys in 2.15.3

`2.15.3` (2026-12-22) lets `mhwi.batch_export` write Blender shape keys into the `.mod3` (an extra `MHWKEYS` block). In game the **ShapeKeySystem-World** plugin reads the hunter's own face animation and moves the shape keys with matching names. Without that plugin the keys do nothing.

**Needs:** the exporter fork [MHW-Model-Editor-ShapeKeys](https://github.com/moon135246/MHW-Model-Editor-ShapeKeys) instead of the normal MHW Model Editor, and the game plugin [ShapeKeySystem-World](https://github.com/moon135246/ShapeKeySystem-World). The fork uses the same folder name as MHW Model Editor, so try it in a separate Blender user folder (`BLENDER_USER_RESOURCES`) and never enable both.

**State:** the plugin moved a HelmFace character's face in game, with keys written by a separate script in the older v1 format `[confirmed in game]`. The toolkit's own export was compared with that script on one character in Blender `5.3.1` headless: `17 of 17` shapes, movement within `0.0008 cm`, same weights, bones and materials `[measured]`. A character exported by the toolkit (`MHWKEYS` v2, plugin `1.1.3`) plays in game, with a full blink after its closed shape was corrected in the file `[confirmed in game]`. Building the shapes, eye weights, blink strength: [shape-key faces](../../../mhw-faces/reference/shape-key-faces.md).

| Topic | What to do | Tag |
|---|---|---|
| Key names | Use the plugin's names. The toolkit picks a name profile by itself; it knows the MMD names (`あ`, `う`, `ウィンク２`, `じと目`, `怒り`, ...). A game's own names are not recognised (Genshin Impact: `6 of 36`), so rename or rebuild the shapes first | `[measured]` |
| Left / right | If you have both one-sided keys, leave out the both-sides key of the same movement (`まばたき`, `口角上げ`, `口角下げ`), or it is added twice | `[inferred]` |
| Key values | Set every key to `0` before the export; a value that is not `0` becomes the resting face | `[measured]` |
| Outline shell | Give it the same shape keys as the skin under it, or the ink stays behind when the mouth opens | `[measured]` |
| Eyes | The MMD profile has no gaze key. Iris and pupil still turn with bones `315` / `328`; keep the eye whites 100% on `MhBone_004` | `[confirmed in game]` (whites on the eye bones turned with the gaze and covered the lids) |
| Format | The toolkit writes `MHWKEYS` v2. Its exporter's guide asks for v1 with plugin `1.0.3`, so use a newer plugin (`1.1.3` was the one used in game) | `[measured]` |
| Size | Seams get about `2 %` more points than the normal export; positions, UVs and weights stay the same | `[measured]` |
| Mantles fix | `MOD3_EXPORT_SETTINGS["invisibleMantlesModFix"]` in `games/mhwi/batch_export.py` is still `True`: set it to `False`, or `mod_verify.py` fails on a material that is missing from the `.mrl3` | `[measured]` |

## 8. MHWI Buttons in 2.15.4

Used for one full port in Blender `4.5.9`, first by script, then with the mouse. The order of steps and their counts: [button route](../../../mhw-mod-workflow/reference/button-route.md).

| Topic | What to know | Tag |
|---|---|---|
| **One-Click Convert World Model** | Takes any bone template from `assets/presets/import`. The toolkit brings none for Wuthering Waves, Star Rail or Genshin Impact; **Add Bone Templates** in [gacha-setup-mhw](https://github.com/kong1912/gacha-setup-mhw) installs them. Bone names are compared without `_` and capitals | `[confirmed in game]` (Wuthering Waves), `[untested]` (the others) |
| **One-Click Create Chain** (`mhwi.auto_create_chains`) | "Create Directly" shows only when no bone is marked as a chain head. After Convert there are old marks, so neck, arms and fingers get chains. Press **Clear Mark** (`modder.clear_chain_role`) on all bones first | `[measured]` |
| **Create Full Body Collisions** | Fills only the active CTC collection. Set it to the body first, then copy the exported body `.ccl` over the empty one of the other piece | `[measured]` |
| **Rename Physics Bones** | "Use the Remove Physics Limit plugin" = PartPhysics. The window shows which body region goes to which piece | `[confirmed in game]` |
