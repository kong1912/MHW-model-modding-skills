# Helper Scripts

Zero-dependency Python 3 (stdlib-only) CLI utilities (sections 1 to 4) for Monster Hunter: World / Iceborne character and armor modding.

These four work on Windows, Linux, and macOS with any standard Python 3.10+ interpreter (no third-party packages required).

## Environment Variable

`armor_id_lookup.py` and `slot_relocate.py` can read your unpacked game chunks directory from `--chunks <UNPACKED_CHUNKS>` or the `MHW_UNPACKED_CHUNKS` environment variable:

```bash
# Bash / zsh
export MHW_UNPACKED_CHUNKS="/path/to/unpacked_chunks"
```

```powershell
# PowerShell
$env:MHW_UNPACKED_CHUNKS = "D:\mhw_unpacked_chunks"
```

---

## 1. `armor_id_lookup.py` — Armor Name <-> `plNNN_NNNN` Lookup

Queries `<UNPACKED_CHUNKS>/common/equip/armor.am_dat` and `<UNPACKED_CHUNKS>/common/text/steam/armor_<lang>.gmd` directly to map in-game armor names (including Alpha/Beta/Gamma and Layered variants) to their exact `plNNN_NNNN` model folder IDs.

```bash
# Search by armor name (grouped by unique plNNN_NNNN folder + disk presence check)
python scripts/armor_id_lookup.py Nergigante --chunks <UNPACKED_CHUNKS> --group

# Search with individual piece records
python scripts/armor_id_lookup.py "Death Stench" --chunks <UNPACKED_CHUNKS>

# Reverse lookup: see every armor / layered piece sharing a model folder
python scripts/armor_id_lookup.py --id pl030_0000 --chunks <UNPACKED_CHUNKS>

# Filter by slot or export JSON
python scripts/armor_id_lookup.py Vespoid --slot helm --chunks <UNPACKED_CHUNKS> --json
```

---

## 2. `slot_relocate.py` — Clean Armor Slot Relocation

Relocates a full-set HelmFace character mod (`.zip` or unpacked `nativePC/` folder) from `pl<SRC>` to `pl<DST>` cleanly:

- Renames every `nativePC/pl/<f|m>_equip/pl<SRC>/` file byte-identically to `pl<DST>`.
- Installs the target slot's vanilla `.evhl` from `<UNPACKED_CHUNKS>` with neutralized face scale `(1.0, 1.0, 1.0)` at `0x0C` and visibility flag `1` at `0x26`.
- Injects verified blank 80-byte `.ctc` and 16-byte `.ccl` files on any of the 5 pieces (`helm`, `body`, `arm`, `wst`, `leg`) that lack them so zero vanilla target-slot physics or collision capsules bleed through in game.
- Runs full MOD3 / MRL3 / CTC / CCL binary, texture-path, and cross-piece PartPhysics bone-ID validation before writing and CRC-checking the output `.zip`.

```bash
# Auto-detect source slot from zip and relocate to pl030_0000 (Nergigante Alpha)
python scripts/slot_relocate.py CharacterMod.zip --dst pl030_0000 --chunks <UNPACKED_CHUNKS> -o CharacterMod_NergiganteAlpha.zip

# Relocate from an unpacked nativePC/ directory with explicit source slot
python scripts/slot_relocate.py ./build --src pl053_0000 --dst pl030_0010 --chunks <UNPACKED_CHUNKS> -o CharacterMod_NergiganteBeta.zip
```

> **Note:** Mods that store their textures in an isolated folder (e.g. `nativePC/pl/<mod_id>/`) relocate with zero `.mrl3` edits. If a mod's `.mrl3` references textures inside the old `pl<SRC>` folder, `slot_relocate.py` will catch and report the old-slot leak before writing.

---

## 3. `mod_verify.py` — Universal Mod Package Validator

Validates any MHW character or armor mod `.zip` archive or unpacked `nativePC/` directory:

- ZIP CRC integrity check (`testzip()`)
- MOD3 magic, hunter piece bone cap (`<= 255`), mesh vertex cap (`<= 65535`), and material-to-MRL3 JAMCRC hash matching
- MRL3 magic, table bounds, bundled `.tex` resolution, and old-slot texture leak detection
- CTC magic, exact byte length (`80 + chains * 80 + nodes * 112`), chain-node count sum, and cross-piece PartPhysics bone-ID collision detection (u16 at node `+72`)
- CCL magic, version (`0x00080618`), exact byte length (`16 + count * 64`), and sphere bone/position symmetry
- TEX magic, header bounds, dimensions, and mip table bounds
- EVHL face-scale `(1.0, 1.0, 1.0)` (`0x0C`) and flag `1` (`0x26`) check, plus EVBD/EVAM magic checks

```bash
# Validate a packaged .zip mod
python scripts/mod_verify.py MyCharacterMod.zip

# Validate an unpacked build directory containing nativePC/
python scripts/mod_verify.py ./build

# Fail if .evhl is non-neutral or if any warnings occur (useful in automated pipelines)
python scripts/mod_verify.py --strict-evhl --strict-warnings MyCharacterMod.zip
```

---

## 4. `evhl_neutralize.py` — `.evhl` Inspector & Neutralizer

Inspects or neutralizes one or more `.evhl` helmet visibility files (`0x0C` face scale -> `(1.0, 1.0, 1.0)`, `0x26` flag -> `1`).

```bash
# Inspect a single .evhl file (read-only)
python scripts/evhl_neutralize.py --check f_helm030_0000.evhl

# Scan an entire unpacked chunks folder for non-neutral vanilla helmets
python scripts/evhl_neutralize.py --check --only-non-neutral <UNPACKED_CHUNKS>/pl/f_equip

# Write a neutralized copy to a new file
python scripts/evhl_neutralize.py f_helm011_0001.evhl -o f_helm011_0001_neutral.evhl

# Neutralize in place
python scripts/evhl_neutralize.py --in-place nativePC/pl/f_equip/pl011_0001/helm/mod/f_helm011_0001.evhl
```

---

## 5. `weapon_effect_map/` — Vanilla Weapon Effect Facts

Writes one text file per weapon class: call table x animation calls x move names x shells x effect contents. It is the raw source of [weapon-maps](../skills/mhw-effects/reference/weapon-maps/README.md). Read-only on the game files. Unlike the scripts above it needs the [MHW EFX Editor](../skills/mhw-toolchain/reference/addons/mhw-efx-editor.md) add-on folder (its pure-Python part, no Blender) and the published `.shlp` key.

```bash
export MHW_SHLP_KEY="..."        # ".shlp" key from Synthlight/MHW-Editor, MHW-Template/EncryptionKeys.cs
python scripts/weapon_effect_map/build.py ./raw <UNPACKED_CHUNKS> <EFX_EDITOR_FOLDER> Player-Weapon-Action-IDs.md

# Single files (set MHW_EFX_EDITOR to the add-on folder first)
python scripts/weapon_effect_map/efx_deep.py dump some.efx
python scripts/weapon_effect_map/efx_deep.py diff vanilla.efx edited.efx
python scripts/weapon_effect_map/epv_deep.py dump hm_wp03.epv3
python scripts/weapon_effect_map/vp_calls.py w03_00.lmt
python scripts/weapon_effect_map/xfs_read.py wp03_action.fsm
python scripts/weapon_effect_map/shlp_read.py bow_01_normal_1.shlp
```

---

## 6. `hjt_port_kit/` — Game Model to Finished Zip, and the Final Check

One shared script set with one settings file per character, plus `final_check.sh`, which checks any finished HelmFace zip and makes a picture sheet from that zip only. Unlike the scripts above it needs Linux or WSL, Python with `bpy`, and your own unpacked game files. See [hjt_port_kit/README.md](hjt_port_kit/README.md).

```bash
bash scripts/hjt_port_kit/setup.sh ~/hjt_tools <UNPACKED_CHUNKS>
bash scripts/hjt_port_kit/final_check.sh "MyMod.zip" ./check_out
```
