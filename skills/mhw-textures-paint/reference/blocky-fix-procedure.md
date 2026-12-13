# Fixing Blocky, Plain, or Patchy Texture Paint — 3D Procedure

Numbered workflow for repairing revealed/unfinished skin and cloth textures (e.g. after removing a coat, stocking, or overlay) so edited regions blend seamlessly with the original artist's shading and grain.
Evidence tags as in [SKILL.md](../SKILL.md): `[confirmed in game]`, `[measured]`, `[untested]`.

## Why This Procedure Exists

1. **Flat per-UV-island color fills** look visibly blocky and artificial in game `[confirmed in game]`.
2. **Over-painting whole regions** erases original anatomical shading (knees, collarbones, cloth folds) and makes the surface look plain `[confirmed in game]`.
3. **Starting from the author's full-resolution original texture** — removing only cast shadows/marks in 3D while preserving original fine grain and measured shading curves — passes visual inspection in game `[confirmed in game]`.

## Step-by-Step Procedure

### Phase A: Diagnose Before Painting Anything
1. **Grey file-normals check**: Render the problem area untextured in neutral grey using the `.mod3`'s own stored normals under strong directional side light. If blocks, dark bands, or zig-zag thigh stripes appear in grey, fix **normals** (see [SKILL.md section 7](../SKILL.md)), not paint `[confirmed in game]`.
   - Common geometry cause: zig-zag thigh stripes come from area-weighted normals on same-direction split quads -> recompute **corner-angle-weighted** vertex normals `[measured]`.
2. **Check texel density**: If a patchy piece has no dedicated UV area (borrowing another part's texels at `~3.4 px/cm` vs `~8 px/cm` normal), its "angular blocks" are magnified foreign shading. Give it its own UV space (step 13) `[confirmed in game]`.
3. **Check overlapping UVs**: If one texel maps to two 3D locations, pick the visible location (e.g. the point farthest from covering cloth) before editing `[measured]`.
4. **Check for author's own alternate textures / presets**: Before painting a revealed zone (e.g. coat-off shoulder or arm), inspect the source package for an official coat-off texture half or UV-shift preset `[confirmed in game]`.
5. **Start from the author's full-resolution original texture**: Never build iterative repaints on top of degraded previous edits `[confirmed in game]`.

### Phase B: Map Texels to 3D Rest Space
6. **Rasterize UV triangles to 3D texels**: For each triangle of the material, rasterize texels (with small gutter) storing triangle ID and barycentric coordinates, then interpolate each texel's 3D rest position and vertex normal `[measured]`.
   - Use **each triangle's own signed UV area** when testing inside-triangle so mirrored UV islands are never skipped (credit `cece8258/mhwi-modding (MIT)`) `[measured]`.
   - Handle periodic UV wrapping (`u > 1.0` / `u < 0.0`) explicitly so border triangles do not smear across the texture `[measured]`.
7. **Normalized 3D voxel Gaussian blurs**: Perform all neighborhood blurs and masks on a 3D voxel grid as **normalized Gaussian blurs** (`sum(weight * color) / sum(weight)`), ensuring both sides of every UV seam receive identical values `[measured]`.
   - Keep `sigma` well above voxel size (e.g. `voxel = 0.3–0.4 cm`, `sigma >= 1.0 cm`): setting `sigma` near the voxel size produces visible dot-grid artifacts `[measured]`.

### Phase C: Remove Only What Is Wrong (Keep Original Detail)
8. **Remove cast shadows from removed parts (Lab shadow subtraction)**: Treat a painted coat/strap cast shadow as a shadow layer in Lab space: `new = col + S * (lit - shad)`, where `S` is a smoothstep shadow weight on lightness (morphologically opened in 3D so thin intended fold strokes survive), and `lit`/`shad` are 3D blurs of unshadowed/shadowed texels. Lift to local lit tone across a **whole zone** — hard threshold masks leave dark halo outlines `[measured]`.
9. **Remove constant-ratio multiply shadows**: Measure the inside/outside RGB ratio along the shadow edge; if it is nearly constant (`sd ~ 1%`), divide the constant ratio out and rebuild only the soft transition band via Laplace interpolation so all original shading underneath returns `[measured]`.
10. **Remove one-sided marks (asymmetric stocking band, strap line)**: Clone the author's own clean pixels from the 3D-mirrored point `(x -> -x)` wherever the target texel is noticeably darker/pinker than its mirror, blended with a feathered smoothstep mask `[measured]`.
11. **Remove unwanted baked blush/tint**: Fill from surrounding clean skin via multi-scale normalized 3D blur of texels **outside** the footprint, then re-add the texel's own high-pass fine grain (`texel - small_3d_blur`). Do **not** divide out an old multiplier on previously smoothed areas (over-whitens the surface) `[measured]`.

### Phase D: Fill and Shade Unfinished Areas in the Author's Style
12. **Fill unfinished/hidden regions**: Pull surrounding clean pixels inward with a normalized 3D blur from texels outside the mask. Measure the author's shading rule on finished areas (`Lab` vs surface facing `|n_z|`), then add that rule as **structure only** (`ramp - local_mean`) through a distance-based smoothstep mask `[measured]`.
13. **Add soft cloth folds on flat unfinished cloth**: Generate soft fold strokes aligned around the skirt/garment axis with amplitude ramping toward the hem, sampling shadow hue from the author's own dark cloth values with smoothstep edges `[measured]`.
14. **Paint newly allocated UV islands (from step 2)**: Sample a smooth 3D color field from surrounding cloth (`sigma ~ 1.5 cm`) plus the high-pass grain of the nearest original texel (`~8 texels/cm`) `[confirmed in game]`.

### Phase E: Tone Balancing and Spot Healing
15. **Fix overall pale or overly red zones**: Bin texels by surface facing `|n_z|`, shift each band's tone curve to match a reference area on the same character (e.g. legs -> torso), smooth the shift in 3D (`sigma ~ 2 cm`), and feather out at joins (neck, wrists) so every local highlight and shadow shape stays intact `[confirmed in game]`.
16. **Heal isolated hard-edged spots**: Flag texels deviating sharply from the `2 cm` 3D mean, apply a soft 3D mask, pull in surrounding pixels via normalized 3D blur, and re-add fine grain `[measured]`.

### Phase F: Convert, Decode-Verify, and Visually Inspect
17. **Convert PNG -> `.tex` with `-srgb`** using the target archive's own `.tex` as header/mip template; swap only that `.tex` in the archive `[confirmed in game]`.
18. **Decode-verify from the built archive**: Decode mip0 back out of the `.zip` and verify mean difference vs source PNG is `~0.1/255` `[measured]`.
19. **Render one-sided close-up verification**: Render full views (`>= 1600 px`, backface culling enabled where linings exist) plus tight close-ups of every edited area beside untouched original texture under neutral bright light; inspect every UV seam for tone jumps `[measured]`.
20. **Pass/fail bar**: There is no numeric pass threshold for "harmonious" — a decode diff of `0.1/255` only proves conversion succeeded. Any visible border, block, dot grid, or seam jump in close-up fails; also check posed views if cloth layers move `[confirmed in game]`.

## Quick Do / Don't Summary

- **Do**: Start from author pixels; check normals in grey first; use 3D normalized blurs and soft smoothstep masks; preserve high-pass grain; lift whole zones; decode-check the packaged `.tex`.
- **Don't**: Flat-fill UV islands; use hard threshold masks; sample per-island flat colors; use blur `sigma` near voxel size; divide out a multiplier over already-edited skin; paint a hidden lining to fix a poke-through (the visible lining is what pokes through).
