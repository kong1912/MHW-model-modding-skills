# Preview Tool Limits & Blind Spots

Offline previews catch gross defects before launching Monster Hunter World, **but they are never a substitute for in-game testing**. Never mark an issue `[confirmed in game]` from a render or offline simulation alone.

Evidence tags follow [../SKILL.md](../SKILL.md) (`[confirmed in game]`, `[measured]`, `[untested]`).

---

## 1. Offline Physics Previewers ([mhw-physics-preview](https://github.com/kong1912/mhw-physics-preview))

Companion repository **[mhw-physics-preview](https://github.com/kong1912/mhw-physics-preview)** provides a lightweight Python/NumPy + `ffmpeg` offline physics suite (`pp_sim.py`, `pp_orphans.py`, `pp_lmt_dump.py`):

- **`pp_sim.py`**: Auto-detects any `plNNN_NNNN` (`f_equip`/`m_equip`) armor slot inside a mod `.zip` (override with `--slot`) and renders front/side preview video + per-chain `_report.txt`. Supports `--simple` (built-in procedural idle/run/turn/roll motion with zero game motion files required), `--fast` (60 fps physics with 30 fps lightweight video), and `--motions <path>` (real hunter clips dumped from your own unpacked `<UNPACKED_CHUNKS>/hm/common/mot/co00_00/co00_00.lmt` via **`pp_lmt_dump.py`** in Blender + MHW-FreeKinetics) `[measured]`.
- **Blender add-on** ([`blender_addon/`](https://github.com/kong1912/mhw-physics-preview/tree/main/blender_addon), v1.2+): runs the same solver on the real imported mesh in the Blender viewport (MHW Model Editor imports, N-panel **MHW Physics > Bake Preview**), with real hunter motions from `motions.json`, the **Follow fix** on by default, and one shared hunter skeleton so heads, faces and arms stay on the body in turns and rolls `[measured]`.
- **`pp_orphans.py`**: Scans any armor slot zip to catch weighted physics bones (`id >= 300`) missing from their piece's `.ctc` (skips `helm` by default for HelmFace rigs) `[measured]`.

Use `pp_sim.py` for **relative A/B comparisons** (old vs. new build) — it is a position-based chain approximation and differs from Capcom's in-game solver in critical ways:

| Blind Spot / Limitation | Effect on Results | Mitigation | Tag |
|---|---|---|---|
| **Different solver math** | Absolute sway amplitudes do not match in-game values; useful only for relative A vs. B deltas. | Always calibrate on a known-good vs. known-bad pair before trusting any metric. | `[measured]` |
| **Naive `TransForce` velocity injection** | Adding follow displacement directly into node velocity pushes hair/cloth **forward** during sprints, invalidating run-jerk and limit-hit readings. | Fixed in the Blender add-on 1.2 (**Follow fix**, on by default). In `pp_sim.py`, still present: treat sprint-forward drift as a sim artifact. | `[measured]` |
| **Ignored `.ctc` node rest frames** | Simulators that derive rest directions only from bone positions miss broken `.ctc` rest-frame matrices, which look fine offline but **tear cloth in game**. | Explicitly validate that every `.ctc` node matrix row 0 matches `normalize(head[k+1] - head[k])` in game space (`cece8258/mhwi-modding (MIT)`). | `[confirmed in game]` |
| **Dropped tiny skin weights (`< 1%`)** | Omitting small weights without renormalizing shifts posed meshes by centimeters over travel, corrupting penetration/depth checks. | Preserve full vertex weights and renormalize to `1.0` in offline LBS checks. | `[measured]` |
| **Half vs. full node radius** | Simulators that halve node collision radii make gaps look artificially wider than in game. | Verify rest clearances using the **full** `.ctc` node radius + `.ccl` capsule radius. | `[measured]` |
| **Short run-cycle loop & branch chains** | Short motion loops, branching chains, hinge axis sign, `colFlag`, and self-collision flags often diverge from in-game behavior. | Verify hinge directions, branch chains, and collision response directly in game. | `[measured]` |
| **Idle jitter, standing sag & face clipping** | Offline sims routinely miss subtle idle hair/skirt pops, standing sag, and individual hair strands crossing the face. | Do not reject or approve face-strand fixes based solely on offline sim counts; judge in game. | `[measured]` |
| **Skirt vs legs in motion** | No preview (CLI or add-on) can prove legs stay inside a skirt while running or rolling; a skirt stiffened to look tidy in the preview poked more in game. | Use the preview for tears, rest contact and dead chains only; judge poking in game. | `[confirmed in game]` |
| **Unsettled early frames** | Frame 0–15 shows gravity drop settling, not steady-state posture. | Judge skirts and hair on **settled** frames, never the opening drop frames. | `[measured]` |

**Reporting convention:** State the simulated motion, old vs. new numbers, and explicitly note `"offline preview only — not an exact game match"`.

---

## 2. Offline VFX Previewers (EFX / EPV)

| Limitation | Impact | Mitigation | Tag |
|---|---|---|---|
| **Static single-`.efx` sim** | Ignores weapon bone attachment, `.lmt` TIML call timing, and `.epv3` color-slot tinting. | Check `.epv3` records and color slots (1–8) alongside `.efx` entries (see [mhw-effects](../../mhw-effects/SKILL.md)). | `[measured]` |
| **Brightness `0` and color-byte-4 `0` defaults** | Some add-on previewers multiply by raw `brightness=0` / `alpha=0` and draw nothing, whereas the game treats `0` as active defaults (`1.0` / `255`). | Map `brightness == 0 -> 1.0` and `pad/alpha == 0 -> 255` in custom previewers. | `[measured]` |
| **Big dust / MESH glow shells** | Particle dust sprites often render as oversized white blobs; MESH glow-shell scale/orientation and in-game post-processing bloom are unmodeled. | Treat VFX previews as sanity checks for trigger membership, lifetimes, and rough color/size only. | `[measured]` |

---

## 3. Blender Render Previews

| Limitation | What Goes Wrong | Required Practice | Tag |
|---|---|---|---|
| **Two-sided preview shading** | Renders the interior lining of single-sided cloth over the exterior, masking wrong colors or inverted faces. | Enable **Backface Culling** on all single-sided game materials (`80700400`). | `[measured]` |
| **Missing custom split normals** | Drops stored normal faults, hiding blotchy face shadows or seam breaks. | Always render with real stored normals and inspect under raking side light; audit `corner_normals` vs. `vertex_normals` angles (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| **Untextured / solid clay renders** | Tiny normal tweaks look exaggerated in clay mode even when invisible under actual anime/cel textures. | Always inspect **textured** renders with game-recipe lighting before shipping normal-only fixes. | `[measured]` |
| **Alpha-blind material setup** | Draws alpha-cut lace, eyelashes, or hair cards as solid black polygons. | Wire texture alpha to the shader alpha/clip socket in preview blends. | `[measured]` |
| **MHW transparency pass sorting** | Offline Blender Eevee/Cycles cannot reproduce MHW's in-game `00700406` overlay depth-sorting holes. | Never assign `00700406` to opaque body/cloth meshes; keep main surfaces on `80700400` (see [mhw-textures-paint](../../mhw-textures-paint/SKILL.md)). | `[confirmed in game]` |
| **Scalar-only pass checks** | A single automated score (e.g., mean clearance or intersection count) can pass while renders show floating props or clipped faces. | Always visually inspect full-body (`>= 1600 px`) and close-up renders alongside automated metrics. | `[measured]` |
