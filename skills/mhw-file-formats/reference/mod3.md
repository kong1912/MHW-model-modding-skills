# `.mod3` Format (Skeleton & Meshes)

Everything below is `[measured]` against byte-for-byte roundtrip parsers/writers unless tagged otherwise. Upstream findings from `cece8258/mhwi-modding (MIT)` are credited explicitly.

---

## 1. Header

| Offset | Type | Field |
|---|---|---|
| `0x00` | `4 B` | Magic `MOD\0` (version `u16` at `0x04` = `237` in Iceborne player armor) |
| `0x06` / `0x08` / `0x0A` | `u16` | `boneCount` / `meshCount` / `materialCount` |
| `0x0C` / `0x10` / `0x14` | `u32` | `vertexCount` / `faceCount` (total index count) / unknown |
| `0x18` | `u64` | Vertex buffer size in bytes |
| `0x20` | `u32` | Group count |
| `0x30` | `8 x u64` | Section offsets: `bones (0x30)`, `groups (0x38)`, `materials (0x40)`, `meshes (0x48)`, `vertices (0x50)`, `faces (0x58)`, `trailing (0x60)`, `unknown (0x68)` |

- Standard writers place the bone block at byte `320` (header + padding) and align sections to 16 bytes.
- **Self-check:** `materialOffset + materialCount * 128 == meshOffset` `[measured]` (also verified in `cece8258/mhwi-modding (MIT)`).

---

## 2. Bone Block & Per-Piece Bone ID Spaces

Layout at `boneOffset` (for `N = boneCount`):
1. `N x 24 B` bone records (`<HBBff3f`)
2. `N x 64 B` local matrices (`4 x 4 f32`)
3. `N x 64 B` inverse-bind (world) matrices (`4 x 4 f32`, starting at `boneOffset + 88 * N`)
4. `512 B` remap table (`remap[bone_id] = bone_index`, `0xFF` = unused)

### 24-Byte Bone Record (`<HBBff3f`)

| Offset | Type | Field |
|---|---|---|
| `+0` | `u16` | Bone function ID (must be `<= 511` to fit the 512 B remap table; custom physics IDs typically `>= 300`) |
| `+2` | `u8` | Parent bone index (`255` = root / none) |
| `+3` | `u8` | Symmetry / mirror bone index (`255` = none) |
| `+4` / `+8` | `f32` | Unknown / approximate length |
| `+12` | `3 x f32` | Local translation offset from parent (world position = sum up the parent chain) |

### Hard Limits & Per-Piece Rules

- **Max 255 bones per piece:** Vertex bone slots and parent indices are `u8`, capping each piece `.mod3` at `<= 255` bones `[confirmed in game]`.
- **Bone IDs `<= 511`:** Indexed directly into the 512-byte remap table `[measured]`.
- **No per-bone rest orientation:** Bit-level audits show `.mod3` bone matrices store identical orientation axes across bones; only translations differ (`cece8258/mhwi-modding (MIT)` `[measured]`).
- **Per-piece `MhBone_NNN` namespace hazard** (`cece8258/mhwi-modding (MIT)` `[confirmed in game]`): The four body-armor pieces (`body`, `arm`, `wst`, `leg`) do **not** share identical meanings for every auxiliary bone number! For example, `MhBone_194/195/197/198` can be wrist-support bones inside `arm` while referring to chest/bust bones inside `body` and `wst`. Always verify a bone's world `head` position and parent bone inside the target piece before placing a mesh there; never match bones across pieces by numeric ID alone.
- **Fallback root:** When rebinding dropped bones or creating an invisible empty-piece placeholder, use universal core skeleton IDs present in every piece (e.g., `MhBone_002` Chest or `MhBone_001` Spine; `MhBone_004` Head for head/hair locks) `[confirmed in game]`.

---

## 3. Material Name Table

- `materialCount x 128 B` null-terminated ASCII/Latin-1 strings at `materialOffset`.
- Each unique material name appears once; meshes reference it by index.
- At runtime, MHW matches `.mod3` material names to `.mrl3` entries via `crc32(name) ^ 0xFFFFFFFF` (table order does not need to match `.mrl3` order) `[measured]`.
- Keep **Invisible Mantles Mod Fix = OFF** in MHW Model Editor; turning it ON injects an extra `InvisibleMantlesModEmiFix` entry at index `0` `[confirmed in game]`.

---

## 4. Mesh Table (`80 B` per Mesh at `meshOffset`)

| Offset | Type | Field |
|---|---|---|
| `+0` | `u16` | Shadow flags: bit `0x2` = casts real-time shadow (vanilla body/face `19` or `3`; eye/lens `17` or `1`) |
| `+2` | `u16` | Vertex count (`<= 65535` per submesh) |
| `+4` | `u16` | Group ID |
| `+6` | `u16` | Material index (into `.mod3` material table) |
| `+8` | `u16` | LOD mask (`65535` = all LODs; also `1` in single-LOD exports) |
| `+14` | `u8` | Vertex stride (bytes per vertex) |
| `+16` | `u32` | `vertexSub` (base vertex index added to face indices) |
| `+20` | `u32` | `vertexOffset` (byte offset inside vertex buffer) |
| `+24` | `u32` | Vertex block-type hash (see Section 5) |
| `+28` | `u32` | Face start counted in **indices** (byte offset = `faceOffset + 2 * faceStart`) |
| `+32` | `u32` | Index count (`triangles * 3`) |
| `+36` | `u32` | `vertexBase` |
| `+41` | `u8` | Bounding-box count for this mesh |
| `+42` | `3 x u16` | `meshIndex + 1`, first vertex, last vertex |
| `+60` | `u32` | Cumulative first vertex |

- Vertex data for a mesh begins at `fileVertexOffset + mesh.vertexOffset + stride * (vertexSub + vertexBase)`.
- Face indices are `u16` values including `vertexSub`; subtract `vertexSub` to obtain mesh-local vertex indices.
- Bounding-box section immediately follows the mesh table: `u32 count` + `count x 144 B` bounding boxes.
- *Upstream reconciliation:* `cece8258/mhwi-modding (MIT)` refers to `+28` as a triangle count; verified roundtrip parsers confirm `+28` is an **index** count (`faceOffset + 2 * start`) `[measured]`.

---

## 5. Vertex Block Formats

| Block Hash | UV Sets | Max Weights | Vertex Color |
|---|---|---|---|
| `0xF637401C` / `0xF471FE45` | 1 / 2 | 4 | No |
| `0x3C730760` / `0xB2FC0083` | 1 / 2 | 4 | Yes |
| `0x81F58067` / `0x83B33E3E` | 1 / 2 | 8 | No |
| `0x366995A7` / `0xB8E69244` | 1 / 2 | 8 | Yes |

Per-vertex layout:
`position (3 x f32, +0)` | `normal (4 x int8, +12)` | `tangent (4 B, +16)` | `UVs (4 B per set, +20)` | `weights` | `bone indices (4 or 8 x u8)` | `vertex color (4 B, optional)`

- **4-weight encoding:** Single `u32` storing three 10-bit weights (`/ 1023.0`) while preserving the top 2 bits; the 4th weight is implicit (`1.0 - sum`).
- **8-weight encoding:** Adds 4 extra `u8` weights (`/ 255.0`); the 8th weight is implicit. Up to **8 weights per vertex** work natively in game `[confirmed in game]`.
- **Bone index bytes index the piece's bone table**, NOT bone function IDs — renumbering a bone's function ID in the bone record + remap table does not alter vertex bytes `[measured]`.
- **Zero normals/tangents** (`00 00 00` at `+12` / `+16`) cause black shading artifacts; verify none exist after export `[measured]`.

---

## 6. Safe In-Place Patch & Empty-Piece Recipes

| Task | Technique | Tag |
|---|---|---|
| Hide a submesh | Rewrite every `u16` face index of the mesh (across all LODs) to its first index (zero-area triangles). Note: Blender's MOD3 importer crashes when re-importing zero-area meshes — read them in Python instead. | `[confirmed in game]` |
| Disable shadow casting | Clear bit `0x2` at mesh record `+0` (`u16`). | `[measured]` |
| Lock orphan physics bones | Re-point vertex bone-index bytes referencing unchained physics bones (`id >= 300`) to `MhBone_004` (head) or `MhBone_002` (chest). | `[confirmed in game]` |
| Renumber physics IDs | Update bone record `+0`, 512 B `remap` table, and `.ctc` node `+72` simultaneously across all pieces. | `[confirmed in game]` |
| Empty armor piece placeholder | Never ship an empty `.mod3` (exporter rejects `NoMeshesInCollection`, and omitting the file lets vanilla armor bleed through). Place a tiny **3-vertex, 1-triangle** placeholder (~2 cm) buried `~3 cm` inside the chest, weighted 100% to `MhBone_002` (Chest/Spine) — never copy/shrink a limb strip, which can poke out in motion (`cece8258/mhwi-modding (MIT)`). | `[confirmed in game]` |
| Blender shape-key export trap | MHW Model Editor exports `obj.evaluated_get(dg)`, so active shape keys silently overwrite edits made only to `mesh.vertices`. Apply vertex deltas to **all** `key_blocks` or delete unused shape keys before exporting (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
