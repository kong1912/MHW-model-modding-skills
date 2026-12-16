---
name: mhw-physics
description: "Hair, bang, skirt, overskirt, coat, cape, chest, and strap physics for Monster Hunter World: Iceborne character mods (CTC chains, CCL collision, PartPhysics IDs, hybrid skirt skinning, cross-piece sync, and preview sims). Use before building, tuning, locking, or diagnosing anything that swings, sinks, pokes through, shakes, tears, or looks stiff."
---

# MHW Physics (CTC / CCL / PartPhysics)

Evidence tags used throughout this skill:
- `[confirmed in game]` = verified visually in MHW: Iceborne gameplay.
- `[measured]` = verified in binary files, renders, math probes, or offline physics sims.
- `[untested]` = from wikis, community mods, plugin READMEs, or theory.

Reference files:
- [`reference/values.md`](reference/values.md) — tested parameter tables by garment/hair archetype, CCL shapes, and vanilla/community baselines.
- [`reference/verdicts.md`](reference/verdicts.md) — generalized cookbook of in-game pass/reject verdicts across hair, chest, skirts, coats, and collision.
- [`reference/rejected.md`](reference/rejected.md) — failed recipes, structural bugs, and diagnosis traps (read before proposing changes).
- [`reference/tools.md`](reference/tools.md) — portable validators ([`mod_verify.py`](../../scripts/mod_verify.py)), algorithmic recipes, upstream `cece8258/mhwi-modding (MIT)` patterns, and preview sim caveats.

Related skills: `mhw-mod-workflow`, `mhw-file-formats`, `mhw-troubleshooting`, `mhw-removable-outfits`, `mhw-toolchain`.
Blender add-on guides: [MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md) · [Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md).

---

## 1. Terminology and CTC Binary Fields

| Term | Also called | Binary `.ctc` field | Effect / Notes |
|---|---|---|---|
| gravity | `g` | chain `+32..+40` (`vec3`, `y` used) | `-980` = full earth weight (cm/s²); `0` = holds rest shape (zero droop). **Warning:** [MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md) multiplies Blender `Gravity` and `LimitForce` by **100** on export (Blender `-3.0` → binary `-300.0`), whereas node `BoneColRadius` is already in **cm** (`×1`) `[measured]`. |
| damping | drag, `d` | chain `+48` (`f32`) | How quickly swing decays; vanilla `0.08–0.20`, anime mods `0.14–0.65`. |
| follow | `TransForce`, `f` | chain `+52` (`f32`) | Carry-along with parent motion; `0.0` = full inertia/bounce; negative lags/pushes opposite. |
| pull-back | spring, return, `p` | chain `+56` (`f32`) | Spring return toward rest pose; `>= 0.20` already feels stiff on long cloth/hair. |
| angle limit | bend, `lim` | node `+84` (`f32`, radians) | Max bend per joint (`0.26 rad ≈ 15 deg`). |
| angle mode | limit shape | node `+68` (`u32`) | `0` Free, `1` Cone, `2` Hinge (rotates around node Z), `3` Oval (`WidthRate` at node `+88`). |
| node radius | `colRadius` | node `+80` (`f32`, cm) | Collision sphere size of each joint (`1.2–2.5 cm` skirts, `1.5–2.0 cm` bangs, `2.5–3.0 cm` back hair). |
| collision flags | `colFlag` | chain `+4` (`u8`) | Bit 4 (`4`) = collide with `.ccl`; bit 2 (`2`) = chain-to-chain (game effect `[untested]`). Must pair with `colAttr=0xFFFFFFFF` (`+8`), `colGroup=1` (`+12`), `colType=1` (`+16`), and node `colShape=257` (`+70`) (`cece8258/mhwi-modding (MIT)`) `[measured]`. |
| bone ID | `BoneFunctionID` | node `+72` (`u16`) | The `MhBone_NNN` physics bone driven by this node. |

**Binary length self-check:** `80 + chainCount * 80 + nodeCount * 112 == file_length` `[measured]` (`cece8258/mhwi-modding (MIT)`). Run [`../../scripts/mod_verify.py`](../../scripts/mod_verify.py) to validate `.ctc` and `.ccl` headers automatically.

---

## 2. Hard Rules (Violations Break In-Game)

1. **PartPhysics ID ranges:** With `nativePC/plugins/MHWI-PartPhysics.dll` (enable `mhwi_physics_unlocked` in [Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)), non-chest pieces (`arm` / `wst` / `leg`) run their own `.ctc` on physics IDs **201–244** and **256–511** (typically allocated in `300–511`) `[confirmed in game]`. Without it, `arm`/`wst`/`leg` execute live physics **only on `150–199`** (`50` non-tail slots; `200` is non-physics — see `mhwi_physics_budget.py` in [Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)) `[measured]`. The `body` (chest) piece always uses the game's native solver.
2. **Hard limits:** Physics bone IDs `<= 511`; maximum **255 bones** per `.mod3` (1-byte bone slot; PartPhysics does not raise this) `[measured]`. IDs `0–149` and `245–255` belong to the standard hunter skeleton.
3. **Unique piece IDs & chainless-bone following:** A non-chest bone that is NOT in its piece's `.ctc` follows the `body` bone with the same ID `[confirmed in game]`. Never let a locked or orphaned non-chest bone share an ID with a `body` physics chain, or it will snap to that body chain (e.g., hair sticking to an arm) `[confirmed in game]`. Best practice: allocate disjoint physics ID ranges per piece (e.g., `body: 300+`, `arm: 350+`, `wst: 380+`, `leg: 460+`).
4. **Never delete a chain from `arm`/`leg`/`wst` `.ctc` to stiffen a part:** Its vertices keep weights to those bones without a driver, creating a flat stretched sheet beside the character `[confirmed in game]`. Instead, move the mesh weights to the rigid parent bone (e.g., `MhBone_004` head) while keeping the chain bones as unweighted CTC nodes, or lock via tiny angle limits.
5. **CTC node rest frames must match bone geometry:** Each CTC node stores a 3×3 rest orientation matrix (no translation; row 0 = unit rest vector `head[k+1] - head[k]` in game coordinates) `[measured]` (verified to `0.0000` error across 61 chains / 242 nodes in `cece8258/mhwi-modding (MIT)`). Moving physics bones without rotating their CTC rest frames tears skirts into strips or causes the solver to diverge and explode `[confirmed in game]`. Either move vertices only, or rebuild/rotate the CTC rest frames alongside the bones.
6. **Same-piece CCL scope:** `.ccl` capsules only collide with CTC chains belonging to the **same armor piece** (skirt capsules must live in the skirt's piece; hair capsules in the hair's piece) `[confirmed in game]`.
7. **Zero rest contact (including node radius!):** Never let any `.ccl` sphere/capsule intersect a movable chain joint at rest. Compute effective clearance as `center_dist - node_colRadius >= 0.5 cm` (`0.005 m`) and auto-clamp or skip any capsule that violates it `[confirmed in game]`. Any rest penetration flares skirt panels or pushes hair ~5 cm outward permanently `[confirmed in game]`.
8. **No zero-length chain joints:** Avoid placing a child physics bone directly on top of its parent (`head[k+1] == head[k]`); zero-length joints destabilize chest-piece skirt solvers `[measured]`.
9. **Verify piece bone-ID spaces before moving parts:** On some base rigs, auxiliary bone IDs (such as `194–199`) map to chest/breast bones in `body`/`wst` but wrist support bones in `arm` (`cece8258/mhwi-modding (MIT)` Case 14) `[confirmed in game]`. Always verify bone head coordinates and parent bone in the target piece's armature.
10. **Lock scope & user picks:** Apply weight locks strictly within the CTC's own piece (never match bone IDs across pieces) `[confirmed in game]`. Treat previously approved character physics settings as locked unless the user explicitly requests changes `[confirmed in game]`.

---

## 3. Workflow for a Physics Task

**Key Blender add-on operators (see [`reference/tools.md`](reference/tools.md) for full headless usage):**
- **[Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md):** `bpy.ops.mhwi.split_physics_bones('EXEC_DEFAULT', ...)` (enforces `core/mhwi_physics_budget.py` `150–199` vanilla vs `300–511` PartPhysics bone budgets and two-pass renumbering) and `bpy.ops.mhwi.auto_create_chains('EXEC_DEFAULT', ...)` (Pose Mode; uses `chain_role="head"` markers and `core/fork_resolver.py` to split branching trees into linear CTC chains).
- **[MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md):** `mhw_ctc.create_chain_from_bone`, `mhw_ctc.align_frames`, `mhw_ctc.apply_angle_limit_ramp`, single-property copy ops, chain presets, `mhw_ccl.create_collision_from_bone` (1 bone = sphere, 2 bones = capsule), and `mhw_ccl.create_full_body_collisions` (imports bundled `full_body.ccl`).

1. **Check active plugins & slot context:** Confirm whether `MHWI-PartPhysics.dll` and `HelmFace` are active and check for conflicting mods on the same slot.
2. **Identify the exact chain(s):** Highlight-render candidate vertex groups before editing — visual descriptions ("side hair", "front sash") frequently map to unexpected chains `[confirmed in game]`.
3. **Inspect current state:** Dump CTC chain parameters, node `AngleMode` / `AngleLimit` / `colShape` / `colRadius`, CCL shapes, and vertex weights. Check for dead chains (chains driving zero vertices -> looks stiff) and hidden accessories sharing hair chains.
4. **Compare against proven baselines:** Check [`reference/values.md`](reference/values.md), [`reference/verdicts.md`](reference/verdicts.md), and [`reference/rejected.md`](reference/rejected.md) before inventing numbers.
5. **Make one change at a time:** Do not mix geometry shifts, weight rewrites, and CTC retuning in a single unverified pass.
6. **Run pre-release guards (Section 6):** Verify binary integrity with [`../../scripts/mod_verify.py`](../../scripts/mod_verify.py), check rest clearance, and inspect multi-pose renders.
7. **Two-strikes rule:** If two consecutive fixes fail on the same symptom, stop tuning numbers — your root-cause hypothesis is wrong. Run a binary diagnostic (e.g., extreme `colRadius` test to check whether collision is alive, or field-by-field diff against a working build) `[confirmed in game]`.

---

## 4. Proven Recipes by Part

Exact numerical tables live in [`reference/values.md`](reference/values.md).

### A. Capcom-Style Hybrid Mini-Skirt Physics `[confirmed in game]`
Pure CTC mini-skirts let thighs poke through during high-knee runs/rolls, while heavy thigh skinning (`0.75` front / `0.50` back + `damp=0.30`) feels stiff and "pants-like" `[confirmed in game]`. The natural flowing sweet spot combines **four pieces together**:

1. **Light hybrid thigh-follow skinning:** Blend skirt vertices between pelvis/thigh follow (`MhBone_013` pelvis → `MhBone_014`/`018` L/R thighs with smooth `±6 cm` center crossfade) and live CTC skirt bones:
   - Smooth mask over skirt weight (`sw > 0.05` ramping across `0.35`) so waistbands/belts stay 100% untouched.
   - Upper-hip anti-poke guard **`0.48`** at waist (`top_z = hip_z + 0.045 m`), tapering down via **`t_hem ** 0.7`** to:
     - **`0.25` at front/side hem** (= **75% live CTC physics**),
     - **`0.05` at back hem** (= **95% live CTC physics**, smoothstep across `hip_y + 0.02..0.09 m`).
   - **Critical:** Apply the exact same hybrid blend to BOTH the cloth mesh AND any 3D inverted-hull outline mesh so dark-ink outlines never detach in motion `[confirmed in game]`.
   - **Continuous front apron / centre panel exception:** On a skirt whose front is one continuous panel across `x = 0`, the `±6 cm` left/right thigh crossfade tore the panel at the centre in the Blender preview. Sending the centre strip (`|x| < 6 cm`) to `MhBone_013` (pelvis) and letting only the sides follow the thighs kept it whole (it still crumples slightly at the hem on high knee lifts in the preview) `[measured]`. This version was then installed (old `.ctc` values kept, only `.mod3` weights changed) and tried in game once; the user moved on without reporting poking, but gave no explicit pass, so it is not yet `[confirmed in game]`. Same rule as Section 4B's continuous-panel note.
2. **Pendulum CTC tuning:** `g = -300` (`-3.0` in Blender), `damp = 0.22`, `spring = 0.03`, `lim = 80 deg`, `AngleMode = 1` (Cone), `trans = -0.10` (front) / `0.00` (side) / `+0.10` (back) `[confirmed in game]`.
3. **Backward-offset thigh CCL capsules:** Shift upper thigh capsules **`+2.5 cm` backward** (`+Y` Blender / `-Z` MHW) and main thigh capsules **`+1.5 cm` backward** (`+Y` Blender / `-Z` MHW). Because front skirt nodes hang closest to the anterior thigh, shifting the capsule axis slightly back lets rest-clearance auto-clamping (`eff_clear >= 0.5 cm`) preserve full-sized **`7.3–9.5 cm`** thigh capsules instead of clamping them down to thin, ineffective rods `[confirmed in game]`.
4. **Tapered hem node radius:** Keep upper/mid skirt nodes at **`1.2 cm`** (`0.012 m`) so they clear hips cleanly, and widen the hem tip node (`ni == cnt - 1`) to **`2.5 cm`** directly in the exported binary `.ctc`. This pushes the skirt hem cleanly outside moving thighs without flaring the upper skirt `[confirmed in game]`.

### B. Long 5-Node Floor-Length Overskirts & Front Aprons `[confirmed in game]`
Long 5-node coats/overskirts accumulate much more swing momentum than 3-node mini-skirts; using mini-skirt damping (`0.22`) or hair damping (`0.055`) causes endless post-roll swaying `[confirmed in game]`:
- **Floor-length 5-node overskirt:** `g = -200` (`-2.0`), `damp = 0.28`, `spring = 0.06`, `lim = 66 deg`, `trans = -0.10 / 0.00 / +0.10`, `rad = 2.0 cm` + full pelvis/dual-thigh/shin/boot CCL capsules in the skirt's piece `[confirmed in game]`.
- **Front apron / tabard:** `g = -180` (`-1.8`), `damp = 0.30`, `spring = 0.08`, `lim = 62 deg`, `trans = -0.12`, `rad = 1.8 cm` `[confirmed in game]`.
- **Continuous front/back panels spanning `x ≈ 0`** (e.g., cheongsam / slit dresses): Never split L/R thigh weights across a continuous center panel (running stretches left and right halves across each other), and never put multiple independent parallel chains on one panel (causes phase drift and crossing). Use **one multi-node chain per continuous panel** (`cece8258/mhwi-modding (MIT)` Case 16) `[confirmed in game]`.

### C. Zero-Droop Bouncy Chest Physics & Cross-Piece Sync `[confirmed in game]`
- **Natural bouncy chest recipe:** **`g = 0`, `damp = 0.14`, `trans = 0.0`, `spring = 0.06`, `lim = 17 deg`**, `rad = 1.5 cm`, forward `-Y` (Blender) tip `[confirmed in game]`.
  - **`g = 0`** prevents unnatural downward rest droop.
  - **`trans = 0.0` is essential:** any positive `TransForce` drags the breast bone along with torso translation and actively **cancels bounce inertia** `[confirmed in game]`.
  - If the entire breast is weighted 100% on the root joint, widen the angle limit (`0.26 → 0.45 rad` / `15 → 26 deg`) so motion waves smoothly instead of snapping at the limit `[confirmed in game]`.
- **100% phase-locked cross-piece removable armor sync:** When a removable piece (e.g., a left knight breastplate in `leg` or `arm`) sits over an animated `body` chest, mirror the **exact breast bone head/tail coordinates** and **identical CTC parameters** (`g=0, damp=0.14, trans=0.0, spring=0.06, lim=17 deg`) onto the removable piece (with its own piece physics ID). Both pieces receive identical hunter motion and solve in exact phase lockstep `[confirmed in game]`.

### D. Hair, Bangs, Open Coats, and Straps
- **Center front bangs:** Lock 100% to `MhBone_004` (head) while keeping chain bones in `.ctc`, or partial height-based head tie (70–75% rising to 100% at tip) `[confirmed in game]`.
- **Side bangs:** Root **Hinge 12–15 deg** + lower joints **Cone 5 deg**, `g = -120`, `damp = 0.40–0.55`, `trans = 0.20–0.30`, `spring = 0.10–0.28`, `rad = 1.2–2.0 cm` `[confirmed in game]`.
- **Bangs sinking into forehead during runs:** Add a forehead sphere on `MhBone_004` in the hair's piece (`9.5–12.5 cm` above head joint, `r ≈ 7.5–9.0 cm`, clear of all movable joints at rest) `[confirmed in game]`.
- **Side locks / face locks:** Oval `15 deg` side / `7.5 deg` fore-aft (`WidthRate = 0.5`). If long locks sink into the chest, lock top joints (`head → head+chest → chest`), let only lower joints sway, and add two chest spheres (`MhBone_002`) in the hair piece `[confirmed in game]`.
- **Back hair:** Heavier (`g = -980`, `damp = 0.60`, `spring = own*2 max 0.15`) or tuned bob/ponytail (`g = -250..-450`, `damp = 0.42–0.65`, `spring = 0.14–0.18`); first 4 joints **Oval `WidthRate = 0.5`** keep hair behind the shoulders `[confirmed in game]`. Straight hanging back hair tolerates wider limits (`45 deg`, `g = -600`), while layered/shoulder-draped hair fails with free-hang values `[confirmed in game]`.
- **Open coat panels:** Never use a skirt's negative front `TransForce` (`-0.10`) on open coats — use positive **`trans = +0.15` front / `+0.30` sides** `[confirmed in game]`.
- **Long coat tails with 20–25 cm segments flipping after rolls:** Set every node to `AngleMode = 0` (Free), `limit = 0`, collision enabled `[confirmed in game]`.
- **Belly straps / hood strings:** Use belly capsules on `MhBone_001` (spine) rather than chest-height capsules `[measured]`.

---

## 4b. Checklist: "Legs Poke Through the Skirt"

1. **Test on real stances, not frame 0:** Evaluate settled idle, wide-stance idle, walk, run, and roll-recovery frames — never judge a skirt by the first transient frames `[measured]`.
2. **Measure rest fit first:** Compare real thigh radius vs skirt radius at the same height, and verify CCL capsule radius vs real thigh radius (a `4.5 cm` capsule inside an `8.7 cm` thigh does nothing) `[measured]`.
3. **Check whether collision is alive:** Verify `colFlag=4`, `colAttr=0xFFFFFFFF`, `colGroup=1`, `colType=1`, and node `colShape=257` (`cece8258/mhwi-modding (MIT)` Case 04/10). If you suspect a base rig has dead skirt collision, run a decisive extreme test (`colRadius = 4.0 cm` — if collision is alive it visibly flares; zero change means collision is dead on that shell) (`cece8258/mhwi-modding (MIT)` Case 14) `[confirmed in game]`.
4. **Apply proven fixes (one per test):**
   - **Preferred (mini-skirts):** Capcom-style hybrid skirt weights (`0.48 → 0.25/0.05`) + backward-offset thigh CCL (`+2.5 / +1.5 cm` `+Y` Blender) + tapered hem tip radius (`1.2 → 2.5 cm`) `[confirmed in game]`.
   - **Long overskirts / aprons:** Full dual-stage thigh + shin + boot CCL capsules + higher damping/spring (`damp=0.28–0.30, spring=0.06–0.08`) `[confirmed in game]`.
   - **Mild geometric clearance:** Small A-line vertex widening (`0 cm` at waist up to `~3 cm` at hem, bones and CTC untouched) `[measured]`.
   - **Fallback when base-shell collision is dead:** Capped leg-follow (`0%` within `|x| < 2 cm` center seam, ramping linearly to `cap = 0.30` at `|x| >= 10 cm`, excess moved to `MhBone_013` pelvis, applied to both skirt and outline) (`cece8258/mhwi-modding (MIT)` Case 14 `Z35`) `[confirmed in game]`.
5. **Avoid known failures:** Looser limits alone make run pokes worse; full thigh-carry (`0.75+`) feels stiff or tears center seams; rotating skirt bones without rotating CTC rest frames tears strips `[confirmed in game]`. Stiffening the skirt instead (high pull-back `0.20`, tight `8 deg` waist limit, tuned to look tidy in the offline preview) made legs poke through **more** in game: stiff joints cannot swing out of the leg's way `[confirmed in game]`. See [`reference/rejected.md`](reference/rejected.md).
6. **Let the game decide:** No offline preview (CLI or Blender add-on) can prove whether legs poke through a skirt in motion. Use the preview to catch tears, rest contact and dead chains, then judge poking in game only `[confirmed in game]`.

---

## 5. Offline Diagnostics & Preview Sims

- **Chain weight gradient check (`Y8c` pattern, `cece8258/mhwi-modding (MIT)` Case 15/16):** Always compute arc-length parameter `u` along the actual **chain node polyline** (`head[0]..head[n-1]`), NEVER from `last_bone.tail - first_bone.head` (imported MHW chain bones often carry dummy `+Z, length=0.05` display tails). Verify both monotonic root-to-tip transition AND median chain weight sum (`≈ 1.000` for pure-CTC cloth; `0.3–0.6` reveals unexpected torso weight contamination) `[measured]`.
- **Chain ordering direction check (`cece8258/mhwi-modding (MIT)` Case 15):** Nearest-neighbor ordering from `Head` bone head (at skull base) can invert hanging hair chains so the root lands at the hair tip! Check a `z`-binned weight table to verify root = near skull and tip = lowest end `[measured]`.
- **Tight-garment skin alignment (`Z32`/`Z33` pattern, `cece8258/mhwi-modding (MIT)` Case 10):** For tight non-CTC clothing (bodysuits, thigh rings, socks, sleeves) that clip during standing hip-shift poses, transfer weights from `Body_base` via BVH nearest-face barycentric interpolation — **never** include physics-chained garments or hair (if `Body_base` omits the head). Always copy transferred weights to matching 3D outline shells `[confirmed in game]`.
- **Blender add-on ([`mhw-physics-preview/blender_addon`](https://github.com/kong1912/mhw-physics-preview/tree/main/blender_addon), v1.2+):** Bakes the same chain solver on the real imported mesh inside Blender (MHW Model Editor imports; N-panel **MHW Physics > Bake Preview**). Plays real hunter motions from your own `motions.json` (idle, run, running 180 deg turn, evade roll; 492 frames at 60 fps), has the **Follow fix** on by default (TransForce no longer adds forward run speed), and drives every piece from one shared hunter skeleton so the head, face and arms stay on the body in turns and rolls. `CCL_*` capsules can be moved or scaled in the viewport and re-baked. Same limits as the CLI below `[measured]`.
- **Offline physics previewer CLI ([`mhw-physics-preview`](https://github.com/kong1912/mhw-physics-preview)):** Run `pp_sim.py <mod.zip> <out_dir> <tag> --simple --fast` (auto-detects any `plNNN_NNNN` slot; supports built-in procedural motion or real hunter animations dumped from your own unpacked `.lmt` via `pp_lmt_dump.py` and passed with `--motions`) and `pp_orphans.py --strict <mod.zip>` to catch unweighted/orphaned physics bones before launching the game.
- **Preview sim limitations `[measured]`:** Offline sims are great for A/B relative comparisons, rest contact checks, and catching dead chains, **not** as final proof. Common sim bugs include follow-force turning into extra forward run velocity (fixed in the Blender add-on 1.2 via **Follow fix**; `pp_sim.py` still has it), ignoring CTC rest frames, dropping weights `< 1%` without renormalizing, treating Hinge as fore/aft only, and exaggerating light-skirt lift or tail sag. Several real in-game faults (idle skirt pop, middle-bang flip, fringe sink) never appeared in offline sims.

---

## 6. Required Pre-Release Physics Checks

1. **Binary & ID validator:** Run `python ../../scripts/mod_verify.py <mod.zip>` — verify CTC length (`80 + ch*80 + nd*112`), CCL length (`16 + cnt*64`), valid magics, and zero unintended cross-piece PartPhysics bone ID collisions `[measured]`.
2. **Orphan physics bone check:** Run `python pp_orphans.py --strict <mod.zip>` from [`mhw-physics-preview`](https://github.com/kong1912/mhw-physics-preview) (auto-detects any `plNNN_NNNN` slot; skips `helm` HelmFace bones by default) to confirm every vertex-weighted physics bone (`>= 150`) is driven by a `.ctc` chain in its piece (or intentionally follows a matching `body` chain via PartPhysics).
3. **Rest clearance check:** Every `.ccl` sphere/capsule must clear every movable (`idx >= 1`) chain joint in that piece by `center_dist - (capsule_r + node_colRadius) >= 0.5 cm` `[confirmed in game]`.
4. **Weight & outline parity:** If hybrid skirt weights or skin alignment were applied, verify the 3D outline mesh received identical vertex weights and top-4 normalization `[confirmed in game]`.
5. **Single-variable diff:** Confirm only intended files (`.ctc`, `.ccl`, modified `.mod3`) changed compared to the last working build.
6. **Multi-pose visual check:** Inspect idle, walk, run, and roll views (front/side/back + close-ups of changed parts) with backface culling enabled.

---

## 7. Open / Untested Items (Do Not Present as Proven Fact)

- Whether the game engine ignores a chain's root (first movable joint) angle limit on some fringe chains: two root-limit tightening passes on a sinking fringe had no effect `[confirmed in game]`, root cause unproven.
- Chain-to-chain collision (`colFlag` bit 2): in-game behavior `[untested]`.
- Undocumented CTC floats (`chain +72`, `node +92`, header float `#9`): `[untested]`.
- No-PartPhysics ID remapping (squeezing all pieces into `150–200`): `[untested]`.
- Kneeling knee float and slope knee fold are skeleton proportion issues, not physics — see `mhw-troubleshooting`.
