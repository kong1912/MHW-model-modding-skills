# Portable Scripts & Automation Patterns

This repository ships zero-dependency Python 3 CLI utilities under [../../../scripts/](../../../scripts/README.md) for the most error-prone MHW binary and packaging tasks.

---

## 1. Bundled Portable Scripts (`scripts/`)

Run with any standard Python 3 interpreter (no `numpy` or `Pillow` required for these 4 scripts). Full CLI flags and examples are in [../../../scripts/README.md](../../../scripts/README.md).

| Script | Purpose | Key Checks / Operations | Tag |
|---|---|---|---|
| [armor_id_lookup.py](../../../scripts/armor_id_lookup.py) | Search MHW armor names -> `plNNN_MMMM` folder IDs | Parses `<UNPACKED_CHUNKS>/common/equip/armor.am_dat` (60 B records: `+10` slot, `+13/+15` ModelId1/ModelId2, `+55` GMD index) joined with `common/text/steam/armor_eng.gmd`. | `[measured]` |
| [slot_relocate.py](../../../scripts/slot_relocate.py) | Relocate a character/armor mod zip from `pl<SRC>` to `pl<DST>` | Byte-identical piece renaming; pulls & neutralizes target `.evhl` from `<UNPACKED_CHUNKS>` (`0x0C=(1,1,1)`, `0x26=1`); injects blank 80 B `.ctc` & 16 B `.ccl` on any missing piece across all 5 slots (`helm`/`body`/`arm`/`wst`/`leg`) so vanilla physics never bleed through; validates MRL3 textures and bone IDs. | `[confirmed in game]` |
| [mod_verify.py](../../../scripts/mod_verify.py) | Validate any MHW mod `.zip` or unpacked `nativePC/` tree | Checks MOD3/MRL3/CTC/CCL/TEX/EVHL magic bytes and length formulas (`80 + ch*80 + nd*112 == len(ctc)`, `16 + cnt*64 == len(ccl)`), cross-piece PartPhysics CTC bone ID collisions (u16 at node `+72`), MRL3 texture resolution (missing `.tex` or stale slot leaks), and `.evhl` neutralization (`0x0C`, `0x26`). | `[measured]` |
| [evhl_neutralize.py](../../../scripts/evhl_neutralize.py) | Inspect or neutralize any `.evhl` helm visibility file | Reads or patches `0x0C` face scale (`3 x f32 -> 1.0, 1.0, 1.0`) and `0x26` flag (`u8 -> 1`) so target helms never shrink or hide HelmFace heads. | `[confirmed in game]` |

---

**Bigger tools with their own requirements:** [`hjt_port_kit/`](../../../scripts/hjt_port_kit/README.md) (game model -> zip, and `final_check.sh` for any HelmFace zip; Linux / WSL, `bpy`), [`weapon_effect_map/`](../../../scripts/README.md) (vanilla weapon effect facts).

---

## 2. Standard Automation Patterns (When Writing Custom Build Scripts)

When authoring project-specific build or patch scripts in `<WORKSPACE>`, follow these verified patterns (format details in [mhw-file-formats](../../mhw-file-formats/SKILL.md)):

### A. In-Place Binary Patching (No Blender Re-Export Needed)

Prefer pure-Python in-place patching over Blender re-export whenever you only need to adjust weights, normals, materials, physics, or visibility — it preserves unmodified bytes cleanly and enables exact byte-diff verification `[measured]`:

- **MOD3 mesh hiding:** Rewrite every face index of the target material's meshes to the mesh's first index (zero-area triangles across all LODs); vertex buffers and tables stay untouched `[confirmed in game]`.
- **MOD3 shadow flag:** Clear bit `0x2` at mesh record `+0` (`u16`) to disable real-time shadow casting on a submesh `[measured]`.
- **MOD3 physics bone ID renumbering:** Update all three locations together — bone record `u16 @ +0`, the 512-byte `remap` table, and `.ctc` node `u16 @ +72` — and check every piece in the zip (including face rigs) `[confirmed in game]`.
- **MOD3 orphan-bone lock:** Re-point bone index bytes on unchained physics bones (e.g., `id >= 300` absent from the piece's `.ctc`) to the head (`MhBone_004`) or chest (`MhBone_002`) so vertices never stretch to world origin `[confirmed in game]`.
- **MRL3 in-place edits:** Texture table entries (`272 B`, ASCII path at `+16`) and PL CB floats (`fBaseMapFactor @ CB+0`, `fEmissiveMapFactor @ CB+16`) are fixed-size and patch safely without changing file size `[confirmed in game]`.
- **TEX assembly:** Encode PNG -> DDS with `TexConv` (`-srgb` for color formats `31`, raw linear for `26`/`30`), strip the 128 B / 148 B DDS header, and write a verified 184 B `.tex` header + `8 * mips` offset table, updating `@5` (mips), `@6/@7` (W/H), `@9` (format), `@17` (sRGB lockstep), `@30` (width), and `@31/@34/@37` (`(W<<16)|(W>>1)`) (`cece8258/mhwi-modding (MIT)` `[measured]`).

### B. Headless Blender Build Pipeline Pattern

A clean single-command build script inside `<WORKSPACE>/<project>/` follows this sequence:
1. **Idempotent inputs:** Read immutable donor/source files (`.blend`, `.pmx`, `.fbx`, `.bak`); never mutate originals.
2. **Headless guards:** Disable `MHW_Model_Editor.preferences.showConsole`, guard `scene.world`, enforce `OBJECT` mode.
3. **Geometry & rig assembly:** Align to MHW T-pose, transfer or write weights, keep shape keys synchronized (or remove unused keys), verify `boneCount <= 255`, generate optional inverted-hull outlines with identical weights (see [mhw-textures-paint](../../mhw-textures-paint/SKILL.md)).
4. **Export & binary post-pass:** Export `.mod3` per piece (`Export All LODs = ON`, `Invisible Mantles Mod Fix = OFF`), patch `.mrl3` / `.ctc` / `.ccl` / `.evhl` in Python, pack `nativePC/...` via fresh `zipfile` entries.
5. **Automated verification:** Run [mod_verify.py](../../../scripts/mod_verify.py), check byte/entry diffs, and render front/side/back full-body + close-up contact sheets.
