# `.mrl3` (Materials) & `.tex` (Textures)

All offsets are `[measured]` against working parsers/patchers unless tagged otherwise. Statistical census values and dictionary lookups from `cece8258/mhwi-modding (MIT)` are credited explicitly.

---

## 1. `.mrl3` Layout

| Section | Size / Offset | Fields |
|---|---|---|
| Header | `40 B` at `0x00` | Magic `MRL\0` (`u32 5001805`), `version 12` (`u32 @ 0x04`), `timestamp` (`u64 @ 0x08`), `materialCount` (`u32 @ 0x10`), `textureCount` (`u32 @ 0x14`), `textureOffset` (`u64 @ 0x18`), `materialOffset` (`u64 @ 0x20`) |
| Texture entry | `272 B` (`0x110`) each | ASCII path, null-padded, from `+16` to `+272` (omit `nativePC/` prefix and `.tex` extension); fixed-length, safe to rewrite in place |
| Material entry | `56 B` (`0x38`) each | `+0x00 typeID`, `+0x04 nameHash`, `+0x08 mmtrHash`, `+0x0C shaderHash`, `+0x10 blockSize (u32)`, `+0x14 surfaceCoef (2 B)`, `+0x16 resourceCount (u16; actual entries = value / 2)`, `+0x18 alphaCoef / header flag (4 B)`, `+0x30 blockOffset (u64)` |
| Resource entry | `16 B` each (at `blockOffset`) | `+0x00 typeByte` (`0xC0` CB, `0xC1` sampler, `0xC2` texture), `+0x04 resHash`, `+0x08 resValue`, `+0x0C unk` |

### Key `.mrl3` Rules

- **Material name hash:** `nameHash = (~zlib.crc32(name.encode("ascii"))) & 0xFFFFFFFF` (`crc32(name) ^ 0xFFFFFFFF`). Plain `crc32` fails `[measured]` (2738/2738 verified in `cece8258/mhwi-modding (MIT)`).
- **Resource slot lookup:** Look up resource names using `master_material_dict[str(mmtrHash)]["resourceDict"][str(resHash >> 12)]` — **not** the resource entry's disk `typeID` (CB `typeID` carries a constant `0xDCDC0` low pattern and fails dictionary lookups) (`cece8258/mhwi-modding (MIT)` `[measured]`).
- **Dual meaning of `resValue`:**
  - For texture resources (`0xC2`): **1-based index** into the texture table (`0` = unbound). Common binding hashes: RMT `0x93FA6000`, Normal `0xC2545000` `[measured]`.
  - For CB resources (`0xC0`): byte offset inside the material block. For `PL_Mt` (24 resources, `blockSize = 752`), the main local CB fields start `32` bytes after the first `0xC0` resource whose offset sits past the resource list `[measured]`.
- **Dead material / live-slot pruning:** MHW never instantiates `.mrl3` materials that no `.mod3` in that piece references `[confirmed in game]` (also in `cece8258/mhwi-modding (MIT)`). When pruning unused `.tex` files from a mod, compute live slots **per piece** (each piece has its own `.mod3` + `.mrl3`) and verify every live slot resolves to an existing file in the zip (or a valid vanilla `Assets\default_tex\null_*` path — never prepend a mod folder prefix to `Assets\default_tex\...`).
- **Each piece has its own `.mrl3`:** Patching `body.mrl3` does not affect `helm`, `arm`, `wst`, or `leg` (`cece8258/mhwi-modding (MIT)` `[measured]`).

---

## 2. `PL_Mt` Constant Buffer (CB) Offsets

Offsets relative to `CBMhMaterialPLLocal__disclosure` start (`cece8258/mhwi-modding (MIT)` dictionary layout; factors marked `[confirmed in game]` verified live):

| Field | Offset | Type | Typical Anime / Mod Value | Tag |
|---|---|---|---|---|
| `fBaseMapFactor__uiColor` | `0` | `float[4]` | `0.3`–`0.4` (cel/pseudo-emissive recipe); `1.0` for standard PBR | `[confirmed in game]` |
| `fEmissiveMapFactor__uiColor` | `16` | `float[3]` | `1.5`–`5.5` (with `tEmissiveMap = Albedo`); `0.0` disables glow | `[confirmed in game]` |
| `fMetalic__uiUNorm` | `28` | `float` | `1.0` (let RMT map control; zeroing alone under emissive recipe darkens surfaces) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `fRoughness__uiUNorm` | `32` | `float` | `1.0` (let RMT map control) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `fSpecular__uiUNorm` | `36` | `float` | `1.0` (some template slots default to `0.0`, causing overly bright white diffuse) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `fSubSurfaceBlend__uiUNorm` | `40` | `float` | Template default | `[untested]` (`cece8258/mhwi-modding (MIT)`) |
| `fTranslucency__uiUNorm` | `48` | `float` | Template default (`~0.3`) | `[untested]` (`cece8258/mhwi-modding (MIT)`) |
| `bBaseColorEmissive` | `52` | `bbool` | Template default | `[untested]` (`cece8258/mhwi-modding (MIT)`) |
| `bBackFaceNormalFilp` | `56` | `bbool` | Template default | `[untested]` (`cece8258/mhwi-modding (MIT)`) |
| `bUseCMM` | `68` | `bbool` | Template default | `[untested]` (`cece8258/mhwi-modding (MIT)`) |
| `fEmissiveBlendColor__uiColor` | `288` | `float[3]` | Template default | `[untested]` (`cece8258/mhwi-modding (MIT)`) |
| `fDetailNormalBlend__uiUNorm` | `316` | `float` | Template default | `[untested]` (`cece8258/mhwi-modding (MIT)`) |

> **Disabling emission cleanly:** `Assets\default_tex\null_black` has `alpha = 1`, which can still act as a full emissive mask on some shaders; always set `fEmissiveMapFactor = 0.0` **and** bind a clean black/zero-alpha map so neither path emits (`cece8258/mhwi-modding (MIT)` `[measured]`).

---

## 3. Material Header Flags (`+0x14` / `+0x18`)

| Field / Value | Use | Tag |
|---|---|---|
| `+0x18 = 80 70 04 00` (+ CB float `+348 = 1.0`) | **Opaque** main surfaces: skin, body, cloth, hair cards (still supports alpha-cut cutouts) and dark-ink inverted-hull outlines. | `[confirmed in game]` |
| `+0x18 = 00 70 04 06` | **Overlay / translucent pass**: eyelashes, irises, eye highlights only. Assigning this to whole outfits or skin overlays causes depth-sorting see-through holes in game. | `[confirmed in game]` |
| `+0x14 = 00 11`, `+0x18 = 00 70 04 04` | Alternative single-sided inverted-hull outline material header (also requires `tAlbedoBlendMap` bound to prevent white snow tinting, `cece8258/mhwi-modding (MIT)`). | `[confirmed in game]` |

---

## 4. `.tex` Container Layout (`184 B` Header + Mip Table + DDS Payload)

All header fields are little-endian `u32` (`u32@N` = byte offset `4 * N`):

| `u32` Index (Byte) | Field / Invariant | Tag |
|---|---|---|
| `0` (`0x00`) | Magic `TEX\0` (`5784916`) | `[measured]` |
| `1` (`0x04`) / `4` (`0x10`) / `8` (`0x20`) | Constant `16` (version) / `2` / `1` (depth) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `5` (`0x14`) | `mipCount` (e.g., `11` for 1024², `12` for 2048², `13` for 4096²) | `[measured]` |
| `6` / `7` (`0x18` / `0x1C`) | `width` / `height` | `[measured]` |
| `9` (`0x24`) | `format` code (see enum table below) | `[measured]` |
| `17` (`0x44`) | **sRGB/BC7 flag lockstep:** `1` for formats `{28, 30, 31}`, `0` for `{22, 23, 26}` (2345/2349 across 109 mods) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `22..29` (`0x58..0x74`) | `0xFFFFFFFF` (`32 B` of `0xFF`) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `30` (`0x78`) | `width` (repeated) | `[measured]` |
| `31` / `34` / `37` (`0x7C` / `0x88` / `0x94`) | Packed **width**: `(W << 16) | (W >> 1)` for block-compressed formats (2338/2349); `(W << 16) | W` for raw formats (`9`, `19`) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |

- **Mip offset table:** Immediately follows at byte `184`; `mipCount` entries of `(absOffset u32, 0 u32)`. `mip0_offset == 184 + 8 * mipCount` `[measured]`.
- **Payload:** Raw DDS bytes with the DDS file header stripped (`128 B` legacy header, or `148 B` DX10 extended header) `[measured]`.
- **Always rewrite `@5`, `@6`, `@7`, `@9`, `@17`, `@30`, and `@31/@34/@37`** whenever changing texture dimensions or format! Leaving stale `4096` packed-width values in `@31/@34/@37` is a common header bug (`cece8258/mhwi-modding (MIT)`).

### Format Enum & Role Consensus

Authoritative `MHW_TEX_FORMAT` enum (from MHW Model Editor `file_tex.py`, cross-checked against 2,349 real mod `.tex` files in `cece8258/mhwi-modding (MIT)` plus our uncompressed eye format `9`):

| Code | Format | `@17` Flag | Role & Usage | Tag |
|---|---|---|---|---|
| `31` | `BC7_UNORM_SRGB` | `1` | **Albedo & Emissive color maps** (99.2% / 99.0% of third-party mod slots) | `[confirmed in game]` |
| `30` | `BC7_UNORM` (linear) | `1` | **RMT** (70.5%) & custom **CM/CMM masks**; also linear BC7 normals | `[confirmed in game]` |
| `26` | `BC5_UNORM` | `0` | **Tangent-space normal maps** (73.8% of mod normal slots; always raw linear) | `[confirmed in game]` |
| `22` / `23` | `BC1_UNORM` / `BC1_UNORM_SRGB` | `0` | Legacy/vanilla color or 2-channel normal maps | `[measured]` |
| `28` | `BC6H_UF16` | `1` | HDR maps (avoid for standard RMT) | `[measured]` |
| `9` | `R8G8B8A8_UNORM_SRGB` (raw) | `0` / template | Uncompressed RGBA8 with per-mip hard-cut alpha & edge padding — eliminates speckled eyes/irises/lashes when DLSS is off | `[confirmed in game]` |

---

## 5. Safe `.tex` Authoring Rules

1. **Use power-of-two dimensions (`>= 4` multiples)** (`512`, `1024`, `2048`, `4096`) so block-aligned and plugin mip-offset formulas match identically (`cece8258/mhwi-modding (MIT)` `[measured]`).
2. **Encode color PNGs with `TexConv -f BC7_UNORM_SRGB -srgb`** (omitting `-srgb` produces ~2x over-bright textures) and decode mip 0 back to compare mean luminance against the source PNG `[confirmed in game]`.
3. **Never gamma-convert normal maps.** An accidental sRGB->linear pass shifts neutral `(127, 127)` down to `(54, 54)`, tilting every surface normal by ~54° (`cece8258/mhwi-modding (MIT)` `[measured]`).
4. **Ship full mip chains** (especially on VFX and hero textures) to prevent distant shimmering/blockiness; pad RGB colors into `alpha == 0` regions to stop white/black mip bleed on face and hair textures `[confirmed in game]`.
