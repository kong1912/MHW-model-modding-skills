# `.lmt`, `.efx`, `.epv3`, `.evwp`, Visibility Files & `armor.am_dat`

All layouts are `[measured]` unless tagged otherwise. Use [armor_id_lookup.py](../../../scripts/armor_id_lookup.py), [evhl_neutralize.py](../../../scripts/evhl_neutralize.py), and [mod_verify.py](../../../scripts/mod_verify.py) rather than patching these formats manually where possible.

---

## 1. `.lmt` (Animation Container)

| Section | Layout |
|---|---|
| Header | Magic `LMT\0` at `0x00`, version `95` at `0x04`, `entryCount` (`u16`) at `0x06`, `entryOffsets` (`u64[]`) from `0x10` (`0` = empty entry) |
| Entry | `trackListOffset` (`u64 @ +0x00`), `trackCount` (`u32 @ +0x08`), `frameCount` (`u32 @ +0x0C`), `timlOffset` (`u64 @ +0x58`) |
| Track (`0x30 B`) | `+0` buffer type, `+1` usage, `+4` bone ID (`s32`, `-1` = root), `+12` buffer size, `+16` buffer offset (`u64`), `+24` reference value (`3 x f32`), `+40` bounds offset (`u64`) |
| Buffer Type `3` | `3 x f32` + `u32` frame delta (`16 B` per key) |
| Buffer Type `4` / `5` | `3 x u16` + `u16` delta (`8 B`) / `3 x u8` + `u8` delta (`4 B`); decoded as `add + mult * q / max` (`mult` at `bounds`, `add` at `bounds + 16`) |

- Keyframes store **frame deltas** until the next key, not absolute frame indices `[measured]`.
- Common track usages: `0` = local rotation quaternion `xyzw`, `1` = translation, `3`/`4` with bone `-1` = root rotation/translation `[measured]`.
- Compressed tracks can be scaled cleanly by adjusting only their `bounds` vectors; constant tracks scale via their `+24` reference value `[measured]`.
- Clip numbers used by weapon moves: `hm/wp/wpNN/mot/wNN_00/wNN_00.lmt`. `.fsm` (below) names the moves, but only connector clips are linked by number `[measured]`.
- Weapon VFX call events live in `TIML` `nTimelineParam::EffectParameter1` (`KeyFrameNN` = frame, `WorkNoNN` = EPV call ID) `[measured]`.

### Recommended `.lmt` / `.timl` Blender Add-ons

Two distinct Blender add-ons handle `.lmt` / `.timl` editing depending on Blender version and workflow:
- **MHW Anim Tools** (`wowo-dot/mhw-anim-tools`, **Blender 4.5 LTS**, MIT — see [addon guide](../../mhw-toolchain/reference/addons/mhw-anim-tools.md)): clean-room `core/` + Blender UI (`mhw_anim_tools.inspect_lmt`, `import_selected_lmt_action`, `analyze_export_action`, `export_source_lmt`) with **source-backed full-LMT merge export** (SHA256 source-identity guard) and a Graph Editor `TIML Workspace` `[measured]`.
- **MHW-FreeKinetics** (`Dimcirui/MHW-FreeKinetics`, **Blender 4.3 LTS / 4.4** — not Blender 5.0+ — see [addon guide](../../mhw-toolchain/reference/addons/mhw-freekinetics.md)): `FreeHKNodeTree` workflow (`freehk.import_lmt`, `freehk.export_selected_to_file`), MMD-to-MHW retargeting (`freehk.redefine_rest_pose`, `freehk.apply_bmap`, `freehk.rig_transfer`), IK baking (`freehk.recalculate_ik_bones` for `247–254`), and zero-`bpy` `struct/`/`common/` parsers `[confirmed in game]`.

### Gameplay Face Animation (`nativePC/pl/common/face_mot/pl_face.lmt`)

| Item | Value | Tag |
|---|---|---|
| Key expression entry indices | Rest/open `0`; eyes closed `69`; sleep `50`, `52`; Guild Card `400`–`402` | `[measured]` |
| Eyelid & eyeball bone IDs | Upper lids `321`, `334`; lower lids `325`, `338`; eyeballs `315`, `328` | `[measured]` |
| Boosted eyelid pack | Required for anime-proportioned faces (without it, eyes close only ~15%); globally affects all hunter faces | `[confirmed in game]` |

Full facial rigging details: [mhw-faces](../../mhw-faces/SKILL.md).

---

## 2. `.efx` (Visual Effects)

**Rule:** Edit `.efx` files **only** through **MHW EFX Editor** (`Dimcirui/MHW-EFX-Editor` — see [addon guide](../../mhw-toolchain/reference/addons/mhw-efx-editor.md) and [mhw-effects](../../mhw-effects/SKILL.md)), via `bpy.ops.efx.import_efx` / `bpy.ops.efx.export_efx` (or its pure-Python `efx_format` / `efx_format.uvs` libraries), never by raw byte patching.

| Fact | Tag |
|---|---|
| Only entries listed in the Direct Trigger (EOF / play) list spawn in game; newly added entries must be toggled on (`bpy.ops.efx.eof_toggle_entry`). | `[confirmed in game]` |
| `EXTERN` color tables inside an `.efx` override `MESH` entry colors. | `[confirmed in game]` |
| `MESH` entries reference a `.mod3` (`mod3Path`); textures resolve via the `.uvs` (`UVSEQUENCE`) first string or `MATERIAL` slot. | `[measured]` |
| Always export with `recalc_timl_length=False` and `auto_sort_attributes=False` (defaults rewrite TIML lengths and reorder blocks). | `[measured]` |
| Some DLC weapons (e.g., Wyvern Ignition) use non-standard `.efx` layouts. | `[untested]` |

---

## 3. `.epv3` (Effect Call Tables)

Edit via **MHW EFX Editor** (`bpy.ops.epv.import_epv` / `bpy.ops.epv.export_epv`) or its zero-`bpy` `epv_format` library (`EPVFile.parse` / `.serialize` roundtrips `.epv3` byte-identically — see [addon guide](../../mhw-toolchain/reference/addons/mhw-efx-editor.md)) `[measured]`:
- Hierarchy: `groups -> records`. Each record holds record ID, attachment bone ID (`-1` = world/static), position, rotation, up to 4 `.efx` paths, and EPV color slots (`slot`, `color`, `saturation`).
- **EPV color slots `1`–`8`** (`0` = disabled) override `.efx` colors on blocks referencing that slot and require non-zero saturation — check these first when an `.efx` recolor fails to appear `[confirmed in game]`.
- **Armor continuous VFX:** `nativePC/pl/f_equip/plNNN_MMMM/body/epv/f_bodyNNN.epv3` loops while the body armor is worn `[confirmed in game]`.
- **Weapon VFX tables:** Class-wide table `wp/<class>/epv/hm_wpNN.epv3` affects most weapons in that class; local `wp/<class>/<id>/epv/` handles sheathe/unsheathe `[confirmed in game]`.

---

## 4. `.evwp` (Weapon Settings)

| Offset | Meaning | Tag |
|---|---|---|
| `0x6C` | Effect table suffix `N` -> loads weapon-specific `wp/<class>/epv/hm_wpNN_<N>.epv3` + `wp/<class>/sound/hm_wpNN_<N>.epvsp` (isolates custom VFX to one weapon). Kinsects use the same byte (`hm_wp10mus_<N>`), not `0x74` | `[confirmed in game]` |
| `0x64` | Kinsect motion set index (`wp/mus/mot/wg10mus_<N>`). Also non-zero on some weapons of most other classes; meaning there unknown | `[confirmed in game]` (kinsect) |
| `0x68` | Weapon hold type (`0` standard blades, `1` forearm gauntlet dual blades, `2`–`4` other) | `[measured]` |
| `0x5C` | Suspected sheath scale | `[untested]` |

---

### `.shlp` (Shell Parameters: projectiles and explosions) `[measured]`

`hm/wp/wpNN/shell/data/*.shlp`. Unlike the other weapon files they are **encrypted**: Blowfish ECB over little-endian 32-bit words; the key and the field list are published by [Synthlight/MHW-Editor](https://github.com/Synthlight/MHW-Editor) (`EncryptionKeys.cs`, wiki page `.shlp`). Decoding every player weapon shell and looking its slots up in the call tables resolved about 300 references; the few misses are placeholders (`999`) or a table our unpacked chunks lack.

1. 12-byte header, then the model path.
2. 12 effect slots, each an optional `.epv3` path: body, muzzle, ground hit, wall hit, object hit, delay set, life end, locus, monster reflect, custom 0-2; then 12 sound slots in the same order.
3. Integers give **group ID + record ID** (the record's own ID field, not its position) for body, muzzle, ground, wall, object and locus.
4. Child shells by path (for example arrow -> explosion).

An empty slot means the shell draws nothing itself; the blast then comes from the move's call table. `.shll` lists a weapon's shells in plain text.

### `.fsm` (Move Graph) `[measured]`

`hm/wp/wpNN/wpNN_action.fsm` is a plain `XFS` file: nodes with the developers' Japanese move names, the action number (`ActionNo.EnumValue`, named in the [community action list](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Player-Weapon-Action-IDs)), links to the next moves, and for **connector** nodes the clip number (`MotionNo`). The clip number of a full attack is not in the file.

---

## 5. Armor Visibility & Face-Scale Files (`.evhl`, `.evbd`, `.evam`)

| File | Verified Binary Details & Neutralization | Tag |
|---|---|---|
| **`.evhl`** (helm) | Header starts `01 10 09 18 'EVHL'`; total size varies by armor (e.g., ~49 KB–60 KB across armors; also confirmed variable in `cece8258/mhwi-modding (MIT)`). **Face scale:** `3 x f32` at **`0x0C`**. **Helm-face flag:** `u8` at **`0x26`**. Many vanilla closed helms shrink the head/face (e.g., `0.7 / 0.6 / 0.8`) or disable facial visibility. **Mandatory neutralization for HelmFace slots:** pull the target armor's vanilla `.evhl` from `<UNPACKED_CHUNKS>`, patch **`0x0C` = `(1.0, 1.0, 1.0)`** (`<3f`) and **`0x26` = `1`** (`u8`), or run [evhl_neutralize.py](../../../scripts/evhl_neutralize.py). | `[confirmed in game]` |
| **`.evbd`** (body) | `16 B` visibility file inside `<slot>/body/mod/`. Copy from source/vanilla armor if missing on slot ports. | `[measured]` |
| **`.evam`** (arm) | Starts `01 10 09 18 'EVAM'` (`26 B` on typical armors). Per-byte meanings vary across armors (`[untested]`); copy from a known-working armor when porting slots. | `[measured]` |

---

## 6. `armor.am_dat` & `armor_eng.gmd` (Armor Slot Lookup Database)

Located in `<UNPACKED_CHUNKS>`:
- `<UNPACKED_CHUNKS>/common/equip/armor.am_dat`
- `<UNPACKED_CHUNKS>/common/text/steam/armor_eng.gmd`

Use [armor_id_lookup.py](../../../scripts/armor_id_lookup.py) to query these files directly `[measured]`.

### `armor.am_dat` Structure (`10 B` Header + `N x 60 B` Records)

- **Header (`10 B`):** `u16` at `0x00`, `u32` at `0x02`, `recordCount` (`u32` = `3480` in Iceborne) at `0x06`. Length check: `10 + recordCount * 60 == len(file)` `[measured]`.
- **60-Byte Record** (at `offset = 10 + 60 * i`):

| Record Offset | Type | Field | Tag |
|---|---|---|---|
| `+0` | `u32` | Sequential record index | `[measured]` |
| `+4` | `u16` | Menu sort order | `[measured]` |
| `+7` | `u16` | Armor set ID (used by transmog/layered tools) | `[measured]` |
| `+9` | `u8` | Armor type / rank variant | `[measured]` |
| `+10` | `u8` | **Equip slot:** `0` = helm, `1` = body, `2` = arm, `3` = wst, `4` = leg | `[measured]` |
| `+13` | `u16` | **`ModelId1`** -> `NNN` in `plNNN_MMMM` | `[measured]` |
| `+15` | `u16` | **`ModelId2`** -> `MMMM` in `plNNN_MMMM` (e.g., `0000` Alpha, `0010` Beta, `0020` Gamma) | `[measured]` |
| `+53` | `u16` | HelmFace logged helm ID (matched `13/13` plugin log entries) | `[measured]` |
| `+55` | `u16` | **GMD string index** into `armor_eng.gmd` (even indices = armor piece name, odd = description) | `[measured]` |

### `armor_eng.gmd` String Block Extraction

- Magic `GMD\0` at `0x00`.
- `stringCount` (`u32`) at `0x18` (`24`).
- `str_sz` (`u32`, byte length of string block) at `0x20` (`32`).
- **String block start:** `len(gmd) - str_sz` `[measured]`.
- Split `gmd[len(gmd) - str_sz:]` on `b"\x00"` and decode UTF-8; `names[gmd_idx]` gives the exact localized English armor name for record offset `+55` `[measured]`.
