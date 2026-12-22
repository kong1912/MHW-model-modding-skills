# Porting Models Downloaded from HJT Studio (`hjtstudio.com`)

Evidence tags as in [SKILL.md](../SKILL.md). Checked against local downloads (`<Character> - Default.zip` packs from Zenless Zone Zero and Wuthering Waves, `hjt_fbx_plus` 1.7.1, `hjt_shaders` 1.0.0) and two finished ports (a ZZZ `.fbx` and a WuWa `.uemodel` character). The per-game texture table in Section 4 was read from files only: each row is `[measured]` unless it says `[confirmed in game]`, and needs an in-game look before you rely on it.

## 1. Archive Layout `[measured]`

A `<Character> - Default.zip` is a raw game-engine character rip in three parts:
- **Model:** `.fbx` (Unity games: Zenless Zone Zero, Genshin Impact, Honkai: Star Rail, Honkai Impact 3rd, Punishing: Gray Raven) or FModel `.uemodel` (`UEFORMAT`, Unreal games such as Wuthering Waves).
- **`Materials/*.json`:** the game's material instances with exact texture-slot bindings (`_MainTex`, `PM_Diffuse`, `_N`, ...). Read these to know which PNG belongs to which material instead of guessing from file names.
- **`Textures/*.png`:** uncompressed source images: albedo, normals, shader masks, ramps, matcaps, face lightmaps, sometimes blush or damage variants.
- **No physics:** the pack has the game's deform skeleton (cloth, hair and ribbon bones) and shape keys, but no MMD rigid bodies and no `.ctc` / `.ccl`. Build chains from the deform bones with [mhw-physics](../../mhw-physics/SKILL.md).

## 2. Importing into Blender `[measured]`

- **`HJT FBX+` (`hjt_fbx_plus` 1.7.1+, Blender 4.2+)** imports `.fbx`, `.uemodel`, `.obj` and archives directly, detects the source game, reads `Materials/*.json` and aligns bone chains.
  - `.uemodel` (UEFORMAT v8+) stores Unreal left-handed coordinates; the reader flips Y into Blender metres. Multi-part packs ship one skeleton per part and are merged by bone name.
- **Do not use `HJT Shaders` for MHW work.** It builds Blender viewport toon shaders only; MHW uses `.mrl3` + `.tex`. Take geometry, UVs, weights, shape keys and the raw PNGs.

## 3. Delete Hidden Stencil, Outline and Variant Meshes Before Export

`HJT FBX+` **hides** game stencil / outline / effect meshes instead of deleting them `[measured]` (its post-process calls `hide_set` / `hide_viewport`). A hidden mesh left in the export collection still goes into the `.mod3` and draws as solid grey or black geometry in game.
- **Zenless Zone Zero:** delete `HairShadow` (`MAT_HairShadow_UI`) stencil meshes and the source `Outline` meshes (rebuild MHW inverted-hull outlines instead, see [mhw-textures-paint](../../mhw-textures-paint/SKILL.md) §3) `[measured]`. Delete the separate curved **upper-eyelid shadow strip** that sits about 1 mm in front of the iris: MHW's opaque material draws it as a grey bar across the upper iris `[confirmed in game]`.
- **Wuthering Waves:** delete every `*_OL` outline mesh, `*Damage` battle-damage duplicate and `_HET` / `_HETA` / `_FS` (hair-eye transparency / face shadow) overlay `[confirmed in game]`.
- **Genshin Impact / Honkai: Star Rail:** delete `EffectMesh` and separate translucent shadow cards `[measured]`.

## 4. Texture and Normal-Map Traps by Engine

Never put anime-shader data maps (`_M`, `_A`, `_ID`, `_HM`, `_HET`, `_FTM`, `_LightMap`, `_SDF`, `_Ramp`, `MatCap`) into MHW's RMT or normal slots: they are cel-shader masks and lookup tables, not PBR maps `[measured]`.

| Source game | Albedo | Normal map | Masks to skip | Tag |
|---|---|---|---|---|
| Zenless Zone Zero | `_D` (`_MainTex`) | `_N` (`_LightTex` on body / cloth; on face and eyes `_LightTex` is a face lightmap, not a normal) | `_M` (`_OtherDataTex`), `_A` (`_OtherDataTex2`), `Face_Lightmap`, `Eff_MatCap_*` | `[measured]` |
| Wuthering Waves | `_D` / `_LD` (`PM_Diffuse`) | `_N` = packed normal + roughness + metallic, **two-channel RG normal** (rebuild Z). **Drop `_HN` hair maps**, see [mhw-textures-paint](../../mhw-textures-paint/SKILL.md) §7 | `_ID`, `_HM`, `_FTM`, `_HR`, `_HET`, `_SDF`, `T_HairNoise*` | `_N` `[measured]`; `_HN` `[confirmed in game]` |
| Punishing: Gray Raven | `MainTex` | `NM` (`_BumpMap`) is DXT5nm: X in alpha, Y in green; unpack to tangent RG before building a BC5 `_NM` | `AO`, `PBR`, `HEAO`, `Skin` (ramp), `MC` (matcap) | `[measured]` |
| Genshin / HSR / HI3 | `_Diffuse` / `_Color` | `_Normalmap` where present | `_Lightmap`, `_Shadow_Ramp`, `_Cool_Ramp` / `_Warm_Ramp`, `FaceLightmap` / `FaceMap` | `[measured]` |

## 5. HJT Rip or MMD `.pmx`?

When both an HJT raw rip and an official `.pmx` exist for the same character:
- **Prefer the HJT rip** for mesh, UVs, textures and outfit topology: original game geometry and cleaner weights, no MMD conversion artefacts `[confirmed in game]` (one ZZZ and one WuWa port).
- Costs of the rip: stencil / outline / damage cleanup (Section 3) and building physics from scratch. A `.pmx` sometimes carries Japanese facial morphs (`まばたき`, `口角上げ`, vowels) that are useful references for HelmFace face work ([mhw-faces](../../mhw-faces/SKILL.md)) `[measured]`.
