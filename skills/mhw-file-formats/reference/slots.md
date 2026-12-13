# Armor Slots, Bone ID Spaces & Slot Relocation

All rules below are `[confirmed in game]` or `[measured]` as tagged. Look up exact folder IDs with [armor_id_lookup.py](../../../scripts/armor_id_lookup.py) and automate slot ports with [slot_relocate.py](../../../scripts/slot_relocate.py).

---

## 1. Armor Folder Naming (`plNNN_MMMM`)

- Female player armor lives at:
  `nativePC/pl/f_equip/plNNN_MMMM/<part>/mod/f_<part>NNN_MMMM.{mod3,mrl3,ctc,ccl}`
  where `<part>` is `helm`, `body`, `arm`, `wst`, or `leg`.
- Male armor uses `m_equip/` and `m_<part>NNN_MMMM`.
- `NNN` = `ModelId1` (`+13` in `armor.am_dat`), `MMMM` = `ModelId2` (`+15` in `armor.am_dat`, e.g., `0000` Alpha, `0010` Beta, `0020` Gamma) `[measured]`.
- **Set ID != Folder ID:** Transmog / layered set IDs (`+7` in `armor.am_dat`) do **not** equal `plNNN_MMMM`. Always query `armor.am_dat` + `armor_eng.gmd` with [armor_id_lookup.py](../../../scripts/armor_id_lookup.py) rather than guessing folder numbers `[measured]`.
- **Fallback when `<UNPACKED_CHUNKS>` is unavailable (ID lookup only):** The community wiki [Ezekial711/MonsterHunterWorldModding](https://github.com/Ezekial711/MonsterHunterWorldModding) publishes **Armor IDs**, **Weapon IDs**, and **Monster IDs** tables that can be consulted to find a candidate `plNNN_MMMM` / weapon / monster folder number without unpacking the game `[untested]` (cross-check against `armor.am_dat` via [armor_id_lookup.py](../../../scripts/armor_id_lookup.py) once chunks are unpacked). **Warning — use for ID lookup tables only:** do **not** follow that wiki's legacy Blender 2.79 tooling, 4-weight-per-vertex limits, or pre-HelmFace / pre-PartPhysics workflow guides; the guides in this skill suite supersede them.
- **Shared armor folders:** Multiple sets often share one `plNNN_MMMM` folder (for example, Leather, Leather Alpha, Leather Beta, and Layered Leather all share `pl001_0000`; some collab sets like Ryu `pl069` lack female files). Modding a shared folder replaces every set pointing to it `[measured]`.

---

## 2. HelmFace vs. Legacy Full-Body Collab Bases

| Architecture | Layout | Pros / Constraints | Tag |
|---|---|---|---|
| **HelmFace** (recommended standard, e.g., Direwolf `pl105_0000` or any target `plNNN_MMMM`) | Custom head/face `.mod3`/`.mrl3` placed in `<slot>/helm/mod/f_helmNNN_MMMM.*` + neutralized `.evhl`; outfit pieces in `body`/`arm`/`wst`/`leg`. | Works on **any** armor slot, allowing multiple custom characters to be installed simultaneously on different armor slots without replacing `face003`. Requires `MHWI-HelmFace.dll`, `MHWI-PartPhysics.dll`, gameplay `pl_face.lmt`, Face Preset 7, and helm visible. | `[confirmed in game]` |
| **Legacy Full-Body Collab** (e.g., Ciri `pl119_0000`) | Body/arm/wst/leg in `pl119_0000` + head in global `pl/f_face/face003` + hair hider `pl/hair/hair404`. | Global `face003` override conflicts if installing multiple characters; port to HelmFace for multi-character packs. | `[confirmed in game]` |

---

## 3. Physics Bone ID Spaces & Cross-Piece Uniqueness

| Rule | Details | Tag |
|---|---|---|
| **Unique physics IDs across all 5 pieces** | Under `MHWI-PartPhysics`, every `.ctc` bone ID (`node +72`) must be unique across `helm`, `body`, `arm`, `wst`, and `leg`. Duplicate IDs across pieces cause cross-part attachment bugs (e.g., hair snapping to an arm or leg). | `[confirmed in game]` |
| **Valid ID range** | Custom physics bones typically use IDs `>= 300`, strictly **`<= 511`** (512-byte `.mod3` remap table cap). Each piece `.mod3` holds at most **`255` bones**. | `[confirmed in game]` |
| **Check face rig IDs first** | Custom facial rigs (e.g., collab/HelmFace head `.mod3`) can occupy bone IDs up to **`509`** — audit all pieces before picking "free" IDs for cloth/hair. | `[measured]` |
| **Per-piece auxiliary bone ID mismatch** | Vanilla skeletons reuse auxiliary IDs differently per piece (e.g., `MhBone_194..198` = wrist support in `arm` vs. chest in `body`/`wst`). Always check bone world positions and parent bones per piece (`cece8258/mhwi-modding (MIT)`). | `[confirmed in game]` |
| **PartPhysics bone behavior without `.ctc`** | Per PartPhysics documentation, auxiliary bones without a `.ctc` in a sub-piece may follow a matching bone ID on `body`; keep IDs disjoint unless intentional cross-piece sync is desired (see [mhw-physics](../../mhw-physics/SKILL.md)). | `[untested]` |

---

## 4. Mandatory Slot Relocation Rules (Zero Vanilla Bleed-Through)

When relocating any character or armor mod from `pl<SRC>` to `pl<DST>` (automated by [slot_relocate.py](../../../scripts/slot_relocate.py)):

1. **Byte-identical piece rename:** Rename `pl<SRC>` -> `pl<DST>` and `<SRC>.` -> `<DST>.` across `helm`, `body`, `arm`, `wst`, `leg`. Do not re-export `.mod3` unnecessarily.
2. **Neutralize the target slot's `.evhl`:** Drop the source slot's `.evhl`, pull `<UNPACKED_CHUNKS>/pl/f_equip/pl<DST>/helm/mod/f_helm<DST>.evhl`, and patch:
   - `0x0C` (`<3f`) -> `(1.0, 1.0, 1.0)` (prevents shrunken/crushed faces on closed-helm target slots)
   - `0x26` (`u8`) -> `1` (ensures HelmFace visibility) `[confirmed in game]`
   (Standalone tool: [evhl_neutralize.py](../../../scripts/evhl_neutralize.py).)
3. **Mandatory `.ctc` and `.ccl` coverage on ALL 5 pieces:** Every piece (`helm`, `body`, `arm`, `wst`, `leg`) **MUST** ship a `.ctc` and `.ccl` file inside the zip. If a piece has no custom physics or collision, inject a **blank 80-byte `.ctc`** (`0` chains / `0` nodes) and **blank 16-byte `.ccl`** (`0` records) `[confirmed in game]`. Omitting `.ctc`/`.ccl` on any piece allows the target vanilla armor's physics/collision to bleed through and deform or jitter the custom mesh!
4. **Ship `.evbd` and `.evam`:** Ensure `body/mod/f_body<DST>.evbd` and `arm/mod/f_arm<DST>.evam` are present (keep from source or copy vanilla defaults).
5. **Isolated texture directories (`nativePC/pl/<mod_id>/`):** Store all custom `.tex` files under a unique per-mod folder (never inside `pl<SRC>` or a shared generic directory) and verify `.mrl3` texture paths point there with zero `pl<SRC>` leftovers `[confirmed in game]`. This enables zero-collision multi-mod packs where many relocated characters stay enabled simultaneously on distinct slots.
6. **Verify before packing/installing:** Run [mod_verify.py](../../../scripts/mod_verify.py) to confirm zero old-slot filename/MRL3 leaks, zero missing `.tex` references, valid CTC/CCL lengths on all 5 pieces, zero cross-piece CTC bone ID collisions, and neutralized `.evhl` `[measured]`.

---

## 5. Invisible Armor & Weapon/Palico Paths

- **Invisible armor piece:** Use either a tiny 3-vertex internal chest placeholder (`.mod3` buried inside the chest weighted to `MhBone_002`) or degenerate/empty meshes paired with **blank 80 B `.ctc`** + **blank 16 B `.ccl`** so vanilla armor physics never run `[confirmed in game]`.
- **Weapons:** `nativePC/wp/<class>/<weapon_id>/mod/` (e.g., `wp/one/one031/mod/`, `wp/two/two010/mod/`).
- **Palico armor:** `nativePC/otomo/equip/otNNN/` (same `<= 255` bones per `.mod3` limit) `[measured]`.
- **Conflict rule:** Only one mod per `plNNN_MMMM` armor folder may be active at a time. When switching between two archives sharing any path, disable the old archive first, enable the new one, clean any leftovers in `<MHW_DIR>/nativePC/`, and restart the game `[confirmed in game]`.
