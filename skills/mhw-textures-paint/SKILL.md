---
name: mhw-textures-paint
description: "Textures, materials, painting, and cel-shaded surface appearance for Monster Hunter World: Iceborne character mods — .tex formats/headers/sRGB flags, .mrl3 CB parameters and glow calibration, hair RMT roughness patching, 3D anime inverted-hull outlines, seamless 3D painting to eliminate blocky patches, soft-alpha/premultiply/see-through fixes, and normal-map/vertex-normal diagnostics. Use before converting, painting, recoloring, calibrating materials, building cel-shaded outlines, or diagnosing visual defects (blocky, patchy, bright, dark, speckled, see-through, or snow-white)."
---

# MHW Textures, Materials, and Painting

Tags: `[confirmed in game]` verified live in Monster Hunter World: Iceborne; `[measured]` measured in binary files, decoded textures, or renders; `[untested]` inferred or documented externally without live verification.
Paths use universal placeholders: `<MHW_DIR>`, `<WORKSPACE>`, `<UNPACKED_CHUNKS>`, `<MODS_CACHE>`.
Detailed references:
- [reference/formats-glow.md](reference/formats-glow.md) — `.tex` header & format census, `.mrl3` CB offsets, glow & UV-covered brightness calibration
- [reference/outlines-cel-shading.md](reference/outlines-cel-shading.md) — 3D cel-shaded / anime inverted-hull outlines (normals, thicknesses, exclusions, tinted ink vs flat-black, physics lockstep)
- [reference/blocky-fix-procedure.md](reference/blocky-fix-procedure.md) — numbered 3D texel-painting procedure for eliminating blocky/plain patches
- [reference/texture-cases.md](reference/texture-cases.md) — diagnostic case history (symptom -> real cause -> verified fix)

Related skills: [mhw-faces](../mhw-faces/SKILL.md) (eye/lash textures, blush, sclera), [mhw-file-formats](../mhw-file-formats/SKILL.md) (`.tex`/`.mrl3` binary layouts), [mhw-effects](../mhw-effects/SKILL.md) (EFX textures), [mhw-physics](../mhw-physics/SKILL.md) (outline + hybrid-skirt lockstep), [mhw-toolchain](../mhw-toolchain/SKILL.md) (TexConv & Blender headless), [mhw-troubleshooting](../mhw-troubleshooting/SKILL.md), [mhw-mod-workflow](../mhw-mod-workflow/SKILL.md).
Blender add-on guides: [Modding Toolkit](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) (`mhwi.mrl3_gen_process`, `mhwi.mrl3_tex_process`, `mrl3_coef_rules`, `mhw.create_outline`, `mhw.cylindrical_face_normals`, `mtk.convert_to_packed_shader`), [MHW Model Editor](../mhw-toolchain/reference/addons/mhw-model-editor.md) (MRL3 live shader linking, presets, `mhw_mrl3.replace_string`, bundled `default_tex/` & hash/property dicts).

## 1. `.tex` Formats, Header Invariants, and Conversion

| Texture Role | `.tex` Format ID (`u32@9`) | DXGI Format | `u32@17` sRGB Lockstep | Tag |
|---|---|---|---|---|
| Albedo (BML) and emissive | `31` | `BC7_UNORM_SRGB` | `1` | `[confirmed in game]` |
| RMT (roughness/metallic/translucency) & CM/CMM masks | `30` | `BC7_UNORM` (linear) | `1` | `[measured]` |
| Normal map (NM) | `26` | `BC5_UNORM` (linear) | `0` | `[measured]` |
| Soft-alpha eye / iris / lash / face-part textures | `9` | `R8G8B8A8_UNORM_SRGB` (uncompressed, hard-cut alpha `0.5` per mip) | `1` | `[confirmed in game]` |
| Effect (EFX) textures | Template format with **full mip chain** | — | Match template | `[confirmed in game]` |

### Required Conversion Steps and Header Checks
1. **Use TexConv with `-srgb` for sRGB PNGs**: Converting an sRGB PNG to `BC7_UNORM_SRGB` without `-srgb` double-gammas the pixels (`~2x` too bright in game) `[confirmed in game]`. Never use mode-6-only BC7 encoders (blocky on fine lines) `[measured]`.
2. **Use pure ASCII temp directories for TexConv**: DirectXTex `texconv.exe` fails with `80070032` on non-ASCII paths; if WIC PNG I/O is unavailable on a host, pipe raw `R8G8B8A8_UNORM` DDS in/out instead `[measured]` (credit `cece8258/mhwi-modding (MIT)`).
3. **Header self-checks** (verified across 2,349 `.tex` files, credit `cece8258/mhwi-modding (MIT)`):
   - `u32@124 == u32@136 == u32@148 == (W << 16) | (W >> 1)` (packed **width**, not height) `[measured]`.
   - `u32@17` must stay locked to format (`{28, 30, 31} -> 1`, `{22, 23, 26} -> 0`) `[measured]`.
   - Keep dimensions multiples of 4 (`4096`/`2048`/`1024`) with block-aligned mip offset tables (`mip0 = 184 + 8 * mipCount`) and verify `184 + 8*mips + sum(mip_bytes) == filesize` (also checked by `../../scripts/mod_verify.py`) `[measured]`.
4. **Decode-verify every output**: Decode mip0 back out of the built `.tex` inside the final archive and assert its mean RGB matches the source PNG (`~0.1/255` diff) `[measured]`.
5. **Never linearize normal maps**: Tangent-space BC5 normal maps must stay raw (`mean R ≈ mean G ≈ 127`). Accidental `sRGB -> linear` drops R/G mean to `~54`, tilting the entire surface normal by `~54°` `[measured]` (credit `cece8258/mhwi-modding (MIT)`).
6. **Small surgical repairs**: Swap only touched BC7 blocks in each mip rather than re-encoding the entire atlas when making tiny local patches `[measured]`.

## 2. Glow, `.mrl3` CB Calibration, and Hair Roughness

### Proven Anime Character Glow Recipe (`emissive = albedo`)
| Material Class | `fBaseMapFactor` | `fEmissiveMapFactor` | Tag |
|---|---|---|---|
| Face, skin, hair | `0.3` | `5.5` | `[confirmed in game]` |
| Clothes, metal | `0.3` | `3.5` (up to `4.5` for dark fabrics) | `[confirmed in game]` |
| Eyes, lashes, face overlays | `0.3` | `3.5` default (`5.5` if they read dark beside a `5.5` face) | `[confirmed in game]` |

- Props and weapons generally stay matte (no emissive boost). Blender cannot preview MHW's emissive tone-mapping honestly — always judge final glow in game `[measured]`.
- **Hair RMT roughness patching `[confirmed in game]`**: Patch `RMT_hair.tex` red channel (roughness) to **`0.90`** (BC1 color565 `((round(0.9 * 31) & 31) << 11) | 31`, or flat `R ≈ 230/255`) so anime hair never glows harsh blue/white under moonlight or specular highlights at night.
- **Snow-white bug (`tAlbedoBlendMap`) `[confirmed in game]`**: Leaving `tAlbedoBlendMap` unbound (`resValue = 0`) samples default opaque white (`alpha = 1`), turning boots, outfits, or outlines pure white in snowy maps (Hoarfrost Reach). Keep `tAlbedoBlendMap` bound to a valid `snow_Col_CMM` texture (credit `cece8258/mhwi-modding (MIT)`).
- **Effective Emissive & UV-Covered Brightness Calibration `[measured]`** (credit `cece8258/mhwi-modding (MIT)`):
  - Measure fabric brightness strictly over **UV-covered pixels** (rasterizing each triangle using its own signed area so mirrored UV islands are not skipped — never full-image average or non-black pixel count).
  - `Effective Emissive = fEmissiveMapFactor × UV_covered_mean` (and check overexposure share where `pixel * EmiF >= 1.0`).
  - **Pair coefficients with texture brightness**: Never copy `.mrl3` CB factors from another mod without checking its texture scale, and never lower CB factors to "compensate" for a wrong format-30/31 sRGB flag — fix the format flag first.
- **Material Name Hash `[measured]`**: `crc32(name.encode("ascii")) ^ 0xFFFFFFFF` (verified 2738/2738, credit `cece8258/mhwi-modding (MIT)`).
- **Blender Add-on Material & Texture Workflows**:
  - **Modding Toolkit** ([mhw-modding-toolkit.md](../mhw-toolchain/reference/addons/mhw-modding-toolkit.md)): `mhwi.mrl3_generator_dialog` / `mhwi.mrl3_gen_process` generates `.mrl3` + `.tex` with `use_toon` (emissive = albedo) and automatic `mrl3_coef_rules` transparency fixup on `PL_Mt`/`Npc_Mt` (`surfaceCoef=(1, 17)`, `alphaCoef=(128, 112, 5, 0)`); `mhwi.mrl3_tex_processor_dialog` / `mhwi.mrl3_tex_process` composites PBR maps while forcing **`NormalMap.B = 0`** (in MHWI `PL_Mt`, `NormalMap.B` drives the EFX rim/emissive mask, NOT normal Z — non-zero B causes unintended EFX glow); also provides `mtk.add_packed_shader` / `mtk.convert_to_packed_shader`, `mhw.cylindrical_face_normals`, `mhw.reset_face_normals`, and `mhw.create_outline`.
  - **MHW Model Editor** ([mhw-model-editor.md](../mhw-toolchain/reference/addons/mhw-model-editor.md)): provides `.mrl3` live shader linking (`linkedMaterial`), JSON material presets (`mhw_mrl3.add_preset_material`, `mhw_mrl3.save_selected_as_preset`), batch texture path editing (`mhw_mrl3.replace_string`), bundled fallback `Assets/default_tex/` textures, and bundled lookup dicts (`master_material_dict.json`, `property_dict.json`, `block_format_dict.json`, `various_hash_dict.json`). Note: avoid `mhw_tex.*` operators in `blender -b` (use standalone `TexConv` + pure-Python `.tex` writer instead).

## 3. 3D Cel-Shaded / Anime Inverted-Hull Outlines (Summary)

Full step-by-step guide, formulas, and both material recipes: [reference/outlines-cel-shading.md](reference/outlines-cel-shading.md).
- **Smooth position-welded area-weighted normals** prevent cracks at UV and material seams `[confirmed in game]`.
- **Thickness by surface**: Cloth/Hair `1.8–1.9 mm`, Hat `1.8 mm`, Skin `1.5 mm`, Face `1.3 mm`, Fingers `1.0 mm` (or `1.0 mm` for fine hair-only flat-black outlines) `[confirmed in game]`.
- **Mandatory exclusions**: Eyelids/blink-morph vertices (`> 0.15 mm` delta), eye sockets, nose/mouth frontal interior, flyaway alpha hair cards, and flush-mounted thin accessories (`< 2 mm` BVH guard) `[confirmed in game]`.
- **Rendering & shadows**: Flip triangle winding (`flip_normals`), use single-sided backface culling (`80700400` solid flag on cloned solid blocks, or `surfaceCoef = 00 11` + `alphaCoef = 00 70 04 04` when reusing a dead `PL_Mt` slot), disable shadow casting (`Mod3_Mesh_ShadowFlag = 17`), use matte zero-specular `RMT_outline` (`roughness = 0.98`), and bind tinted dark-ink albedo (`OutBody`/`OutHair`/`OutHead`) or `null_black` `[confirmed in game]`.
- **Mandatory physics lockstep**: Apply the **exact same** bone remapping and hybrid-skirt weight blending to both the main cloth mesh and its outline shell so outlines never float or separate during combat and cloth simulation `[confirmed in game]`.

## 4. Seamless 3D Painting Standard (Eliminating "Blocky" Patches)

Full 20-step workflow: [reference/blocky-fix-procedure.md](reference/blocky-fix-procedure.md).
1. **Never flat-fill per UV island or triangle patch** with a single sampled color `[confirmed in game]`.
2. **Prefer the author's own pixels**: Check for the author's alternate/coat-off texture half or UV-shift preset before repainting revealed skin/cloth; otherwise clone from a matching clean area of the same texture `[confirmed in game]`.
3. **Paint and blend in 3D across UV borders**: Rasterize UV triangles to 3D rest positions and use normalized 3D Gaussian blurs (`voxel 0.3–0.4 cm`, `sigma >= 1.0 cm`) with soft smoothstep masks so both sides of a UV seam match `[measured]`.
4. **Preserve surrounding shading and grain**: Keep high-pass grain (`texel - small_blur`), lift cast shadows over whole zones in Lab space (or divide out constant-ratio multiply shadows), and match local shading direction `[confirmed in game]`.
5. **Visual close-up gate**: Inspect close-ups beside untouched texture on a one-sided render — any visible edge, block, voxel dot grid, or seam tone jump fails `[confirmed in game]`.

## 5. Soft Alpha, Dither Speckles, Alpha-Channel Patterns, and Premultiply

- **Why speckles appear**: MHW renders intermediate alpha (`1..254`) using stippled screen-door dither that only TAA/DLSS hides — visible as dots on eyes, lashes, mouths, lace, and cloth edges when DLSS is off `[confirmed in game]`.
- **Survey alpha distribution first**: Measure opaque (`>= 250`), soft (`1..249`), and clear (`0`) pixel shares per material before converting `[measured]`.
- **Choose the fix by case**:
  - **Lashes / mouth fringes / sharp cutouts**: Hard-cut alpha at `0.5` **per mip** (format 9 uncompressed for eyes/lashes, or per-mip TexConv BC7) with edge color padding `[confirmed in game]`.
  - **Soft shading overlays over skin (eyelid shade, blush)**: Bake the soft layer directly onto the underlying opaque skin albedo (never hard-cut — hard cuts turn soft shading into flat dark patches) `[confirmed in game]`.
  - **Soft iris rims / highlights**: Composite soft iris rim over opaque sclera; never hard-cut soft iris highlights (they turn into harsh white bars) `[confirmed in game]`.
  - **Patterns drawn inside Alpha (fishnet stockings, lace where RGB is flat white, `std ≈ 0`)** `[confirmed in game]` (credit `cece8258/mhwi-modding (MIT)`): Never run empty-pixel hole-fill (erases the pattern to solid white) and don't leave raw soft alpha (produces colored dither). Premultiply `RGB' = RGB * (alpha / 255)` and flatten `alpha = 255`.
  - **Opaque textures with empty UV-island gutters (especially face)**: Fill **only `alpha == 0` vacuum pixels** from nearest painted texels; keep `0 < alpha < 250` soft details (e.g. nose dots, mouth lines) intact before setting alpha opaque, and **never** premultiply white-filled empty gutters (causes dark halos in mipmaps) `[measured]` (credit `cece8258/mhwi-modding (MIT)`).
  - **Additive EFX (`blendState 2`)**: Requires black RGB (`0, 0, 0`) where `alpha == 0` to prevent pale rectangular blocks `[confirmed in game]`.

## 6. See-Through Faults and Material Flags

- Main cloth, skin, hair, face skin, opaque iris, and hard-alpha lashes must use solid flag **`80700400`** (`+0x18` in `.mrl3` material header) `[confirmed in game]`.
- Placing whole outfits on `00700406` or shipping uniform translucent overlays (e.g. `30%` eye/hair shadow planes) over solid skin/eyes causes see-through holes in game `[confirmed in game]`.
- Remove or blank uniform translucent overlays (zero-area their triangles or bake them into opaque albedo). Offline previews do not reproduce this fault — only the live game does `[measured]`.

## 7. Normals Before Texture (Diagnosing Dark Marks and Blotches)

1. **Always run a grey untextured normal render first** using the file's own stored normals under strong directional side light: if blocks, stripes, or blotches appear in grey, the fault is geometry/normals, not paint `[confirmed in game]`.
2. **Fixes by case**: Restore author custom normals (with pose-rotation correction), weld split normals across UV seams on skin/arms, recompute corner-angle-weighted normals on split-quad legs, and re-orthogonalize tangents `[confirmed in game]`.
3. **Respect anime flat-face custom normals**: Stylized face custom normals are intentionally flattened toward the front; clearing them makes faces overly 3D/harsh. Judge face normals by local neighbor-angle smoothness rather than deviation from raw geometric normals `[measured]` (credit `cece8258/mhwi-modding (MIT)`).
4. **Judge textured before/after**: If a grey-render normal gain is invisible on textured dark/painted hair in game, skip the build `[measured]`.
5. **Drop Unreal `_HN` hair maps**: Unreal character packs (e.g. Wuthering Waves `.uemodel`) ship `_HN` hair direction/anisotropy maps that are not MHW tangent-space BC5 `_NM` maps. In MHW's normal slot they draw dark patchy bands across the strands; leave them out and use a flat neutral normal plus clean smooth vertex normals `[confirmed in game]`. Other engine traps: [mhw-mod-workflow/reference/hjtstudio-sources.md](../mhw-mod-workflow/reference/hjtstudio-sources.md).

## 8. Fitting External Repaints and Review Hygiene

- **Preserve external artist pixels**: Copy the artist's UVs onto your target mesh (by vertex index where topology matches, else by rest position) so their texture is used unresampled; never double-bake `[measured]`.
- **One-sided previews for lined garments**: Enable backface culling in Blender preview renders where cloth linings exist so inner linings don't obscure the outside `[confirmed in game]`.
- **Verify the installed archive, not stale preview folders**: Decode `.tex` files directly out of the packaged `.zip` and diff against source PNGs `[measured]`.
- **UV edge wrap**: Triangles crossing `u = 1.0` (`0.986..1.003`) smear when rasterized with naive `u % 1`; handle periodic wrapping explicitly `[measured]`.
- **Windows case-insensitive filename collisions**: Never mix `Hair.tex` and `HAIR.tex` in the same texture directory — Windows silently overwrites one with the other and existence checks will not catch it `[confirmed in game]` (credit `cece8258/mhwi-modding (MIT)`).
- **Drop dead textures**: Textures referenced only by hidden/unused materials can be safely removed to reduce package size (`../../scripts/mod_verify.py` verifies every live `.mrl3` slot resolves) `[confirmed in game]`.
