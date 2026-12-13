# Delivery, Backup, Installation & Packaging

Evidence tags follow [../SKILL.md](../SKILL.md) (`[confirmed in game]`, `[measured]`, `[untested]`).

## 1. Archive Layout & Naming

| Rule | Details | Tag |
|---|---|---|
| Internal root | Archives must start directly at `nativePC/...` (never nested as `<mod_folder>/nativePC/...`) so mod managers extract cleanly. | `[confirmed in game]` |
| Build with Python `zipfile` | Use fresh `ZipInfo` objects or plain string paths with `writestr()`; never pass a `ZipInfo` copied directly from a source `ZipFile` reader into a writer (causes CRC/overlap corruption). | `[measured]` |
| Exclude working backups | Never pack `.bak`, `.bak_*`, temporary `.dds`, or `.blend` files into the release archive (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| Isolated texture paths | Place custom textures under a unique per-mod folder (`nativePC/pl/<mod_id>/...`) rather than a shared generic folder so multi-mod packs never collide. | `[confirmed in game]` |
| Stable MD5 after review | Zip timestamps change the archive MD5; do not repack a reviewed zip without re-verifying hashes. | `[measured]` |
| Clear naming convention | Include the character/mod name, target armor slot, and test status (e.g., `<ModName> (<ArmorSlot>)_test.zip`, removing `_test` on promotion). | `[measured]` |

## 2. Safe In-Place Installation Procedure

1. **Verify current installed hash.** Compute the MD5 of the target zip in `<MODS_CACHE>` and confirm it matches the base build you started from. If it does not match, stop — the installed archive was modified externally.
2. **Require passed verification.** Confirm [mod_verify.py](../../../scripts/mod_verify.py) passed on the new zip (and the 4-point mesh guard passed if any `.mod3` changed).
3. **Back up the existing zip.** Copy the old archive to `<WORKSPACE>/backups/<name>_pre_<change>_<YYYYMMDD_HHMMSS>.zip` and verify the backup's MD5 matches the original.
4. **Install and verify.** Copy the new archive into `<MODS_CACHE>` over the target filename and verify the destination MD5 matches the built archive.
5. **Log hashes.** Record `old_md5 -> new_md5` and the backup filename in your report.
6. **Respect permission denials.** If the OS or a security boundary blocks writing to or deleting from `<MHW_DIR>` or `<MODS_CACHE>`, stop immediately and instruct the user to copy the verified zip manually.

## 3. Cleaning Mod-Manager Leftovers

Mod managers overwrite matching files when re-enabling a rebuilt zip, **but they do not delete files that were present in the old zip and dropped in the new zip** `[confirmed in game]` (for example, old VFX or alternate piece files lingering after a rebuild).

1. Compute `dropped = set(old_zip_entries) - set(new_zip_entries)`.
2. For every path in `dropped` that exists under `<MHW_DIR>/nativePC/`:
   - Copy it to `<WORKSPACE>/backups/nativePC_leftovers_<YYYYMMDD_HHMMSS>/`.
   - Remove the leftover file from `<MHW_DIR>/nativePC/`.
3. Instruct the user to toggle the mod off/on and restart the game.

## 4. Slot Relocation & Multi-Mod Compatibility

When moving a completed mod to a different armor slot (`pl<SRC>` -> `pl<DST>`):

1. Look up the exact `plNNN_MMMM` folder ID from `<UNPACKED_CHUNKS>/common/equip/armor.am_dat` + `armor_eng.gmd` using [armor_id_lookup.py](../../../scripts/armor_id_lookup.py) `[measured]`.
2. Relocate the archive using [slot_relocate.py](../../../scripts/slot_relocate.py) so that:
   - Piece files are renamed byte-identically (`pl<SRC>` -> `pl<DST>`).
   - Target `.evhl` is sourced from `<UNPACKED_CHUNKS>` and neutralized (`0x0C` scale `(1.0, 1.0, 1.0)`, `0x26` flag `1`).
   - All 5 armor pieces (`helm`, `body`, `arm`, `wst`, `leg`) ship either active or blank `.ctc` (80 B) and `.ccl` (16 B) files so vanilla armor physics/collision never bleed through `[confirmed in game]`.
   - Custom textures remain in an isolated `nativePC/pl/<mod_id>/` directory so multiple mods can coexist with zero file collisions `[confirmed in game]`.
3. Validate the relocated zip with [mod_verify.py](../../../scripts/mod_verify.py).
4. List any other installed archives targeting `pl<DST>` as mutually exclusive conflicts (only one mod per armor slot active at a time).

## 5. Promoting a Test Build to Official

1. Confirm the current official archive's MD5 matches its expected baseline.
2. Back up the current official archive (`<name>_pre_promote_<YYYYMMDD_HHMMSS>.zip`, MD5-verified).
3. Copy the approved `_test.zip` byte-for-byte over the official filename (do not rebuild; hash must match the tested build).
4. Archive the old `_test.zip` to `<WORKSPACE>/backups/<name>_moved_<YYYYMMDD_HHMMSS>.zip` (MD5-verified) before removing it from `<MODS_CACHE>`.
5. If distributing a multi-archive release pack, verify zero path collisions across included zips and confirm every archive passes [mod_verify.py](../../../scripts/mod_verify.py).

## 6. Runtime Requirements for HelmFace Character Mods

Include these user-facing checklist items whenever delivering a HelmFace-based character mod `[confirmed in game]`:
- **Stracker's Loader** installed in `<MHW_DIR>`.
- **MHWI-HelmFace.dll** and **MHWI-PartPhysics.dll** present in `<MHW_DIR>/nativePC/plugins/`.
- Gameplay **`pl_face.lmt`** expression boost pack enabled (without it, anime-proportioned eyelids close only ~15%; note that enabling it affects all hunter faces — see [mhw-faces](../../mhw-faces/SKILL.md)).
- Character appearance set to **Hunter Face Preset 7** (or the mod's specified base preset) with the target armor's **helm visible/equipped**.
- Only **one** mod active per `plNNN_MMMM` armor slot at a time.
