# MHW Free Kinetics (Blender Addon Guide)

Complete source-verified reference for **Free Kinetics** (`MHW-FreeKinetics`), the Blender 4.x port of AsteriskAmpersand's *Free Hyperkinetics* for Monster Hunter World: Iceborne animation (`.lmt`), timeline (`.timl`), effect timeline (`.efx`), and `.pl` proxy workflows.

## 1. Metadata and Disambiguation

| Field | Value |
|---|---|
| **Addon Name (`bl_info`)** | `Free Kinetics` (internal operator prefix `freehk.*`, node tree `FreeHKNodeTree`) |
| **Author** | AsteriskAmpersand (original Blender 2.79c *Free Hyperkinetics*); Blender 4.x port & MMD authoring extensions by **Dimcirui** |
| **Version** | `1.2.0` |
| **Canonical Repository** | `https://github.com/Dimcirui/MHW-FreeKinetics` (upstream 2.79c: `https://github.com/AsteriskAmpersand/MHW-Free-HyperKinetics`) |
| **Documentation Wiki** | `https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Free-Hyperkinetics-and-Independent-TIML-Works-Overview` |
| **UI Locations** | `File > Import / Export`, `Dope Sheet > Action Editor > Sidebar > MHW Kinetics`, `Node Editor > FreeHKNodeTree > Sidebar > MHW Kinetics`, `3D View > Sidebar > MHW Tools`, `Properties > Object` |
| **Supported Blender Versions** | **Blender 4.3 LTS / 4.4** (`"blender": (4, 3, 0)`). **Blender 5.0+ is NOT supported** (see Section 5). |

### Free Kinetics vs. MHW Anim Tools (Do Not Confuse)

These are **two completely separate Blender addons** maintained by different authors with different architectures and Blender version targets:

| Feature | **Free Kinetics** (`Dimcirui/MHW-FreeKinetics`) | **MHW Anim Tools** ([mhw-anim-tools.md](mhw-anim-tools.md), `wowo-dot/mhw-anim-tools`, v1.0.1) |
|---|---|---|
| **Blender Target** | **Blender 4.3 LTS / 4.4** (no 5.0+) | **Blender 4.5 LTS** |
| **Operator Prefix / UI** | `freehk.*`, `pl_tools.*`; `FreeHKNodeTree` + `MHW Kinetics` / `MHW Tools` tabs | `mhw_anim_tools.*`; `3D View > MHW Anim` + `Graph Editor > TIML Workspace` |
| **Architecture** | Node-graph export (`LMTFileNode` / `TIMLFileNode` / `EFXFileNode`) + Action tether transforms | Session-based LMT/TIML inspector with source-backed full-LMT merge writer (SHA256 source-identity guard) |
| **Supported Formats** | `.lmt`, `.timl`, `.efx` (TIML blocks), `.pl` proxies, MHFU `.fua`/`.fhat` | `.lmt`, standalone & embedded `.timl` (no `.efx`, no `.pl`) |
| **External Rig Retargeting** | Built-in: `Redefine Rest Pose`, `.bmap` bone maps, `Rig Transfer`, `Recalculate IK Bones` | Not included (requires baking external rigs to standard F-Curves first) |
| **Best Use Case** | Authoring/porting MMD or custom animations onto MHW rigs, node-based multi-file builds, `.efx`/`.pl` timelines | Inspecting/editing existing vanilla `.lmt`/`.timl` containers in Blender 4.5 LTS with conservative round-trip preservation |

## 2. Architecture and Modern `MhBone_NNN` Support

Free Kinetics keeps all original `.blend` identifiers (`freehk.*`, `freehk_*`, `FreeHKNodeTree`) compatible with 2.79c files while adding modern **MHW Model Editor** (`MhBone_NNN`) compatibility:

- **Dual Skeleton Detection (`tetherOps.py`)**:
  - `boneFunctionId(bone)` checks the legacy `boneFunction` custom property first, then parses `MhBone_NNN` / `bonefunction_NNN` / `BoneFunction.NNN` from the bone name.
  - Legacy 2.79 skeletons carry an explicit `Root` bone (`boneFunction = -1`) in native MHW space; modern MHW Model Editor skeletons omit `Root` and bake `MHW_IMPORT_MATRIX = Rotation(+90°, X) @ Scale(0.01)` into the rest pose.
  - Free Kinetics supplies `MHW_IMPORT_MATRIX` as a virtual root frame for parentless bones (`000`, `101`, `102`, `247–253`) and maps LMT root motion (`boneFunction = -1`) to/from the **armature object transform** (`object = M @ root @ M⁻¹` on import; inverse-conjugated and densely sampled at 1-frame spacing on export via `restoreRootFromObject()`).
- **Pure-Python Binary Layer (`struct/`, `common/`)**:
  - Core `.lmt`, `.timl`, and `.efx` binary parsers/serializers (everything under `struct/` and `common/` except `struct/freedomUniteAnim.py`) do **not** import `bpy` and can run standalone in CPython with a minimal `mathutils.Vector` stub `[measured]`.

## 3. Feature Breakdown by Module and Panel

### A. File Import and Node-Tree Export (`operators/lmt_io.py`, `timl_io.py`, `export_ops.py`, `blender/nodetree/`)
- **Import Formats**:
  - `.lmt` (`freehk.import_lmt`): Supports selective entry-range filtering (`anim_filter`, `anim_filter_string` e.g. `'1-12,33-44'`, `include_parents`, `include_siblings`), immediate skeleton tethering (`anim_skeleton` using `scene.freehk_tether`), buffer-type stripping (`strip_buffer`), and TIML property auto-remapping (`advanced_remap`). Filtered imports automatically set `node.inject = True` on the output node so exporting injects back into the master `.lmt`.
  - `.timl` (`freehk.import_timl`) and `.efx` embedded TIML (`freehk.import_efx`).
- **Node Tree (`FreeHKNodeTree`)**:
  - **Action Nodes**: `LMTActionNode`, `TIMLActionNode`.
  - **Entry / Data Nodes**: `LMTEntryNode`, `TIMLEntryNode`, `TIMLDataNode`, `EFXEntryNode`.
  - **Output File Nodes**: `LMTFileNode`, `TIMLFileNode`, `EFXFileNode`, `JSONFileNode`.
  - **Node Editor Panels (`MHW Kinetics`)**: `FREEHK_PT_tree_tools_lmt_ops` (batch action operations on selected tree nodes), `FREEHK_PT_tree_tools_export` (export mode buttons), `FREEHK_PT_tree_tools` (`freehk.goto` jump to entry node).
- **Export Operators**:
  - `freehk.export`: Exports output nodes in the active node editor (`mode`: `all`, `selected`, `lmt`, `efx`, `timl`, `json`).
  - `freehk.export_selected_to_file`: Available from `File > Export`; exports the single selected `LMTFileNode`/`TIMLFileNode`/`EFXFileNode` in any `FreeHKNodeTree`.

### B. Dope Sheet / Action Editor Tools (`blender/lmt_operators.py`, `lmt_tools.py`)
Panels under `Dope Sheet > Action Editor > MHW Kinetics`: `FREEHK_PT_action_props`, `FREEHK_PT_action_tools`, `FREEHK_PT_fcurve_props`, `FREEHK_PT_keyframe_props`.

- **Tether & Metadata Sync**:
  - `freehk.transform_tether` / `freehk.transform_tether_silent` / `freehk.clear_tether`: Convert keyframes between MHW neutral space and a target armature's rest space (with automatic source-armature inference when transferring a freshly baked pose-space action).
  - `freehk.update_bone_function` / `freehk.update_name` / `freehk.match_bone_id`: Synchronize bone-function IDs and channel paths.
- **Channel & Encoding Hygiene**:
  - `freehk.create_fcurve` / `freehk.create_fcurve_action`: Attach Free Kinetics custom metadata to Blender F-Curves.
  - `freehk.complete_channels`: Adds missing X/Y/Z/W component curves to partial transforms.
  - `freehk.synchronize_keyframes`: Inserts missing keyframes across X/Y/Z/W channels so tuple timings match (required by LMT buffers).
  - `freehk.resample_action` / `freehk.resample_fcurve` / `freehk.resample_timl_fcurve`: Inserts intermediate keys at `action.freehk.resampleRate` spacing.
  - `freehk.clear_buffer_quality` / `freehk.maximize_buffer_quality`: Resets encoding types to auto-detect or forces maximum encoding precision.
  - `freehk.fold_fcurve`, `freehk.add_keyframes`, `freehk.rescale_animation`, `freehk.preview_actions` (NLA sequence), `freehk.check_export` (dry-run export verifier).
- **IK Controller Baking (`freehk.recalculate_ik_bones`)**:
  - Bakes MHW IK controllers into the active tethered action so custom/baked animations do not snap hands to body center or clip feet through ground in game.
  - **Body IK (`IK_BODY_MAP`)** — sampled only on frames where the target deform bone is keyed (avoids LMT bloat):
    - `247 -> 57` (R Hand IK -> R palm, `FULL` loc+rot)
    - `248 -> 40` (L Hand IK -> L palm, `FULL` loc+rot)
    - `249 -> 20` (R Leg IK -> R ankle, `FULL` loc+rot)
    - `250 -> 16` (L Leg IK -> L ankle, `FULL` loc+rot)
    - `252 -> 4` (Head IK -> head, `LOC` position only)
    - `254 -> 3` (Neck IK -> neck, `LOC` position only)
  - **Ground / Anchor IK (`IK_GROUND_MAP`)** — single reference keyframe pinned at world origin `(0, 0, 0)` with rest orientation (clears stale scale channels):
    - `253` (ground anchor), `251` (upper-body anchor).

### C. Rig Transfer and MMD -> MHW Workflow (`operators/lmt_rig_ops.py`)
Panel: `3D View > Sidebar > MHW Tools > Rig Transfer Tools` (`FREEHK_PT_rig_props`).
Scene properties: `scene.freehk_rig_ops` (`rigType`: `Humanoid`/`Monster2`/`Monster4`/`Custom`, `cat`, `byname`, `sourceName`, `targetName`, `bake`, `groundRoot`, `bmapFile`, `timeScale`).

Standard MMD -> MHW authoring flow:
1. Align source rig's feet to world ground (`Z = 0`).
2. **`freehk.redefine_rest_pose`**: Unassign action, rotate source A-pose arms into T-pose, run `Redefine Rest Pose (Keep Animation)` — applies current pose as new rest and re-expresses every action's keyframes (`B_new = (poseL⁻¹ @ restL) @ B_old`) so motion looks unchanged. Re-assign action.
3. **`freehk.open_bmap_folder` / `freehk.apply_bmap`**: Select a `.bmap` bone map (bundles `bmaps/mmd_to_mhw_hunter.bmap`, 4-line `%`-delimited records) and tag source bones with `boneFunction`.
4. **`freehk.rig_transfer`**: Builds an orthogonalizer guide clone with constraints, bakes onto target MHW armature, applies `timeScale`, and optionally zeroes root Y (`groundRoot`).
5. Run **`freehk.recalculate_ik_bones`**, then **`freehk.check_export`**, then export LMT.

### D. TIML Controller, PL Proxies, and Auxiliary Tools
- **TIML Properties (`blender/timl_controller.py`, `operators/timl_ops.py`)**: `Object.FreeHKTiml` registers 797 annotated TIML timeline parameters (`m<HASH>`); `freehk.timl_remap` remaps transform channels.
- **PL Proxy System (`blender/pl_importer.py`, `pl_exporter.py`, `pl_tools.py`)**: `custom_import.import_mhw_pl`, `custom_import.export_mhw_pl`, and `pl_tools.{create_pl, selection_pl, enable_pl, disable_pl, update_pl}` for MHW `.pl` part-position/visibility-condition proxies (`MHW Tools > PL Tools`).
- **Bit / Input / Notes Utilities**: `FREEHK_PT_input_editor` (`freehk_inputs.{get,set}`), `FREEHK_PT_bitutils`, `freehk_notes.{list_action,clear_list}`.
- **MHFU Legacy Exchange**: `custom_import.import_mhfu_fuanim` (`.fua`) and `custom_export.export_mhfu_anim` (`.fhat`).

## 4. Key `bpy.ops.*` Operators for Headless Scripting (`blender -b`)

| Operator ID | Key Parameters | Headless Notes |
|---|---|---|
| `bpy.ops.freehk.import_lmt(...)` | `filepath`, `anim_filter=False`, `anim_filter_string=""`, `include_parents=False`, `include_siblings=False`, `anim_skeleton=False`, `strip_buffer=False`, `reuse_tree=False`, `advanced_remap=True`, `hide=True` | Set `bpy.context.scene.freehk_tether = arm_obj` before calling if `anim_skeleton=True`. |
| `bpy.ops.freehk.import_timl(...)` / `import_efx(...)` | `filepath`, `reuse_tree=False`, `advanced_remap=True`, `hide=True` | Creates a `FreeHKNodeTree` and `TIMLController` object. |
| `bpy.ops.freehk.export_selected_to_file('EXEC_DEFAULT', filepath=...)` | `filepath` | **Best headless exporter**: select exactly one output node in `bpy.data.node_groups[<tree>].nodes` (does not require an open Node Editor `space_data`). |
| `bpy.ops.freehk.export('EXEC_DEFAULT', mode=..., filepath=...)` | `mode='all'|'selected'|'lmt'|'efx'|'timl'|'json'`, `filepath` | Requires `context.space_data.node_tree` (needs Node Editor context override in `-b`). |
| `bpy.ops.freehk.transform_tether(limit=False)` | `limit=True` (active action only) or `False` (all LMT actions) | Reads target armature from `context.scene.freehk_tether`. |
| `bpy.ops.freehk.recalculate_ik_bones('EXEC_DEFAULT', ...)` | `limit=True`, `ik_247..ik_254` booleans (all default `True`) | Pass `'EXEC_DEFAULT'` to bypass `invoke_props_dialog`; requires active tether. |
| `bpy.ops.freehk.complete_channels(limit=False)` / `synchronize_keyframes(limit=False)` | `limit` | Run before export on hand-edited or externally baked actions. |
| `bpy.ops.freehk.check_export(limit=True)` | `limit` | Runs `LMTActionParser` verifier and logs errors to stdout/console. |
| `bpy.ops.freehk.rescale_animation('EXEC_DEFAULT', ...)` | `scale_factor=1.0`, `start_frame=0`, `end_frame=-1`, `discretize=True` | Pass `'EXEC_DEFAULT'` to skip popup dialog. |
| `bpy.ops.freehk.redefine_rest_pose()` | Active object must be an `ARMATURE` in current desired rest pose | Re-expresses all actions in `bpy.data.actions` for moved bones only. |
| `bpy.ops.freehk.apply_bmap()` / `freehk.rig_transfer()` | Configured via `context.scene.freehk_rig_ops.*` (`sourceName`, `targetName`, `bmapFile`, `rigType`, `bake`, `groundRoot`, `timeScale`) | Non-destructive `.bmap` tagging; `rig_transfer` bakes onto `targetName`. |

## 5. Known Limitations, Version Constraints, and Pitfalls

1. **Blender 5.0+ Hard Incompatibility `[measured]`**: Blender 5.0 removed `action.fcurves` in favor of slotted ("Baklava") actions (`channelbag`/`slot`). Free Kinetics relies directly on `action.fcurves` throughout and explicitly targets **Blender 4.3 LTS / 4.4** only. Keep a separate Blender 4.3 LTS install if you author LMT/TIML animations with Free Kinetics alongside Blender 5.x model editing.
2. **Popup Dialogs in Headless Mode**: `freehk.recalculate_ik_bones`, `freehk.rescale_animation`, and `freehk.export` define `invoke()` popups/file selectors; always call with `'EXEC_DEFAULT'` in `blender -b` scripts.
3. **Node Editor Poll on `freehk.export`**: `TreeExporter.poll()` checks `context.space_data.node_tree`, which is `None` in headless mode. Use `freehk.export_selected_to_file('EXEC_DEFAULT', filepath=...)` (polls `bpy.data.node_groups` directly) or call `operators.export_ops.exportNodeToFile(node, prefs)` directly.
4. **LMT `uint8` Frame-Delta Limit (Max 255)**: LMT quantized tracks store frame deltas as `uint8` (`0..255`). Sparse actions with gaps `> 255` frames fail serialization with `struct.error` unless resampled (`freehk.resample_action`). Root object motion is automatically densely sampled at 1-frame intervals during `restoreRootFromObject()`.
5. **Guide Clone Shares Source Armature Datablock**: `RigAnimationTransfer.cloneArmature()` intentionally links the temporary `FreeHK_GuideClone_*` object to `source.data` (adding hidden orthogonalizer bones) and only unlinks the clone object on cleanup — do not run `rig_transfer` on an unsaved master source `.blend` without backing up.
6. **Updater Metadata Artifact**: `addon_updater_ops.py` retains a legacy template string (`updater.addon = "sorcar"`); update Free Kinetics manually from `https://github.com/Dimcirui/MHW-FreeKinetics` releases rather than using the in-addon auto-updater.
