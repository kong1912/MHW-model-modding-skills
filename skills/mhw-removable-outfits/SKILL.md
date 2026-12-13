---
name: mhw-removable-outfits
description: "Split a Monster Hunter World: Iceborne character mod's outfit parts (coat, cape, overskirt, breastplate, hat, ribbons, tail) across arm/waist/leg armor pieces so the player can toggle them off with an invisible armor piece; covers armor slot lookup, re-slotting, cross-piece physics sync, empty-piece placeholders, invisible armor, verification, and multi-mod bundling. Use for any removable-part split, coat-off/armor-off variant, slot relocation, or invisible-armor task."
---

# Removable Outfits (Toggleable Parts Across Armor Pieces)

Evidence tags used throughout this skill:
- `[confirmed in game]` = verified visually in MHW: Iceborne gameplay.
- `[measured]` = verified in binary files, renders, or offline sims.
- `[untested]` = from wikis, community mods, or theory.

Reference files:
- [`reference/removable-coat.md`](reference/removable-coat.md) — step-by-step recipe for removable coats, capes, and armor overlays (proven patterns and failure modes).
- [`reference/slots-and-limits.md`](reference/slots-and-limits.md) — armor slot lookup (`armor.am_dat`), re-slotting rules, invisible armor design, hard engine limits, and variant switch matrices.
- [`reference/checks-and-packages.md`](reference/checks-and-packages.md) — pre-install verification ([`mod_verify.py`](../../scripts/mod_verify.py)), safe install workflow, and zero-collision release bundling.

Portable helper scripts:
- [`../../scripts/armor_id_lookup.py`](../../scripts/armor_id_lookup.py) — search MHW armor names → `plNNN_NNNN` model folder IDs from `<UNPACKED_CHUNKS>`.
- [`../../scripts/slot_relocate.py`](../../scripts/slot_relocate.py) — relocate any character mod `.zip` cleanly from `pl<SRC>` to `pl<DST>` with neutralized `.evhl` and blank `.ctc`/`.ccl`.
- [`../../scripts/evhl_neutralize.py`](../../scripts/evhl_neutralize.py) — inspect or neutralize `.evhl` face scale (`0x0C=(1,1,1)`) and flag (`0x26=1`).
- [`../../scripts/mod_verify.py`](../../scripts/mod_verify.py) — validate binary headers, CTC/CCL lengths, cross-piece bone IDs, MRL3 textures, and EVHL neutrality.

Related skills: `mhw-mod-workflow`, `mhw-physics`, `mhw-faces`, `mhw-file-formats`, `mhw-textures-paint`, `mhw-troubleshooting`.
Blender add-on guides: [Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) · [MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md).

---

## 1. Core Architecture

1. **One layered armor slot per character:**
   - `helm` = animated face (`HelmFace` — never put removable accessories in `helm`).
   - `body` = base body + head hair + everything that always stays visible.
   - `arm` / `wst` / `leg` = up to **3 independent removable groups** (e.g., coat, overskirt, breastplate, hat, ribbons, weapon-back ornaments) `[confirmed in game]`.
2. **How toggling works:** The player hides any removable group by equipping an **invisible layered armor** piece in that slot (`arm`, `wst`, or `leg`). A slot swap can only **HIDE** geometry — it cannot alter textures (such as painted shadows), morph shapes, or add replacement geometry `[measured]`.
3. **When to use a second armor slot instead:** If an alternate look requires adding new geometry that conflicts with the full look, changing textures/UVs, or hiding two pieces simultaneously for one look, build a **second version on another armor slot** (e.g., No-Coat or No-Hood variant) instead of forcing a broken hide `[confirmed in game]`.
4. **Split first, tune physics separately:** The initial piece split should produce **0 px rest difference** and **0.00 cm motion difference** vs the unsplit full-outfit build. Apply physics tuning (e.g., open-coat `TransForce` adjustments) as a separate, independently verified step `[measured]`.

---

## 2. Deciding What Can Be Removable (Audit Before Building)

1. **Inspect source presets and morphs first:** Check whether the source model's coat-off / armor-off toggle merely hides meshes, or whether it adds inner geometry, shifts vertices, or swaps textures `[measured]`.
2. **Verify underlying geometry exists:** A part can only be cleanly hidden if the body/clothing beneath it is fully modeled (no torso or bare arms underneath a hoodie = not removable via plain hide) `[measured]`.
3. **Handle added inner geometry cleanly:** If the source off-preset reveals an inner mesh (bare arms, inner shirt, waist lining), either place that inner mesh permanently inside `body` ("always-on inner" method, see [`reference/removable-coat.md`](reference/removable-coat.md)) or make a second armor-slot variant. Requiring two separate invisible swaps for a single look fails in game (e.g., showing duplicate sleeves when wearing the full set) `[confirmed in game]`.
4. **Check painted shadows:** Baked shadows under a coat or hat remain visible on the skin/hair after hiding the part. Only replace the base texture with a shadow-free version if the user approves the shadowless look with the garment on `[measured]`.
5. **Audit neighboring small parts:** Whenever hiding a part, inspect every adjacent mesh it covers or that sits on top of it — floating knots, straps, buttons, bandages, or brooches must move into the same removable piece (`cece8258/mhwi-modding (MIT)` Case 09) `[measured]`.

---

## 3. Build and Split Rules

1. **Two valid build paths:**
   - **Direct binary `.mod3` split** (from a proven full-outfit `.zip`): cut triangles directly without Blender re-export, preserving exact raw vertex/normal/tangent bytes and verifying every triangle and vertex lands in exactly one piece with identical weights `[measured]`.
   - **Clean per-piece Blender build** (from source `.fbx`/`.pmx`/`.blend`): classify faces into `body`/`arm`/`wst`/`leg`/`helm`, build each piece's MHW armature with disjoint physics bone IDs, and export each piece cleanly with its own `.ctc` and `.ccl` `[confirmed in game]`.
     - **[Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md):** use `bpy.ops.mhwi.split_physics_bones('EXEC_DEFAULT', target='BODY'|'PART')` to split weight-coupled physics subtrees across pieces with `core/mhwi_physics_budget.py` budgeting (`150–199` vanilla vs `300–511` PartPhysics `mhwi_physics_unlocked`), and `bpy.ops.mhwi.set_mesh_display_condition('EXEC_DEFAULT', ...)` to set `Group_<g>_Sub_<n>__<mat>` visibility conditions.
     - **[MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md):** set `scene.mhw_mod3_toolpanel.exportMod3Collection` and `scene.mhw_ctc_toolpanel.exportCTCCollection` per piece before calling `mhw_mod3.export_mhw_mod3` / `mhw_ctc.export_mhw_ctc` (with `preferences.showConsole = False` in headless runs).
2. **Physics chain ownership rules (three proven patterns):**
   - **Exclusive chain:** A chain used *only* by a removable part moves into that piece (`arm`/`wst`/`leg`) along with a copy of the `.ccl` collision shapes it needs `[confirmed in game]`.
   - **Shared chain (chainless follow):** A chain used by both `body` and a removable part stays in `body`. The removable piece keeps those bone IDs in its `.mod3` with **NO `.ctc`** for those bones — `PartPhysics` automatically drives them to follow the `body` bones of the same ID `[confirmed in game]`.
   - **100% phase-locked cross-piece sync (`[confirmed in game]`):** When a removable overlay (e.g., a removable left breastplate in `leg` or `arm`) must move in exact lockstep with an animated `body` physics chain (e.g., chest bounce) without risking PartPhysics cross-piece artifacts, mirror the **exact bone head/tail coordinates** and **identical `.ctc` chain parameters** (e.g., `g=0, damp=0.14, trans=0.0, spring=0.06, lim=17 deg`) onto the removable piece under its own unique piece physics ID range (`body: 300+`, `arm: 350+`, `wst: 380+`, `leg: 460+`). Both pieces receive identical hunter motion and solve in exact phase lockstep `[confirmed in game]`.
3. **Never let an unchained non-following bone collide with a `body` ID:** A piece bone without a `.ctc` chain that shares a physics ID with a `body` chain will follow that `body` chain `[confirmed in game]`. Allocate disjoint per-piece ID ranges whenever a bone is NOT intentionally following `body`.
4. **Piece bone-ID spaces differ on some base rigs (`cece8258/mhwi-modding (MIT)` Case 14):** Auxiliary IDs such as `194–199` can be chest/breast bones in `body`/`wst` but wrist support bones in `arm` `[confirmed in game]`. Always verify bone head coordinates and parent bone in the destination piece before moving a weighted mesh.
5. **Empty-piece placeholder rule (`cece8258/mhwi-modding (MIT)` Case 13/14):** Never export a 0-mesh `.mod3` (exporters fail and the game can fall back to vanilla geometry). If a piece has no visible geometry, insert a **3-vertex ~2.4 cm triangle** weighted to chest/spine (`MhBone_002`/`001`, common to all 4 pieces) placed **3 cm inside the torso** along the inward surface normal (or a zero-area triangle) `[confirmed in game]`.
6. **Per-piece `.ccl` isolation:** `.ccl` capsules only affect chains in the **same piece**. Give any moved skirt/coat piece its own `.ccl` in the original shape order, checked for `>= 0.5 cm` rest clearance including `node_colRadius` `[confirmed in game]`.
7. **4-to-8 weight format conversion:** When expanding a 4-weight vertex to an 8-weight `.mod3` format, place the 4th weight in vanilla's **byte slot 3**, NOT the implicit 8th slot, and normalize the 8-weight sum (wrong slot assignment makes bangs sink behind the face) `[confirmed in game]`.
8. **Re-slotting to target armor:** Run [`../../scripts/slot_relocate.py`](../../scripts/slot_relocate.py) to rename all files byte-identically, ship a neutralized target `.evhl` (`0x0C=(1,1,1)`, `0x26=1`), and emit blank 80B `.ctc` / 16B `.ccl` files wherever vanilla has physics so vanilla dynamics never bleed onto custom pieces `[measured]`.

---

## 4. Verification Before Install

1. **Automated binary validation:** Run `python ../../scripts/mod_verify.py <mod.zip>` to confirm valid MOD3/MRL3/CTC/CCL/TEX/EVHL headers, zero unintended cross-piece physics ID collisions, zero missing `.tex` files, and neutral `.evhl` face scale `[measured]`.
2. **Rest-pose toggle gallery:** Verify every piece-off combination (`full`, `no_arm`, `no_wst`, `no_leg`) equals the full outfit minus the hidden piece, with zero floating straps/buttons and zero broken under-body holes `[measured]`.
3. **Motion parity check:** Compare the split build vs the pre-split build across idle, run, roll, and arms-raised poses (expect `0.00 cm` deviation on unmodified chains).
4. **Backface-culled visual inspection:** Render with backface culling matching the game (two-sided viewport shading can hide flipped linings or inner-layer poke-through). Always inspect images visually — numeric scores alone miss lining crossovers `[measured]`.

---

## 5. Install and Deployment Safety

1. **Back up before overwriting:** Close the game, back up any existing archive with hash verification before installing a rebuild, and keep new armor-slot builds under distinct zip names `[measured]`.
2. **Disable shared-texture conflicts first:** If a newly relocated removable build shares texture paths with an older build on another slot (e.g., Direwolf), disable the old mod before enabling the new one, then restart the game `[measured]`.
3. **Check `<MHW_DIR>/nativePC` for stale leftovers:** Mod managers do not always remove files dropped in a rebuilt zip (such as a removed `.ccl` or old `.epv3`). Verify `<MHW_DIR>/nativePC` matches the zip contents and archive any stale leftovers `[confirmed in game]`.
4. **Respect permission checks:** If writing to `<MODS_CACHE>` or `<MHW_DIR>` is denied by a permission check, stage the archive in `<WORKSPACE>` and ask the user to confirm or copy it — never bypass access controls `[confirmed in game]`.

---

## 6. Known Gaps / Untested Items

- Mixing individual `arm`/`wst`/`leg` pieces from two *different* character mods: `[untested]` (skeleton proportions, physics IDs, and seam heights usually differ).
- Exact meaning of every non-default `.evam` field on custom arm event files: `[measured]` differences observed vs vanilla Leather, semantics `[untested]`.
- Exact `.mrl3` two-sided shader flag bit: `[untested]`.
