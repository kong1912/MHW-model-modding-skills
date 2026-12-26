---
name: mhw-mod-workflow
description: End-to-end engineering workflow for Monster Hunter World Iceborne character, armor, and VFX modding — intake, evidence-based diagnosis, isolated single-change builds, visual and physics review, safe backup and installation, and structured reporting. Use at the start of every build, fix, slot port, or packaging task.
---

# MHW Mod Workflow

Universal six-stage pipeline for MHW: Iceborne model and effect mods:

`Intake -> Diagnose -> Build -> Visual/Physics Review -> Backup & Install -> Report`

## Evidence Tags

Every technical claim in this skill suite carries an evidence tag so hypotheses never get confused with proven behavior:

- `[confirmed in game]` — verified live inside Monster Hunter World: Iceborne.
- `[measured]` — verified by binary inspection, byte-level diff, mesh guard, or offline render/simulation.
- `[untested]` — derived from theory, community documentation, or external mod observations without direct in-game verification here.

Where upstream observations originate from `cece8258/mhwi-modding (MIT)`, they are credited explicitly.

## Standard Placeholders & Workspace Layout

| Placeholder | Meaning |
|---|---|
| `<MHW_DIR>` | Monster Hunter World installation directory (contains `nativePC/` and `MonsterHunterWorld.exe`). |
| `<MODS_CACHE>` | Mod manager archive cache (e.g., `<MHW_DIR>/ModManagerData/ModsCache` or Fluffy Mod Manager's `Mods/`). |
| `<UNPACKED_CHUNKS>` | Unpacked vanilla game chunks extracted via WorldChunkTool. |
| `<WORKSPACE>` | Isolated working directory outside `<MHW_DIR>` for builds, renders, and diffs. |
| `<BLENDER_EXE>` | Path to the Blender executable used for headless (`blender -b`) operations. |

Related skills:
- Tool setup & headless Blender: [mhw-toolchain](../mhw-toolchain/SKILL.md)
- Binary layouts & armor slots: [mhw-file-formats](../mhw-file-formats/SKILL.md)
- Cloth, hair & chest physics: [mhw-physics](../mhw-physics/SKILL.md)
- Face rigs & expressions: [mhw-faces](../mhw-faces/SKILL.md)
- Textures, materials & cel-shaded outlines: [mhw-textures-paint](../mhw-textures-paint/SKILL.md)
- Multi-piece removable outfits: [mhw-removable-outfits](../mhw-removable-outfits/SKILL.md)
- VFX (`.efx` / `.epv3`): [mhw-effects](../mhw-effects/SKILL.md)
- Symptom lookup: [mhw-troubleshooting](../mhw-troubleshooting/SKILL.md)

---

## 1. Intake (Scope Before Building)

1. **Clarify intent before touching files.** Distinguish a question ("is this expected?"), an audit/list request, a design option comparison, and an actual build/fix request. Do not build when only an answer or option list was requested.
2. **Inventory source presets first.** For any outfit variant (coat off, hat off, alternate palette), inspect the source asset's built-in morphs, material/UV toggles, alternate textures, and mesh groups before hand-editing geometry `[confirmed in game]`. Rebuilding a variant manually often re-solves problems the source author already handled.
3. **Identify target slot and dependencies.** Confirm the target armor folder (`plNNN_MMMM`, looked up via [armor_id_lookup.py](../../scripts/armor_id_lookup.py)), required runtime plugins (Stracker's Loader, HelmFace, PartPhysics), and any installed mods sharing the same armor slot or texture paths.
4. **Game rips from HJT Studio** (`.fbx` / `.uemodel` packs): follow [reference/hjtstudio-sources.md](reference/hjtstudio-sources.md) for import, the hidden stencil/outline meshes that must be deleted, and which textures never go into MHW slots. New ports use the [port kit](../../scripts/hjt_port_kit/README.md); a port clicked in Blender with add-on buttons follows [reference/button-route.md](reference/button-route.md).
5. **Preserve author proportions.** Do not alter a model's original sculpted shapes as a workaround for a rigging, weight, or physics fault; restoring the original shape is a valid diagnostic test `[confirmed in game]` (also documented in `cece8258/mhwi-modding (MIT)`).

---

## 2. Diagnose Before Fixing (Evidence Over Guessing)

1. **Check the active mod environment first.** Confirm which plugins and companion packs are enabled (HelmFace, PartPhysics, gameplay `pl_face.lmt`, overlapping armor mods, or older test zips). Many "broken blink" or "missing physics" reports trace to a disabled dependency or conflicting archive `[confirmed in game]`.
2. **Compare against a known-good reference.** Diff the failing build field-by-field against vanilla files in `<UNPACKED_CHUNKS>`, a working mod, or the last known-good build. If the user provides gameplay footage, inspect it frame by frame before theorizing.
3. **Calibrate every measurement before trusting it.** A metric must distinguish the competing hypotheses on a known-good vs. known-bad control first `[measured]` (also emphasized in `cece8258/mhwi-modding (MIT)`). For example, signed-volume winding checks fail on open shells far from the origin, and channel statistics alone cannot prove whether a normal map's green channel is inverted.
4. **Stop after two failed fixes of the same kind.** If two consecutive tuning passes on the same parameter (e.g., two angle-limit or radius tweaks) produce no in-game change, stop tuning that knob. Run a decisive extreme-value test or revert earlier pipeline steps to confirm whether the underlying mechanism is active at all `[confirmed in game]` (also in `cece8258/mhwi-modding (MIT)`).
5. **Reverse-engineering from a packaged zip only.** When no `.blend` workspace exists, parse the binary assets (`.mod3`, `.mrl3`, `.ctc`, `.ccl`) directly, compare weight/parameter distributions against working reference mods, test deformation offline with a lightweight Linear Blend Skinning (LBS) check, and apply minimal in-place patches rather than guessing (workflow documented in `cece8258/mhwi-modding (MIT)` `[measured]`).
6. **Never claim "fixed" before in-game confirmation.** Report what changed and what offline checks showed; reserve `[confirmed in game]` for live game verification.

---

## 3. Build in Isolation (One Change Per Test)

1. **Never build directly inside `<MHW_DIR>` or `<MODS_CACHE>`.** Work in a dedicated `<WORKSPACE>/<project>/` directory, keeping original donor/source assets read-only.
2. **Use the standard Blender add-ons for rig setup and I/O.**
   - **Modding Toolkit** ([addon guide](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)): run `bpy.ops.mhwi.preprocess_model(male=False)` on MMD/VRChat sources to convert A-pose -> T-pose, import the bundled 86-bone `f_mesh.mod3` (preserving `MhBone_247..254` IK bones), scale/snap, and ground to MHW pelvis origin (`SOLE_OFFSET_Z = 1.0468 m`); use `mhwi.batch_import` / `mhwi.batch_export` and `modder.pre_export_check` for multi-piece armor sets `[confirmed in game]`.
   - **MHW Model Editor** ([addon guide](../mhw-toolchain/reference/addons/mhw-model-editor.md)): import/export `.mod3`, `.mrl3`, `.ctc`, and `.ccl` (`mhw_mod3.import_mhw_mod3` / `export_mhw_mod3`, `mhw_mrl3.*`, `mhw_ctc.*`, `mhw_ccl.*`), and run `mhw_mod3.delete_loose_geometry`, `mhw_mod3.remove_empty_vertex_groups`, and `mhw_mod3.limit_total_normalize` before exporting `[confirmed in game]`.
3. **One logical change per test build.** Keep variables isolated so any improvement or regression in-game maps unambiguously to one change.
4. **Byte-diff and validation guards.** After every rebuild:
   - Diff every file inside the output zip against the previous working build and verify only intended files changed.
   - Run [mod_verify.py](../../scripts/mod_verify.py) to validate MOD3/MRL3/CTC/CCL/TEX/EVHL headers, length self-checks, cross-piece PartPhysics bone ID uniqueness, MRL3 texture path resolution, and `.evhl` neutralization `[measured]`.
   - Re-read the written zip and compare per-entry MD5/CRC32 hashes against the build outputs `[measured]`.
5. **Mandatory four-point mesh safety guard for any `.mod3` edit** `[confirmed in game]`:
   1. Compare vertex counts, byte sizes, and modified byte ranges across every piece against the prior build.
   2. Verify only planned files and vertices changed (e.g., weight edits touch only weight/bone-index bytes on allowed vertices; never match bones by numeric ID across different pieces because bone IDs repeat per piece).
   3. Run a same-skeleton pose sanity check confirming `0.0 cm` unintended drift outside the edited region.
   4. Render whole-body idle + posed views (front/side/back) plus close-ups of every modified area with nothing hidden.
6. **Export with a straight skeleton.** The exporter bakes the current pose into the mesh but not into the bones, and no file check sees it. Clear the pose of every armature first ([button route](reference/button-route.md) §4) `[confirmed in game]`.
7. **Keep `.mod3` physics bones and `.ctc` rest frames synchronized.** Moving chained physics bone positions in a `.mod3` without recomputing the matching `.ctc` node rest-frame matrices causes the in-game solver to snap joints back and tear cloth `[confirmed in game]`. Either edit vertices only, or update bone positions and `.ctc` node matrices together.
8. **Make patch pipelines idempotent.** Always recompute in-place binary patches from immutable `.bak` originals (and exclude `.bak*` files during zip packaging) so repeated runs never double-apply offsets or overwrite prior fixes (also in `cece8258/mhwi-modding (MIT)` `[measured]`).
9. **Weapon ports: align to the vanilla weapon, never by eye.** Import the slot's vanilla weapon `.mod3` beside the custom mesh and match the handle centre line, the guard, both hand-contact zones and the tip bone (`200`). Grip shifts guessed by eye pull the second hand off the handle `[confirmed in game]` (Long Sword, Sword and Shield).
10. **Rigid (non-folding) Heavy Bowgun.** Weighting the whole Heavy Bowgun mesh 100% to the weapon root bone removes the bent, folded look when sheathed. Tell the owner the trade-off first: the gun still follows the vanilla back-sheathe bone angle, so it may sit at a slightly odd angle on the back `[confirmed in game]`.

---

## 4. Visual & Physics Review

Full checklist and report template: [reference/review-and-report.md](reference/review-and-report.md).

1. **Render before packaging.** Produce full-body renders (`>= 1600 px` tall, front/side/back, bright neutral lighting) and close-ups of every edited area alongside untouched neighboring surfaces.
2. **Enforce game-faithful render rules** `[measured]`:
   - **Enable backface culling** for single-sided materials — two-sided rendering hides inverted windings and lets inner linings bleed over exterior colors.
   - **Preserve custom split normals** — stripping normals during preview hides shading seam faults; check `corner_normals` vs. `vertex_normals` angles (`> 90°` indicates inverted imported normals, `cece8258/mhwi-modding (MIT)`).
   - **Render alpha-cut / transparent materials with alpha enabled** — alpha-blind previews turn lace/eyelashes into solid black blocks.
   - **Check faces across all expression categories** — rest, full blink, half-blink, sleep, smile, angry, and Guild Card poses (see [mhw-faces](../mhw-faces/SKILL.md)).
   - **Judge cloth and skirts on settled poses**, not initial drop frames.
3. **Run offline physics & orphan checks (respecting simulator limits).** For cloth/hair/chest mods, run [mhw-physics-preview](https://github.com/kong1912/mhw-physics-preview) (`pp_orphans.py` to catch unchained weighted physics bones, and `pp_sim.py` or the Blender add-on for relative A/B motion previews). Offline simulators are relative A/B checks, not Capcom's exact solver — never promise an in-game physics fix from simulation alone; verify limits in [mhw-toolchain/reference/preview-limits.md](../mhw-toolchain/reference/preview-limits.md).
4. **Independent second pass.** Before delivering, re-open the actual rendered images and inspect the final zip contents (not intermediate working directory files) to confirm the exact packaged build is what was reviewed `[measured]`. For HelmFace characters run [`final_check.sh`](../../scripts/hjt_port_kit/README.md) on the zip and show only its pictures: they carry the zip's md5.

---

## 5. Backup & Install

Full installation, leftover-cleanup, and promotion procedures: [reference/delivery-and-packages.md](reference/delivery-and-packages.md).

1. **Always back up before overwriting.** Copy the existing archive in `<MODS_CACHE>` to `<WORKSPACE>/backups/<mod>_pre_<change>_<YYYYMMDD_HHMMSS>.zip` and verify MD5 before replacing it.
2. **Verify source MD5 before in-place overwrite.** Confirm the installed archive's current MD5 still matches the base build you patched; if it differs, stop so you do not clobber someone else's changes.
3. **Never bypass OS or permission blocks.** If a copy or delete into `<MHW_DIR>` is denied by permissions or security controls, stop and report the exact blocked path for manual user action.
4. **Clean mod-manager leftovers.** Mod managers overwrite existing paths but **do not delete files removed in a newer zip** `[confirmed in game]`. Diff the old zip's file list against the new zip's file list; if dropped paths still exist under `<MHW_DIR>/nativePC/`, back them up and remove them.
5. **Reload procedure for testing.** Toggle the mod off and back on in the mod manager, ensure conflicting mods on the same armor slot are disabled, and **fully restart the game** (MHW caches loaded models, textures, and VFX in memory) `[confirmed in game]`.

---

## 6. Report

Deliver one concise, actionable report per completed task (template in [reference/review-and-report.md](reference/review-and-report.md)):

- **Outcome summary** — plain-language result and current verification status (`[measured]` vs. awaiting in-game check).
- **What changed** — exact archive name, modified files, MD5 before -> after, and backup path.
- **How to test** — toggle/restart instructions, required plugins/presets (e.g., HelmFace + PartPhysics + Face Preset 7), target armor piece/slot, and any conflicting mods to disable.
- **Known uncertainties / remaining items** — anything imperfect or unverified in game.
- **Review visuals** — paths or links to before/after comparison sheets.

For a video of the work (practice, recording, voice, subtitles, handover to another helper): [reference/tutorial-recording.md](reference/tutorial-recording.md).
