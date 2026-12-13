# MHW Model Editor (Blender Add-on Reference)

Comprehensive feature, operator, and headless-scripting reference sourced directly from the **MHW Model Editor** add-on codebase (`V0.12`).

---

## 1. Metadata and Compatibility

| Field | Value |
|---|---|
| **Add-on Name (`bl_info["name"]`)** | `MHW Model Editor` |
| **Authors (`bl_info["author"]`)** | `诸葛不太亮` (`chikichikibangbang`), `NSACloud` (adapted from NSACloud's *RE Mesh Editor* & *RE Chain Editor*) |
| **Audited Version** | `0.12` (2025-12-10, Beta) |
| **License** | GPL-3.0-or-later (`LICENSE.GPL`) |
| **Blender Compatibility** | Minimum `2.93.0` (`bl_info`); drag-and-drop import/texture conversion requires **`4.1+`**; fast `useDDS` texture caching requires **`4.2+`**; **`5.0–5.2`** supported (see Blender 5.3 custom-normals caveat in Section 4) |
| **Canonical GitHub Repo** | `https://github.com/chikichikibangbang/MHW_Model_Editor` |
| **Wiki / Issue Tracker** | `https://github.com/chikichikibangbang/MHW_Model_Editor/wiki` · `.../issues` |
| **Nexus Mods Mirror** | `https://www.nexusmods.com/monsterhunterworld/mods/8390` |
| **Supersedes** | Legacy `Mod3-MHW-Importer` and standalone `MHW_CTC_CCL_Editor` (existing chain presets can be copied over via **Open Preset Folder**) |

---

## 2. Feature Breakdown by Module

### A. MOD3 Module (`modules/mod3/`, Sidebar Tab: `MHW Mesh` → `MHW Mesh Tools`)
- **Import / Export:** Fast binary `.mod3` I/O (`mhw_mod3.import_mhw_mod3`, `mhw_mod3.export_mhw_mod3`) with optional nested parent collections (`<name>` containing `.mod3`, `.mrl3`, `.ctc`), per-LOD sub-collections (`LOD ALL - ...` or `Main Mesh LOD0 - ...`), and sub-collection grouping inside `.mod3` for variant visibility toggling (`visibleOnly=True`).
- **Proper 8-Weight & Encrypted-MOD3 Handling:** Eliminates the legacy importer's "negative weight" corruption on 8-weight meshes (e.g., Dante/Frostfang/Fatalis/head meshes) so 8-weight meshes and facial weight transfers export cleanly `[measured]`. Automatically filters illegal/corrupted submeshes on import so "encrypted" community `.mod3` files can still load.
- **Automatic Bounds & Attributes:** Automatically computes mesh/bone bounding spheres, AABBs, and OBBs on export, and preserves or auto-populates mesh metadata (`Mod3_Mesh_ShadowFlag`, `blocklabel`, `weightdynamics`, `Mod3_Mesh_Index`).
- **Mesh & Collection Utilities:**
  - `mhw_mod3.create_mod3_collection` / `mhw_mod3.create_nested_collections` — initializes properly tagged collections (`MHW_MOD3_COLLECTION`, `MHW_MRL3_COLLECTION`, `MHW_CTC_COLLECTION` + `CTC_HEADER` empty).
  - `mhw_mod3.rename_meshes` — formats mesh names to `Group_0_Sub_N__<MaterialName>`.
  - `mhw_mod3.set_mesh_group_id` — batch-updates `Group_X` IDs across selected meshes (`0..65535`).
  - `mhw_mod3.delete_loose_geometry` — strips loose vertices/edges that fail export pre-checks.
  - `mhw_mod3.remove_empty_vertex_groups` / `mhw_mod3.limit_total_normalize` — cleans empty vertex groups and clamps/normalizes bone influences for `.mod3` export.
  - `mhw_mod3.bake_normal_to_vertex_color` — bakes world/object/tangent normals into a vertex color layer (default `"World Space Normal"`, configurable RGB swizzle).
- **Pre-Export Validator (`mod3_export_errors.py`):** Validates `<= 65,535` vertices per submesh, `<= 255` bones per armature, single armature per collection, unique LOD levels, valid `MhBone_NNN` names, and material assignments.

### B. MRL3 Module (`modules/mrl3/`, Sidebar Tab: `MHW Mesh` → `MHW Mrl3 Tools`, `Presets` + Properties → Data → `Mrl3 Material Properties`)
- **Import / Export:** Imports `.mrl3` material entries as Empty objects inside a `.mrl3` collection (`Mrl3MaterialPG`: `materialName`, `materialNameHash`, `mmtrHash`, `mmtrName`, `shaderHash`, `surfaceCoef`, `alphaCoef`, `linkedMaterial`, `mapList_items`, `samplerList_items`, `propertyBlock_items`). Supports arbitrary and UTF-8/Chinese material names as long as `.mod3` and `.mrl3` names match.
- **Live Shader Linking:** Setting `linkedMaterial` binds a `.mrl3` material object to its Blender shader material so edits to supported texture paths and CB parameters update the viewport material in real time.
- **Material Utilities:**
  - `mhw_mrl3.create_mrl3_collection` — creates an empty `.mrl3` collection.
  - `mhw_mrl3.reindex_mrl3_materials` — renumbers material entries cleanly.
  - `mhw_mrl3.add_preset_material`, `mhw_mrl3.save_selected_as_preset`, `mhw_mrl3.open_preset_folder` — reusable JSON material preset library.
  - `mhw_mrl3.replace_string` — batch find-and-replace across texture paths inside `.mrl3` material map lists.
- **Bundled Lookup Dictionaries (`modules/mrl3/dict/`, loaded lazily via `mrl3_dicts.py`):**
  - `master_material_dict.json` (~227 KB) — maps `mmtrHash` → master material resource definitions (`t*` textures and `CB*` constant buffers).
  - `property_dict.json` (~330 KB) — CB property field names, byte layouts, and types.
  - `block_format_dict.json` (~11 KB) — shader block format metadata.
  - `various_hash_dict.json` (~16.3 MB) — ~260,000 material/resource name ↔ hash entries (credited to AsteriskAmpersand's MRL3 Editor).
- **Bundled Default Game Textures (`modules/chunk/Assets/default_tex/`):** Ships vanilla fallback `.tex` files (`null_black.tex`, `null_black_alpha_BM.tex`, `null_white.tex`, `null_NM.tex`, `null_RMT.tex`, `null_CMML.tex`, cubemaps in `CM/`, etc.) so `.mrl3` previews resolve default slots even without a full chunk unpack.

### C. CTC Module (`modules/ctc/`, Sidebar Tab: `MHW Chain` → `MHW CTC & CCL Tools`, `Clipboard`, `Presets`, `Visibility`, `Properties` + Data Properties Panels)
- **Import / Export:** Imports/exports `.ctc` physics hierarchies (`CTC_HEADER` → `MHW_CTC_CHAIN` → linked `MHW_CTC_NODE` empties + angle-limit gizmos), optionally bundling `.ccl` I/O (`loadCCL=True`, `exportCCL=True`).
- **Chain & Bone Construction:**
  - `mhw_ctc.create_ctc_collection` — creates `.ctc` collection + `CTC_HEADER`.
  - `mhw_ctc.create_chain_from_bone` — builds a physics chain hierarchy from selected pose bones.
  - `mhw_ctc.rename_chain_bones` (`newStartBoneID`, default `150`, max `511`) + `mhw_ctc.rename_bone_settings` (`alignBoneDirection` resets bone roll cleanly as of V0.5).
  - `mhw_ctc.align_frames` — aligns angle-limit frames along chain bone directions.
  - `mhw_ctc.apply_angle_limit_ramp` — linearly ramps `AngleLimitRadius` up to `maxAngleLimit` over `maxIteration` nodes.
- **Flags, Clipboard, Presets & Visibility:**
  - `mhw_ctc.set_collision_flags` (`CollisionSelfEnable`, `CollisionModelEnable`, `CollisionVGroundEnable`) and `mhw_ctc.set_chain_flags` (`AngleLimitEnable`, `AngleLimitRestitutionEnable`, `EndRotConstraintEnable`, `TransAnimationEnable`, `AngleFreeEnable`, `StretchBothEnable`, `PartBlendEnable`).
  - Whole-object clipboard (`copy_ctc_properties` / `paste_ctc_properties`) AND **single-property node copy operators** (`copy_node_anglemode`, `copy_node_collisionshape`, `copy_node_bonecolradius`, `copy_node_angleradius`, `copy_node_widthrate`, `copy_node_mass`, `copy_node_elasticcoef`, `copy_node_unknflags`, `copy_node_unknenum`) so one field can be pasted across multiple nodes without clobbering others.
  - Presets (`save_selected_as_preset`, `apply_ctc_chain_preset`, `open_preset_folder`) and viewport visibility toggles (`only_show_chains`, `only_show_nodes`, `only_show_angle_limits`, `show_all_objects`).
- **Scene/Object Property Groups:**
  - `CTCHeaderPG` (`obj.mhw_ctc_header`): `AttributeFlags`, `StepTime`, `GravityScaling`, `GlobalDamping`, `GlobalTransForceCoef`, `SpringScaling`, `WindScale`, `WindScaleMin`, `WindScaleMax`, `WindScaleWeight`.
  - `CTCChainPG` (`obj.mhw_ctc_chain`): `CollisionAttrFlagValue`, `ChainAttrFlagValue`, `ColAttribute`, `ColGroup`, `ColType`, `Gravity`, `Damping`, `TransForceCoef`, `SpringCoef`, `LimitForce`, `FrictionCoef`, `ReflectCoef`, `WindRate`, `WindLimit`.
  - `CTCNodePG` (`obj.mhw_ctc_node`): `AngleMode`, `CollisionShape`, `BoneColRadius`, `AngleLimitRadius`, `WidthRate`, `Mass`, `ElasticCoef`.

### D. CCL Module (`modules/ccl/`, Sidebar Tab: `MHW Chain` + Data Properties → `CCL Collision Properties`)
- **Import / Export:** `mhw_ccl.import_mhw_ccl`, `mhw_ccl.export_mhw_ccl` (also triggered automatically by `mhw_ctc.export_mhw_ctc(exportCCL=True)`).
- **Collision Creation:**
  - `mhw_ccl.create_collision_from_bone` — select **1** pose bone (`MhBone_NNN`) to create a `MHW_CCL_SPHERE`, or **2** pose bones to create a `MHW_CCL_CAPSULE` (`CHILD_OF` bone constraints, `StartColOffset`, `EndColOffset`, `ColRadius`).
  - `mhw_ccl.create_full_body_collisions` — imports the bundled `modules/ccl/full_body.ccl` template onto the active armature.
  - `mhw_ccl.only_show_collisions` — isolates collision shapes in the 3D viewport.

### E. TEX & DDSConv Modules (`modules/tex/`, `modules/ddsconv/`, Sidebar Tab: `MHW Mesh` → `MHW Tex Tools`)
- **Bidirectional `.tex` ↔ `.dds` Conversion:**
  - `mhw_tex.convert_mhw_tex_dds_files` — converts selected `.dds` → `.tex` and `.tex` → `.dds` (also supports drag-and-drop into the 3D Viewport on Blender 4.1+).
  - `mhw_tex.convert_tex_directory` — batch-converts all `.dds` files in `scene.mhw_mrl3_toolpanel.textureDirectory` into `Converted_MHW_Tex/`.
  - `mhw_tex.copy_converted_tex` — copies converted `.tex` files into `scene.mhw_mrl3_toolpanel.modDirectory` matching the active `.mrl3` collection paths.
  - `mhw_tex.convert_settings` / `mhw_tex.open_conversion_folder` — toggles `addConversionFolder` and `addDXGIFormatPrefix` (prefixes output `.dds` with format tag, e.g., `BC7S_body_BML.dds`).
- **Bundled `Texconv-Custom-DLL` (`modules/ddsconv/`):** Ships `texconv.dll` (Windows), `libtexconv.so` (Linux), `libtexconv.dylib` (macOS) from `matyalatte/Texconv-Custom-DLL` to decode `.tex` textures into the texture cache during `.mrl3` import (`useDDS=True` in Preferences skips TIF/TGA transcoding for ~6× faster imports on Blender 4.2+).

---

## 3. Key Blender Python Operators (`bpy.ops.*`) for Headless Scripting

Before invoking any export operator in headless mode (`blender -b -P script.py`), assign the target collection on the corresponding scene toolpanel property group:

```python
import bpy

# 1. Always disable console toggling in headless scripts!
for key, addon in bpy.context.preferences.addons.items():
    if "MHW_Model_Editor" in key and hasattr(addon.preferences, "showConsole"):
        addon.preferences.showConsole = False

# 2. Point export toolpanels at the target collections
scene = bpy.context.scene
scene.mhw_mod3_toolpanel.exportMod3Collection = mod3_col
scene.mhw_mrl3_toolpanel.exportMrl3Collection = mrl3_col
scene.mhw_ctc_toolpanel.exportCTCCollection   = ctc_col
scene.mhw_ccl_toolpanel.exportCTCCollection   = ctc_col
```

### Core I/O & Utility Operators

| Operator (`bpy.ops.*`) | Key Arguments & Defaults | Recommended Headless Usage |
|---|---|---|
| `mhw_mod3.import_mhw_mod3` | `filepath`, `directory`, `files=[{"name": ...}]`, `clearScene=False`, `addNestedCollections=True`, `createCollections=True`, `importArmatureOnly=False`, `importAllLODs=False`, `loadMaterials=True`, `loadMrl3Data=False`, `loadPhysics=False` | Pass `loadMaterials=False, loadPhysics=False, importAllLODs=True` when importing a reference skeleton or mesh geometry headlessly (avoids Texconv cache & color-management side effects). |
| `mhw_mod3.export_mhw_mod3` | `filepath`, `selectedOnly=False`, `visibleOnly=False`, `exportAllLODs=True`, `autoSolveRepeatedUVs=True`, `preserveSharpEdges=True`, `useBlenderMaterialName=False`, `exportBoundingBoxes=False`, `invisibleMantlesModFix=True` | Set `scene.mhw_mod3_toolpanel.exportMod3Collection` first. Use `exportAllLODs=True, autoSolveRepeatedUVs=True`. Choose `invisibleMantlesModFix=False` if exact material slot parity is required (or `True` for Temporal Mantle compatibility). |
| `mhw_mod3.remove_empty_vertex_groups` | *(operates on selected meshes)* | Run on selected export meshes before `export_mhw_mod3`. |
| `mhw_mod3.limit_total_normalize` | *(operates on selected meshes)* | Run immediately after `remove_empty_vertex_groups` to guarantee valid 4/8-weight normalization. |
| `mhw_mod3.delete_loose_geometry` | *(operates on selected meshes)* | Cleans loose vertices/edges before export. |
| `mhw_mod3.bake_normal_to_vertex_color` | `layer_name="World Space Normal"`, `space="WORLD"`, `swizzle_x="+X"`, `swizzle_y="+Y"`, `swizzle_z="+Z"` | Useful for stylized/outline normal baking. |
| `mhw_mrl3.import_mhw_mrl3` / `export_mhw_mrl3` | `filepath` (plus `directory`, `files` on import) | Set `scene.mhw_mrl3_toolpanel.exportMrl3Collection` before export. |
| `mhw_ctc.import_mhw_ctc` | `filepath`, `directory`, `files`, `loadCCL=True` | Set `scene.mhw_ctc_toolpanel.importCTCArmature = arm` first. |
| `mhw_ctc.export_mhw_ctc` | `filepath`, `exportCCL=True` | Set `scene.mhw_ctc_toolpanel.exportCTCCollection = ctc_col`. Pass `exportCCL=False` if generating custom `.ccl` bytes in Python. |
| `mhw_ccl.import_mhw_ccl` / `export_mhw_ccl` | `filepath` | Set `scene.mhw_ccl_toolpanel.exportCTCCollection = ctc_col` before export. |

---

## 4. Known Bugs and Headless Pitfalls (Verified in Code)

1. **`showConsole = True` calls `bpy.ops.wm.console_toggle()` on every I/O call** (`mod3_io.py:332`, `mrl3_io.py:52`, `ctc_io.py:90`, `ccl_io.py:85`, `tex_operators.py:43`):
   Every import, export, and texture-conversion operator toggles the Windows console twice if `preferences.showConsole` is enabled. Always force `preferences.showConsole = False` at the start of headless scripts `[measured]`.
2. **`.tex` operators crash or fail in `blender -b`** (`tex_operators.py:74-78`, `message_functions.py:31`):
   `mhw_tex.convert_mhw_tex_dds_files` and `mhw_tex.convert_tex_directory` call `showMessageBox()` (`bpy.context.window_manager.popup_menu`), and running the bundled `.tex` conversion operator in background mode has been observed to crash with `EXCEPTION_ACCESS_VIOLATION` (`cece8258/mhwi-modding (MIT)`) `[measured]`. For automated pipelines, encode PNG → DDS with standalone `texconv.exe` and write the 184-byte `.tex` header + mip table in pure Python (see `mhw-file-formats`).
3. **Export validation error windows have no UI window in `-b`** (`mod3_export_errors.py:57-69, 382`):
   When pre-export validation fails, `showMHWMod3ErrorWindow` (and its MRL3/CTC/CCL counterparts) invokes `show_export_error_window('INVOKE_DEFAULT', ...)`, which accesses `context.window.cursor_warp(...)` and `invoke_props_dialog`. In headless runs, **always** check both console stdout for `MHW Mod3 export finished.` AND the output file's existence/mtime — never rely solely on Blender's exit code `[measured]`.
4. **`InvisibleMantlesModEmiFix` dummy material injection** (`blender_mod3.py:352-354`):
   With `invisibleMantlesModFix=True` (the default), the exporter inserts an unused material named `"InvisibleMantlesModEmiFix"` at index 0 of `mod3File.materialNameList` to work around an Invisible Mantles Mod bug that disables emissive on body material 0 when wearing the Temporal Mantle. Pass `invisibleMantlesModFix=False` if a downstream script expects exact 1:1 material indexing `[measured]`.
5. **`useBackfaceCulling` import flag is ignored in V0.12** (`mod3_io.py:282`, `blender_mod3_mrl3.py:351`):
   The `useBackfaceCulling` checkbox is commented out in the import dialog, and `importMHWMrl3()` ignores the passed `useBackfaceCulling` argument completely — it unconditionally assigns `blenderMaterial.use_backface_culling = (matInfo["surfaceCoef"][1] >> 4 not in {0, 14})` `[measured]`. Always set `mat.use_backface_culling` explicitly in automated render scripts.
6. **Blender 5.3 custom-normals crash on slim variant `.mod3` imports** (`mod3_functions.py:129`):
   `meshData.normals_split_custom_set_from_vertices(...)` can crash Blender 5.3 / experimental builds when importing certain slim-body variant `.mod3` pieces `[measured]`. Prefer Blender `4.2 LTS – 5.2` for production pipelines, or guard custom-normal assignment during preview-only imports.
7. **Exporter reads `obj.evaluated_get(dg)`, not raw `mesh.vertices`** (`blender_mod3.py`, `cece8258/mhwi-modding (MIT)`):
   If a mesh still has Shape Keys, direct edits to `mesh.vertices` are silently overwritten by the evaluated shape-key basis on export `[measured]`. Call `obj.shape_key_clear()` (or apply vertex deltas across every shape key) before exporting.
8. **CTC unit scaling trap: `Gravity`/`LimitForce` × 100 vs `BoneColRadius` × 1** (`ctc_properties.py:738-770, 889-905`):
   - `obj.mhw_ctc_chain.Gravity` and `LimitForce` are divided by `100` on import and multiplied by `100` on export (Blender `-3.0` → binary `.ctc` `-300.0` cm/s²).
   - `obj.mhw_ctc_node.BoneColRadius` is stored directly in **cm** (viewport gizmo scales by `0.01 * BoneColRadius`); the exact property name is `BoneColRadius` (not `ColRadius`).
9. **Color management mutation on material import** (`blender_mod3_mrl3.py:158-161`):
   Calling `import_mhw_mod3(..., loadMaterials=True)` overwrites `scene.view_settings.view_transform = 'Standard'` and `look = 'Medium High Contrast'`. Restore your scene's color management afterwards if rendering with AgX/Filmic.
10. **Hyphenated GitHub ZIP directory name:**
    Installing directly from GitHub's `Download ZIP` creates `MHW_Model_Editor-main`, which cannot be imported via `importlib` because of the hyphen (`cece8258/mhwi-modding (MIT)`). Always call its registered `bpy.ops.mhw_*` operators and look up preferences dynamically by substring match (`"MHW_Model_Editor" in key`).
