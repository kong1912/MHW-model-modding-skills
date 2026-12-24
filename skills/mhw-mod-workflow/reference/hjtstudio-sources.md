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

## 6. More ZZZ Rip Traps (Miyabi rip, 2026-12-24)

Measured on one Zenless Zone Zero rip (Hoshimi Miyabi, HJT Studio and Gacha Dispenser packs are the same mesh: `27,725` verts / `33,048` tris, same `.mod3` export size, `23/23` shared PNGs pixel-identical). Blender-side checks only; nothing in this section has been looked at in game yet.
- **Near-black tights:** the body `_D` stores the tights at `RGB ≈ 0–4` because ZZZ colours them with a matcap (`Eff_Matcap_Socks`). In MHW they come out pitch black. Lift that area's brightness in the albedo, or use the official MMD texture (Section 7) `[measured]` `[untested]` in game.
- **Soft alpha on opaque hair:** bang tips carry soft alpha (`~2 %` of pixels between `32..249`) even on materials that ZZZ draws opaque. Flatten opaque hair / body alpha to `255` before `.tex` conversion, or it dithers with DLSS off ([mhw-textures-paint](../../mhw-textures-paint/SKILL.md) §5) `[measured]`.
- **Open cloth with `_Cull = 0` (coat and skirt):** ZZZ draws these materials from both sides (`MAT_Unagi_Body_2`). MHW culls back faces, so the inside disappears (or shows the outline shell). Add an inner lining: duplicate the faces that can be seen from behind, flip them, push them about `0.5 mm` inward along seam-welded normals (otherwise the lining cracks at UV seams, up to `1 mm` measured), use a plain colour taken from the cloth (not the outer texture, which would show emblems mirrored) and keep the same weights. Skip parts that already have an inner layer `[measured]` `[untested]` in game. See also [mhw-removable-outfits](../../mhw-removable-outfits/SKILL.md) on inner geometry.
- **Normal map green channel: do not flip.** ZZZ `_N` and vanilla MHW `_NM` are both green-up: a surface check gave `3 of 3` ZZZ maps and `41 of 42` vanilla armor maps the same way round, and the exported Miyabi body has the same tangent directions as `12` vanilla `.mod3` files. Flipping green presses rope, buttons and folds in instead of out `[measured]` `[untested]` in game. ZZZ blue holds a cavity/AO value; BC5 keeps only red and green, so blue never reaches the game.
- **RMT blue is translucency in MHW**, not AO: keep it `0` (vanilla body maps: median `0`) `[measured]`.
- **Faces:** the game FBX's own face shape keys (`41` on Miyabi) are enough to build a HelmFace face with the shared anime-face bones ([mhw-faces](../../mhw-faces/SKILL.md)) `[measured]`. A `.uemodel` face (Unreal rip) has not been tried with that method `[untested]`.

## 7. Optional: Mixing the Rip with an Official MMD `.pmx`

Only when an official `.pmx` exists and the rip has a texture problem. On Miyabi the official MMD model shares the rip's mesh (`0.000 mm` median face / neck / skirt difference) and its `2048×2048` UV layouts (`93.8–99.2 %` identical pixels), so MMD's shaded albedo (e.g. tights) can be dropped onto the rip's UVs with no baking `[measured]`. Check the overlap on your own character before relying on it. The MMD face can serve as a **mesh source** only: it must still be built as a HelmFace face on the game's face bones, because shape keys never reach the game. MMD's `484` bones are over the `255` per-piece cap; the rip's `209` fit `[measured]`.

## 8. Optional Helper: `gacha-setup-mhw`

[`kong1912/gacha-setup-mhw`](https://github.com/kong1912/gacha-setup-mhw) (branch `mhw-workflow`, fork of `PaoloESAN/gacha-setup` v3.9.5) adds an **MHW: Iceborne Mode** that prepares a ZZZ rip in Blender before MHW Model Editor / Modding Toolkit (`bpy.ops.mhw_gacha.run_zzz_mhw_prep`): it really deletes hidden stencil / junk meshes, removes the eyelid shadow strips, strips extra UV layers, adds coat linings, makes outlines and writes a readiness report. Tested headless in Blender `5.3.1` only, and `skills/scripts/mod_verify.py` passed on its test exports `[measured]`. Nothing it makes has been looked at in game `[untested]`.

Limits `[measured]` by reading and running the code:
- **It stops before the game:** no hunter skeleton, armor piece split, HelmFace face, cloth physics, `.mod3` / `.mrl3` / `.tex` export or zip. Those stay separate steps.
- **Version `f819df1` has known faults:** one outline thickness for everything, flipped normal maps, RMT blue at full translucency, no lining inside skirts, and ZZZ `Outline` meshes are kept. Use a version that contains `tests/mhw_mode_blender.py`; those faults are fixed there.
- **After any weight change** (face bones, retarget, cloth chains) run **Sync Outline + Lining Weights**, or the shells slide through the cloth `[inferred]`.
- Never use the original add-on's Rigify / ExpyKit rigging on an MHW file: keep MHW mode on (`disable_rigging = True`).
