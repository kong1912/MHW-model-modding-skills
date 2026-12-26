---
name: mhw-toolchain
description: Universal tool setup, Blender add-on configuration, headless blender -b best practices, texture/archive utilities, export settings, and preview limitations for Monster Hunter World Iceborne modding. Use before running headless Blender, TexConv, WorldChunkTool, EFX Editor, or any automation script.
---

# MHW Modding Toolchain

Universal setup and execution rules for Monster Hunter World: Iceborne model, texture, animation, and VFX modding.

Evidence tags: `[confirmed in game]`, `[measured]`, `[untested]`. Upstream observations from `cece8258/mhwi-modding (MIT)` are credited where used.

Related skills:
- Build/review/install workflow: [mhw-mod-workflow](../mhw-mod-workflow/SKILL.md)
- Binary file formats & offsets: [mhw-file-formats](../mhw-file-formats/SKILL.md)
- Physics tuning: [mhw-physics](../mhw-physics/SKILL.md)
- VFX (`.efx` / `.epv3`): [mhw-effects](../mhw-effects/SKILL.md)
- Textures & cel-shading: [mhw-textures-paint](../mhw-textures-paint/SKILL.md)
- Troubleshooting: [mhw-troubleshooting](../mhw-troubleshooting/SKILL.md)

---

## 1. Required Tools & Runtime Plugins

### Authoring & Conversion Tools

| Tool & Source | Role | Notes | Tag |
|---|---|---|---|
| **Blender** (`<BLENDER_EXE>`, 4.2 LTS / 4.5 / 5.x) | Headless (`-b`) mesh/rig/render/import-export pipeline | Pin user add-on profiles if Steam auto-updates Blender (`BLENDER_USER_RESOURCES`). | `[confirmed in game]` |
| **MHW Model Editor** (v0.12+, 诸葛不太亮 (chikichikibangbang) & NSACloud — [GitHub](https://github.com/chikichikibangbang/MHW_Model_Editor) / [Nexus #8390](https://www.nexusmods.com/monsterhunterworld/mods/8390)) | `.mod3`, `.mrl3`, `.ctc`, `.ccl`, `.tex` Blender import/export + material/property dictionaries (`master_material_dict.json`, `property_dict.json`) | Primary modern Blender add-on (replaces legacy Blender 2.79 `Mod3-MHW-Importer`); disable `showConsole` in headless mode. See [addon guide](reference/addons/mhw-model-editor.md). | `[confirmed in game]` |
| **Modding Toolkit** (v2.10+, Dimcirui — [GitHub](https://github.com/Dimcirui/Modding-Toolkit)) | Capcom/MHWI bone-mapping, skeleton alignment, batch export & rigging utilities (Blender 4.x / 5.x) | Pairs with MHW Model Editor for character/outfit porting workflows. See [addon guide](reference/addons/mhw-modding-toolkit.md). | `[confirmed in game]` |
| **MHW EFX Editor** (v0.7.8+, Dimcirui — get it from [Nexus #8796](https://www.nexusmods.com/monsterhunterworld/mods/8796); the [GitHub](https://github.com/Dimcirui/MHW-EFX-Editor) repo was still at 0.7.1 on 2026-12-19) | `.efx`, `.epv3`, `.uvs`, `.timl` import/export and headless particle preview | Pure-Python `efx_format` / `epv_format` modules also work outside Blender; never hand-edit `.efx` bytes. See [addon guide](reference/addons/mhw-efx-editor.md). | `[confirmed in game]` |
| **MHW Anim Tools** (`mhw-anim-tools` v1.0+, wowo (`wowo-dot`) — [GitHub](https://github.com/wowo-dot/mhw-anim-tools)) | Modern Blender 4.5 LTS `.lmt` / `.timl` animation import/export (MIT) | Actively maintained Blender 4.5 LTS add-on with source-backed LMT merge export. See [addon guide](reference/addons/mhw-anim-tools.md). | `[measured]` |
| **MHW-FreeKinetics** (v1.2+, Dimcirui, orig. AsteriskAmpersand — [GitHub](https://github.com/Dimcirui/MHW-FreeKinetics)) | `.lmt` animation read/write and VMD/gesture conversion | Blender 4.x port of legacy 2.79 `MHW-Free-HyperKinetics` (Blender 4.3–4.4; no 5.0+ due to removed `action.fcurves`). See [addon guide](reference/addons/mhw-freekinetics.md). | `[confirmed in game]` |
| **mmd_tools** (MMD-Blender — [GitHub](https://github.com/MMD-Blender/blender_mmd_tools)) | `.pmx` / `.pmd` / `.vmd` import for MMD character/gesture assets | Useful alongside pure-Python PMX parsers for inspecting source rigs and morphs. | `[confirmed in game]` |
| **TexConv** (Microsoft DirectXTex — [GitHub](https://github.com/microsoft/DirectXTex)) | PNG/TGA/DDS -> BC7/BC5/BC1 DDS payload encoding | Always pass `-srgb` with `*_SRGB` color formats; use pure-ASCII working paths (`cece8258/mhwi-modding (MIT)`). | `[confirmed in game]` |
| **WorldChunkTool** (MHVuze — [GitHub](https://github.com/MHVuze/WorldChunkTool)) | Unpack vanilla `.bin` chunks into `<UNPACKED_CHUNKS>` | Required for vanilla `.evhl`/`.evbd`/`.evam`, `armor.am_dat`, `armor_eng.gmd`, and reference skeletons/animations. | `[measured]` |
| **ffmpeg** | Extract gameplay frames for diagnosis; assemble preview clips | Use for frame-by-frame inspection of clipping, blinking, or cloth sway. | `[measured]` |
| **mhw-physics-preview** ([GitHub](https://github.com/kong1912/mhw-physics-preview)) | Offline `.ctc`/`.ccl` cloth & hair physics video previewer (`pp_sim.py`), Blender viewport add-on (`blender_addon/`, bake + play on the real mesh), orphan physics-bone checker (`pp_orphans.py`), and `.lmt` motion dumper (`pp_lmt_dump.py`) | Pure Python + NumPy + ffmpeg; auto-detects any `plNNN_NNNN` slot, runs procedural (`--simple`) or dumped MHW hunter motions (`--motions`). See [preview limits](reference/preview-limits.md). | `[measured]` |
| **gacha-setup-mhw** (fork of PaoloESAN/gacha-setup — [GitHub](https://github.com/kong1912/gacha-setup-mhw), branch `main`) | Optional one-command preparation of game rips from ten gacha games before MHW export (import, junk layers, coat linings, outlines, PNG textures, readiness report) | Keep **MHW: Iceborne Mode** on. Prepares the model, has buttons for face shapes, eyes, bone templates, physics numbers and a scene check, but no `.mod3` export; see [button route](../mhw-mod-workflow/reference/button-route.md) and [HJT guide](../mhw-mod-workflow/reference/hjtstudio-sources.md) §8. One Honkai: Star Rail and one Wuthering Waves character seen in game, the other games in Blender only. | `[measured]` |
| **hjt_port_kit** ([scripts](../../scripts/hjt_port_kit/README.md)) | HJT game model -> finished HelmFace zip, one settings file per character, plus a final check that reads only the finished zip | Linux / WSL, Python with `bpy` 5.3.1; `setup.sh` installs the tools at fixed versions. The final check works on any HelmFace zip. | `[measured]` |
| **Python 3** (`numpy`, `Pillow`) | Binary patching, texture baking, `.tex` assembly, zip verification | Portable scripts in [../../scripts/](../../scripts/README.md) use standard library only (zero third-party dependencies). | `[confirmed in game]` |

### In-Game Runtime Dependencies

| Plugin / Mod | Install Location | Role | Tag |
|---|---|---|---|
| **Stracker's Loader** (Strackeror — [Nexus #1982](https://www.nexusmods.com/monsterhunterworld/mods/1982)) | `<MHW_DIR>` (root DLLs) | NativePC file loading and C++ plugin host. | `[confirmed in game]` |
| **Standalone Face Driver (MHWI-HelmFace)** (Dimcirui — [Nexus #9006](https://www.nexusmods.com/monsterhunterworld/mods/9006)) | `<MHW_DIR>/nativePC/plugins/MHWI-HelmFace.dll` | Enables custom character head/face `.mod3` inside any armor's `helm` slot. | `[confirmed in game]` |
| **Physic Bones Limit Unlocker (MHWI-PartPhysics)** (Dimcirui — [Nexus #9005](https://www.nexusmods.com/monsterhunterworld/mods/9005)) | `<MHW_DIR>/nativePC/plugins/MHWI-PartPhysics.dll` | Enables `.ctc` cloth/hair physics across all armor pieces (`helm`, `body`, `arm`, `wst`, `leg`); requires unique physics bone IDs across pieces. | `[confirmed in game]` |
| **ShapeKeySystem-World** (moon135246 — [GitHub](https://github.com/moon135246/ShapeKeySystem-World); [English fork](https://github.com/kong1912/ShapeKeySystem-World-EN)) | `<MHW_DIR>/nativePC/plugins/` | Plays shape keys stored in a `.mod3` from the hunter's face animation ([shape-key faces](../mhw-faces/reference/shape-key-faces.md)). The original `1.1.3` stops Astera Loader's `mhw_dlss`; the English fork works with it. Install only one of the two. | `[confirmed in game]` |

---

## 2. Headless Blender (`blender -b`) Best Practices

Run automation and renders headlessly (`<BLENDER_EXE> -b --python <script.py> -- <args>`) so pipelines are reproducible, scriptable, and never block on GUI dialogs.

### Mandatory Headless Guards

```python
import bpy

# 1. Disable MHW Model Editor console popup BEFORE any import/export (prevents headless crash)
addon_prefs = bpy.context.preferences.addons.get("MHW_Model_Editor")
if addon_prefs is not None and hasattr(addon_prefs.preferences, "showConsole"):
    addon_prefs.preferences.showConsole = False

# 2. Guard scene.world in empty / --factory-startup blends (prevents NoneType AttributeError)
scene = bpy.context.scene
if scene.world is None:
    scene.world = bpy.data.worlds.new("World")
scene.world.use_nodes = True

# 3. Ensure OBJECT mode and an active object before mode_set or vertex-group edits
if bpy.context.view_layer.objects.active is None and bpy.data.objects:
    bpy.context.view_layer.objects.active = bpy.data.objects[0]
try:
    bpy.ops.object.mode_set(mode="OBJECT")
except RuntimeError:
    pass
```

### Known Headless & Blender API Pitfalls

| Pitfall | Symptom | Fix | Tag |
|---|---|---|---|
| `showConsole = True` in `MHW_Model_Editor` | Headless `.mod3` import/export crashes immediately | Set `preferences.showConsole = False` before calling any `bpy.ops.mhw_*` operator (also in `cece8258/mhwi-modding (MIT)`). | `[measured]` |
| `scene.world is None` in empty blend | `AttributeError: 'NoneType' object has no attribute 'use_nodes'` during render setup | Create `bpy.data.worlds.new("World")` if `scene.world is None` before enabling nodes. | `[measured]` |
| Blender auto-update splits add-on profile | Add-ons disappear after Steam updates Blender (e.g., 5.2 -> 5.3) | Set `BLENDER_USER_RESOURCES` to the pinned add-on profile folder, or use a portable Blender with `--factory-startup` + `addon_utils.enable(...)`. | `[measured]` |
| Intermittent `mesh_set_custom_normals` crash (Blender 5.x) | Random crash during `.mod3` import | Wrap batch Blender invocations in a 3-attempt retry loop and check for an explicit completion sentinel in stdout/log. | `[measured]` |
| Zero-area hidden meshes on `.mod3` import | Importer crashes when reading meshes hidden via degenerate triangles | Inspect hidden-mesh `.mod3` files with a pure-Python binary parser instead of re-importing into Blender. | `[measured]` |
| MHW Model Editor `.tex` operator in `-b` | `EXCEPTION_ACCESS_VIOLATION` with unflushed stdout | Never run the add-on's `.tex` converter headlessly; convert PNG -> DDS via `TexConv` and assemble the `.tex` header in Python (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| Skeleton still posed at export | One limb is broken in every game animation, all file checks pass | The exporter bakes the pose into the mesh. Pose Mode, `A`, `Alt+G`, `Alt+R`, `Alt+S` on every armature, or set each `matrix_basis` to identity ([details](../mhw-mod-workflow/reference/button-route.md)). | `[confirmed in game]` |
| Shape keys override `mesh.vertices` on export | Vertex coordinate edits vanish in game | Exporter reads `obj.evaluated_get(dg)` — update every `shape_keys.key_blocks` entry (or remove unused shape keys) and call `mesh.update()` + `depsgraph.update()` (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| Placeholder imported bone tail/length | All imported MHW bones show `+Z`, `5 cm` tail regardless of real direction | Measure bone spans `head -> head` (never `head -> tail`) or read positions directly from the `.mod3` bone table (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| Editing vertex groups across chained scripts or in Edit/Pose mode | Instant Blender segfault; `numpy.int64` rejected by `VertexGroup.add()` | Switch to `OBJECT` mode, make shared mesh data single-user (`obj.data = obj.data.copy()`), collect edits before mutating, cast indices to `int(i)`, and avoid chaining back-to-back vertex-group rebuild scripts (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| Applying `gacha-setup` outline Geometry Nodes (`ZZZ Outlines` / `face_outlines`) | `modifier_apply` fails: "Evaluated geometry from modifier does not contain a mesh" | The node groups end in instances; add `Realize Instances` before `Group Output`, then apply the modifier at index `0` above `Armature` so weights stay. | `[measured]` |
| Cycles `EMIT` bake of `Kythera ZZZ Shader V2.1` / `ZZZ Setup v7` | Baked PNG is pure black | Those shaders use Eevee-only nodes (`ShaderToRGB`, `Light Accumulation`). Connect whatever feeds the `Diffuse Light` input of `Light Accumulation` to an `Emission` node before baking. | `[measured]` |
| Add-on directory name with hyphens | `importlib.import_module` fails on `MHW_Model_Editor-main` | Invoke operators through `bpy.ops.mhw_*` rather than direct module imports (`cece8258/mhwi-modding (MIT)`). | `[measured]` |

---

## 3. Verified Export & Encoding Settings

| Setting | Required Value | Why | Tag |
|---|---|---|---|
| **MOD3: Export All LODs** | `ON` | Prevents missing geometry at distance LOD transitions. | `[confirmed in game]` |
| **MOD3: Invisible Mantles Mod Fix** | `OFF` | Turning it ON injects a dummy `InvisibleMantlesModEmiFix` material at index 0. | `[confirmed in game]` |
| **MOD3: Bone count per piece** | `<= 255` | Vertex bone-slot indices and parent fields are `u8`; `remap` table caps bone IDs at `<= 511`. | `[confirmed in game]` |
| **MOD3: Weights per vertex** | Up to `8` (`Weight8` block hashes) | Game supports 8 weights per vertex (not limited to 4). | `[confirmed in game]` |
| **MOD3: Clean geometry** | Zero loose vertices; exactly 1 UV map per mesh (unless using a 2-UV block); triangulated after `bisect_plane` | Exporter pre-checks reject loose vertices or missing UVs (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| **EFX export** | `recalc_timl_length=False`, `auto_sort_attributes=False` | Default `True` rewrites TIML lengths and reorders attribute blocks, causing unwanted diffs or broken timings. | `[measured]` |
| **TexConv: Albedo / Emissive** | `-f BC7_UNORM_SRGB -srgb` (full mip chain, match template `-m`) | Omitting `-srgb` produces textures ~2x too bright in game. | `[confirmed in game]` |
| **TexConv: Normal maps** | `-f BC5_UNORM` (raw linear, **never** `-srgb` / `-srgbi`) | Accidental sRGB->linear conversion tilts every normal by ~54° (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| **TexConv: RMT / Masks** | `-f BC7_UNORM` (linear data, format `30`) | Tagging linear RMT as sRGB (`31`) skews roughness/metallic values (`cece8258/mhwi-modding (MIT)`). | `[confirmed in game]` |
| **TexConv: Paths & WIC** | Pure-ASCII input/output paths; DDS-in/DDS-out fallback if WIC fails (`0x80070032`) | Non-ASCII paths cause `TexConv` write failures on some Windows setups (`cece8258/mhwi-modding (MIT)`). | `[measured]` |

> **Re-export determinism note:** Blender `.mod3` re-exports are not byte-identical because of floating-point evaluation noise; compare re-exports semantically (vertex/weight/material tables), not by raw SHA/MD5 (`cece8258/mhwi-modding (MIT)` `[measured]`).

---

## 4. Shell, Scripting & Packaging Hygiene

1. **Write scripts to UTF-8 (no BOM) `.py` files before running.** Avoid shell heredocs or PowerShell here-strings containing Windows paths (`\u`, `\U`, quotes, or backslashes get mangled); avoid PowerShell `Set-Content -Encoding UTF8` on `.py` files (PowerShell 5.1 writes a `U+FEFF` BOM that breaks `ast.parse`) (`cece8258/mhwi-modding (MIT)` `[measured]`).
2. **Build zips in Python `zipfile` with fresh string paths or `ZipInfo`.** Reusing a `ZipInfo` read from another `ZipFile` corrupts entries (`Bad CRC` / overlapped data). Always re-open the finished zip and verify per-entry hashes `[measured]`.
3. **Never edit `.efx` bytes by hand.** Always script `.efx` changes through the EFX Editor add-on in headless Blender (see [mhw-effects](../mhw-effects/SKILL.md)).
4. **Always inspect packaged outputs.** Run [mod_verify.py](../../scripts/mod_verify.py) on the final `.zip` before installation.
5. **FFmpeg 8 frame extraction:** FFmpeg 8 rejects the old `-vsync 0`; use `-fps_mode vfr` when cutting frames or contact sheets from gameplay clips `[measured]`.

---

## 5. Blender Add-on Guides, Portable Scripts & Preview Reference

### Source-Verified Blender Add-on Deep-Dive Guides

- [MHW Model Editor](reference/addons/mhw-model-editor.md) — MOD3/MRL3/CTC/CCL/TEX modules, bundled material/property dictionaries, headless `bpy.ops.*` flags, and source-verified pitfalls.
- [Modding Toolkit](reference/addons/mhw-modding-toolkit.md) — MHWI skeleton/face/physics-budget/chain/MRL3/outline automation and universal porting operators (Blender 4.x / 5.x).
- [MHW EFX Editor](reference/addons/mhw-efx-editor.md) — `.efx`/`.epv3`/`.uvs`/`.timl` operators, pure-Python `efx_format`/`epv_format`/`sim` libraries, and headless export caveats.
- [MHW Anim Tools](reference/addons/mhw-anim-tools.md) — Blender 4.5 LTS `.lmt`/`.timl` editing, source-backed merge export, and TIML Workspace.
- [MHW-FreeKinetics](reference/addons/mhw-freekinetics.md) — Blender 4.3–4.4 `.lmt` node-tree animation tools, IK recalculation, and MMD-to-MHW gesture conversion.

### Portable Scripts & Preview Caveats

- Portable CLI utilities bundled with this repository: [reference/script-index.md](reference/script-index.md) and [../../scripts/README.md](../../scripts/README.md).
- Offline physics, VFX, and Blender render preview caveats: [reference/preview-limits.md](reference/preview-limits.md).
