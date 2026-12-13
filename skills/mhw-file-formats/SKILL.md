---
name: mhw-file-formats
description: Verified binary layouts, length self-checks, and in-place patching rules for Monster Hunter World Iceborne mod files — .mod3, .mrl3, .tex, .ctc, .ccl, .lmt, .efx, .epv3, .evwp, .evhl/.evbd/.evam, armor.am_dat, armor_eng.gmd, and armor slot folders. Use before reading, validating, or patching any MHW game asset or relocating a mod to another armor slot.
---

# MHW File Formats

Little-endian binary specifications and safe in-place patching rules for Monster Hunter World: Iceborne assets.

Evidence tags: `[confirmed in game]` verified live in MHW: Iceborne; `[measured]` verified by working parsers/writers and byte-for-byte roundtrips; `[untested]` derived from theory or external documentation. Upstream observations from `cece8258/mhwi-modding (MIT)` are credited explicitly; where layouts conflict, direct roundtrip measurements take precedence.

Related skills:
- Workflow & verification: [mhw-mod-workflow](../mhw-mod-workflow/SKILL.md)
- Tooling & headless Blender: [mhw-toolchain](../mhw-toolchain/SKILL.md)
- Cloth/hair/chest physics values: [mhw-physics](../mhw-physics/SKILL.md)
- Face rigs & `pl_face.lmt`: [mhw-faces](../mhw-faces/SKILL.md)
- Textures, materials & outlines: [mhw-textures-paint](../mhw-textures-paint/SKILL.md)
- Multi-piece removable outfits: [mhw-removable-outfits](../mhw-removable-outfits/SKILL.md)
- VFX (`.efx` / `.epv3`): [mhw-effects](../mhw-effects/SKILL.md)

Portable CLI validators & utilities:
- [armor_id_lookup.py](../../scripts/armor_id_lookup.py) — search `armor.am_dat` + `armor_eng.gmd` for `plNNN_MMMM` slot IDs
- [slot_relocate.py](../../scripts/slot_relocate.py) — relocate any HelmFace character zip cleanly across armor slots
- [mod_verify.py](../../scripts/mod_verify.py) — full binary/header/length/bone-ID/texture/EVHL verifier
- [evhl_neutralize.py](../../scripts/evhl_neutralize.py) — inspect or neutralize `.evhl` face scale (`0x0C`) and flag (`0x26`)

---

## 1. Standard `nativePC/` Directory Layout

| Asset | Relative Path Inside Archive / `<MHW_DIR>` | Tag |
|---|---|---|
| Armor mesh / material / physics / collision | `nativePC/pl/f_equip/plNNN_MMMM/<part>/mod/f_<part>NNN_MMMM.{mod3,mrl3,ctc,ccl}` (`part` = `helm`, `body`, `arm`, `wst`, `leg`) | `[confirmed in game]` |
| Armor visibility & face-scale files | Same `mod/` folder: `.evhl` (`helm`), `.evbd` (`body`), `.evam` (`arm`) | `[confirmed in game]` |
| Armor continuous VFX call table | `nativePC/pl/f_equip/plNNN_MMMM/body/epv/f_bodyNNN.epv3` | `[confirmed in game]` |
| Collab full-head face (legacy base) | `nativePC/pl/f_face/face003/mod/f_face003.{mod3,mrl3}` (+ `f_face003_eyelens`) | `[confirmed in game]` |
| Gameplay hunter facial animations | `nativePC/pl/common/face_mot/pl_face.lmt` | `[confirmed in game]` |
| Hunter motions / weapon motions | `hm/common/mot/co00_NN/co00_NN.lmt` (gestures `co00_06`); `hm/wp/wpNN/mot/wNN_00/` | `[measured]` |
| Weapon VFX & settings | `vfx/efx/...`; class table `wp/<class>/epv/hm_wpNN.epv3`; `wp/<class>/<id>/mod/<id>.evwp` | `[confirmed in game]` |
| Mod custom textures (isolated) | `nativePC/pl/<mod_id>/...tex` (MRL3 paths omit `nativePC/` and `.tex`) | `[confirmed in game]` |
| Native C++ plugins | `nativePC/plugins/*.dll` (`MHWI-HelmFace.dll`, `MHWI-PartPhysics.dll`) | `[confirmed in game]` |
| Vanilla armor ID database | `<UNPACKED_CHUNKS>/common/equip/armor.am_dat` + `common/text/steam/armor_eng.gmd` | `[measured]` |

---

## 2. In-Place Patch Rules

1. **Prove roundtrip understanding before writing.** Verify the format's length self-check (Section 3) or rebuild a known file byte-for-byte before patching `[measured]` (also in `cece8258/mhwi-modding (MIT)`).
2. **Fixed-size records patch safely in place.** MRL3 texture/material records, CTC chains/nodes, CCL records, TEX headers, and EVHL fields can be patched without altering file size. Inserting or deleting records requires updating all counts, buffer sizes, and downstream offsets `[measured]`.
3. **Diff every patched file.** After writing, verify only intended bytes changed and run [mod_verify.py](../../scripts/mod_verify.py) on the final zip `[measured]`.
4. **Material name hash algorithm.** MHW hashes material names as `(~zlib.crc32(name.encode("ascii"))) & 0xFFFFFFFF` (`crc32(name) ^ 0xFFFFFFFF`). Plain `crc32` fails to match `[measured]` (verified 2738/2738 in `cece8258/mhwi-modding (MIT)`).
5. **Physics bone IDs live in three places.** Renumbering a physics bone requires updating: (a) `.mod3` bone record `u16 @ +0`, (b) `.mod3` 512-byte `remap` table, and (c) `.ctc` node `u16 @ +72`. Check **every** `.mod3` in the mod (including face rigs, which can occupy IDs up to `509`) `[confirmed in game]`.
6. **Keep `.mod3` physics bones and `.ctc` rest frames in sync.** Moving chained physics bones without recomputing `.ctc` node rest-frame matrices tears cloth in game `[confirmed in game]` (`cece8258/mhwi-modding (MIT)` confirmed 0.0000 angular error between node matrix row 0 and `head[k+1] - head[k]` across 242 nodes).
7. **Mesh hiding without re-export.** Set every face index of the target submesh to its first index (degenerate zero-area triangles) across all LODs; vertex buffers stay intact `[confirmed in game]`.
8. **Blender re-exports are not byte-identical.** Re-exporting from Blender introduces float noise and evaluates shape keys (`obj.evaluated_get(dg)`); compare re-exports by semantic content, not raw MD5 (`cece8258/mhwi-modding (MIT)` `[measured]`).

---

## 3. Binary Length Self-Checks

| Format | Magic | Exact Length / Consistency Check | Tag |
|---|---|---|---|
| `.ctc` | `CTC\0` | `80 + chainCount * 80 + nodeCount * 112 == len(file)` (`chainCount @ 0x10`, `nodeCount @ 0x14`) | `[measured]` |
| `.ccl` | `CCL\0` | `16 + recordCount * 64 == len(file)` (`recordCount @ 0x08`) | `[measured]` |
| `.tex` | `TEX\0` | `mip0_offset == 184 + 8 * mipCount`; `184 + 8 * mipCount + sum(mip_bytes) == len(file)` | `[measured]` |
| `.mod3` | `MOD\0` | `materialOffset + materialCount * 128 == meshOffset` | `[measured]` |
| `.mrl3` | `MRL\0` | Texture entries `0x110` B from `textureOffset`; material entries `0x38` B from `materialOffset` | `[measured]` |
| `armor.am_dat` | `01 10 ...` | `10 + recordCount * 60 == len(file)` (`recordCount u32 @ 0x06`) | `[measured]` |

---

## 4. Quick-Reference Offset Cheat Sheet

| Target | Offset / Encoding | Tag |
|---|---|---|
| `.mod3` counts (bones / meshes / materials) | `u16` at `0x06` / `0x08` / `0x0A` | `[measured]` |
| `.mod3` section offset table | `8 x u64` starting at `0x30` (`bones, groups, materials, meshes, vertices, faces, ...`) | `[measured]` |
| `.mrl3` counts & table offsets | `matCount u32 @ 0x10`, `texCount u32 @ 0x14`, `texOff u64 @ 0x18`, `matOff u64 @ 0x20` | `[measured]` |
| `.mrl3` opaque vs. overlay flag | `4 B` at material `+0x18`: `80700400` opaque, `00700406` overlay/alpha | `[confirmed in game]` |
| `.mrl3` `PL_Mt` base / emissive factors | `CB + 0` (`f32[4]`) / `CB + 16` (`f32[3]`) (`CB` start = first `0xC0` resource value + `32`) | `[confirmed in game]` |
| `.tex` mips / width / height / format / sRGB | `u32` at `0x14` / `0x18` / `0x1C` / `0x24` / `0x44` (`u32@17`) | `[measured]` |
| `.ctc` gravity Y / damping / follow / spring | Chain record `+36` / `+48` / `+52` / `+56` (`f32`) | `[confirmed in game]` |
| `.ctc` node bone ID / radius / angle limit | Node record `+72` (`u16`) / `+80` (`f32`) / `+84` (`f32`, radians) | `[confirmed in game]` |
| `.ccl` capsule bone IDs / shape / radius | Record `+4` (`2 x u16`) / `+8` (`0` sphere, `1` capsule) / `+44` (`f32`) | `[measured]` |
| `.evhl` face scale / helm-face flag | `3 x f32` at `0x0C` (neutral = `1.0, 1.0, 1.0`) / `u8` at `0x26` (neutral = `1`) | `[confirmed in game]` |
| `armor.am_dat` slot / ModelId1 / ModelId2 / GMD idx | Record (`10 + 60*i`): `+10` (`u8`) / `+13` (`u16`) / `+15` (`u16`) / `+55` (`u16`) | `[measured]` |

---

## 5. Detailed Format & Add-on References

- [reference/mod3.md](reference/mod3.md) — Header, bone block, 512 B remap, per-piece bone spaces, meshes, vertex blocks, weights, shadow flags, empty-piece placeholders.
- [reference/mrl3-tex.md](reference/mrl3-tex.md) — MRL3 materials, resource bindings, PL CB fields, flags, live-slot pruning; TEX header, format enum, sRGB lockstep, mip rules.
- [reference/ctc-ccl.md](reference/ctc-ccl.md) — CTC header/chain/node layouts, rest-frame matrix math, blank CTC/CCL files, CCL capsule records.
- [reference/anim-fx-vis.md](reference/anim-fx-vis.md) — `.lmt`, `.efx`, `.epv3`, `.evwp`, `.evhl`/`.evbd`/`.evam` neutralization, `armor.am_dat`, and `armor_eng.gmd`.
- [reference/slots.md](reference/slots.md) — Armor slot folders, `plNNN_MMMM` lookup, HelmFace layout, PartPhysics bone ID spaces, slot relocation, isolated texture paths.
- Blender add-on I/O guides: [MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md) (`.mod3`/`.mrl3`/`.ctc`/`.ccl`/`.tex`), [Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) (MHWI batch/MRL3/physics tools), [MHW EFX Editor](../mhw-toolchain/reference/addons/mhw-efx-editor.md) (`.efx`/`.epv3`/`.uvs`), [MHW Anim Tools](../mhw-toolchain/reference/addons/mhw-anim-tools.md) (Blender 4.5 `.lmt`/`.timl`), and [MHW-FreeKinetics](../mhw-toolchain/reference/addons/mhw-freekinetics.md) (Blender 4.3–4.4 `.lmt`/`.timl`/MMD).

---

## 6. Known Gaps (Unverified)

- Exact `.mrl3` flag controlling two-sided rendering (if any): `[untested]`.
- Exact per-byte semantics of `.evam` (arm visibility) beyond vanilla copy behavior: `[untested]`.
- `.ctc` node float `+92` (hypothesized as mass in `cece8258/mhwi-modding (MIT)`), chain flag `0x20`, and whether the engine enforces angle limits on chain root nodes: `[untested]`.
- `.mrl3` material byte `+0x15` (`0x11` vs. `0xE1` in vanilla armor; suspected dither/outline interaction): partially tested for inverted-hull outlines, general behavior `[untested]`.
