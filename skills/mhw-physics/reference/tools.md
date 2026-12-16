# Physics Tools, Script Patterns, and Preview Limits

Always run Blender automation headlessly (`blender -b -P <script.py> -- <args>`) with the **MHW Model Editor** add-on enabled (see `mhw-toolchain`).

---

## 1. Portable Repository Validators and Blender Add-ons

### Portable CLI Validators
| Tool | Purpose |
|---|---|
| [`../../../scripts/mod_verify.py`](../../../scripts/mod_verify.py) | Zero-dependency validator for any `.zip` or unpacked `nativePC/` tree: verifies `.ctc` length (`80 + ch*80 + nd*112`), `.ccl` length (`16 + cnt*64`), `.mod3`/`.mrl3`/`.tex`/`.evhl` magics, cross-piece PartPhysics bone ID collisions (`node +72`), MRL3 texture resolution, and EVHL neutrality. |
| [`../../../scripts/slot_relocate.py`](../../../scripts/slot_relocate.py) | Relocates a character mod between armor slots and writes embedded blank 80B `.ctc` / 16B `.ccl` files so vanilla slot physics never bleed onto custom pieces. |
| [`mhw-physics-preview`](https://github.com/kong1912/mhw-physics-preview) (`pp_orphans.py`) | Offline orphan physics-bone checker: auto-detects any `plNNN_NNNN` slot(s) in a `.zip`, skips `helm` by default (HelmFace uses 300+ facial IDs; opt-in `--include-helm`), and exits non-zero on `--strict` if any weighted physics bone lacks a `.ctc` chain. |
| [`mhw-physics-preview/blender_addon`](https://github.com/kong1912/mhw-physics-preview/tree/main/blender_addon) (v1.2+) | Blender 4.2+ add-on: bakes the same solver on the real mesh in the viewport (N-panel **MHW Physics**), real hunter motions from `motions.json`, **Follow fix** on by default, one shared hunter skeleton for all pieces, editable `CCL_*` capsules, short per-chain report in the sidebar. |
| [`mhw-physics-preview`](https://github.com/kong1912/mhw-physics-preview) (`pp_sim.py`, `pp_lmt_dump.py`) | Standalone offline `.ctc`/`.ccl` physics video previewer & per-chain report generator: auto-detects any `plNNN_NNNN` (`f_equip`/`m_equip`) slot, supports `--simple` (procedural motion fallback), `--fast` (60 fps sim / 30 fps lightweight video), and `--motions <motions.json>` (dumped from your own unpacked `.lmt` via `pp_lmt_dump.py`). |

### Blender Add-on Physics Operators
- **[Modding Toolkit](../../mhw-toolchain/reference/addons/mhw-modding-toolkit.md):**
  - `bpy.ops.mhwi.split_physics_bones('EXEC_DEFAULT', target='BODY'|'PART')` — splits weight-coupled physics subtrees across `body`/`arm`/`wst`/`leg` using `core/mhwi_physics_budget.py` (enforcing `150–199` active vanilla slots on non-chest pieces vs `300–511` when `mhwi_physics_unlocked` PartPhysics is enabled) with collision-free two-pass `MhBone_NNN` renumbering.
  - `bpy.ops.mhwi.auto_create_chains('EXEC_DEFAULT', has_no_markers=False, auto_refresh=True, auto_create_collection=True, collection_name=..., straighten_orientation=False)` — runs in **Pose Mode** from `chain_role="head"` pose-bone markers and uses `core/fork_resolver.py` to split forked bone trees into linear CTC chains (requires MHW Model Editor).
- **[MHW Model Editor](../../mhw-toolchain/reference/addons/mhw-model-editor.md):**
  - CTC editing & export: `mhw_ctc.create_chain_from_bone`, `mhw_ctc.align_frames`, `mhw_ctc.apply_angle_limit_ramp`, `mhw_ctc.set_collision_flags` / `set_chain_flags`, single-property copy/paste ops, chain presets, and `mhw_ctc.export_mhw_ctc(filepath=..., exportCCL=False)` after setting `scene.mhw_ctc_toolpanel.exportCTCCollection`. Remember `Gravity` and `LimitForce` are multiplied by **100** on export, while `BoneColRadius` is already in **cm** (`×1`), and always set `preferences.showConsole = False` in `blender -b`.
  - CCL editing & export: `mhw_ccl.create_collision_from_bone` (1 selected pose bone = sphere, 2 = capsule), `mhw_ccl.create_full_body_collisions` (imports bundled `full_body.ccl`), and `mhw_ccl.export_mhw_ccl`.

---

## 2. Proven Build & Patch Patterns (Blender / Python)

### A. Capcom-Style Hybrid Skirt Skinning `[confirmed in game]`
Apply identically to **both** the cloth mesh and any 3D inverted-hull outline mesh before exporting `.mod3`:

```python
# Smoothstep helper: v*v*(3 - 2*v) clamped to [0, 1]
# hip_z, hip_y = world coords of MhBone_014 head; top_z = hip_z + 0.045
# hem_z = min world Z of vertices with skirt_weight > 0.25; span_z = max(top_z - hem_z, 0.05)
mask = smoothstep((skirt_weight - 0.05) / 0.35)
back_t = smoothstep((p.y - (hip_y + 0.02)) / 0.07)
hem_follow = 0.25 + (0.05 - 0.25) * back_t          # 0.25 front/side -> 0.05 back
t_hem = smoothstep((top_z - p.z) / span_z) ** 0.7
s = (0.48 + (hem_follow - 0.48) * t_hem) * mask     # 0.48 waist guard -> 75%/95% live CTC at hem

h = smoothstep((hip_z + 0.04 - p.z) / 0.10)         # pelvis -> thighs across hip joint
u = smoothstep((p.x + 0.06) / 0.12)                 # smooth L/R crossfade across +-6 cm
follow = {"MhBone_013": 1.0 - h, "MhBone_014": h * u, "MhBone_018": h * (1.0 - u)}
# Blend: new_w = (1 - s) * old_w + s * follow, keep top 4 weights, renormalize to 1.0.
```

### B. Binary `.ctc` Tapered Hem Radius & `colShape=257` Enforcement `[confirmed in game]`
After exporting `.ctc` via `bpy.ops.mhw_ctc.export_mhw_ctc`:
- Header: `nch, nnd = struct.unpack_from("<II", raw, 16)`; node table starts at `noff = 80 + nch * 80`.
- For each chain `ci` (`cnt = raw[80 + ci * 80]`), patch node `ni` at `off = noff + (cur + ni) * 112`:
  - `struct.pack_into("<H", raw, off + 70, 257)` — guarantees collision is active (`cece8258/mhwi-modding (MIT)` Case 10).
  - `r_cm = 2.5 if (is_mini_skirt and ni == cnt - 1) else role_rad_cm` (`1.2 cm` upper/mid → `2.5 cm` hem tip) at `off + 80` (`<f`).

### C. Rest-Clearance Auto-Clamping Binary `.ccl` Builder `[confirmed in game]`
When packing binary `.ccl` (`16B` header + `N * 64B` entries):
1. Collect every movable (`idx >= 1`) chain joint world position AND its `node_colRadius` in meters. (Skip root `idx == 0`, which is fixed to parent.)
2. For each shape `(type, boneA, offA, boneB, offB, rad_m)`, compute `min_eff = min(pt_seg_dist(joint, wA, wB) - node_colRadius)`.
3. Clamp `r_use = min(rad_m, min_eff - 0.005)` (`>= 0.5 cm` rest clearance); skip shapes with `max_rad < 0.02 m`.
4. Convert Blender meter offsets to MHW cm: `(x * 100, z * 100, -y * 100)`.
5. Pack header `<4sIII` (`b"CCL\0"`, `0x00080618`, `count`, `count * 64`) and each 64B record (`+4 <HHB` `bA, bB, type`, `+16 <fff` `pA`, `+32 <fff` `pB`, `+44 <f` `r_cm`).

### D. CTC Rest-Frame Matrix Construction (`cece8258/mhwi-modding (MIT)`) `[measured]`
When building or patching `.ctc` chains in pure Python without Blender's CTC operator (`Y4` + `Y4b` pattern):
1. Collect world `head_local` of every chain bone from the piece armature (never rely on dummy `+Z` display tails).
2. For each segment `k`, compute `v_blender = head[k+1] - head[k]` and convert to game coordinates `v_game = R_x(-90 deg) @ v_blender` (Y-up, Z-forward).
3. Compute the minimal Rodrigues rotation `R` mapping `+X` onto `unit(v_game)` and store `R.T` in the 4×4 node matrix (row 0 = `unit(v_game)`, translation = `0`; last node = identity). Verified to `0.0000` error across 242 vanilla/mod nodes.

### E. Upstream Weight-Alignment & Diagnostic Patterns (`cece8258/mhwi-modding (MIT)`)
- **Chain-axis polyline audit (`Y8c` pattern):** Project weighted vertices onto the chain's actual node-head polyline (`u ∈ [0, 1]`). Check (1) root weight share decreases monotonically with `u`, and (2) median chain weight sum is `≈ 1.000` for pure-CTC cloth (values `0.3–0.6` reveal unintended torso weight leakage) `[measured]`.
- **Tight-garment BVH skin alignment (`Z32` pattern):** Transfer `Body_base` skin weights via `BVHTree.FromPolygons` nearest-face barycentric interpolation onto non-CTC tight clothing (bodysuits, socks, arm/thigh rings), then copy transferred weights by nearest vertex onto matching 3D outline shells. Run **after** all body-side weight fixes (`fingers → glutes → crotch → ankle → clothing`). Exclude hair and CTC-chained garments `[confirmed in game]`.
- **Curved hip/crotch smoothstep repair (`Z33` pattern):** Redistribute `pool = MhBone_013 + MhBone_014 + MhBone_018` smoothly across a height threshold `zc(|x|)` that is lower at the center crotch and higher at the outer hips (`HW ≈ 3.5 cm`), preserving glute/spine/shin weights untouched `[measured]`.
- **Skirt leg-follow cap (`Z35` pattern):** Fallback for base shells whose skirt collision is dead: cap total leg weight (`014/018/015/019`) to `cap * clamp((|x| - 0.02) / 0.08, 0, 1)` (default `cap = 0.30`, `0%` within `|x| < 2 cm`), moving excess to `MhBone_013` (pelvis) on both skirt and outline `[confirmed in game]`.

---

## 3. Offline Preview Simulators ([`mhw-physics-preview`](https://github.com/kong1912/mhw-physics-preview)): Capabilities and Known Faults

The standalone [`mhw-physics-preview`](https://github.com/kong1912/mhw-physics-preview) suite (`pp_sim.py`, `pp_orphans.py`, `pp_lmt_dump.py`) runs an LBS + Verlet chain simulation directly on any armor `.zip` (auto-detecting any `plNNN_NNNN` slot; `--simple --fast` for quick procedural previews, or `--motions <motions.json>` dumped from your own unpacked `.lmt` via `pp_lmt_dump.py`) and is useful for:
- A/B comparison of two builds on identical motion sequences (idle → walk → run → roll → settle).
- Measuring rest/idle capsule contact and catching frozen vs free chains.
- Highlight-rendering bone groups to confirm which chain drives which visual panel.

**Known pitfalls (`[measured]` — never treat a passing offline sim as final proof):**
- **Follow-force bug:** Simple Verlet sims often turn `TransForce` into extra forward run velocity, creating false limit flicks and exaggerated run sinks. The Blender add-on 1.2 fixes this (**Follow fix**, on by default); `pp_sim.py` still has it, so add-on and CLI run numbers differ unless the fix is turned off.
- **Skirt vs legs in motion:** Even with real motions and the follow fix, the preview cannot prove whether legs poke through a skirt. A skirt stiffened to look tidy in the preview poked more in game `[confirmed in game]`.
- **Ignored rest frames:** Most simple sims ignore the CTC 3×3 node rest matrix, so bone/frame mismatches that tear skirts into strips in game look fine in the sim unless explicitly emulated.
- **Weight truncation:** Dropping small weights (`< 1%`) without renormalizing, or misreading unnormalized 8-weight sums, flares skirt panels that never flare in game.
- **Hinge axis & branch chains:** Treating `AngleMode=2` (Hinge) purely as fore/aft, or attaching branch chains to the parent's rest pose instead of live pose, diverges from engine behavior.
- **Non-reproduced faults:** Several real in-game issues (idle skirt pops, middle-bang flips, fringe sink during runs) never appeared in offline sims. Always calibrate new metrics against a known ground-truth case and verify final changes in-game.
