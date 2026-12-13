# MHW Anim Tools (Blender Addon Guide)

Complete source-verified reference for **MHW Anim Tools** (`mhw_anim_tools`), wowo's clean-room Blender 4.5 LTS addon for inspecting, editing, and source-backed merge-exporting Monster Hunter World `.lmt` animations and standalone/embedded `.timl` timelines.

## 1. Metadata and Relationship to Free Kinetics

| Field | Value |
|---|---|
| **Addon Name (`bl_info`)** | `MHW Anim Tools` (package `mhw_anim_tools`, operator prefix `mhw_anim_tools.*`) |
| **Author** | **wowo** (`wowo-dot`) |
| **Version** | `1.0.1` |
| **License** | **MIT License** |
| **Canonical Repository** | `https://github.com/wowo-dot/mhw-anim-tools` |
| **UI Locations** | `3D View > Sidebar > MHW Anim` (`MHWANIMTOOLS_PT_workspace`), `Graph Editor > Sidebar > MHW Anim` (`MHWANIMTOOLS_PT_timl_workspace_editor`), `Properties > Object > TIML Inspector (Fallback)` (`MHWANIMTOOLS_PT_timl_inspector`) |
| **Supported Blender Version** | **Blender 4.5 LTS** (`"blender": (4, 5, 0)`) |
| **Companion Armature Workflow** | Designed for `MhBone_*` armatures imported via **MHW Model Editor** (`https://github.com/chikichikibangbang/MHW_Model_Editor`) |

- **Distinct from `MHW-FreeKinetics`**: `mhw_anim_tools` is an independent MIT codebase written specifically for Blender 4.5 LTS with a conservative source-backed merge writer and Graph Editor TIML workspace. It does **not** use node trees, does **not** support `.efx` / `.pl`, and does **not** include MMD rig-transfer/IK-recalculation tools — for those workflows, see [mhw-freekinetics.md](mhw-freekinetics.md) (Blender 4.3 LTS / 4.4).

## 2. Architecture and Whole-Corpus Validation

- **Layered Clean-Room Core**:
  - `core/` — pure Python binary reader/decoder/validator/planner/merge-writer for `.lmt` and `.timl` (`core/formats/lmt/`, `core/formats/timl/`, `core/animation/`, `core/diagnostics/`). Can be tested and imported independently without Blender (`292 / 292` unit tests).
  - `blender_adapter/` — Blender Action/FCurve/Space/TIML-controller translation layer.
  - `integration/` — MHW Model Editor `MhBone_*` / `BoneFunction` discovery helpers.
  - `ui/` — 3 panels, 48 operators, scene state (`scene.mhw_anim_tools`), and built-in GitHub release updater.
- **Documented Corpus Coverage `[measured]`**: Validated by upstream against the full extracted game corpus (`5,774 / 5,774` `.lmt` files / `105,040` actions with `0` replay-planning or decode errors; `5,774 / 5,774` embedded TIMLs and `268 / 268` standalone `.timl` files with `0` parse/validation errors).
- **Quaternion Convention**: Raw LMT binary tuples are `XYZW`; `core/` normalizes all decoded quaternions to `WXYZ` for Blender adapters.

## 3. Feature Breakdown by Panel and Module

### A. Main Sidebar (`3D View > Sidebar > MHW Anim`)
1. **Workspace & Armature Selection (`ui/operators_tools.py`)**:
   - `mhw_anim_tools.use_active_armature`, `mhw_anim_tools.auto_detect_armature`, `mhw_anim_tools.refresh_workspace`.
   - Adapts local translation samples and object-level root motion between MHW game units and MHW Model Editor `MhBone_*` pose space. When an armature lacks an explicit `Root` bone, import can create a non-deforming `MHW_RootMotion` helper bone (or bind object-level root motion).
2. **LMT Inspector & Session Editing (`ui/operators_import.py`)**:
   - `mhw_anim_tools.inspect_lmt` (works without a target armature — displays entry counts, frame counts, loop frames, track breakdowns, hex flags, and embedded TIML summaries).
   - `mhw_anim_tools.import_selected_lmt_action` / `mhw_anim_tools.import_all_lmt_actions`: Imports supported rotation, translation, and scale tracks with linear keyframes. Missing-bone or duplicate `bone_id + usage` tracks are preserved as technical raw custom-property F-Curves (on the pose bone when possible, else on the armature object) instead of being silently dropped.
   - Structural session edits: `mhw_anim_tools.add_lmt_entry`, `mhw_anim_tools.delete_lmt_entry` (marks holes in the slot table), `mhw_anim_tools.add_lmt_track` (`usage`: `0` Local Rot, `1` Local Trans, `2` Local Scale, `3` Root Rot, `4` Root Trans, `5` Root Scale; `bone_id`), `mhw_anim_tools.remove_lmt_track`.
   - Attached TIML: `mhw_anim_tools.import_selected_attached_timl`, `mhw_anim_tools.import_all_attached_timl`, `mhw_anim_tools.clear_lmt_session`.
3. **Standalone TIML Inspector (`ui/operators_import.py`)**:
   - `mhw_anim_tools.inspect_timl`, `mhw_anim_tools.import_selected_timl_entry`, `mhw_anim_tools.import_all_timl_entries`, `mhw_anim_tools.focus_selected_timl_entry_controller`, `mhw_anim_tools.clear_timl_session`.
4. **Source-Backed Export & Analysis (`ui/operators_export.py`)**:
   - `mhw_anim_tools.analyze_export_action`: Samples the active Blender Action back into MHW track space, reconstructs sparse keys, selects candidate buffer families (basis vector/quaternion, float vector keys, `q14` quaternion keys), and publishes track/warning/error diagnostics before writing any bytes.
   - `mhw_anim_tools.export_source_lmt` (**Write Full LMT**): Main supported export path. Performs slot-aware source-backed merge export — preserving sibling actions, source chunk ordering (byte-identical on unedited passthrough), holes, added entries (seeded with blank attached TIML), and rebased TIML subtrees.
   - `mhw_anim_tools.save_timl_file` (**Export TIML**): Writes an inspected standalone `.timl` controller session back to `.timl`.

### B. TIML Workspace (`Graph Editor > Sidebar > MHW Anim`, `ui/operators_timl.py`)
- **Session & Controller Controls**: `open_timl_workspace`, `select_timl_controller`, `focus_selected_entry_timl_controller`, `analyze_timl_controller`.
- **Header / Type / Transform Structure Editing**:
  - `edit_timl_header` (`data_index_a`, `data_index_b`, `animation_length`, `loop_start_point`, `loop_control`, `label_hash_hex`)
  - `add_timl_type` / `edit_timl_type` / `duplicate_timl_type` / `delete_timl_type`
  - `add_timl_transform` / `edit_timl_transform` / `duplicate_timl_transform` / `clone_timl_transform_from_existing` / `delete_timl_transform`
  - `create_timl_eventloop`
- **Graph Editor Curve & Preview Helpers**:
  - `materialize_timl_transform_preview` / `materialize_timl_block_previews` (binds custom properties for editable curves)
  - `select_timl_block_curves` / `select_timl_property_curves` / `select_timl_transform_curves`
  - `use_timl_block_frame_span` / `use_timl_transform_frame_span`
- **Conservative TIML Writeback**: Preserves unchanged raw payloads verbatim, applies value-only edits safely, rebuilds simple `CONSTANT`/`LINEAR` curves, and **intentionally blocks** unsafe advanced-source structural rebuilds instead of guessing.

### C. Add-on Updater (`ui/addon_preferences.py`)
- Built-in GitHub release checker (`mhw_anim_tools.check_for_updates`, `install_update`, `ignore_current_update`, `clear_ignored_update`, `reload_scripts_after_update`). Safely refuses to overwrite a git worktree.

## 4. Key `bpy.ops.*` Operators for Headless Scripting (`blender -b`)

Scene session state lives on `bpy.context.scene.mhw_anim_tools`.

| Operator ID | Key Parameters / State | Notes |
|---|---|---|
| `bpy.ops.mhw_anim_tools.auto_detect_armature()` / `use_active_armature()` | Sets `scene.mhw_anim_tools.target_armature` | Run before importing LMT actions onto a MOD3 armature. |
| `bpy.ops.mhw_anim_tools.inspect_lmt('EXEC_DEFAULT', filepath=...)` | `filepath` | Loads `.lmt` metadata into `scene.mhw_anim_tools.lmt_entries` without needing a viewport. |
| `bpy.ops.mhw_anim_tools.import_selected_lmt_action()` / `import_all_lmt_actions()` | Uses `scene.mhw_anim_tools.selected_entry_index` and `target_armature` | Stores source file size + SHA256 on imported Actions for writeback safety. |
| `bpy.ops.mhw_anim_tools.add_lmt_entry()` / `delete_lmt_entry()` | Session-level slot edits | Materialized when `export_source_lmt` runs. |
| `bpy.ops.mhw_anim_tools.add_lmt_track(usage='1', bone_id=0)` | `usage` (`'0'`..`'5'`), `bone_id` | Adds a new raw LMT track to the active session action. |
| `bpy.ops.mhw_anim_tools.analyze_export_action()` | Reads `scene.mhw_anim_tools.export_action` | Populates `last_export_error_count`, `last_export_warning_count`, and `diagnostics`. |
| `bpy.ops.mhw_anim_tools.export_source_lmt('EXEC_DEFAULT', filepath=...)` | `filepath` | Source-backed full `.lmt` merge write. |
| `bpy.ops.mhw_anim_tools.inspect_timl('EXEC_DEFAULT', filepath=...)` / `import_all_timl_entries()` | `filepath` | Inspects and imports standalone `.timl` into controller actions. |
| `bpy.ops.mhw_anim_tools.save_timl_file('EXEC_DEFAULT', filepath=...)` | `filepath` | Exports standalone `.timl` session back to disk. |

## 5. Known Limitations, Version Constraints, and Pitfalls

1. **Blender 4.5 LTS Target**: Built and tested specifically for **Blender 4.5 LTS**; do not assume Blender 5.0+ slotted-action compatibility without re-testing.
2. **Source-Identity SHA256 Guard**: Imported LMT actions cache the original `.lmt` file's byte size and SHA256 at import time. If the source `.lmt` on disk is modified or replaced before `export_source_lmt`, source-backed export blocks to prevent container corruption — re-inspect and re-import if the source file changes.
3. **`q14` Quaternion Frame-Delta Safety**: Like the LMT binary format itself, the `q14` writer rejects frame deltas above `255` instead of silently wrapping them — ensure keyframes exist at intervals `<= 255` frames.
4. **Duplicate Raw Track Identities**: Across the game corpus (`114 / 5,774` files, `773` actions), some entries have multiple tracks sharing the same `bone_id + usage`. These import as raw custom-property F-Curves that remain editable in the Graph Editor and survive merge export, but they do **not** preview as normal pose-bone viewport transforms.
5. **Bake Constraints/Drivers Before Export**: Procedural rig constraints, drivers, and external retarget rigs are not evaluated automatically into custom LMT tracks — bake to standard pose-bone `rotation_quaternion`/`location`/`scale` F-Curves before running `analyze_export_action` / `export_source_lmt`.
6. **Out-of-Scope Features**: No `.efx` support (use [mhw-efx-editor.md](mhw-efx-editor.md) or [mhw-freekinetics.md](mhw-freekinetics.md)), no built-in MMD `.bmap` rig transfer / IK rebaking (use [mhw-freekinetics.md](mhw-freekinetics.md)), and creating brand-new standalone `.timl` payloads from empty slots is not a v1 promise.
