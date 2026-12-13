# `.ctc` (Chain Physics) & `.ccl` (Collision Shapes)

Byte layouts are `[measured]` against roundtrip parsers/writers; gameplay effects and recommended tuning recipes live in [mhw-physics](../../mhw-physics/SKILL.md). Upstream observations from `cece8258/mhwi-modding (MIT)` are credited explicitly.

---

## 1. `.ctc` Layout

Total file size invariant:
`80 + chainCount * 80 + nodeCount * 112 == len(file)` `[measured]`

Nodes are stored sequentially in chain order (all nodes of chain 0, then chain 1, etc.).

### Header (`80 B` at `0x00`)

| Offset | Type | Field | Tag |
|---|---|---|---|
| `0x00` | `4 B` | Magic `CTC\0` (`4412483`) | `[measured]` |
| `0x04` | `u32` | Version `28` (`0x1C`) | `[measured]` |
| `0x10` / `0x14` | `u32` | `chainCount` / `nodeCount` | `[measured]` |
| `0x18` | `u32` | `attribute` | `[measured]` |
| `0x1C..0x2C` | `5 x f32` | `StepTime`, `GravityScaling`, `GlobalDamping`, `TransForceScale`, `SpringScale` | `[measured]` |
| `0x30..0x38` | `3 x f32` | `WindScaleAvg`, `WindScaleMin`, `WindScaleMax` | `[measured]` |
| `0x3C..0x44` | `3 x f32` | Wind weights | `[measured]` |

- Custom builds typically keep editor defaults (`GlobalDamping = 0.0`, wind `0.6 / 0.3 / 1.0`); vanilla capes often set `GlobalDamping = 0.5` `[measured]`.

### Chain Record (`80 B` each, starting at `0x50`)

| Offset | Type | Field | Tag |
|---|---|---|---|
| `+0` | `u32` (low byte) | `nodeCount` (joints in this chain; must be `>= 2` for a valid moving chain) | `[measured]` |
| `+4` | `u8` | `colFlag` (`4` enables CCL collision; `0` disables collision) | `[confirmed in game]` |
| `+5` | `u8` | `chaFlag` bitmask (`AngleLimit / Restitution / EndRot / TransAnim / AngleFree / StretchBoth`; typical custom `39`, vanilla capes `7`) | `[measured]` |
| `+8` / `+12` / `+16` | `u32` | `colAttr` / `colGroup` / `colType` | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `+32` / `+36` / `+40` | `3 x f32` | Gravity `(x, y, z)` in game coordinates (`cm/s²`; Y at `+36`, `-981` = full Earth gravity, `0` = zero droop) | `[confirmed in game]` |
| `+48` | `f32` | `damping` (drag / energy decay) | `[confirmed in game]` |
| `+52` | `f32` | `transForce` (movement follow / inertia; `0.0` preserves bounce inertia, negative values push outward/trail) | `[confirmed in game]` |
| `+56` | `f32` | `spring` (pull-back force toward rest pose) | `[confirmed in game]` |
| `+60` / `+64` / `+68` | `3 x f32` | `LimitForce` / `Friction` / `Reflect` | `[measured]` |
| `+72` | `f32` | `WindRate` (custom builds `~0.1`; vanilla capes `0.3`–`0.5`) | `[measured]` |
| `+76` | `s16` | `WindLimit` (followed by `0xCD` padding) | `[measured]` |

### Node Record (`112 B` each, starting at `80 + chainCount * 80`)

| Offset | Type | Field | Tag |
|---|---|---|---|
| `+0` / `+16` / `+32` | `4 x 4 f32` (`64 B`) | Rest-frame rotation matrix (no translation; bone positions come from `.mod3`) | `[confirmed in game]` |
| `+66` | `u16` (`u8` flag) | `isParent` / first-joint flag (`1` on the root node of a chain, `0` on child nodes; must be updated when trimming top nodes) | `[measured]` |
| `+68` | `u8` | Joint limit type: `1` cone, `2` hinge, `3` oval | `[confirmed in game]` |
| `+70` | `u16` | `colShape` (`257` commonly used on collision-active nodes) | `[measured]` (`cece8258/mhwi-modding (MIT)`) |
| `+72` | `u16` | `BoneFunctionID` (must match `.mod3` bone record `+0` and be unique across all pieces under PartPhysics) | `[confirmed in game]` |
| `+76` | `f32` | Unknown float | `[measured]` |
| `+80` | `f32` | `colRadius` (joint collision sphere radius, in game cm) | `[confirmed in game]` |
| `+84` | `f32` | `angleLimit` (radians) | `[confirmed in game]` |
| `+88` | `f32` | `widthRate` / type parameter (`1.0` for hinge, `0.5` for oval aspect ratio) | `[measured]` |
| `+92` | `f32` | Unknown (vanilla coats ramp `2.5`–`60`; hypothesized as `mass` in `cece8258/mhwi-modding (MIT)`) | `[untested]` |
| `+96` | `f32` | `elastic` (hypothesized) | `[untested]` (`cece8258/mhwi-modding (MIT)`) |

### Node Rest-Frame Matrix Rule (Critical)

- **Row 0 of each node's 4x4 matrix equals the unit segment direction `normalize(head[k+1] - head[k])` in game coordinates** (Y-up, Z-forward), stored as the transpose of the minimum rotation mapping `+X` to that segment direction (`row 2` = orthogonalized `+Z`, `row 1 = row2 x row0`), with zero translation (`cece8258/mhwi-modding (MIT)` verified `0.0000` angular error across 61 chains / 242 nodes; terminal nodes often store identity).
- **Consequence:** Repositioning chained physics bones in a `.mod3` **without recomputing every node matrix in that chain** causes the in-game solver to snap joints violently and tear cloth `[confirmed in game]`. Moving non-chained auxiliary skinning bones (bones absent from `.ctc` node `+72`) is safe (`cece8258/mhwi-modding (MIT)` `[measured]`).

### Blank `.ctc` & Chain Removal

- **Blank `.ctc`:** `80`-byte header with `chainCount = 0`, `nodeCount = 0`. Ship this on every armor piece that has no custom chains so vanilla armor `.ctc` files never load and deform/crash the slot `[confirmed in game]` (handled automatically by [slot_relocate.py](../../../scripts/slot_relocate.py)).
- **Removing a chain:** Delete its chain record and all its node records, then decrement `chainCount` (`0x10`) and `nodeCount` (`0x14`). Any weighted bones left outside every `.ctc` chain become rigid children of their parent bone; if they are orphan physics bones (`id >= 300`) whose weights stretch in game, rebind those vertices to `MhBone_004` (head) or `MhBone_002` (chest) `[confirmed in game]`.
- **PartPhysics ownership criterion:** `MHWI-PartPhysics` activates physics based on whether a bone has a `.ctc` controller, not merely whether its bone ID is `>= 150` (`cece8258/mhwi-modding (MIT)` `[measured]`).

---

## 2. `.ccl` Layout (Collision Capsules & Spheres)

Total file size invariant:
`16 + recordCount * 64 == len(file)` `[measured]`

### Header (`16 B`)

| Offset | Type | Field | Tag |
|---|---|---|---|
| `0x00` | `4 B` | Magic `CCL\0` | `[measured]` |
| `0x04` | `4 B` | Version bytes `18 06 08 00` | `[measured]` |
| `0x08` | `u32` | `recordCount` | `[measured]` |
| `0x0C` | `u32` | Data size (`recordCount * 64` in vanilla; `0` on blank 16 B file) | `[measured]` |

### Collision Record (`64 B` each, starting at `0x10`)

| Offset | Type | Field | Tag |
|---|---|---|---|
| `+4` | `2 x u16` | Bone function IDs `(boneA, boneB)` anchoring the capsule endpoints | `[measured]` |
| `+8` | `u32` | Shape type: `0` = sphere (uses `boneA` + `offsetA`), `1` = capsule (`boneA` -> `boneB`) | `[measured]` |
| `+16` | `3 x f32` | `offsetA` in `boneA` local space (game cm; e.g., negative Y moves down the thigh) | `[measured]` |
| `+32` | `3 x f32` | `offsetB` in `boneB` local space (game cm) | `[measured]` |
| `+44` | `f32` | **Radius** in game cm (**NOT `+48`** — reading `+48` is a known offset bug) | `[measured]` |

### Collision Scope Rules

- **Piece isolation:** A piece's `.ctc` chains collide **only** with the `.ccl` inside that same armor part folder (`body`, `arm`, `wst`, `leg`, `helm`); `.ccl` shapes from other pieces do not interact `[measured]`.
- **Rest clearance:** Never let a `.ccl` capsule intersect a `.ctc` node's sphere at rest (instant pop-out jitter). See [mhw-physics](../../mhw-physics/SKILL.md) for backward-offset thigh capsules that preserve full radius without clipping.
- **Blank `.ccl`:** `16`-byte header with `recordCount = 0`, `size = 0`. Ship on every armor piece without custom collision shapes so vanilla armor capsules never bleed through on slot ports `[confirmed in game]`.
