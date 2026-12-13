# Armor Slots, Re-Slotting, Invisible Armor, and Hard Limits

---

## 1. Armor Slot Selection and `armor.am_dat` Lookup

Use [`../../../scripts/armor_id_lookup.py`](../../../scripts/armor_id_lookup.py) to resolve armor display names to `plNNN_NNNN` folder IDs directly from `<UNPACKED_CHUNKS>/common/equip/armor.am_dat` + `common/text/steam/armor_eng.gmd` `[measured]`.

### `armor.am_dat` Record Layout (60 bytes/record) `[measured]`
- `+4`: in-game menu-order field (determines layered armor menu sorting; `0` appears last — note that menu order differs from set ID `[confirmed in game]`).
- `+7`: armor set ID.
- `+9`: armor type.
- `+10`: equipment slot (`0` helm, `1` body, `2` arm, `3` wst, `4` leg).
- `+13` / `+15`: `ModelId1` / `ModelId2` → forms `pl{ModelId1:03d}_{ModelId2:04d}`.
- `+53`: ID logged by the `HelmFace` plugin (matches logged helm IDs).
- `+55`: GMD text index into `armor_eng.gmd` (string block at `len(gmd) - str_sz`).

### Slot-Picking Rules
- Pick a layered (or standard) armor set that has its **own unique model folder** and all **5 female pieces** (`helm`, `body`, `arm`, `wst`, `leg`) `[measured]`.
- Skip **full-body** layered sets (Ciri/Ryu/Geralt-style single-piece sets) and male-only model folders (e.g., `pl069` has no female armor files) `[measured]`.
- Watch for **shared model folders**: multiple armor names can share one folder (e.g., Leather variants → `pl001_0000`; Butterfly & King Beetle → `pl019_0000`; duplicate Origin/Brigade entries). Claiming a folder overrides every armor pointing to it `[measured]`.
- Check installed mods in `<MODS_CACHE>` for collisions before assigning a slot. Reserve a dedicated slot (commonly Direwolf `pl105_0000`) for your **Invisible Armor** mod so it never collides with permanent character slots `[measured]`.
- Second outfit variants (e.g., No-Coat / No-Hood / No-Eyepatch) take the next free armor slot `[confirmed in game]`.

---

## 2. Re-Slotting Rules (Moving a Mod Between Armor Slots)

Automate with [`../../../scripts/slot_relocate.py`](../../../scripts/slot_relocate.py) (and inspect/fix `.evhl` with [`../../../scripts/evhl_neutralize.py`](../../../scripts/evhl_neutralize.py)) `[measured]`:

1. **Byte-identical file renames:** Rename folder `plNNN_NNNN` and every piece file (`f_body`, `f_arm`, `f_wst`, `f_leg`, `f_helm` `.mod3`/`.mrl3`/`.ctc`/`.ccl`/`.ev*`). Note: the chest effect file uses only the 3-digit model ID (`f_bodyNNN.epv3`) `[measured]`.
2. **Neutralized target `.evhl`:** Pull the target slot's vanilla `.evhl` from `<UNPACKED_CHUNKS>` and force:
   - `0x0C`: face scale `(1.0, 1.0, 1.0)` (trap: some vanilla helms store `0.5` face scale, which shrinks HelmFace heads! `[measured]`),
   - `0x26`: flag `= 1`.
3. **Blank `.ctc` and `.ccl` blockers:** Ship a blank **80-byte `.ctc`** and blank **16-byte `.ccl`** on every piece where the target vanilla armor has physics or collision that your mod does not use (many vanilla leg/waist sets carry hidden `.ccl` files; omitting a blocker lets vanilla physics deform your custom mesh) `[measured]`.
4. **Missing event files:** If the target armor lacks `.evbd`/`.evam`/`.evwt`/`.evlg`, supply clean vanilla event files (e.g., from Direwolf `pl105_0000`) `[measured]`.
5. **Preserve source dependencies:** When moving off an existing slot, confirm no `.mrl3` texture paths still point inside the old `pl<SRC>` directory — [`../../../scripts/mod_verify.py`](../../../scripts/mod_verify.py) checks for old-slot path leaks `[measured]`.
6. **Safe swap:** Close the game, disable affected mods, back up old archives, install the relocated zip, then verify in game `[confirmed in game]`.

---

## 3. Invisible Armor Design

An invisible layered armor lets the player toggle off any `arm`, `wst`, or `leg` group without disturbing `helm` (face) or `body` (base character):

| Component | Recommended Clean Build | Why |
|---|---|---|
| `arm` / `wst` / `leg` `.mod3` | Minimal hidden placeholder mesh (3-vertex ~2.4 cm triangle inside chest weighted to `MhBone_002`/`001`, or zero-area triangle) | Avoids 0-mesh export errors and prevents fallback to vanilla meshes (`cece8258/mhwi-modding (MIT)` Case 13/14) `[confirmed in game]` |
| `body` `.mod3` | Vanilla skeleton + minimal zero-area/hidden placeholder | Keeps slot valid if ever equipped in chest `[measured]` |
| `helm` `.mod3` | Empty HelmFace-compatible helm | Optional safety fallback `[measured]` |
| `.ctc` / `.ccl` / `.ev*` | Blank 80B `.ctc` and 16B `.ccl` wherever the slot has vanilla physics | Prevents vanilla physics chains from running on invisible pieces `[measured]` |

In gameplay, keep the character's `helm` and `body` equipped, and equip the Invisible Armor piece only in `arm`, `wst`, and/or `leg` to hide those removable groups `[confirmed in game]`.

---

## 4. Hard Engine Limits

| Limit | Value | Source / Tag |
|---|---|---|
| Bones per `.mod3` piece | **255** (1-byte bone slot; PartPhysics does not lift this) | `[measured]` |
| Vertices per piece (standard 16-bit index / binary cutter) | **65,535** | `[measured]` |
| Physics bone IDs (`BoneFunctionID`) | `<= 511`; unique inside each piece; disjoint per piece recommended (vanilla non-chest active physics `150–199`; PartPhysics `300–511` via `mhwi.split_physics_bones` — see [Modding Toolkit](../../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)) | `[confirmed in game]` |
| Cross-piece ID matching (chainless bone) | Part bone with NO `.ctc` follows `body` bone of the same ID via PartPhysics | `[confirmed in game]` |
| Removable groups per armor slot | **Max 3** (`arm`, `wst`, `leg`) | Design / slot limit |
| `.mod3` binary repack | Cannot mix vertex formats within one submesh; preserve format stride | `[measured]` |

---

## 5. CTC / CCL Mechanics Relevant to Splitting `[measured]`

- **Chain root flag:** CTC node byte `+66 = 1` marks the first (fixed) joint; chain byte `+0` stores node count. If trimming top joints off a chain, update both `+66` on the new root and the chain's node count.
- **Rest frame coupling:** CTC node 3×3 matrix row 0 stores the world rest direction `head[k+1] - head[k]` (in game coordinates); last node is identity. Never move chained bones without updating CTC rest frames `[confirmed in game]` (`cece8258/mhwi-modding (MIT)` Case 17).
- **CCL record offsets:** Byte `+8` is shape type (`0` = sphere, `1` = capsule); float `+44` is radius in cm.
- **Locking without orphans:** Never delete chains from `.ctc` to make a part rigid; re-weight vertices 100% to the rigid parent bone while keeping the chain bones in `.ctc` `[confirmed in game]`.
- **Zero-length joints:** Child placed at the exact same position as parent can destabilize chest-piece skirt solvers `[measured]`.

---

## 6. Multi-Variant Single-Project Pattern (`cece8258/mhwi-modding (MIT)` Case 09)

When shipping multiple pre-baked toggles (e.g., with/without underwear, stockings, outlines, or tail) from one Blender project:
- Drive every toggle via CLI feature flags rather than duplicating project folders `[measured]`.
- Name output zips explicitly by active feature dimensions rather than opaque version numbers `[measured]`.
- **Clean up dependent legacy objects:** When toggling a feature off (e.g., `nooutline`), explicitly remove any leftover dependent objects (like pre-existing outline shells referencing a skipped material) so you never export a mesh pointing to a missing material `[measured]`.
- **Use a fixed per-chain bone ID dictionary** (e.g., `CHAIN_FNS = {"Tail": [300..304], ...}`) instead of sequential auto-numbering so toggling one chain off never shifts the bone IDs of unrelated chains `[measured]`.
- **Blender add-on helpers:** Use [Modding Toolkit](../../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) (`mhwi.split_physics_bones`, `mhwi.set_mesh_display_condition`) and [MHW Model Editor](../../mhw-toolchain/reference/addons/mhw-model-editor.md) (`exportMod3Collection` / `exportCTCCollection`, sub-collection `visibleOnly=True` exports) when generating multi-piece or multi-variant builds directly in Blender.
