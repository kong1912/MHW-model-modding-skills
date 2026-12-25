---
name: mhw-faces
description: "Building, rigging, and troubleshooting faces on Monster Hunter World: Iceborne character mods — HelmFace delivery, shared pl_face.lmt expression packs, rigid facial subtree alignment, shape-key-to-bone eyelid/jaw conversion (MMD/PMX and Unreal/stylized models), closed-eye lash shaping, sclera poke-through fixes, teeth/mouth/blush/eye-alpha handling, and multi-expression verification. Use when building, porting, fixing, or evaluating any character face, eyes, eyelids, lashes, mouth, or blush."
---

# MHW Faces

Tags: `[confirmed in game]` verified live in Monster Hunter World: Iceborne; `[measured]` measured in binary files, meshes, or renders; `[untested]` inferred or documented from external sources without live verification.
Paths use universal placeholders: `<MHW_DIR>`, `<WORKSPACE>`, `<UNPACKED_CHUNKS>`, `<MODS_CACHE>`.
Detailed numbers and case history: [reference/face-values.md](reference/face-values.md), [reference/face-cases.md](reference/face-cases.md). **Models that bring their own face shapes (game rips, MMD, VRM): read [reference/shape-key-faces.md](reference/shape-key-faces.md) first**; it plays the author's shapes through a plugin instead of fitting lid and lip bones.
Related skills: [mhw-textures-paint](../mhw-textures-paint/SKILL.md) (eye/lash texture formats, blush painting, glow, outlines), [mhw-file-formats](../mhw-file-formats/SKILL.md) (`mod3`/`lmt`/`evhl` layouts), [mhw-physics](../mhw-physics/SKILL.md) (bangs over the face), [mhw-troubleshooting](../mhw-troubleshooting/SKILL.md) (symptom table), [mhw-mod-workflow](../mhw-mod-workflow/SKILL.md) (review and packaging).
Blender add-on guides: [Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) (`mhwi.preprocess_model`, `mhwi.add_facial_bones`, `mhw.mmd_face_weights`), [MHW Anim Tools](../mhw-toolchain/reference/addons/mhw-anim-tools.md) (`pl_face.lmt` inspection/export, Blender 4.5 LTS), [MHW-FreeKinetics](../mhw-toolchain/reference/addons/mhw-freekinetics.md) (`pl_face.lmt` authoring, Blender 4.3–4.4).

## 1. HelmFace Architecture and Delivery

1. **HelmFace delivery**: Export the custom face/head mesh as the armor slot's `helm` file (`f_helm<NNN>_<NNNN>.mod3`) built on the vanilla 132-bone hunter face armature with `MhBone_003` (neck) at local origin `(0, 0, 0)` `[confirmed in game]`.
2. **Slot packaging**: Pair the helm `.mod3` with a neutralized target `.evhl` (`0x0C` face scale `(1.0, 1.0, 1.0)`, `0x26` flag `1` — see `../../scripts/evhl_neutralize.py`) and blank helm `.ctc`/`.ccl` files so vanilla helm physics never bleed through. Use `../../scripts/slot_relocate.py` to port a working HelmFace character byte-identically to another armor slot `[confirmed in game]`.
3. **In-game prerequisites** (bone-driven faces; shape-key faces need the plugin instead of the animation pack): Enable **HelmFace**, **PartPhysics**, and a strong-lid **face animation pack** (`pl_face.lmt`); set hunter face to **Preset 7**; equip the target armor helm; and enable only one mod per armor slot at a time `[confirmed in game]`.
4. **Core facial bone map**:
   - Body anchors: `MhBone_002` (chest), `MhBone_003` (neck, origin), `MhBone_004` (head)
   - Eye sockets: `MhBone_314` (character's left) / `MhBone_327` (character's right)
   - Eye rotation pivots: `MhBone_315` (L) / `MhBone_328` (R)
   - Upper eyelids: `MhBone_321` (L) / `MhBone_334` (R)
   - Lower eyelids: `MhBone_325` (L) / `MhBone_338` (R)
   - Mouth (under `MhBone_373`): upper `379–383` (center `381`), lower `386–390` (center `388`), corners `384`/`385`
   - Eyebrows (under static `MhBone_418`): `305–313` `[measured]`

## 2. First Diagnostic Check: Which Face Animation Pack Is Active?

- Gameplay facial animation is driven by `nativePC/pl/common/face_mot/pl_face.lmt`.
- Vanilla `pl_face.lmt` moves upper eyelids only `~0.91 cm`, so large anime/stylized eyes close only `~15%`. A strong-lid expression pack (`~2x` travel, `~9.47 cm` full track) is required for full blinks `[confirmed in game]`.
- Before tuning any eyelid weights, verify that the expression pack is installed and enabled in `<MODS_CACHE>` — multiple wasted blink rebuilds happen when the pack is accidentally disabled `[confirmed in game]`.
- Never enable two mods that both replace `pl_face.lmt` at the same time `[measured]`.
- Ship only gameplay `pl_face.lmt` in expression packs (omit cutscene LMTs). Note that replacing `pl_face.lmt` affects all hunter faces globally, so vanilla realistic faces blink slightly deeper while it is active `[confirmed in game]`.
- **Inspecting or editing `pl_face.lmt`**: Use **MHW Anim Tools** (`mhw_anim_tools.inspect_lmt`, `import_selected_lmt_action`, `export_source_lmt` on Blender 4.5 LTS — see [mhw-anim-tools.md](../mhw-toolchain/reference/addons/mhw-anim-tools.md)) for source-backed entry inspection/round-trip edits, or **MHW-FreeKinetics** (`freehk.import_lmt`, `freehk.export_selected_to_file` on Blender 4.3–4.4 — see [mhw-freekinetics.md](../mhw-toolchain/reference/addons/mhw-freekinetics.md)) for node-tree authoring.

## 3. Engine Capabilities and the Rigid Facial Subtree Rule

| Constraint | Measured Behavior | Tag |
|---|---|---|
| Eyelid motion type | Game eyelids only **translate** up/down; MMD/stylized lashes that fold or curl inward during a blink cannot fold in game | `[measured]` |
| Lower-lid travel asymmetry | Vanilla blink (entry 69) lifts left `0.313 cm` vs right `0.163 cm`; always equalize lower-lid weights symmetrically | `[confirmed in game]` |
| Effective in-game blink share | Live gameplay exhibits `~0.75` of the strong pack's full blink track (`EB_GAME = 0.75` matches screenshots) | `[measured]` |
| Lip travel caps | Lower lip max `2.3 cm`, upper lip max `0.6 cm`, mouth corners `0.8 cm` (vertex weights cap at `1.0`) | `[measured]` |
| HelmFace / Ciri slot scaling | HelmFace/Ciri slots move lids farther (`lid_travel_scale = 1.5`, shrinking lid weights by `1/1.5`) and render eyes `~12%` larger (`eye_scale ≈ 0.89` if needed) | `[confirmed in game]` |

### Mandatory Rigid Facial Subtree Alignment `[confirmed in game]`

When fitting the 132-bone HelmFace reference armature to a custom character's head:
1. Compute `d_head = (target_head - target_neck) - ref_arm["MhBone_004"].head`.
2. Translate `MhBone_004` **and every descendant bone in its subtree rigidly by `d_head`** (recursive `head += d_head; tail += d_head`). Also translate `MhBone_002` to `target_chest - target_neck`.
3. Never move individual eyelid or mouth bones freely without preserving their `LMT_REST` local offsets relative to `MhBone_004` / `MhBone_314` / `MhBone_327` — breaking `LMT_REST` offsets causes stretched eyes and torn lids in game.
4. Assert local offsets in MHW coordinates `(X, Y=up, Z=front)` in cm after editing: `314 -> 321 ≈ (0.242, 0.342, 2.806) cm` (tolerance `< 0.02 cm`) and `314 -> 315 Z ≈ 1.31 cm` (tolerance `< 0.05 cm`) `[confirmed in game]`.

### Bake World Transforms Before Editing Face Vertices `[confirmed in game]`

On preprocessed MMD/PMX or imported FBX/UE meshes that carry non-identity `matrix_world` transforms (from scaling or grounding), bake `(mw @ v.co) - neck` into **both** the base mesh vertices **and every shape key block**, clear parent/modifiers, and reset `matrix_world = Identity` before reading shape-key deltas or pushing sclera vertices.

## 4. Porting Faces from MMD/PMX and Unreal Engine / Stylized Rigs

### A. MMD / PMX Rig and Face Recovery `[confirmed in game]`
- **Preserve original smooth normals**: Restore per-vertex PMX normals (`normals_split_custom_set_from_vertices` with smooth shading enabled) to prevent hard centerline face seams. Anime custom face normals are a style asset — see [mhw-textures-paint](../mhw-textures-paint/SKILL.md) (credit `cece8258/mhwi-modding (MIT)` for flat-face normal smoothness metrics).
- **Eliminate sclera poke-through (white dots in pupils)**: Push **only** the eye-white (sclera) mesh vertices back `+3.0 mm` (`+Y` in Blender, into the head) on both base mesh and shape keys, leaving the iris and highlight meshes completely untouched `[confirmed in game]`.
- **Keep eyebrows rigid**: Weight thin anime eyebrows 100% to `MhBone_004`; weighting them to `305–313` bends them into cups/kinks during game expressions `[confirmed in game]`.
- **Fix floating legs / broken PMX root grounding**: Run **Modding Toolkit**'s `bpy.ops.mhwi.preprocess_model(male=False)` ([mhw-modding-toolkit.md](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)), which converts MMD A-pose -> T-pose, imports the official bundled 86-bone `f_mesh.mod3` preserving mandatory IK/grounding bones `MhBone_247..254`, and grounds shoe soles by `SOLE_OFFSET_Z = 1.0468 m` (`Z ≈ -1.046 m` in MHW Blender space); then snap leg bones `MhBone_014..021` plus helpers `074..077`, `084..085` onto the PMX leg joints (propagating movement to children) `[confirmed in game]`.
- **Grafting vanilla facial bones / shape-key weights**: **Modding Toolkit** also provides `bpy.ops.mhwi.add_facial_bones('EXEC_DEFAULT', target_armature=..., reference_character='f_face000.fbx')` (grafts vanilla MHWI facial bones onto `MhBone_004` while aligning spine->head via `POS_ONLY` so local facial offsets stay intact), `mhw.mmd_face_weights` / `mhw.sk_to_weights`, and `mhw.cylindrical_face_normals` ([mhw-modding-toolkit.md](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)).

### B. Unreal Engine / Stylized (Fortnite-Style) Model and Face Porting `[confirmed in game]`
1. **Capture facial shape-key deltas before T-pose baking**: Store `kb.data[i].co - basis[i].co` for `L_blink_pose`, `R_blink_pose`, `jaw_open_pose` (and optional smile keys) **before** clearing shape keys and applying the Armature modifier for A-pose -> MHW T-pose conversion (arms horizontal along `±X`, palms flat facing `-Z`, fingers straightened, legs vertical along `-Z`, feet forward along `-Y`). Because the head does not rotate, the saved deltas remain exact `[confirmed in game]`.
2. **Ground and re-attach shape keys**: Shift mesh vertices and armature edit bones along `Z` so shoe soles sit at `Z = -1.046 m`, then rebuild `Basis` and re-add the saved facial shape keys at `v.co + delta` `[confirmed in game]`.
3. **Eye pivots and iris weighting**: Align `MhBone_315`/`328` to `L_eye`/`R_eye` relative to `neck = (0, 0, 0)`. Weight iris vertices 100% to `MhBone_315` (`x >= 0`) and `MhBone_328` (`x < 0`).
4. **Shape-key-to-bone eyelid conversion with lower-lid deficit transfer**:
   - Use calibrated travel divisors: `T_UP = 0.04735 * 1.5` (L), `0.04749 * 1.5` (R); **evened** `T_LO = 0.00313 * 1.5` (both L and R) `[confirmed in game]`.
   - Bin face vertices into `5 mm` `|x|` columns (`|x| >= 1 cm`), recording max upward lower-lid rise `rise_col[c]` and max downward upper-lid drop `drop_col[c]` from the blink shape key.
   - For lower-lid vertices (`dz > 0.05 mm`): `w_lo = min(1.0, dz / T_LO)`.
   - For upper-lid vertices (`dz < -0.05 mm`): compute the column deficit `deficit = max(0.0, rise_col[c] - T_LO)` and transfer `extra = deficit * (-dz) / drop_col[c]`, setting `w_up = min(1.0, (-dz + extra) / T_UP)`. This guarantees full eye closure despite the engine's tiny lower-lid lift `[confirmed in game]`.
5. **Jaw/mouth conversion**: Restrict strictly below `eye_z - 2 cm`. From `jaw_open_pose` delta `jd`:
   - Lower teeth / tongue / lower lip (`jd.z < -1 mm`) -> `MhBone_388 = min(1.0, -jd.z / 0.023)`.
   - Upper lip (`jd.z > 0.5 mm`, excluding upper teeth) -> `MhBone_381 = min(0.8, jd.z / 0.006)`.
   - Blend remaining weight `1.0 - sum(facial)` into base `MhBone_002`/`003`/`004`, keep top 4 weights per vertex, and normalize `[confirmed in game]`.
   - **Never weight the mouth-corner bones `MhBone_384`/`385`** use only `381` and `388` (as working HelmFace faces do), with the rest on the head. The other lip-row bones (`379`/`380`/`382`/`383`/`386`/`387`/`389`/`390`) are untested on our faces `[untested]`. Automatic face-weight tools can add corner weights (the Modding Toolkit's `mhw.mmd_face_weights` gave `0.6` on `384`/`385`), so check the exported helm and fold any corner weights into `MhBone_004`. In the cutscene face clips sampled (`event/*/mot/pl000*_face.lmt`, 8 files) the corners move about `2x` as far as gameplay (`1.8 cm` vs `0.8 cm`): a corner-weighted mouth looked fine in gameplay but threw a dark-red flap of the mouth interior out across the face in cutscenes; removing the corner weights fixed it `[confirmed in game]`.

## 5. Verified Face Fix Recipes

Always modify weights or minimal vertices on the face `.mod3` only; never distort the author's rest facial shapes for an unrelated goal.

| Problem | Fix Method | Tag |
|---|---|---|
| Closed eye shows zigzag / protruding lash spikes (MMD folding lashes) | Clamp folded lash vertices into the visible closed lash band (`lash_sink` only — do **not** sink lid skin) | `[confirmed in game]` |
| Closed eye collapses to a thin broken line on thick spiky lashes | Re-target upper lash weights onto one smooth closed arc with MMD closed-band thickness (`max 7 mm`, `lash_arc`) | `[confirmed in game]` |
| Ghost crease line or outer lash spike above closed eye | Set upper-lash weight directly from `author_blink_dz / game_travel`; snap painted crease patch to arc top | `[confirmed in game]` |
| One eye closes narrower in smiles / guild-card expressions | Equalize left/right lower-lid weights using symmetric `T_LO = 0.00313 * scale` | `[confirmed in game]` |
| Subtle residual left/right blink asymmetry | Mirror left eyelid weights onto right side (verify no hidden interior face flap gets dragged across the eye) | `[confirmed in game]` |
| Shape-key face (plugin): eyes do not close, or iris shows through closed lids | Two causes, slider or closed shape: [reference/shape-key-faces.md](reference/shape-key-faces.md) §4 | `[confirmed in game]` |
| Eyes close too little or over-close | Scale upper-lid bone weights (`321`, `334`) by factor `K` in place (head `MhBone_004` takes the remainder) — first verify `pl_face.lmt` is active | `[measured]` |
| White dot or diamond over iris when eyes turn | Eye-white sclera sits `0.3–1.0 mm` behind bowl-shaped iris; push **only sclera** vertices back `+3.0 mm` (`+Y` Blender) | `[confirmed in game]` |
| Fangs hidden behind upper lip or poking through cheeks | Narrow and lower upper teeth (`sx = 0.7`, `dz = +0.006 m`) on teeth moving with mouth-open morph | `[confirmed in game]` |
| Character looks angry at rest (mouth corners below center) | Bake author's corner-up morph (`口角上げ`) at `0.7x` into rest shape | `[confirmed in game]` |
| Always-on cheek blush desired | Bake author's blush overlay/morph softly into face albedo (blurred soft upper edge, e.g. `face + (blush - face) / 3`) | `[confirmed in game]` |
| Dark ring / shadow bar above eyelid | Lash material glow (`3.5`) reads dark beside face skin (`5.5`), or author painted a lid-shadow band on lashes; raise lash glow to `5.5` or zero that band's alpha | `[confirmed in game]` |
| Solid grey horizontal bar cutting off the upper iris (ZZZ / Hoyoverse FBX) | Source eye mesh includes separate curved upper-eyelid shadow overlay strips (~1 mm in front of the iris) meant for translucent `multiply` blending; MHW's opaque `PL_Mt` draws them solid grey and hides upper eye highlights. Delete those shadow-strip mesh islands before export | `[confirmed in game]` |
| Speckles / dots on eyes, lids, or mouth with DLSS off | Soft alpha (`1..254`) dithers without TAA/DLSS; convert to format 9 hard alpha (`0.5` cut per mip) or bake soft eye-shade into opaque skin (see [mhw-textures-paint](../mhw-textures-paint/SKILL.md)) | `[confirmed in game]` |

## 6. Face Diagnostic and Verification Procedure

1. **Confirm environment**: Verify active `pl_face.lmt`, HelmFace, PartPhysics, hunter Preset 7, and no duplicate mods for the same armor slot.
2. **Reproduce offline with real LMT poses**: Pose the face `.mod3` in headless Blender (`blender -b`) using real `pl_face.lmt` keyframes at game travel (`~0.75x`). **Reset every posed bone between entries** so poses never stack `[measured]`.
3. **Isolate uncertain causes**: If a mystery artifact/dot appears, build a quick **color-diagnosis test** pointing every face material to a distinct flat solid color — the dot's color immediately proves which mesh caused it `[confirmed in game]`.
4. **Change one variable at a time**: Swap only the face `.mod3` (or single texture) into the working package for clean A/B comparison `[confirmed in game]`.
5. **Verify every expression family** (close-up, both eyes, before and after):
   - **Cutscenes are a separate check**: gameplay expressions passing does not prove cutscenes. Cutscene face clips (`event/*/mot/pl000*_face.lmt`) drive the mouth bones further than `pl_face.lmt` (lower lip `3.6 cm` vs `2.3 cm`, corners `1.8 cm` vs `0.8 cm`); test at least one story or canteen-meal cutscene in game before calling a new face done `[confirmed in game]`.
   - Rest, half blink, full blink, sleep (entry `50`), smiles (`470`, `471`, `472`), guild card expressions (`400`, `401`, `402`, `410`).
   - For **any mouth edit**, also check puckers (`431`, `471`) plus entries `52` and `68` — fixes that look clean on smile `470` / open `503` can tear on puckers `[confirmed in game]`.
   - Measure per-side lid gaps and closed lash-band thickness (`2.5 mm` columns) rather than eyeballing a single frame `[measured]`.

## 7. Material Rules, Proven Dead Ends, and Open Gaps

- **Face material flags**: Use solid flag `80700400` for face skin, hard-alpha lashes, and opaque iris. Uniform soft overlays over skin or eyes create see-through holes in game `[confirmed in game]`. A dedicated soft-alpha iris highlight layer may remain on `00700406` as its own material; never hard-cut soft iris highlights (they turn into harsh white bars) — instead composite soft iris rims over opaque sclera `[confirmed in game]`.
- **Keep the shared `pl_face.lmt` standardized**: Fix individual eye closure issues in each character's face weights rather than weakening the shared expression pack `[confirmed in game]`.
- **Proven dead ends — do not repeat**:
  - Fading the lower-lip weight with depth inside the mouth (to keep a deep mouth interior from swinging out) did not stop the cutscene mouth flap; the corner-bone weights were the cause `[confirmed in game]`.
  - Multi-bone per-character lip/corner weight fitting (12-bone lips, corner gains) tears on pucker expressions `[confirmed in game]`.
  - Weighting thin anime eyebrows to `305–313` bends them into cups/kinks and drops them onto lashes `[confirmed in game]`.
  - Flattening the iris, removing highlight meshes, or swapping iris RMT does **not** fix sclera white-dot poke-through `[confirmed in game]`.
  - Sinking lid skin along with lashes (`lash_sink_skin`) collapses the closed eye into an overly thin seam `[measured]`.
- **Open gaps**:
  - No single LMT entry is universally labeled "angry"; pick the matching squint/angry entry from the reported animation (e.g. entry `33`) `[measured]`.
  - VRM-converted models with unusually shallow blink morphs can hide the iris at half-blink if lid weights are not re-calibrated `[measured]`.
