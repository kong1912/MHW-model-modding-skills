# Checks, Safe Installs, and Multi-Mod Packaging

---

## 1. Read-Only Pre-Install Checks

| Check | How / Tool | What It Catches |
|---|---|---|
| **Full archive & binary audit** | `python ../../../scripts/mod_verify.py <mod.zip \| nativePC_dir>` | Corrupt MOD3/MRL3/CTC/CCL/TEX/EVHL magics, CTC length mismatch (`80 + ch*80 + nd*112`), CCL length mismatch (`16 + cnt*64`), cross-piece PartPhysics bone ID collisions (`node +72`), missing `.tex` references or old-slot path leaks in `.mrl3`, non-neutral `.evhl` face scale (`0x0C != (1,1,1)` or `0x26 != 1`) `[measured]`. |
| **EVHL check / fix** | `python ../../../scripts/evhl_neutralize.py --check <file.evhl>` | Detects vanilla helm face-scale traps (e.g., `0.5` head shrink) before shipping `[measured]`. |
| **Weight-sum suspect scan** | Inspect `.mod3` vertices where stored weights sum `> 1.02` | Suspect list for unnormalized 8-weight exports (note: some vanilla and working mods also flag here — verify posed displacement before "fixing") `[measured]`. |
| **Toggle-state gallery** | Render `full`, `no_arm`, `no_wst`, `no_leg` + close-ups with backface culling | Floating accessories, missing under-body geometry, flipped linings, baked shadow seams `[measured]`. |
| **Motion parity check** | Compare idle → run → roll → idle against pre-split build (driving chainless pieces from `body` via PartPhysics follow) | Unintended physics shifts, detached 3D outline shells, cross-piece phase drift `[measured]`. |
| **Deployment hash check** | Compare SHA256/MD5 of files in `<MHW_DIR>/nativePC` against the built `.zip` | Stale mod-manager cache where a rebuilt zip was never re-deployed `[confirmed in game]`. |

---

## 2. Safe Install Workflow

1. **Close the game completely** before modifying `<MODS_CACHE>` or `<MHW_DIR>/nativePC` `[measured]`.
2. **Hash-verified backup:** Before overwriting an existing archive in `<MODS_CACHE>`, copy the current zip to a timestamped backup folder and verify hashes match. For brand-new armor-slot builds, write a new distinct filename and overwrite nothing `[measured]`.
3. **Disable conflicting mods first:** Any older build occupying the same armor slot OR sharing identical texture paths must be toggled **OFF** before enabling the new archive, then restart the game `[measured]`.
4. **Clean up stale `<MHW_DIR>/nativePC` leftovers:** Mod managers do not always remove files that a rebuilt zip deleted (e.g., a removed `.ccl` or obsolete `.epv3`). Diff `<MHW_DIR>/nativePC/pl/f_equip/<slot>/` against the zip manifest, back up any stale leftovers, and remove them `[confirmed in game]`.
5. **Never bypass permission refusals:** If an automated copy into `<MODS_CACHE>` or `<MHW_DIR>` is denied, stage the ready-to-install `.zip` in `<WORKSPACE>`, report the exact refused path, and let the user perform or authorize the copy `[confirmed in game]`.
6. **Provide a concise player test checklist:**
   - Which old mods to turn OFF first (shared slots/textures).
   - Enable the new mod + ensure `HelmFace`, `PartPhysics`, and `Invisible Armor` are enabled, then restart the game.
   - Equip the full layered set first (verify look & physics), then equip Invisible Armor in `arm` / `wst` / `leg` one by one and test idle, sprint, roll, and combat poses.

---

## 3. Clean Multi-Mod Bundling / Release Packaging

When combining multiple character mods into a single clean pack or merged `nativePC/` tree:

1. **Read `<MODS_CACHE>` strictly read-only** — never mutate or rename original source archives in place `[measured]`.
2. **Verify copy integrity:** Confirm the hash (MD5/SHA256) of every packaged zip matches its source archive `[measured]`.
3. **Zero-collision merge check:** When merging multiple mods into one `nativePC/` tree:
   - Identical file paths with **identical bytes** (e.g., shared common textures) are kept once.
   - Identical file paths with **different bytes** = **hard collision → abort build immediately** and resolve the slot or texture path conflict before shipping `[measured]`.
4. **Clean release names only on copies:** Strip internal dev suffixes (e.g., `_test`) only on packaged copies, keeping clean descriptive names `[measured]`.
5. **Bundle required dependencies cleanly:** Include or document required companion components (`MHWI-PartPhysics.dll`, `HelmFace`, expression packs, `Invisible Armor`), and exclude deprecated/conflicting archives (such as obsolete invisible armor on a slot now claimed by a character mod) `[measured]`.
