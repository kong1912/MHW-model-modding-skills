# Removable Coat and Overlay Armor: Step-by-Step Guide

Proven patterns generalized by garment archetype:

| Archetype | Method | Result |
|---|---|---|
| **Long coat over bare modeled arms** | Plain hide: full coat (upper + lower panels) moved to `arm`; bare arms stay in `body` | **PASS** `[confirmed in game]` |
| **Outer coat sharing chest physics chains** | Chainless follow: coat moved to `arm` with NO `.ctc`; keeps `body` chain bone IDs so PartPhysics follows `body` | **PASS** `[confirmed in game]` |
| **Open coat hiding unmodeled/different inner torso** | "Always-on inner": source no-coat inner mesh + skin texture placed permanently in `body`, coat moved to `arm` (open-coat follow restored later) | **PASS** `[confirmed in game]` |
| **Removable breastplate over bouncy chest** | 100% phase-locked cross-piece sync: breastplate in `leg` mirrors exact `body` chest bone coords & identical CTC values (`g=0, d=0.14, f=0, p=0.06, lim=17 deg`) under its own piece physics ID | **PASS** `[confirmed in game]` |
| **Coat requiring two swaps for one off-look** (e.g., coat in `arm` + sleeve/sash in `wst`) | Two-slot swap | **REJECT** — full set rendered duplicate sleeves; rebuilt as a second armor-slot variant `[confirmed in game]` |
| **Coat with heavy baked arm/torso shadows** | Coat in `arm` + shadow-free texture swap | Requires user sign-off on shadowless coat-on look `[measured]` |

---

## Numbered Steps

1. **Inspect underneath the garment.**
   Render source coat-on and coat-off presets and classify the case `[measured]`:
   - **(a) Underlying body/arms already modeled, same textures:** use plain hide (move garment to `arm`, `wst`, or `leg`).
   - **(b) Off-preset adds an inner mesh (bare skin, inner shirt, undershirt arms):** use Step 4 ("always-on inner").
   - **(c) Off-look needs two simultaneous swaps, alters UVs/morphs, or has no body underneath:** do NOT force a broken hide — build a second variant on another armor slot `[confirmed in game]`.

2. **Check painted shadows.**
   Baked dark shadows on arms/belly stay visible once the outer garment is hidden. If swapping to a shadow-free base texture for all states, give the texture a unique path/filename so it never overrides shared textures used by other mods, and confirm the tradeoff with the user `[measured]`.

3. **Collect every triangle of the garment across ALL pieces.**
   Outer garments frequently span multiple pieces in an unsplit build (e.g., upper coat in `body`, lower coat tails in `leg` or `wst`). Audit neighboring small parts — buttons, fur trim, shoulder straps, knots, brooches — and move them with the garment so nothing floats when hidden (`cece8258/mhwi-modding (MIT)` Case 09) `[measured]`.

4. **Always-on inner mesh (Case b only).**
   Bring the source inner mesh (e.g., bare arms/torso from the no-coat preset) permanently into `body` so it renders cleanly both when the coat is worn (occluded underneath) and when hidden `[confirmed in game]`. Verify zero poke-through under the coat in idle/run/arms-raised poses.

5. **Decide physics chain ownership.**
   - **Exclusive chains** (only deform the removable garment): move into the removable piece with a copy of its `.ccl` shapes `[confirmed in game]`.
   - **Shared chains** (deform both `body` and the removable piece): leave the chain in `body`; keep matching bone IDs in the removable piece with NO `.ctc` for those bones so PartPhysics follows `body` `[confirmed in game]`.
   - **Overlay over an animated `body` chain (e.g., removable breastplate over chest):** mirror the exact bone head/tail coordinates and identical `.ctc` chain parameters (`g=0, damp=0.14, trans=0.0, spring=0.06, lim=17 deg`) onto the removable piece under a unique piece physics ID range so both solve in 100% phase lockstep `[confirmed in game]`.

6. **Verify piece bone-ID spaces (`cece8258/mhwi-modding (MIT)` Case 14).**
   Before placing a garment into `arm`, `wst`, or `leg`, verify that every auxiliary bone ID it uses (e.g., `194–199`) corresponds to the expected body region (head position + parent bone) in that piece's armature — never place chest-weighted mesh in a piece where those IDs map to wrist bones `[confirmed in game]`.

7. **Check the 255-bone per-piece budget.**
   Keep only: (a) chain bones belonging to the piece, (b) skeleton bones actually referenced by vertex weights, (c) parent bones of those bones, (d) bones referenced by `.ccl` shapes, and (e) standard root/head bones required by preview tools `[confirmed in game]`. Pruning unused bones routinely drops a heavy coat from `~290` down to `< 235`. If still `> 255`, ask the user before splitting across two slots `[measured]`.

8. **Check the 65,535-vertex per-piece budget.**
   When binary-cutting with 16-bit index writers, ensure neither `body` nor the removable piece exceeds `65,535` vertices. If `body` overflows, shift an always-on sub-group or secondary accessory into an unused slot `[measured]`.

9. **Assign unique physics IDs inside each piece.**
   Allocate clean disjoint ID blocks per piece (e.g., `body: 300+`, `arm: 350+`, `wst: 380+`, `leg: 460+`), keeping intentional chainless follow bones equal to their `body` target ID `[confirmed in game]`.

10. **Build or copy the piece's `.ccl` collision file.**
    Remember `.ccl` shapes only collide with chains in the **same piece**. Preserve original capsule ordering when copying, verify `colShape=257` on colliding CTC nodes (`cece8258/mhwi-modding (MIT)` Case 10), and verify `>= 0.5 cm` rest clearance after accounting for `node_colRadius` `[confirmed in game]`.

11. **Handle empty pieces cleanly.**
    If moving a garment leaves a piece with zero visible meshes, insert a 3-vertex ~2.4 cm triangle weighted to `MhBone_002`/`001` tucked 3 cm inside the torso (`cece8258/mhwi-modding (MIT)` Case 13/14) so export succeeds and vanilla meshes never bleed through `[confirmed in game]`.

12. **Tune coat follow values separately (after split passes).**
    Never leave a mini-skirt's negative front follow (`-0.10`) on open coat panels — set **`TransForce = +0.15` front / `+0.30` sides** and keep heavier cloth gravity (see `mhw-physics` [`values.md`](../../mhw-physics/reference/values.md)) `[confirmed in game]`. When converting 4-weight to 8-weight `.mod3` vertices, place the 4th weight in byte slot 3 (not the implicit 8th) and normalize sums `[confirmed in game]`.

13. **Validate, re-slot, and test.**
    - Run `python ../../../scripts/mod_verify.py <mod.zip>` (zero errors, zero missing `.tex`, zero unintended ID collisions).
    - Relocate to the target armor slot via [`../../../scripts/slot_relocate.py`](../../../scripts/slot_relocate.py) (byte-identical renames + neutralized `.evhl` + blank `.ctc`/`.ccl` blockers).
    - Verify visually: full look matches original (`0 px` / `0.00 cm`), hidden look (`no_arm`/`no_wst`/`no_leg`) is clean with backface culling on, and posed arms-up / run / roll close-ups show zero under-arm seams or floating buttons `[measured]`.
    - Test in game: full armor set equipped, then Invisible Armor in the toggled slot, checking idle, sprint, roll, and combat stances.
