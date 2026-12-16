# Physics Values by Material / Part

Columns:
- `g` = binary `.ctc` gravity (`cm/s²`; **MHW Model Editor multiplies Blender UI `Gravity` by 100**, so Blender `-3.0` exports `-300`)
- `d` = damping (drag)
- `f` = follow (`TransForce`)
- `p` = pull-back (spring / return)
- `bend` = per-joint angle limit (`deg` or `rad`)

Core design principle: tune from how the real material behaves per part and per joint — never paste one preset blindly onto every chain `[confirmed in game]`.

---

## 1. Hair and Head Parts

| Part / Archetype | `g` (`.ctc`) | `d` | `f` | `p` | `bend` / shape / radius | Tag / notes |
|---|---:|---:|---:|---:|---|---|
| Long back hair, heavy baseline | `-980` | `0.60` (or own if higher) | own | `own×2`, max `0.15` | own limits | `[confirmed in game]` widely adopted heavy-hair upgrade |
| Long back hair / ponytail, tuned anime | `-450` | `0.65` | `0.22` | `0.18` | `14 deg`; first 4 joints Oval `W=0.5`, tips Cone; `r=2.5 cm` | `[confirmed in game]` keeps long hair cleanly behind shoulders |
| Medium bob hair | `-250` | `0.42` | `0.25` | `0.14` | `14 deg` Oval `W=0.5`; `r=1.5 cm` | `[confirmed in game]` natural bob bounce without clipping jaw |
| Straight back hair hanging free (~100 cm) | `-600` | `0.40` | `0.15` | `0.05` | `45 deg` | `[confirmed in game]` works for **straight** hair only |
| Layered / shoulder-draped hair | `-200 / -120` | `0.65 / 0.50` | `0.50` | `0.10` | `30 / 15 deg` (loosen frozen `6 → 12`) | `[confirmed in game]` free-hang values fail on draped hair |
| Back hair stay-behind-shoulders shape | as hair | — | — | — | first 4 joints Oval `WidthRate=0.5` | `[confirmed in game]` halves fore-aft reach vs side sway |
| Front bangs (center, over face) | locked | — | — | — | 100% weight on `MhBone_004` (head), keep chain bones in `.ctc` | `[confirmed in game]` eliminates face clipping |
| Side bangs (gentle hinge) | `-120` | `0.40–0.55` | `0.20–0.30` | `0.10–0.28` | root Hinge `12–15 deg`, lower Cone `4–5 deg`; `r=1.2–2.0 cm` | `[confirmed in game]` pair with forehead CCL ball |
| Softly swaying bangs | `-150` | `0.20` | `0.50` | `0.10` | `5/9/13/17 deg` + top of strand `45% → 0%` tied to head | `[measured]` |
| Side locks (face-framing) | `-120..-200` | `0.40–0.62` | `0.20–0.30` | `0.10–0.30` | Oval `W=0.5` (`15/7.5 deg`) or tight Cone `5–8 deg`; `r=1.0–1.2 cm` | `[confirmed in game]` |
| Long side locks over chest | `-120` | `0.40` | `0.50` | `0.15` | joints 0–3 Cone `2 deg` + weights locked (`head`/`head+chest`/`chest`); lower 2 Oval `8 deg`, `W=0.375` | `[confirmed in game]` pair with 2 chest CCL spheres |
| Ahoge (top hair tuft) | `-30` | `0.45` | — | `0.30` | `0.12 rad` (`~7 deg`) | `[confirmed in game]` |
| Edge strand twitch in run | — | `0.40 → 0.80` | — | — | picked twitching strands only | `[confirmed in game]` reduces twitching |
| Necklace / pendant | `-120` | — | — | — | every joint `5 deg`; pendant follows neck/chest | `[measured]` |
| Dangling tail / soft charm (`cece8258/mhwi-modding (MIT)`) | `-45` | `0.040` | `0.72` | `0.015` | 5 nodes recommended (3 nodes fold rigidly); gravity `~0.36×` hair | `[untested]` by us; confirmed by upstream author |
| Short waist frill (`cece8258/mhwi-modding (MIT)`) | `-50` | `0.060` | `0.70` | `0.030` | higher `f` / lower `d` than long skirts so short frills visibly move | `[untested]` by us; confirmed by upstream author |

---

## 2. Chest

| Variant | `g` (`.ctc`) | `d` | `f` | `p` | `bend` / `r` | Tag / notes |
|---|---:|---:|---:|---:|---|---|
| **Zero-droop bouncy chest (proven default)** | **`0`** | **`0.14`** | **`0.00`** | **`0.06`** | **`17 deg` (`0.30 rad`), Cone; `r=1.5 cm`** | `[confirmed in game]` `g=0` prevents rest droop; **`f=0.0` preserves bounce inertia** (positive `f` cancels jiggle!). Mirror exact bone coords + CTC values on removable chestplate piece for 100% phase lockstep. |
| Subtle / less bouncy chest | `0` | `0.15` | `0.00` | `0.05` | `13 deg` (`0.225 rad`) | `[confirmed in game]` toned-down variant |
| 100%-root-weighted single-block breast | `0` | `0.15` | `0.00` | `0.05` | `26 deg` (`0.45 rad`) | `[confirmed in game]` `0.26 rad` snapped at limit; `0.45 rad` waves smoothly |
| Over-damped calm chest (reference) | `0` | `0.50` | `0.00` | `0.20` | `6 deg` (`0.10 rad`) | `[measured]` usually feels too stiff unless user wants minimal motion |

Note: When 100% of breast vertices sit on the root joint, locking joints 2–3 changes nothing `[measured]`.

---

## 3. Skirts, Overskirts, Aprons, Coats, and Straps

| Part / Archetype | `g` (`.ctc`) | `d` | `f` | `p` | `bend` / joints / radius | Tag / notes |
|---|---:|---:|---:|---:|---|---|
| **Capcom-style hybrid mini-skirt (proven best)** | **`-300`** | **`0.22`** | **`-0.10` front / `0.00` side / `+0.10` back** | **`0.03`** | **`80 deg` Cone; tapered `r=1.2 cm` upper/mid → `2.5 cm` hem tip** | `[confirmed in game]` Pair with light hybrid thigh-follow (`0.48` waist → `t_hem**0.7` → `0.25` front/side hem, `0.05` back hem on BOTH cloth & outline) + backward-shifted thigh CCL (`+2.5/+1.5 cm` `+Y` Blender). |
| Hybrid thigh-follow on a skirt with a continuous front apron | own (old values kept) | own | own | own | own | `[measured]` in preview; tried in game once, no explicit pass yet. Same hybrid weights, but the centre strip `\|x\| < 6 cm` goes 100% to `MhBone_013` (pelvis) instead of crossfading between the thighs (crossfade tore the apron). Weights only, `.ctc` untouched. |
| Classic short mini-skirt pendulum | `-50` | `0.20` | `-0.10` front / `0.00` side / `+0.10` back | `0.04` | `min(45, 225 / joints)` deg; `r=1.0 cm` | `[confirmed in game]` widely proven pure-CTC mini-skirt baseline + leg CCL bumpers |
| **Long 5-node floor-length overskirt** | **`-200`** | **`0.28`** | **`-0.10` front / `0.00` side / `+0.10` back** | **`0.06`** | **`66 deg` Cone; 5 nodes; `r=2.0 cm`** | `[confirmed in game]` Higher `d`/`p` than 3-node mini-skirts prevents endless post-roll sway |
| **Front apron / tabard (4–5 nodes)** | **`-180`** | **`0.30`** | **`-0.12`** | **`0.08`** | **`62 deg` Cone; `r=1.8 cm`** | `[confirmed in game]` Glides smoothly over dual-stage thigh/shin CCL |
| Mid-weight cloth / skirt design | `-400` | `0.40` | `0.15` | `0.05` | `37 deg` | `[confirmed in game]` |
| Open coat panels (over a skirt) | keep | keep | **`+0.15` front / `+0.30` sides** | keep | keep | `[confirmed in game]` negative front `f` pushes open coats awkwardly |
| Long heavy coat / cape | `-980` | `0.30` | `0.15` side / `0.25` back | `0.05` | ramp `8/12/16/22/28/34/40 deg` waist → hem | `[measured]` |
| Long coat tails (20–25 cm segments) | keep | keep | keep | keep | `AngleMode=0` (Free), `limit=0`, collision on | `[confirmed in game]` stops panels pinning/flipping after rolls |
| Long flowing sash / back ribbons | `-800` | `0.55` | `0.25` | `0.08` | `32 deg` Cone; `r=2.0 cm` | `[confirmed in game]` |
| Small cloth bow / ribbon | `-200..-250` | `0.58–0.60` | `0.20` | `0.22–0.24` | `8–10 deg` Cone; `r=1.2–1.5 cm` | `[confirmed in game]` |
| Coat belts / straps | `-500` | `0.10` | `0.15` | light (`< 0.20`) | — | `[confirmed in game]` `p=0.30` judged too stiff |
| Hood strings off belly | `-980` | `0.40` | `0.30` | `0.10` | `3 deg` + 2 belly capsules (`MhBone_001`) | `[measured]` |
| Long slit skirt / cheongsam (`cece8258/mhwi-modding (MIT)`) | `-60` | `0.12` | `0.35` | `0.03` | **1 chain per continuous panel** (`FOLLOW=0`) | `[untested]` by us; confirmed by upstream author |

**Why higher damping on 5-node coats vs 3-node mini-skirts?** Longer chains carry higher rotational inertia; keeping `damp=0.28–0.30` and `spring=0.06–0.08` prevents endless post-roll swinging while still flowing naturally `[confirmed in game]`. Conversely, using too-high hybrid thigh-follow (`0.75/0.50`) + `damp=0.30` on a short mini-skirt kills its bounce; dropping to `0.25/0.05` + `damp=0.22, spring=0.03` hits the sweet spot `[confirmed in game]`.

---

## 4. Collision Shapes (`.ccl`)

Binary layout: **16-byte header** (`magic='CCL\0'`, `ver=0x00080618`, `count @8`, `size=count*64 @12`) + **64-byte records** (`u16 boneA @4`, `u16 boneB @6`, `u8 type @8` [`0`=sphere, `1`=capsule], `vec3 offsetA @16`, `vec3 offsetB @32`, `f32 radius @44` in **cm**) `[measured]`.

Axis conversion (identity bone frames, Blender meters → MHW cm):
`(x_b, y_b, z_b) -> (x_b * 100, z_b * 100, -y_b * 100)` `[measured]`.

**Auto-clamping rest-clearance rule:** For every candidate shape, compute minimum effective distance to every movable (`idx >= 1`) chain joint in the same piece:
`min_eff = min(dist_point_to_segment(joint, wA, wB) - node_colRadius)`.
Clamp `r_use = min(requested_r, min_eff - 0.005)` (keeping `>= 0.5 cm` rest clearance); skip if `max_rad < 0.02 m` `[confirmed in game]`.

| Shape | Piece / Bone(s) | Proven Coordinates (Blender meters, relative to bone head) & Radius | Tag |
|---|---|---|---|
| **Backward-shifted upper thigh capsule (mini-skirt)** | skirt piece, `14→14` / `18→18` | `(0, +0.025, -0.055)` to `(0, +0.025, -0.155)`, `r = 0.090 m` (`9.0 cm`, auto-clamps to `~7.3–9.0 cm`) | `[confirmed in game]` `+2.5 cm` backward shift prevents front-skirt rest contact from shrinking the capsule |
| **Backward-shifted main thigh capsule (mini-skirt)** | skirt piece, `14→15` / `18→19` | `(0, +0.015, -0.145)` to `(0, +0.010, 0.000)`, `r = 0.095 m` (`9.5 cm`) | `[confirmed in game]` `+1.5 cm` backward shift keeps full thigh protection |
| Centered dual-stage thigh capsules (long overskirt / apron) | skirt piece, `14→14` / `18→18` & `14→15` / `18→19` | Upper `(0, 0, -0.045) → (0, 0, -0.160)`, main `(0, 0, -0.155) → (0, 0, 0)`, `r = 0.092–0.096 m` | `[confirmed in game]` |
| Shin capsules (skirt / overskirt) | skirt piece, `15→16` / `19→20` | `(0, 0, 0) → (0, 0, 0)`, `r = 0.078–0.088 m` | `[confirmed in game]` |
| Boot / ankle spheres (floor-length overskirt) | skirt piece, `16` / `20` | `(0, -0.025, -0.015)`, `r = 0.080 m` | `[confirmed in game]` stops back-kicking heels piercing long hems |
| Pelvis bumper | skirt piece, `13` | `(0, 0, -0.025..-0.040)`, `r = 0.092–0.105 m` | `[confirmed in game]` |
| Forehead ball (bangs) | hair piece, `4` (head) | `(0, -0.015..-0.018, +0.095..+0.125)`, `r = 0.075–0.090 m` | `[confirmed in game]` must sit high enough (`>= 9.5 cm` above head joint) |
| Lower-jaw / cheek ball | hair piece, `4` (head) | `(0, -0.012..+0.005, +0.038..+0.040)`, `r = 0.056–0.068 m` | `[confirmed in game]` tuck slightly back (`+0.005`) for jaw-hugging bob hair |
| Neck sphere | hair piece, `3` (neck) | `(0, +0.010..+0.015, +0.020)`, `r = 0.052–0.060 m` | `[confirmed in game]` |
| Chest spheres (side locks / sash) | hair piece, `2` (chest) | `(±0.055..0.062, -0.022..-0.054, +0.082..+0.083)`, `r = 0.055–0.058 m` | `[confirmed in game]` |
| Upper-back / spine spheres (back hair / ponytail) | hair piece, `2` & `1` | `b2 (0, +0.042..+0.048, +0.080..+0.085) r=0.072–0.080`; `b1 (0, +0.042, +0.020) r=0.082` | `[confirmed in game]` keep back hair outside torso (verify no front-roll!) |
| Belly capsules (hood strings) | string piece, `1` (spine) | MHW coords `x=±6.5 cm, y=4–11.5 cm`, `r=5.0 cm` | `[measured]` |

**Critical CTC collision fields (`cece8258/mhwi-modding (MIT)` Case 04/10):** All five must be set on colliding chains or collision silently fails: `colFlag = 4` (`+4`), `colAttr = 0xFFFFFFFF` (`+8`), `colGroup = 1` (`+12`), `colType = 1` (`+16`), and per-node **`colShape = 257`** (`+70`; `258` disables collision completely) `[confirmed in game]`.

---

## 5. Reference Vanilla & Community Ranges (`[measured]`, Not Prescriptions)

Medians `[range]` across vanilla MHW armor and community character mods:

| Group | Source | `g` | `d` | `f` | `p` | Joints | Root / tip limit |
|---|---|---:|---:|---:|---:|---:|---|
| Skirt | Vanilla (1,592 chains) | `-980` | `0.10 [0.02–0.20]` | `0.10` | `0.02` | `2` | `50 / 45 deg` |
| Skirt | Anime mods baseline | `-300 [-400..-50]` | `0.22–0.40` | `-0.10..0.10` | `0.03–0.06` | `3–5` | `30–80 deg` |
| Cape / coat | Vanilla (155 chains) | `-980` | `0.20` | `0.25` | `0.05` | `4` | `45 / 45 deg` |
| Long hair | Vanilla (276 chains) | `-980 [-980..-100]` | `0.14` | `0.20` | `0.05` | `4` | `60 / 45 deg` |
| Short hair | Vanilla (1,079 chains) | `-980` | `0.10` | `0.20` | `0.02` | `2` | `60 / 45 deg` |

Other measured community notes:
- Community long hair (`50+ cm`): tightest joint commonly `45 deg` (~`27.6 deg` per `10 cm`), drag `0.10–0.20`, follow `~0.30`, return `~0.02`, gravity `~-300`, head capsule `r = 8–14 cm` `[measured]`. Copying an entire community hair recipe 1:1 onto a different rig often looks worse `[confirmed in game]`.
- Vanilla long-skirt armor uses thigh `r = 10 cm`, shin `r = 15 cm`, with front panels rooted on thigh helper bones `64`/`67` `[measured]`.
- For curved dangling chains (tails/ribbons), place chain nodes on the **arc center line** at arc fractions `k/n`, not along the straight root-to-tip chord (`cece8258/mhwi-modding (MIT)`) `[measured]`.
