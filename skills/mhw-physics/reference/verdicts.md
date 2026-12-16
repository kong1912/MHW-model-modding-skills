# Verdict Cookbook: In-Game Physics Test Results

Every row records a real in-game test generalized by character/garment archetype.
- `PASS` / `REJECT` = confirmed in MHW: Iceborne gameplay `[confirmed in game]`.
- `MEASURED` / `WAIT` = verified offline or installed pending additional edge-case testing.

Compare proposed parameters against these rows before exporting; flag anything far outside proven ranges.

---

## 1. Skirts, Overskirts, Coats, and Capes

| Archetype | Change Tested | Verdict |
|---|---|---|
| **Short pleated mini-skirt (with 3D outline)** | Capcom-style hybrid weights (`0.48` waist → `t_hem**0.7` → `0.25` front/side hem, `0.05` back hem, mirrored identically on outline) + backward-shifted thigh CCL (`+2.5 / +1.5 cm` `+Y` Blender, `r = 7.3–9.5 cm`) + tapered hem node `r` (`1.2 → 2.5 cm`) + `g=-300, d=0.22, p=0.03, lim=80, f=-0.10/0/+0.10` | **PASS** — natural lively flow with clean leg clearance; outlines stay 100% locked |
| Short pleated mini-skirt | Higher hybrid thigh-follow (`0.75` front / `0.50` back) + `d=0.30` | **REJECT** — felt stiff / "pants-like" in motion |
| **Long 5-node floor-length overskirt (13 panels)** | `g=-200, d=0.28, p=0.06, lim=66, f=-0.10/0/+0.10, r=2.0 cm` + full pelvis/dual-thigh/shin/boot CCL capsules in `wst` | **PASS** — glides cleanly over running/kicking legs without endless post-roll sway |
| **Long front apron / tabard (4–5 nodes)** | `g=-180, d=0.30, p=0.08, lim=62, f=-0.12, r=1.8 cm` + dual-stage thigh/shin CCL in `body` | **PASS** — stays outside thighs cleanly |
| Short mini-skirt (batch baseline) | Classic pendulum (`g=-50, d=0.20, f=-0.10/0/+0.10, p=0.04, lim=min(45, 225/n), r=1 cm`) + same-piece leg bumpers | **PASS** across dozens of mini-skirt builds |
| Short skirt | Thigh capsules starting at hip joint (intersecting skirt joints at rest) | **REJECT** — flared, stiff rest shape |
| Short skirt | Reverted rest-colliding caps + widened skirt vertices + leg caps starting 40% down + clear hip caps | **PASS** |
| Short skirt (idle leg poke) | Front chains lightened `g=-400 → -250` | **REJECT** — thigh still poked through |
| Open coat over skirt | Restored coat follow from skirt's `-0.10` back to `+0.15` front / `+0.30` sides | **PASS** |
| Long coat tails (20–25 cm segments) | `AngleMode=0` (Free), `limit=0`, collision enabled (after thigh-cap shrink, gravity drop, collision off, and unique IDs all failed) | **PASS** — stopped flipping/pinning after rolls |
| Continuous front/back slit skirt (cheongsam, `cece8258/mhwi-modding (MIT)`) | Split L/R leg follow (`FOLLOW > 0`) or 6 independent parallel chains | **REJECT** — left/right cross-stretching and phase-drift overlap |
| Continuous front/back slit skirt (`cece8258/mhwi-modding (MIT)`) | `FOLLOW=0` (zero leg weight) + **1 chain per continuous panel** + `skirt` preset (`d=0.12, f=0.35`, not `hair` `d=0.055`) | **PASS** — moves cleanly as one piece |
| Wide mini-skirt (coatless) | Outward tilt by moving vertices only (`skeleton/CTC` untouched) | **PASS** |
| Wide mini-skirt (coatless) | Same outward tilt by moving physics bones without rotating CTC rest frames | **REJECT** — tore into strips in game |
| Wide mini-skirt under an open coat | Same `15–20 deg` vertex tilt | **REJECT** — collided with coat, reverted |
| Mid-weight skirt + hair pair | Designed per material: skirt `-400 / 0.40 / 0.15 / 0.05 / 37 deg`, hair `-300 / 0.40 / 0.50 / 0.08 / 26 deg` | **PASS** |
| Mini-skirt standing sag | `spring 0.04 → 0.15` | **PASS-ish** — less sag, minor idle shake remained |
| Waist-hung skirt (16 chains), tuned in the offline preview | Stiffer skirt: `d=0.25`, `spring=0.20`, limits `8 deg` waist → `30 deg` hem, full-size thigh capsules | **REJECT** — looked tidy in the preview, but legs poked through more easily in game |
| Same skirt, front = one continuous apron | Old `.ctc` restored + hybrid thigh-follow weights, centre `\|x\| < 6 cm` to pelvis (repo crossfade tore the apron in preview) | **WAIT** — installed and tried in game; user moved on without complaint but gave no explicit pass |

---

## 2. Chest

| Archetype | Change Tested | Verdict |
|---|---|---|
| **Natural bouncy chest + removable breastplate** | `g=0, d=0.14, f=0.00, p=0.06, lim=17 deg, r=1.5 cm` on `body`, mirrored with **identical bone coords & CTC values** onto removable breastplate in `leg` | **PASS** — zero rest droop, lively natural bounce, 100% phase-locked breastplate with zero clipping |
| Standard chest (toned down on request) | `d 0.05 → 0.15`, `lim 0.30 → 0.225 rad` (`13 deg`), `g=0, f=0, p=0.05` | **PASS** |
| Single-block breast (100% weight on root joint) | Calm `d=0.50, p=0.20, lim=0.10 rad` | **REJECT** — too stiff |
| Single-block breast (100% weight on root joint) | `g=0, d=0.15, f=0, p=0.05, lim=0.45 rad` (`26 deg`) | **PASS** — smooth wave (`0.26 rad` snapped at the limit) |

---

## 3. Hair and Head Parts

| Archetype | Change Tested | Verdict |
|---|---|---|
| Long back hair (heavy upgrade) | `g=-980, p=own×2 (max 0.15), d=0.60` | **PASS** — adopted as heavy back-hair baseline |
| Long back hair / ponytail | `g=-200..-450, d=0.65, p=0.10–0.18`, first 4 joints Oval `W=0.5`, limits `14–30 deg` | **PASS** — smooth and stays behind shoulders |
| Long back hair | `p 0.10 → 0.20` | **REJECT** — pull-back felt stiff |
| Straight free-hanging back hair (~100 cm) | `g=-600, d=0.40, f=0.15, p=0.05, lim=45 deg` | **PASS** — straight hair only |
| Straight back hair (MMD import) | `6 deg` limit floor | **REJECT** — looked frozen |
| Straight back hair | Copied full community recipe (ramped `10–60 deg`, short chains, low damping, 5 caps) | **REJECT** — looked worse |
| Layered / shoulder-draped hair | Free-hang values (`45 deg / -600 / f=0.15`) | **REJECT** — flew sideways and in front of arms |
| Layered / shoulder-draped hair | Deleting chains from `arm` `.ctc` | **REJECT** — flat stretched sheet beside face |
| Shoulder curls | Splitting weights between head and chest | **REJECT** — deformed unnaturally |
| Back hair | Back/spine capsules too far out in hair piece | **REJECT** — rolled back hair to the front |
| Side locks | Shoulder/upper-arm capsules in hair piece | **REJECT** — arms threw side hair backward |
| Long side locks over chest | Top joints locked (`head`/`head+chest`/`chest`), lower sway + 2 chest spheres (`MhBone_002`) in hair piece | **PASS** |
| Front/side bangs sinking in run | High forehead sphere on `MhBone_004` (`9.5–12.5 cm` above head joint, clear at rest) | **PASS** — widely adopted |
| Side bangs | Root Hinge `12–15 deg`, lower Oval/Cone `5–10 deg`, `d=0.40–0.55` | **PASS** (`5 deg` side + `10 deg` front was too stiff) |
| Center front bangs | Locked 100% to `MhBone_004` (chain kept in `.ctc`), or `75%` head tie on stray lock | **PASS** |
| Sinking fringe | Tightening root limits only (`26 → 8 deg`, `15 → 5 deg`) | **REJECT** — still sank both times |
| Long twin-tails shaking | `d 0.40 → 0.80` alone | **REJECT** — still shook |
| Long twin-tails | Widening limits `12/15 → 45 deg` | **PASS-ish** — looked much better |
| Hair edge strands twitching in run | `d 0.40 → 0.80` on picked edge strands | **PASS** — noticeably calmer |
| Ahoge (top tuft) | 5-joint chain, `g=-30, d=0.45, p=0.30, lim=0.12 rad` | **PASS** |
| Hair + skirt over-tuned together | `d × 0.7`, `lim × 1.5`, `p × 2` | **REJECT** — "moving like crazy while standing still" |

---

## 4. Structural & Multi-Piece Verdicts

- **Disjoint physics IDs across pieces:** Renumbering `body` chains so they no longer collided with a `leg`/`arm` chain stopped hair from sticking to the arm `[confirmed in game]`.
- **Piece bone-ID spaces (`cece8258/mhwi-modding (MIT)` Case 14):** Moving a chest-weighted jacket out of `arm` (where `194–199` were wrist bones) into `wst` (where `194–199` were chest bones) fixed the chest flap flying backward `[confirmed in game]`.
- **CTC `colShape=257` (`cece8258/mhwi-modding (MIT)` Case 04/10):** Explicitly setting `colShape=257` instead of legacy `258` restored skirt/frill physics response `[confirmed in game]`.
- **Approved picks are locks:** Re-running batch physics sweeps over previously approved characters caused regressions that had to be reverted `[confirmed in game]`.
