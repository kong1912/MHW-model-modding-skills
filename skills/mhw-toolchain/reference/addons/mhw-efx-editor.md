# MHW EFX Editor (Blender Add-on & Format Library)

Source-verified reference for **MHW EFX Editor**, covering its Blender UI/operators, pure-Python binary libraries (`.efx`, `.epv3`, `.uvs`), headless particle simulator, and scripting caveats.

Evidence tags: `[confirmed in game]` = verified live in Monster Hunter World: Iceborne; `[measured]` = verified directly in add-on source code, binaries, or headless runs; `[untested]` = inferred or unverified in game.

---

## 1. Metadata & Installation

| Field | Value |
|---|---|
| **Add-on Name** | `MHW EFX Editor` (extension ID: `efx_editor`) |
| **Author / Maintainer** | `Dimcirui` |
| **Version Inspected** | `0.7.8` (`_VERSION = (0, 7, 8)` in `__init__.py` and `version = "0.7.8"` in `blender_manifest.toml`) |
| **License** | `GPL-3.0-or-later` |
| **Blender Compatibility** | `4.3.0+` via Blender Extensions (`blender_manifest.toml`); legacy `bl_info` declares `3.6.0+` |
| **GitHub Repository** | `https://github.com/Dimcirui/MHW-EFX-Editor` (confirmed in `addon_updater_ops.py`). Note: on 2026-12-19 its `main` branch was still at `0.7.1`; this guide was written from `0.7.8`. |
| **Nexus Mods Page** | `https://www.nexusmods.com/monsterhunterworld/mods/8796` — **download here** for the newest build (`0.7.8`+) |
| **UI Location** | `View3D > Sidebar` tabs: `EFX`, `EPV`, `EFX TIML`, `UVS` |

### Preferences (`EFX_Preferences`)
- **`chunk_root` / `chunk_root_alt`**: Persistent defaults for `<UNPACKED_CHUNKS>` (stored outside Blender preferences in `efx_editor_chunk_root.txt` and `efx_editor_chunk_root_alt.txt` under Blender's `CONFIG` folder so paths survive add-on updates). Per-scene `scene.efx_chunk_root` overrides the default when set.
- **`field_tiers`**: Optional toggle (default `False`) to fold rarely-edited fields under an "Advanced" section. Leave `False` when reverse-engineering fields so raw binary byte order stays visible.
- **Optional companion**: Installing **MHW Model Editor** enables importing and binding `.mod3` meshes referenced by `MESH` attributes (`import_meshes=True`) and loading `.tex` sprite sheets referenced by `.uvs` files.

---

## 2. Architecture & Feature Breakdown

The add-on is cleanly split into four packages: two **pure-Python format libraries** (zero `bpy` dependency) and two **Blender integration packages**.

### 2.1 Pure-Python Libraries (Usable Outside Blender) `[measured]`

Add the add-on's root folder to `sys.path` to use these modules in standalone Python scripts without launching Blender:

- **`efx_format`** (`efxfile.py`, `structs.py`, `schema/`, `assembly/`, `material/`, `ptbehavior/`, `timl/`, `hashes/`):
  - **Lossless `.efx` I/O**: `EFXFile.parse(bytes)` -> `EFXFile.serialize() -> bytes`. Preserves the 72-byte `EFXHeader` (`EFX\0` / `efxr`, `is_3d`, section counts, `double_buffer`), Labels (`Actions` first, then main bodies including root), Play/Actions (`PLAYEFX`, `PLAYEMITTER`), Extern override tables, Main entries (`EntryData` + `AttrBlock` + `timl_bytes`), Subselect tables, and EOF direct-trigger list. Unrecognized attribute blocks remain opaque bytes for exact round-trip fidelity (`serialize(parse(x)) == x`).
  - **Helper**: `recompute_double_buffer(data, factor=2.0)` recalculates the header's `double_buffer` field to `max(old, align16(len(data) * factor))` (monotonically non-decreasing).
  - **Structured codecs**: `ATTR_SCHEMA_MAP` (fixed-size attributes) + `CUSTOM_CODECS` (variable-length path/dynamic blocks: `UVSEQUENCE`, `BILLBOARD3D`, `BILLBOARD2D`, `PLANE`, `MESH`, `RIBBON`, `RIBBONBLADE`, `STRAINRIBBON`, `TURBULENCE`, `LIGHTNING`, `RGBWATER`, `PTBEHAVIOR`, `MATERIAL`, `TONEMAPFILTER`, `TUBELIGHT`, `EMITTERSHAPEMESH`, `LAYOUT`, `RENDERTARGET`). Each `AttrBlock` exposes `.decode() -> dict` and `.encode(values)`.
  - **JSON assembly & presets (`efx_format.assembly`)**: `efx_to_json` / `efx_from_json`, `entry_to_json` / `entry_from_json`, `attribute_to_json` / `attribute_from_json`, `timl_to_json` / `timl_from_json`, `action_to_json` / `action_from_json`, `extern_to_json` / `extern_from_json`, plus `build_preset` and `default_attribute_bytes`.
- **`efx_format.uvs`** (`uvs.py`):
  - **Lossless `.uvs` I/O**: `UVSFile.parse(bytes)` / `.serialize() -> bytes` with `UVSGroup`, `UVSFrame` (`uv0`, `uv1`, `_unkn`), and `UVSString`. Preserves frame index arrays, alignment gaps, empty-group zero offsets, and shared string aliases.
- **`epv_format`** (`epv.py`, `flatten.py`):
  - **Lossless `.epv3` I/O**: `EPVFile.parse(bytes)` / `.serialize() -> bytes`. Exposes `EPVGroup` (`groupID`, `records`), `EPVRecord` (4 C-string `packed_path` slots, `recordID`, `boneID`, `position`/`rotation` + jitter, 8×20-byte `EPVColor` override slots, `ParameterBlock1`, `ParameterBlock2`), and `EPVTrail` (`trailID`, `blockID`, `recordID`).

### 2.2 Built-In Headless Particle Simulator (`efx_format.sim`) `[measured]`

Pure-Python (zero `bpy`) integer-frame particle engine designed for both Blender viewport playback and standalone CLI previews:

- **Core entry points**:
  - `Simulator(blocks, timl_bytes=b"", config=None, resources=None)` or `from_attr_blocks(attr_blocks, ...)` — simulates a single entry.
  - `SimScene` / `from_efx_file(efx, root_index=0, config=None, resources=None)` — simulates an entire `.efx` instance tree, resolving `PTLIFE` -> `Action` -> `PLAYEMITTER` child spawning with infinite-loop safety valves (`max_spawn_depth`, `max_instances`, `max_particles_total`).
  - `step()` advances one 60 fps integer frame (view-independent); `build_render(ViewContext)` produces `RenderItem` / `RibbonStrip` output in game units (`100` game cm = `1` Blender metre).
- **30 registered behavior modules** (`efx_format/sim/behaviors/`):
  `alphacorrection`, `billboard3d`, `blink`, `decal`, `dummy`, `emittershape3d`, `fadebyangle`, `fadebydepth`, `homing`, `life`, `lightning`, `mesh`, `noise`, `parentoptions`, `plane`, `ptcollision`, `ptlife`, `refraction`, `rgbfire`, `rgbwater`, `ribbon`, `ribbonblade`, `rotateanim`, `scaleanim`, `shadersettings`, `spawn`, `transform3d`, `uvcontrol`, `uvsequence`, `velocity3d`.

### 2.3 Blender EFX & EPV Integration (`blender_efx`, `blender_epv`) `[measured]`

- **Scene hierarchy (`blender_efx/io_tree.py`)**: Each imported `.efx` becomes a top-level `EFX_ROOT` collection containing typed Empty objects (`~TYPE` custom property: `EFX_ENTRY`, `EFX_ATTRIBUTE`, `EFX_TIML`, `EFX_ACTION`, `EFX_EXTERN`, `EFX_SUBSELECT`).
- **Entry & attribute authoring**: 39 sidebar panels (`EFX`, `EFX TIML`, `UVS`) and 128 operators covering Direct Trigger (EOF play list) toggling, Action/Extern/Subselect management, `SHADERSETTINGS` preset lookup (`Default`, `Smoke`, `test02`–`test06`, `Hit_test`), bitmask editors, Batch Edit across entries, Color Tool batch recolouring (`import_only_colors=True` mode), TIML curve & color-wheel editing, UVS group/frame editing + GIF-to-PNG power-of-2 sprite sheet packing (`efx.uvs_gif_to_png`), Mesh Drive & `.mod3`/`.uvs` viewport binding, and standalone `.timl`/`.uvs` editing (`EFX Standalone` collection).
- **Bundled presets (`presets/`)**: `31` entry archetypes (`presets/__archetypes__/`) and `72` attribute presets (`presets/__attributes__/`).
- **EPV3 editor (`blender_epv/`)**: `EPV` sidebar tab (`EPV_PT_main`, `EPV_PT_group`, `EPV_PT_record`) with `.epv3` import/export and cross-linking to imported `.efx` collections (`epv.pick_efx_path`, `epv.jump_to_efx`).

---

## 3. Key Blender Python Operators (`bpy.ops.*`)

### Import & Export

```python
# Import .efx (optionally binding referenced .mod3 / .uvs via Chunk Root)
bpy.ops.efx.import_efx(
    filepath="/path/to/effect.efx",
    import_meshes=False,       # requires MHW Model Editor
    import_uvs=False,          # loads referenced .uvs + sprite sheets
    import_only_colors=False,  # True opens simplified Color Editor view
)

# Export .efx — CRITICAL headless flags shown below
bpy.ops.efx.export_efx(
    filepath="/path/to/out.efx",
    recompute_double_buffer=True,
    auto_fix_is_3d=True,
    auto_sort_attributes=False,  # DEFAULT IS True — set False to preserve block order
    recalc_timl_length=False,    # DEFAULT IS True — set False to avoid rewriting TIML durations
)

# Import / Export .epv3
bpy.ops.epv.import_epv(filepath="/path/to/hm_wp01.epv3")
bpy.ops.epv.export_epv(filepath="/path/to/hm_wp01_31.epv3")

# Import / Export .uvs (bound to selected attribute or standalone)
bpy.ops.efx.uvs_import(filepath="/path/to/sheet.uvs", standalone=True)
bpy.ops.efx.uvs_export(filepath="/path/to/out.uvs")
```

> **Critical Export Flags (`recalc_timl_length=False`, `auto_sort_attributes=False`)** `[measured]`
> Both flags default to `True` in `EFX_OT_export`. Leaving them enabled can shorten TIML animation lengths (e.g., 40 -> 26 frames) and reorder attribute blocks. Disabling both keeps an unedited vanilla `.efx` byte-identical on round-trip (aside from `double_buffer` growth if `recompute_double_buffer=True`).

### Common Editing, Validation & Preview Operators

| Operator | Purpose |
|---|---|
| `bpy.ops.efx.validate()` | Run pre-export tree validation (`validate_efx_tree`) |
| `bpy.ops.efx.eof_toggle_entry()` | Toggle active entry on/off the direct-trigger (EOF play) list |
| `bpy.ops.efx.copy_entry()` / `efx.paste_entry()` | Duplicate entry within an `.efx` (does not copy cross-file Extern/Action refs) |
| `bpy.ops.efx.copy_attribute_fields()` / `efx.paste_attribute_fields()` | Copy editable field values to all selected same-type attributes |
| `bpy.ops.efx.add_entry_from_preset(preset_path=...)` | Add entry from a preset JSON |
| `bpy.ops.efx.add_attribute_from_preset(preset_path=...)` | Add attribute from a base64-encoded preset path |
| `bpy.ops.efx.add_action(entry_type=...)`, `efx.add_extern()`, `efx.add_subselect()` | Append Action, Extern, or Subselect sections |
| `bpy.ops.efx.delete_entry()`, `efx.delete_attribute()`, `efx.delete_action()`, `efx.delete_extern()`, `efx.delete_subselect()` | Remove sections/entries (avoid on vanilla `.efx` with refs — see Section 5) |
| `bpy.ops.efx.recolor_apply()` / `efx.recolor_brightness()` | Batch hue/colour/brightness adjustments |
| `bpy.ops.efx.timl_add_track(...)` / `efx.timl_delete_track(...)` / `efx.timl_copy_track(...)` | Manage per-field TIML animation tracks |
| `bpy.ops.efx.uvs_link_load(scope='ROOT', with_texture=True)` | Auto-load referenced `.uvs` and `.tex` sheets |
| `bpy.ops.efx.uvs_gif_to_png(filepath=..., auto_layout=True)` | Convert `.gif` animation to power-of-2 sprite sheet + optional UVS group |
| `bpy.ops.efx.sim_play()`, `sim_pause()`, `sim_stop()`, `sim_restart()`, `sim_step()` | Control viewport particle preview playback |
| `bpy.ops.epv.pick_efx_path(slot=0)` / `epv.jump_to_efx(slot=0)` | Bind or navigate to an imported `.efx` from an EPV record slot |

---

## 4. Scripting `EFXFieldItem` Backing Slots & Codec Caveats

Every editable `EFX_ATTRIBUTE` stores fields in `attr_obj.efx_block.field_items`. When serializing on export, `_read_item_value()` (`blender_efx/fields.py`) reads **only** the slot matching `item.data_type`:

| `item.data_type` | Backing Property Slot | Notes |
|---|---|---|
| `FLOAT` | `item.float_value` | `float32` |
| `INT` | `item.int_value` | Signed integer |
| `UINT` | `item.uint_str` | Decimal string (handles `uint32`/`uint64`) |
| `BOOL` | `item.bool_value` | Boolean |
| `BYTE1` | `item.byte1_value` | Unsigned byte `0..255` (used by `'B'`-backed flags/enums) |
| `SHORT1` | `item.short1_value` | Signed `int16` |
| `FLOAT2` / `FLOAT3` / `FLOAT4` / `FLOAT6` | `float2_value` / `float3_value` / `float4_value` / `float6_value` | `FLOAT6` (`('XYZ', 0)`) stores game axes `(x, xj, y, yj, z, zj)` |
| `INT2` / `INT3` / `INT4` | `int2_value` / `int3_value` / `int4_value` | `INT3` (`('XYZ', 1)`) stores `(x, y, z)` ints |
| `COLOUR` / `COLOR_RGBA` | `colour_value` (0–255) / `color_rgba_value` (0.0–1.0) | `COLOR_RGBA` packs 4 float channels into 4 ubytes (`colour` & `('XYZ', 2)`) |
| `STRING` | `item.string_value` | Asset path without trailing NUL |
| `*_STR` / `INT_PAIR` / `ARRAY_STR` | `float2_str`, `float3_str`, `float5_str`, `float8_str`, `float16_str`, `int_pair_str`, `int10_str`, `int16_str`, `array_str` | Comma-separated numeric strings |

- **Array / `BYTE1` trap** `[confirmed in game]`: Assigning to `int_value` or `bool_value` on a `BYTE1`, `INT3`, or `FLOAT6` field has **zero effect** on export. Always branch on `item.data_type` and write `byte1_value`, `int3_value`, or `float6_value`.
- **Coordinate display proxies**: `float6_display` and `float3_display` convert between game cm (`+Y` up, `+Z` forward) and Blender metres (`+Z` up, `-Y` forward). In scripts, write the raw backing slots (`float6_value` / `float3_value`) in game axes directly to avoid accidental axis flips.
- **`RIBBONBLADE` flowmap flags (`enableFlowmap`, `flowOnce`, `flowReverse`)** `[measured]`: Defined as `'B'` (`BYTE1`) in `_RIBBONBLADE_FIXED_SCHEMA` (`efx_format/schema/custom_codecs.py`). If an attribute falls back to path-only opaque mode (failing the round-trip gate in `_init_path_attribute_props`) or UI toggles fail to persist on a file, patch these fields post-export directly through `efx_format` (`EFXFile.parse` -> `AttrBlock.decode()` -> update keys -> `AttrBlock.encode()` -> `EFXFile.serialize()`).

---

## 5. Known Headless Blender & Simulator Pitfalls

1. **Export popups crash headless Blender (`blender -b`)** `[measured]`:
   - `EFX_OT_export.execute()` (`blender_efx/operators.py`) calls `context.window_manager.popup_menu(...)` both when `validate_efx_tree()` finds `ERROR`s and whenever dangling/skipped references (`dangling`, `eof_raw`, `root_attr_dropped`) are reported.
   - Deleting entries in vanilla `.efx` files frequently creates dangling `Subselect` or `Action` references and triggers this crash in background mode.
   - **Fix**: Never delete vanilla entries—hide them by taking them off the EOF play list (`efx.eof_toggle_entry`) or setting `TRANSFORM3D.resize = 0`. For automated pipelines that need clean exceptions instead of GUI popups, call `blender_efx.io_tree.export_efx_tree(root_col, recalc_timl_length=False)` directly in Python after `validate_efx_tree(root_col)`.
2. **Round-trip editability gate** `[measured]`:
   - On import, custom-codec attributes run a strict byte-perfect check (`rebuild_with_paths(...) == orig_bytes`). If an attribute fails the gate, `attr_obj.efx_block.is_editable` is set `False` (raw base64 fallback). Check `is_editable` in scripts before assuming fields are unpacked.
3. **Export target selection in headless scripts** `[measured]`:
   - `efx.export_efx` resolves the root collection in order: `window_manager.efx_export_target` -> `scene.efx_active_efx` -> active object's root -> sole EFX root in scene. Explicitly set `context.window_manager.efx_export_target = root_col` when multiple `.efx` files are loaded in one session.
4. **Simulator `brightness = 0` / colour pad byte `0` renders invisible** `[measured]`:
   - `efx_format/sim/behaviors/billboard3d.py` multiplies RGB by `brightness` and uses the 4th byte of `color` (`('XYZ', 2)`) as alpha (`a0 * p.alpha`). Vanilla entries that render visibly in game with `brightness = 0.0` or alpha-pad `0` show nothing in the headless simulator unless preview scripts normalize `0 -> 1.0` / `255`.
5. **Simulator blind spots** `[measured]`:
   - External `.epv3` colour overrides (`correctColorNo` / `colorRangeCorrectColorNo`), `PLAYEFX` child `.efx` calls, in-game auto-exposure/bloom/lighting, ground-snapping raycasts, and exact `MESH` item scaling are not fully modelled. Use the simulator for timing, spawn counts, and ~20%-accurate cm sizing, and always confirm final appearance in game.
