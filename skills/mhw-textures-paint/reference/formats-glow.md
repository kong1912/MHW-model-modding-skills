# Texture Formats, `.tex` Headers, `.mrl3` CBs, and Glow Calibration

Evidence tags as in [SKILL.md](../SKILL.md): `[confirmed in game]`, `[measured]`, `[untested]`.
Community survey statistics and `.tex`/`.mrl3` container findings credit `cece8258/mhwi-modding (MIT)` (`mhwi-mod-anatomy`, `X8`, `实战/05`, `实战/12`).

## 1. `.tex` Format IDs and Community Usage

Authoritative enum from `MHW_Model_Editor` (`file_tex.py`) combined with live in-game verification and the 2,349-texture slot-level census (third-party deduplicated, `cece8258/mhwi-modding (MIT)`):

| Role | Format ID (`u32@9`) | DXGI Name | `u32@17` | Census Share (slot-level) | Notes | Tag |
|---|---|---|---|---|---|---|
| Albedo (BML) | `31` | `BC7_UNORM_SRGB` | `1` | `648 / 663` (`99.2%`) | Full mip chain (`4096->13`, `2048->12`, `1024->11`) | `[confirmed in game]` |
| Emissive (EM) | `31` | `BC7_UNORM_SRGB` | `1` | `609 / 619` (`99.0%`) | Usually shares the albedo texture | `[confirmed in game]` |
| RMT | `30` | `BC7_UNORM` | `1` | `79 / 126` (`70.5%` linear vs `29.5%` mislabeled `31`) | Linear data (`R`=roughness, `G`=metallic, `B`≈0); can downsize to `256²` or `4×4` constant | `[measured]` |
| CM / CMM masks | `30` | `BC7_UNORM` | `1` | `15 / 18` (`83.3%`) | Linear mask data; never mark sRGB `31` | `[measured]` |
| Normal (NM) | `26` | `BC5_UNORM` | `0` | `197 / 267` (`73.8%`, `22` BC1 `13.5%`, `30` BC7 `10.5%`) | Two-channel linear normal (`R≈127, G≈127, B=0`); if using BC7, pick `30` not `31` | `[measured]` |
| Soft-alpha eye / iris / lash | `9` | `R8G8B8A8_UNORM_SRGB` | `1` | `0` in census (custom workflow) | Uncompressed; hard-cut alpha `0.5` per mip + edge color padding — eliminates DLSS-off speckles | `[confirmed in game]` |
| Legacy BC1 | `22` / `23` | `BC1_UNORM` / `_SRGB` | `0` | Seen in older templates | `23` often pairs with older mip-table rule B | `[measured]` |
| HDR (misuse warning) | `28` | `BC6H_UF16` | `1` | Rare (`3` mislabeled RMTs) | Do not use for RMT | `[measured]` |

## 2. `.tex` 184-Byte Header Invariants (`cece8258/mhwi-modding (MIT)`)

Little-endian `u32` indices (`u32@N` = byte offset `4 * N`):

| `u32` Index | Byte Offset | Field / Invariant | Verification |
|---:|---:|---|---|
| `0` | `0` | Magic `5784916` (`TEX\0`) | `2349/2349` `[measured]` |
| `1 / 4 / 8` | `4 / 16 / 32` | Version `16` / `2` / depth `1` | `2349/2349` `[measured]` |
| `5` | `20` | `mipCount` (`1..14`) | Varies `[measured]` |
| `6 / 7` | `24 / 28` | `width` / `height` | Keep multiples of 4 `[measured]` |
| `9` | `36` | `format` ID (table above) | `[measured]` |
| `17` | `68` | sRGB lockstep: `{28, 30, 31} -> 1`, `{22, 23, 26} -> 0` | `2345/2349` `[measured]` |
| `20 / 21` | `80 / 84` | Tool fingerprint (`0` standard; `0xFFFFFFFF` in `10.2%`) | Write `0` `[measured]` |
| `30` | `120` | `width` repeat | `2349/2349` `[measured]` |
| `31 / 34 / 37` | `124 / 136 / 148` | Packed **width**: `(W << 16) | (W >> 1)` (NOT height!) | `2338/2349` + `39/39` `[measured]` |

- **Mip offset table** starts at byte `184`, `8` bytes per mip (`u64` absolute offset); `mip0 = 184 + 8 * mipCount`.
- **Mip size formula**: `ceil(w_i / 4) * ceil(h_i / 4) * block_bytes` (`16` for BC7/BC5/BC6H, `8` for BC1/BC4). Using dimensions divisible by 4 guarantees exact agreement between block-aligned tables and the Blender plugin's `w * h` halving loop `[measured]`.
- **Length self-check**: `184 + 8 * mipCount + sum(mip_bytes) == filesize` (`2349/2349`).

## 3. Conversion Rules and Pitfalls

| Rule / Pitfall | Details | Tag |
|---|---|---|
| Always pass `-srgb` for sRGB albedo/emissive | Omitting `-srgb` treats sRGB PNG as linear and double-gammas -> `~2x` brighter (e.g. cloth 127 vs PNG 62) | `[confirmed in game]` |
| Decode-verify mip0 mean | Decoded `.tex` mip0 RGB mean must match source PNG (`~0.1/255` diff) | `[measured]` |
| Pure ASCII TexConv paths & DDS pipe | `texconv.exe` fails (`80070032`) on non-ASCII paths; if host WIC cannot write PNG, feed/read `R8G8B8A8_UNORM` DDS | `[measured]` |
| Never use mode-6-only BC7 encoders | Produces visible blocking on fine lines; always use DirectXTex `TexConv` | `[measured]` |
| Full mip chains for EFX & main textures | Single-mip EFX textures sparkle/block in game; full mip chains avoid distant shimmering | `[confirmed in game]` |
| Additive EFX (`blendState 2`) | Must have black RGB `(0, 0, 0)` where `alpha == 0`, else renders a pale rectangle | `[confirmed in game]` |
| Normal-map accidental gamma detection | Decode BC5 to `nx, ny = (R, G) / 127.5 - 1`. Flat normal maps average `nx ≈ ny ≈ 0` (`R, G ≈ 127`). If `mean R, G ≈ 54`, the map was accidentally `sRGB -> linear` converted, tilting normals by `~54°` (credit `cece8258/mhwi-modding (MIT)`) | `[measured]` |
| Green-channel flip (`OpenGL +Y` vs `DX -Y`) | `G -> 255 - G` is an involution (`|mean G - 127.5|` is invariant), so channel statistics cannot tell if a normal map is flipped — verify from source engine and live A/B. Lossless BC5 block-domain inversion is possible without re-encoding (`e0 > e1` swap endpoints + `perm8 = [1,0,7,6,5,4,3,2]`; `e0 == e1` swap indices `6 <-> 7`) (credit `cece8258/mhwi-modding (MIT)`) | `[measured]` |
| Zip rebuilding in Python | Pass `copy.copy(ZipInfo)` to `writestr`; reusing the source `ZipInfo` corrupts subsequent reads of the source zip | `[measured]` |

## 4. `.mrl3` Material Header, CB Offsets, and Community Stats

### Material Entry Header (`56` bytes)
- `+4`: `nameHash` = `crc32(name.encode("ascii")) ^ 0xFFFFFFFF` (`2738/2738`, credit `cece8258/mhwi-modding (MIT)`) `[measured]`.
- `+20` (`u8[2]`): `surfaceCoef` — `00 11` for backface-culled `PL_Mt` outline shells (vs common `00 e1`).
- `+24` (`u8[4]`): `alphaCoef` / material flags — `80 70 04 00` solid opaque, `00 70 04 06` dedicated soft overlay, `00 70 04 04` backface-culled outline shell `[confirmed in game]`.
- Resource entries (`16` bytes each): resolve resource type by `resHash >> 12` against `master_material_dict.json` (not `typeID`). `resValue` is `1`-based texture table index for textures, or intra-block byte offset for CBs `[measured]`.

### `PL_Mt` Main CB Offsets (`CBMhMaterialPLLocal__disclosure`, 336 B, `cece8258/mhwi-modding (MIT)`)

| Field | CB Offset | Type | Community Distribution (852 materials) |
|---|---:|---|---|
| `fBaseMapFactor__uiColor` | `0` | `float[4]` | `1.0` (vanilla default), `0.4` (most common custom), `0.7`, `0.5`, `0.6` |
| `fEmissiveMapFactor__uiColor` | `16` | `float[3]` | `2.0`, `10.0`, `8.632`, `2.5`, `15.0` |
| `fMetalic__uiUNorm` | `28` | `float` | `1.0` (uses RMT map), `0.0`, `0.05` |
| `fRoughness__uiUNorm` | `32` | `float` | `1.0` (uses RMT map), `0.0`, `0.7`, `0.87` |
| `fSpecular__uiUNorm` | `36` | `float` | `1.0` (dominant), `0.5` |
| `fSubSurfaceBlend__uiUNorm` | `40` | `float` | `0.0` (`811/811`) |
| `fTranslucency__uiUNorm` | `48` | `float` | `0.3` (common), `0.0` |
| `bBaseColorEmissive` | `52` | `bbool` | `0` (`765/775`) |
| `bBackFaceNormalFilp` | `56` | `bbool` | — |
| `bUseCMM` | `68` | `bbool` | `1` (`593/775`), `0` |
| `fEmissiveBlendColor__uiColor` | `288` | `float[3]` | `0` (`blend=0` at `+300`) |

- **Direct-sunlight blowout diagnosis** (credit `cece8258/mhwi-modding (MIT)`): Diff all 44 CB fields of a blown-out material against a known-good material on the same character. To fix bright direct-sun washout without darkening shaded areas, tune only light-dependent knobs (`fBaseMapFactor`, `fSpecular`) rather than `fEmissiveMapFactor` (which also shifts shade brightness).

## 5. Glow Recipes, UV-Covered Calibration, and RMT Patching

### House Anime Glow Recipe (`emissive = albedo`) `[confirmed in game]`
| Material | `fBaseMapFactor` | `fEmissiveMapFactor` | Notes |
|---|---:|---:|---|
| Face / skin / hair | `0.3` | `5.5` | Lower values (`2.5`–`4.5`) look dull in shadow; near-white skin × high glow clips white so colored scene light barely tints it |
| Clothes / metal | `0.3` | `3.5` (up to `4.5`) | Keeps fabric folds readable |
| Eyes / lashes | `0.3` | `3.5` (or `5.5`) | Raise to `5.5` if an upper lid/lash band reads dark beside a `5.5` face |
| Outline shell (`Out*`) | `0.3` (tinted) or `0.2` (flat black) | `3.5` (tinted) or `1.0` (flat black) | Matte `RMT_outline` (`roughness = 0.98`) |

### Body Skin Darker Than the Face

In game rips the body skin picture can be darker than the face picture. One glow number for all skin then leaves legs, hands and neck darker than the face. Measure the mean skin colour per picture, give the skin faces of each clothing part their own material (same textures), and raise only that material's `fEmissiveMapFactor`, the same number in R, G and B.

| Chisa (Wuthering Waves), `fBaseMapFactor 0.2` | Skin colour in the picture | `fEmissiveMapFactor` |
|---|---|---:|
| Face | `255 / 222 / 213` | `6.5` |
| Neck, chest | `245 / 208 / 202` | `7.3` |
| Legs, arms, hands | `220 / 191 / 183` | `9` |
| Hair, bangs | | `5.5` |
| Clothes, eyes, rest | | `5` |

Daylight look approved by the owner `[confirmed in game]`; dark places `[untested]`, high numbers can shine there. Raising all skin to `5.5` alone made no visible difference `[confirmed in game]`. When picking skin faces by hand, check the fingertips, the back of the neck and that no sock or shoe is included: they are easy to miss.

### UV-Covered Effective Emissive Calibration (`cece8258/mhwi-modding (MIT)` `X8` & `实战/05`) `[measured]`
- Rasterize every UV triangle for a material (filtered by armor piece!) onto a `1024²` mask using **each triangle's own signed area** (`inside = (cross_sum * signed_area_2) < 0`) so mirrored UV islands are included.
- Compute `Effective Emissive = fEmissiveMapFactor × mean(rgb[mask])` and overexposure share `mean(bright * EmiF >= 1.0)`.
- **Never copy CB coefficients across different texture brightness scales**: e.g., a reference mod with linearly halved textures (`×0.52`) using `EmiF = 8.0` has effective emissive `8.0 × 0.52 ≈ 4.16` — applying `EmiF = 8.0` to full-brightness (`×1.0`) textures doubles the glow; use `EmiF ≈ 4.0` instead.

### Hair and Outline RMT Roughness Patching `[confirmed in game]`
- **Hair RMT (`RMT_hair.tex`, roughness `0.90`)**: Prevents harsh blue/white moonlight specular sheen on anime hair at night. For a flat BC1 RMT `.tex`, fill every 8-byte block from `mip0` to EOF with `c = ((round(0.9 * 31) & 31) << 11) | 31; blk = struct.pack("<HHI", c, c, 0)`. For BC7 RMT (`format 30`), convert a constant `4×4` or `256×256` RGBA PNG (`R = 230`, `G = 0`, `B = 0`, `A = 255`) using TexConv (`BC7_UNORM`).
- **Outline RMT (`RMT_outline.tex`, roughness `0.98`)**: Flat `4×4` RGBA PNG (`R = 250`, `G = 0`, `B = 0`, `A = 255`) converted to `format 30`.
- **Texture path rules**: Mod-owned textures use relative paths under `nativePC` without leading `nativePC\` and without `.tex` (e.g. `pl\<mod_id>\Body_BML`). Engine defaults must keep `Assets\default_tex\...` (e.g. `Assets\default_tex\null_black`, `null_NM`, `null_RMT`, `noise_LIN`, `null_gray_LIN`) — never prepend a mod folder or invent non-existent default names `[measured]` (credit `cece8258/mhwi-modding (MIT)`).
