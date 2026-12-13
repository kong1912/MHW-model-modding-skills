# 3D Cel-Shaded / Anime Inverted-Hull Outlines

Complete verified guide for building crisp, crack-free, physics-locked 3D anime/cel-shaded outlines in Monster Hunter World: Iceborne.
Combines the tinted dark-ink stylized pipeline `[confirmed in game]` and the flat-black dead-slot shell approach from `cece8258/mhwi-modding (MIT)` (`O1`, `O2`, `mhwi-mod-anatomy §4.8`) `[confirmed in game]`.
Related add-on references: [Modding Toolkit](../../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) (`mhw.create_outline`, `mhw.reset_face_normals`, `mhw.cylindrical_face_normals`, `mhwi.mrl3_gen_process`) and [MHW Model Editor](../../mhw-toolchain/reference/addons/mhw-model-editor.md) (`mhw_mod3.bake_normal_to_vertex_color`, `mhw_mrl3.add_preset_material` / `replace_string`, bundled `default_tex/` & hash/property dicts).

## 1. How Inverted-Hull Outlines Work in MHW

MHW has no native post-process screen-space anime outline pass, so 3D outlines use the **inverted-hull** technique:
1. Duplicate target mesh surfaces into dedicated outline shells.
2. Push each vertex outward along a **smooth welded normal** by a small thickness (`1.0–1.9 mm`).
3. **Flip triangle winding** (`flip_normals`) so front faces point inward.
4. Render the outline material with **single-sided backface culling** so camera-facing shell polygons disappear, leaving only the silhouette rim behind the base mesh `[confirmed in game]`.

Unit conversion: `1 Blender meter = 100 mod3 cm` -> `1.5 mm = 0.0015 m = 0.15 mod3 units` `[measured]`.

## 2. Smooth Position-Welded Normals (Preventing Seam Cracks) `[confirmed in game]`

Pushing vertices along Blender's raw `v.normal` tears open visible cracks along UV seams, hard edges, and material borders because duplicate seam vertices carry slightly different normals.

### Verified Smooth-Normal Algorithm
1. Quantize every vertex coordinate onto a `0.05 mm` grid:
   `pos_key = (round(v.co.x * 20000), round(v.co.y * 20000), round(v.co.z * 20000))`
2. Loop over all polygons (skipping excluded alpha-card materials such as `FlyawayHair`) and accumulate area-weighted face normals `wn = p.normal * max(p.area, 1e-8)` into:
   - `v_local_n[vi]` (per-vertex local normal), and
   - `pos_face_normals[pos_key]` (all polygon normals meeting at that 3D position).
3. For each vertex `vi`, normalize `ln = v_local_n[vi]`, then sum all `wn` in `pos_face_normals[pos_key]` whose direction agrees (`wn.normalized().dot(ln) > -0.25`). The `-0.25` dot guard prevents opposing sides of thin double-sided cloth flaps from canceling each other out to zero!
4. Normalize the accumulated vector to produce `smooth_n[vi]`.

### Shape-Key Synchronization Trap `[confirmed in game]`
When a mesh carries shape keys (facial blink/jaw morphs), Blender's evaluated mesh and exporter read the active shape-key block rather than raw `mesh.vertices`. Always add `delta = smooth_n[vi] * thickness` to **both** `mesh.vertices[vi].co` **and every shape-key block** (`for kb in mesh.shape_keys.key_blocks: kb.data[vi].co += delta`) (also verified in `cece8258/mhwi-modding (MIT)` `O1`).

## 3. Surface-Graded Outline Thicknesses `[confirmed in game]`

Assign outline thickness per surface material and average thicknesses on shared boundary vertices so transitions stay smooth:

| Surface / Zone | Thickness (m) | Thickness (mm / mod3) | Purpose | Tag |
|---|---|---|---|---|
| Cloth & Hair (stylized / anime) | `0.0018 – 0.0019` | `1.8 – 1.9 mm` (`0.18–0.19`) | Bold readable silhouette at combat camera distance | `[confirmed in game]` |
| Hat / Rigid Headgear | `0.0018` | `1.8 mm` (`0.18`) | Matches hair contour weight | `[confirmed in game]` |
| Skin (limbs, torso, neck) | `0.0015` | `1.5 mm` (`0.15`) | Clean body contour without bulking limbs | `[confirmed in game]` |
| Face / Jawline contour | `0.0013` | `1.3 mm` (`0.13`) | Delicate facial silhouette | `[confirmed in game]` |
| Fingers (`thumb_`/`index_`/`middle_`/`ring_`/`pinky_` weight `> 0.25`) | `0.0010` | `1.0 mm` (`0.10`) | Prevents thick merged "sausage fingers" | `[confirmed in game]` |
| Delicate hair-only flat-black shell (`cece8258/mhwi-modding (MIT)`) | `0.0010` | `1.0 mm` (`0.10`) | Fine anime hair-strand outline | `[confirmed in game]` |

## 4. Mandatory Exclusion Zones `[confirmed in game]`

Excluding interior facial details and thin overlapping cards is essential — without exclusions, outlines blacken eyes, smear across blinks, create dark blobs on noses/mouths, or engulf flush accessories.

### A. Face Exclusions (on `helm` piece)
Skip any polygon containing a vertex matching **any** of the following:
1. **Blink / eyelid morph vertices**: `|(blink_key[i].co - basis[i].co)| > 0.00015 m` (`0.15 mm`) — prevents outline shells from lagging or smudging across closed eyes.
2. **Eye-socket proximity**: distance `< 0.032 m` (`3.2 cm`) from `L_eye` or `R_eye` bone head AND forward-facing (`smooth_n[i].y < -0.15` in Blender `-Y` forward).
3. **Frontal nose & mouth zone**: `|v.co.x| < 0.030 m`, `(eye_z - 0.060) < v.co.z < (eye_z + 0.008)`, `v.co.y < (eye_y + 0.015)`, AND `smooth_n[i].y < -0.30`.
4. **Mouth interior & jaw-open inner lips**: vertices weighted `> 0.25` to `teeth_lower`, `teeth_upper`, `tongue`, `L_eye`, or `R_eye`, OR `jaw_open_pose` delta `> 0.002 m` inside the mouth box (`|x| < 0.032`, `eye_z - 0.068 < z < eye_z - 0.015`, `y > eye_y - 0.035`).

### B. Hair Cards & Flush Accessories
- **Flyaway / transparent alpha hair cards** (`FlyawayHair`, thin alpha strands): exclude from both normal accumulation and shell creation so transparent cards never turn into opaque dark shells `[confirmed in game]`.
- **Flush-mounted thin accessories** (e.g. a white bow or ribbon sitting `< 0.1 mm` outside hair cards — credit `cece8258/mhwi-modding (MIT)` `O1`): an outer hair outline of `1.0+ mm` covers the flush accessory and turns it completely black. Build a `BVHTree` of the flush accessory and delete any outline polygon with a vertex closer than `EXCLUDE_M = 0.002 m` (`2.0 mm`); in practice this drops only `~1%` of hair outline faces while preserving `99%` of the silhouette `[confirmed in game]`.

## 5. Geometry Flip, Backface Culling, and Shadow Casting `[confirmed in game]`

1. Delete non-selected faces from the duplicated shell object, select all remaining faces, run `bpy.ops.mesh.flip_normals()`, and remove loose vertices/edges.
2. Verify reversed triangle winding and negated vertex normals (negative signed volume vs positive on base mesh).
3. Enable `mat.use_backface_culling = True` in Blender so offline renders accurately preview only the outer rim.
4. **Disable shadow casting on outline shells**: Set `Mod3_Mesh_ShadowFlag = 17` (clears bit 2 from standard `19`) on every outline mesh (and hair mesh) so the expanded hull never casts self-shadowing dark bands across the character's face or body `[confirmed in game]`.

## 6. Material and Texture Recipes (Two Proven Styles)

### Style A: Tinted Dark-Ink Cel-Shaded Outlines (Stylized / Anime) `[confirmed in game]`
Instead of harsh flat black, derive hue-rich dark ink textures (`OutBody`, `OutHair`, `OutHead`) directly from each part's base albedo `CL` (producing warm sepia ink on skin/face and deep colored ink on hair/cloth):

```python
def tinted_dark_ink(cl, scale=0.24, sat_boost=1.25):
    lum = (0.299 * cl[..., 0] + 0.587 * cl[..., 1] + 0.114 * cl[..., 2])[..., None]
    sat = np.clip(lum + (cl - lum) * sat_boost, 0.0, 1.0)
    dark = np.power(np.clip(sat, 1e-4, 1.0), 1.35) * scale
    return np.clip(dark, 0.015, 0.26)
```

- **Per-part ink scaling**: Body/Cloth `scale=0.23, sat_boost=1.25`; Hair/Hat `scale=0.25, sat_boost=1.35`; Head/Face `scale=0.28, sat_boost=1.30` `[confirmed in game]`.
- **Optional inner anime ink lines**: When a stylized source ships a detail linework mask (`*_DFL.png`), blend darkened tinted ink directly into the base `*_BML.tex` (`strength = 0.88` body / `0.90` head; `ink = min(tinted_dark_ink(...), cl * 0.42..0.45)`) to preserve painted nose dots, mouth lines, and collar/pleat ink `[confirmed in game]`.
- **Matte zero-specular `RMT_outline.tex`**: Create a tiny `4×4` RGBA texture with `R = 250` (`0.98` roughness), `G = 0` (`0.0` metallic), `A = 255` and convert to RMT format (`30`) so ink rims never pick up specular shine `[confirmed in game]`.
- **`.mrl3` material setup**: Clone a proven solid cloth `PL_Mt` block with solid flag `80700400` (`+0x18`), assign `*_Outline_BML` to both `tAlbedoMap` and `tEmissiveMap`, assign `RMT_outline` to `tRMTMap`, and keep `tAlbedoBlendMap` bound (prevents snow-white outlines in Hoarfrost Reach) `[confirmed in game]`.

### Style B: Flat-Black Dead-Slot Outline Shell (`cece8258/mhwi-modding (MIT)`) `[confirmed in game]`
When patching an existing `.mrl3` in place without rebuilding the material table:
1. Repurpose an **unused (dead) `PL_Mt` material entry** (assert it is not referenced by the piece's `.mod3`) and patch its `nameHash` (`+4`) to `crc32("Outline_Black") ^ 0xFFFFFFFF`.
2. **Patch the two decisive 56-byte header render-state bytes** (without these, donor entries fail to backface-cull and turn the entire mesh solid black):
   - `surfaceCoef` (`+20`, 2 bytes) = **`00 11`** (replaces common `00 e1`)
   - `alphaCoef` (`+24`, 4 bytes) = **`00 70 04 04`** (replaces `00 70 04 00`)
   - Note: Some Blender MHW plugin versions contain a buggy Python expression for `surfaceCoef[1]` backface culling; patch and verify these raw bytes directly in `.mrl3` `[measured]`.
3. **CB values**: `fBaseMapFactor = (0.2, 0.2, 0.2, 1.0)`, `fEmissiveMapFactor = (1.0, 1.0, 1.0)` (leave all other CB fields unchanged).
4. **Texture slots**: `tAlbedoMap` & `tEmissiveMap` -> `Assets\default_tex\null_black`, `tNormalMap` & `tDetailNormalMap` -> `Assets\default_tex\null_NM`, `tRMTMap` -> `Assets\default_tex\null_RMT`, `tFurMap` -> `Assets\default_tex\noise_LIN`, `tPanoramaMap` -> `Assets\default_tex\null_gray_LIN`, **`tAlbedoBlendMap`** -> keep bound (`snow_Col_CMM`).

## 7. Mandatory Skinning and Physics Lockstep `[confirmed in game]`

- An outline shell MUST share the **exact same vertex weights** as its parent mesh — including all bone remapping, 4-bone limit/normalization, physics chain weights, and **hybrid skirt weight blending** (e.g., upper-hip guard `0.48` tapering to `0.25` front/side hem and `0.05` back hem — see [mhw-physics](../../mhw-physics/SKILL.md)).
- Generate outline shells **before** running bone remapping and hybrid skirt blending, then run the exact same pipeline loop over both main meshes and outline shells in each piece (`body`, `arm`, `wst`, `leg`, `helm`) `[confirmed in game]`.
- Skipping hybrid skirt blending or physics bone remapping on an outline mesh causes the dark hull to visibly detach and float off skirts, ribbons, or hair during rolls and sprints `[confirmed in game]`.

- **Blender Add-on Shortcuts**: For quick prototyping or normal prep, **Modding Toolkit** offers `bpy.ops.mhw.create_outline(thickness=0.001)` and `mhw.reset_face_normals` (seam welding) ([mhw-modding-toolkit.md](../../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)), while **MHW Model Editor** provides `mhw_mod3.bake_normal_to_vertex_color`, JSON presets (`mhw_mrl3.add_preset_material`, `mhw_mrl3.replace_string`), bundled `Assets/default_tex/null_*` textures, and the `master_material_dict.json` / `property_dict.json` / `various_hash_dict.json` dicts needed by dead-slot `.mrl3` patchers ([mhw-model-editor.md](../../mhw-toolchain/reference/addons/mhw-model-editor.md)). Always verify `mat.use_backface_culling` explicitly in preview scripts because MHW Model Editor V0.12 ignores the `useBackfaceCulling` import flag (`blender_mod3_mrl3.py:351`).

## 8. Pre-Ship Outline Checklist

- [ ] Smooth position-welded normals used (no cracks at UV or material seams)
- [ ] Face exclusion rules applied (eyelids, eye sockets, nose/mouth interior clean during blinks and smiles)
- [ ] Flyaway alpha cards and flush `< 2 mm` accessories excluded
- [ ] Winding flipped (`flip_normals`) and backface culling verified (`80700400` solid clone or `surfaceCoef=0011` + `alphaCoef=00700404`)
- [ ] `Mod3_Mesh_ShadowFlag = 17` on all outline meshes (no self-shadow casting)
- [ ] Matte `RMT_outline` (`roughness = 0.98`) and `tAlbedoBlendMap` bound (no glossy ink, no snow-white outlines)
- [ ] Identical vertex weights and hybrid-skirt blending applied to both main mesh and outline shell
