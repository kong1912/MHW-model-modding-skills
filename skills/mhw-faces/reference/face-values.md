# Face Values, Offsets, and Settings

Evidence tags as in [SKILL.md](../SKILL.md): `[confirmed in game]`, `[measured]`, `[untested]`.

## 1. Vanilla Hunter / HelmFace Rig and Lid Travel

| Item | Value | Tag |
|---|---|---|
| Neck origin (`MhBone_003`) | Local `(0, 0, 0)` in `f_helm*.mod3` | `[measured]` |
| Upper lid joints | `MhBone_321` (character's left), `MhBone_334` (character's right) | `[measured]` |
| Lower lid joints | `MhBone_325` (L), `MhBone_338` (R) | `[measured]` |
| Eye sockets / rotation joints | Sockets `314` (L) / `327` (R); eye pivots `315` (L) / `328` (R) — pivot sits `~1.9 cm` **in front** of the iris, so eye turns dip the iris backward toward the sclera | `[measured]` |
| Verified `LMT_REST` local offsets (MHW cm: X, Y=up, Z=front) | `314 -> 321`: `(0.242, 0.342, 2.806) cm` (tol `< 0.02 cm`); `314 -> 315`: `Z ≈ 1.31 cm` (tol `< 0.05 cm`) | `[confirmed in game]` |
| Raw lid joint travel (rest -> blink entry 69) | Upper: `0.04735 m` (L) / `0.04749 m` (R); Lower: `0.00313 m` (L) / `0.00163 m` (R) (asymmetric in vanilla) | `[measured]` |
| Calibrated HelmFace / Ciri divisors (`x1.5` scale, evened lower) | `T_UP = 0.04735 * 1.5` (L) / `0.04749 * 1.5` (R); `T_LO = 0.00313 * 1.5` (both L and R) | `[confirmed in game]` |
| Upper-lid full close travel across LMT packs | Vanilla `0.91 cm`; original anime pack `3.51 cm`; strong 2x pack `9.47 cm`; medium test `4.74 cm` | `[measured]` |
| Effective in-game share of strong-pack travel | `~0.75` (`EB_GAME = 0.75` matches live screenshots) | `[measured]` |
| Mouth rig | 12 bones under `MhBone_373`: upper `379–383` (center `381`), lower `386–390` (center `388`), corners `384`/`385`; production builds weight only `381`/`388` | `[measured]` |
| Lip travel caps in `pl_face.lmt` | Lower lip max `2.3 cm`, upper lip max `0.6 cm`, corners max `0.8 cm` | `[measured]` |
| Eyebrow rig | `MhBone_305–313` (forehead `300–304`) under static `418`; game moves them up to `~4 cm` (keep anime brows rigid on `MhBone_004`) | `[measured]` |
| Key `pl_face.lmt` expression entries | Sleep `50`; full blink `69`; pucker / stress checks `52`, `68`, `431`, `471`; Guild Card expressions `400+` (`400–402`, `410`, smiles `470–472`); squint/angry sample `33` | `[measured]` |

## 2. Proven Face Build Parameters

| Parameter / Operation | Effect | Typical Verified Value | Tag |
|---|---|---|---|
| `lid_travel_scale` | Divides computed eyelid weights by `k` to match HelmFace/Ciri slot amplification | `1.5` (standard); `1.25`, `1.875`, or `2.0` on atypical eye sizes | `[confirmed in game]` |
| `eye_scale` | Shrinks eye region around each iris center (100% iris, falloff on sclera/lashes/lid skin) to counter slot enlargement | `0.89` when eyes appear oversized | `[confirmed in game]` |
| Lower-lid column deficit transfer | Bins `|x| >= 1 cm` in `5 mm` steps; transfers `max(0, rise_col - T_LO)` proportionally onto upper lid (`321`/`334`) | `BIN = 0.005 m` | `[confirmed in game]` |
| `lash_sink` | Clamps folded lash spikes into the visible closed lash band without sinking lid skin | `lash_sink` only (never sink lid skin) | `[confirmed in game]` |
| `lash_arc` | Maps thick spiky upper lashes onto one smooth closed arc | Band thickness cap `<= 7 mm` | `[confirmed in game]` |
| Sclera setback | Moves **only** eye-white sclera vertices back into the head (base mesh + all shape keys); iris & highlights untouched | `+3.0 mm` (`+Y` in Blender) | `[confirmed in game]` |
| `teeth_fit` | Narrows and lowers upper teeth vertices (those moving in open-mouth morph) so fangs stay visible without poking cheeks | `sx = 0.7`, `dz = +0.006 m` | `[confirmed in game]` |
| Rest smile bake | Bakes author's corner-up morph (`口角上げ`) into rest mesh to fix resting angry mouth | `0.7x` morph weight | `[confirmed in game]` |
| Always-on blush bake | Softly blends author blush overlay into face albedo with blurred upper edge | `face + (blush - face) / 3` | `[confirmed in game]` |
| Grounding Z height | Shoe soles aligned to MHW female ground plane (keeps `MhBone_247..254` IK feet planted) | `Z = -1.046 m` (Blender world) | `[confirmed in game]` |
| Multi-bone mouth/brow fits | Per-character 12-bone lip, corner, or brow weight fitting | **Do not use** — tears on puckers / kinks brows | `[confirmed in game]` |

## 3. Rigid Subtree Alignment Check (Reference Snippet)

Verify `LMT_REST` preservation in Blender immediately after moving `MhBone_004` onto a custom character's head:

```python
# In EDIT mode on the imported 132-bone HelmFace armature:
def move_subtree(bone, delta):
    bone.head += delta
    bone.tail += delta
    for child in bone.children:
        move_subtree(child, delta)

d_head = (target_head - target_neck) - eb["MhBone_004"].head
move_subtree(eb["MhBone_004"], d_head)

# In OBJECT mode, assert MHW (X, Y=up, Z=front) cm offsets:
def rel_cm(arm, child_bn, parent_bn):
    v = arm.data.bones[child_bn].head_local - arm.data.bones[parent_bn].head_local
    return (v.x * 100.0, v.z * 100.0, -v.y * 100.0)

r321 = rel_cm(farm, "MhBone_321", "MhBone_314")
r315 = rel_cm(farm, "MhBone_315", "MhBone_314")
assert abs(r321[0] - 0.242) < 0.02 and abs(r321[1] - 0.342) < 0.02 and abs(r321[2] - 2.806) < 0.02
assert abs(r315[2] - 1.31) < 0.05
```

## 4. Material Flags and Glow on Face Parts

| Material | `.mrl3` Flag (`+0x18`) | `fEmissiveMapFactor` | Notes | Tag |
|---|---|---|---|---|
| Face skin | `80700400` (solid) | `5.5` | `BaseMapFactor = 0.3` | `[confirmed in game]` |
| Lashes (format 9, hard alpha) | `80700400` (solid) | `3.5` default (`5.5` if upper lid band reads dark) | Hard alpha cut `0.5` per mip | `[confirmed in game]` |
| Iris (opaque) | `80700400` (solid) | `3.5–5.5` | Composite soft iris rim over eye white if needed | `[confirmed in game]` |
| Dedicated soft highlight layer | `00700406` (overlay) | Match iris | Own material only; never hard-cut soft highlights | `[measured]` |
| Face outline shell (`OutHead`) | `80700400` (solid) | `3.5` (cloth template) | `Mod3_Mesh_ShadowFlag = 17` (no shadow casting); exclude eyelids/sockets/mouth | `[confirmed in game]` |

See [mhw-textures-paint/reference/formats-glow.md](../../mhw-textures-paint/reference/formats-glow.md) and [mhw-textures-paint/reference/outlines-cel-shading.md](../../mhw-textures-paint/reference/outlines-cel-shading.md) for full `.tex`/`.mrl3` details.

## 5. Offline Measurement and Verification Methods

- **Multi-expression render sheet**: Pose the helm `.mod3` in headless Blender (`blender -b`) from `pl_face.lmt` entries (`rest`, `half blink`, `full blink`, `50`, `470–472`, `400–402`, `410`, plus `52`, `68`, `431` for mouth edits) scaled by `EB_GAME = 0.75`. Reset all bone poses between frames.
- **Closed-band column measurement**: Bin closed upper-lash vertices into `2.5 mm` horizontal columns and measure vertical band thickness (`mm`) per column to catch hidden spikes or collapsed `0 mm` gaps.
- **Per-side lid gap measurement**: Measure open vertical clearance between upper and lower lids on L vs R across smiles and guild-card poses to verify mirror symmetry.
- **Dithered no-AA eye preview**: Render with simulated stipple alpha dither and no anti-aliasing to reveal DLSS-off speckles before packaging.
- **Color-diagnosis isolation zip**: Temporarily point each face material to a distinct solid color (red/green/blue/yellow) to identify which mesh is poking through in game.

## 6. Third-Party HelmFace Anatomy (Comparison Reference)

Measured on external community HelmFace mods for comparison `[measured]`:
- Keeps the vanilla face-bone layout translated rigidly (eye span `6.15 cm`, eye-to-jaw `6.8 cm`), sometimes raised `+2.86 cm` relative to `MhBone_004`.
- Some external mods paint eyes on flat islands weighted to head + `~0.4` upper lid without eye-bone rotation, hiding alternate expression islands `4 cm` inside the head.
- Whole head including back of skull resides in the `helm` mesh while hair and hat reside in `body` with dedicated `300–399` physics bones.
- Body neck skin can extend `~9.75 cm` above the neck joint under the head shell (`~6 cm` overlap) compared to standard `~2.6 cm` overlap.
- Still requires a strong-lid `pl_face.lmt` expression pack for proper blinking.
