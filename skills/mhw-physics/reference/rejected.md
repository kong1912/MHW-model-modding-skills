# Rejected Recipes and Dead Ends

Read before proposing any physics fix. Format: **what was tried → what happened → lesson**.

---

## 1. Structure and Rigging Mistakes

1. **Deleting chains from `arm`/`leg`/`wst` `.ctc` to stiffen strands** → flat stretched mesh sheet hung beside the face `[confirmed in game]`. **Lesson:** Lock via vertex weights to the rigid parent bone (`MhBone_004` head, etc.) while keeping the chain bones in `.ctc`.
2. **Moving physics bones (e.g., tilting a skirt out) without rotating CTC rest frames** → skirt tore into strips / solver diverged violently in game `[confirmed in game]` (confirmed to exact `0.0000` matrix-axis coupling in `cece8258/mhwi-modding (MIT)` Case 17). **Lesson:** Move vertices only, or update every node's 3×3 rest matrix together with the bone positions.
3. **Global "orphan bones to head" pass across all pieces** → sub-strands hanging off a swinging chain were glued to the head, creating stretched edges in motion `[measured]`. **Lesson:** Repoint orphaned chain bones to the nearest simulated bone of the *same* strand.
4. **Matching bang/lock bone IDs across pieces when applying a head-lock** → cuffs, shoes, and skirts in other pieces moved with the head `[confirmed in game]`. **Lesson:** Restrict every weight-lock pass strictly to the CTC's own piece.
5. **Gluing 100% of front-bang weights to the head when gentle sway was wanted** → chains drove zero vertices ("looks stiff") `[measured]`. **Lesson:** Audit active vertex weights before tuning CTC numbers.
6. **Batch-overwriting physics across multiple characters without protecting locked picks** → broke previously approved hair/skirt setups `[confirmed in game]`. **Lesson:** Treat user-approved physics picks as locked.
7. **Renumbering cross-piece IDs as a cure-all** → fixed a hair-sticking-to-arm conflict `[confirmed in game]`, but did nothing for coat-tail flipping `[confirmed in game]`. **Lesson:** Keep piece IDs disjoint as good hygiene, not as a magic fix for limit/angle-mode bugs.
8. **Placing chest-weighted clothing in a piece whose bone-ID space maps those IDs elsewhere** → front jacket flap weighted to chest IDs `194–199` was put in `arm` where `194–199` are wrist support bones, pulling the chest flap backward with the hands (`cece8258/mhwi-modding (MIT)` Case 14) `[confirmed in game]`. **Lesson:** Verify bone head positions and parent bones in the target piece before moving parts.
9. **Applying hybrid skirt weights or skin-alignment (`Z32`/`Z35`) to the cloth mesh but forgetting its 3D outline shell** → dark-ink outline detaches and floats away from the skirt in motion `[confirmed in game]`. **Lesson:** Always apply identical vertex weight transforms to both the cloth mesh and its inverted-hull outline shell.
10. **Applying nearest-surface body skin alignment (`Z32`) to hair when `Body_base` excludes the head** → hair vertices grab neck/chest weights instead of head weights (`cece8258/mhwi-modding (MIT)` Case 15) `[measured]`. **Lesson:** Never include hair or active-CTC chains in body-skin weight-transfer targets.
11. **Nearest-neighbor chain ordering (`order_segs_geo`) starting from `Head` bone head** → `Head` bone head sits at the skull base, closer to hanging hair tips than to the crown, reversing the entire chain so the root lands at the tip (`cece8258/mhwi-modding (MIT)` Case 15) `[measured]`. **Lesson:** Preserve monotonic author segment order (`no_order=True`) and verify with a `z`-binned weight table.

---

## 2. Collision Mistakes

12. **Leaving `colShape = 258` copied from a legacy chain template instead of `257`** → skirt/frill collision has literally zero reaction in game (`cece8258/mhwi-modding (MIT)` Case 04/10) `[confirmed in game]`. **Lesson:** Explicitly write `colShape = 257` (`node +70`) alongside `colFlag=4`, `colAttr=0xFFFFFFFF`, `colGroup=1`, `colType=1`.
13. **Capsules intersecting chain joints at rest** (e.g., centered thigh capsules touching front skirt nodes, or hair bumpers touching resting strands) → skirt panels flare outward or strands float `~5.5 cm` off rest permanently `[confirmed in game]`. **Lesson:** Auto-clamp every CCL radius to `min_eff_dist - 0.005 m` (subtracting `node_colRadius`) and shift mini-skirt thigh capsules backward (`+2.5 / +1.5 cm` `+Y` Blender) so they stay full-sized without touching front skirt nodes.
14. **Aggressive back/spine capsules in the hair piece** → back hair rolled forward over the shoulders `[confirmed in game]`. **Lesson:** Keep spine spheres tucked inside the back silhouette and test turn/run motions.
15. **Shoulder/upper-arm capsules in the hair piece** → side hair got thrown backward whenever arms swung `[confirmed in game]`. **Lesson:** Lock upper side-lock joints or use chest spheres instead of arm bumpers.
16. **Chest-height capsules for belly strings** → pushed hair outward by `19 cm` `[measured]`. **Lesson:** Put belly capsules on `MhBone_001` (spine), not chest height.
17. **Shrinking shared spine/neck capsules to fix one strand** → drove back hair `4.9 cm` deeper into the torso `[measured]`. **Lesson:** Never shrink shared body capsules for a single stray strand.
18. **Enlarging a shoulder capsule underneath joints that already rest inside it** → worsened clipping (`1.3 → 1.8 cm`) `[measured]`. **Lesson:** Place a smaller, clean capsule strictly below the resting joints.
19. **Thicker thigh bumpers alone for an idle skirt pop** → worsened the pop at standing scale `[measured]`, and bumpers starting too low miss upper-thigh pokes. **Lesson:** Use dual-stage (upper + main) backward-shifted thigh capsules plus light hybrid upper-hip guard (`0.48`).

---

## 3. Parameter and Weighting Mistakes

20. **Too-high hybrid skirt thigh-follow (`0.75` front / `0.50` back) + high damping (`0.30`) on a mini-skirt** → feels stiff and "pants-like" in gameplay `[confirmed in game]`. **Lesson:** Taper from `0.48` at the waist to **`0.25` front/side and `0.05` back** at the hem (`75% / 95%` live physics) with pendulum tuning (`g=-300, damp=0.22, spring=0.03, lim=80 deg`).
21. **Setting `TransForce > 0` on chest chains** → cancels vertical/inertial rebound so the chest barely bounces `[confirmed in game]`. **Lesson:** Keep chest `g = 0` and **`trans = 0.0`** (`damp=0.14, spring=0.06, lim=17 deg`).
22. **Split L/R thigh weighting on a continuous front/back cloth panel spanning `x ≈ 0`** → running pulls left and right halves in opposite directions, cross-stretching the center (`cece8258/mhwi-modding (MIT)` Case 16) `[confirmed in game]`. **Lesson:** Continuous front/back panels spanning `x = 0` need `FOLLOW = 0` (zero leg weight) and pure pelvis-rooted CTC.
23. **Multiple independent parallel chains on a single continuous skirt panel** → adjacent columns drift out of phase during runs, tearing/crossing left over right (`cece8258/mhwi-modding (MIT)` Case 16) `[confirmed in game]`. **Lesson:** Assign **one multi-node chain per continuous cloth panel** (2 chains can cover 97% of vertices at `1.000` chain weight sum).
24. **Using low-damping `hair`/`tail` presets (`damp=0.055, trans=0.62`) on long skirts** → severe endless lateral swaying while running (`cece8258/mhwi-modding (MIT)` Case 16) `[confirmed in game]`. **Lesson:** Long 5-node overskirts need higher damping/spring (`damp=0.28–0.30, spring=0.06–0.08`; or upstream `skirt` preset `damp=0.12, trans=0.35`).
25. **Copying an entire community hair recipe 1:1** (ramped limits, short chains, low damping, 5 capsules) onto an unrelated rig → looked worse `[confirmed in game]`.
26. **Free-hang hair values (`45 deg / g=-600 / f=0.15`) on layered or shoulder-draped hair** → strands flew sideways and in front of the arms `[confirmed in game]`.
27. **Lowering damping while raising limits and spring simultaneously** (`d × 0.7`, `lim × 1.5`, `p × 2`) → "moving like crazy while standing still" `[confirmed in game]`.
28. **High pull-back (`spring = 0.20–0.30`) on long back hair or coat belts** → looks stiff `[confirmed in game]`.
29. **Ultra-tight skirt limits (`3–6 deg`) against idle pop** → worsened roll jerks `[measured]`.
30. **Looser short-skirt panel limits (`30–45 deg`) without thigh guard/bumpers** → legs poke more in walk/run `[measured]`.
31. **Gravity alone to calm a stray strand sliding under side bangs (`g=-120, f=0.60`)** → no visible effect `[measured]`. Partial head tie fixed it `[confirmed in game]`.
32. **Tightening only root-joint limits (`26 → 8 deg`, `15 → 5 deg`) for a sinking fringe** → still sank twice `[confirmed in game]`. Lock fringe weights or add a forehead sphere.
33. **Damping `0.80` alone for long twin-tail shaking** → still shook `[confirmed in game]`.
34. **Lightening front skirt gravity (`-400 → -250`) for an idle leg poke** → still poked `[confirmed in game]`.
35. **VRM/MMD-converted `0 deg` limits clamping to a `6 deg` floor** → completely frozen hair/skirt `[confirmed in game]`. Always scan new imports for tiny limits.
36. **Splitting shoulder-curl weights across head and chest** → looked unnatural `[confirmed in game]`.
37. **Wide skirt vertex-tilt (`15–20 deg`) under an open coat** → collided with the coat and looked worse `[confirmed in game]` (same vertex tilt passed on a coatless mini-skirt — treat as archetype-dependent, not universal).

---

## 4. Diagnosis Traps

38. **Trusting an unfixed preview sim's run numbers** → legacy `TransForce` bug turned follow into extra forward run velocity, inventing phantom limit flicks and run sinks `[measured]`. Fixed in the Blender add-on 1.2 (**Follow fix**, on by default); `pp_sim.py` still stores follow as speed, so its run numbers keep this bias.
39. **Computing chain weight gradient `u` from `last_bone.tail - first_bone.head`** → imported MHW chain bones have dummy `+Z, length=0.05` tails, producing meaningless noise (`cece8258/mhwi-modding (MIT)` Case 15) `[measured]`. **Lesson:** Always project vertices onto the chain's actual node-head polyline.
40. **Uncalibrated penetration metrics** → a depth probe read a known `3 cm` poke as `0.5 cm`, and signed-distance sign flips reported 99.75% outside as 99.75% inside `[measured]`. **Lesson:** Always calibrate any metric on a known ground-truth point first.
41. **Guessing chain roles purely from automated heuristics** → misclassified chest jiggle as coat, coats as dress, and a necktie as strap `[measured]`. **Lesson:** Highlight-render every chain group before tuning.
42. **Misreading unnormalized/negative-remainder stored weights in offline previews** → preview flared panels that rendered normally in game `[measured]`.
43. **Tuning a skirt against leg poking in the offline preview** (stiffer: pull-back `0.20`, `8 deg` waist limit, full-size thigh capsules) → looked tidy in the preview, but legs poked through more easily in game `[confirmed in game]`. **Lesson:** The preview cannot prove skirt-vs-leg poking in motion, even with real hunter motions and the follow fix. Use it for tears, rest contact and dead chains, and let the game decide poking.
44. **Crossfading a continuous front apron between left and right thighs** (`±6 cm` centre blend of the hybrid recipe) → apron tore at the centre in the Blender preview `[measured]`. **Lesson:** Send the centre strip to the pelvis (`MhBone_013`); only side panels follow the thighs (see #22).
