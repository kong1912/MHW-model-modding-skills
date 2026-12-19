# Effect Field Values and Recipes

Evidence tags match [SKILL.md](../SKILL.md): `[confirmed in game]`, `[measured]`, `[untested]`.
Frames are `60 fps` unless noted. Use the EFX Editor add-on's Field Descriptions for full per-block documentation.

## 1. File Structure Overview `[measured]`

| Section | Meaning |
|---|---|
| Labels | `Actions` first, then one label per main body including the root (note: naive parsers often get this offset wrong; verify against the EFX Editor add-on's label order) |
| Actions | `PLAYEFX` (launches another `.efx`) / `PLAYEMITTER` (triggers entries inside this `.efx`), fired by `PTLIFE` or `PTCOLLISION` blocks |
| Extern | Colour/value tables referenced by `EXTERNREFERENCE` blocks; override emitter entry colours at runtime |
| Entries | One emitter each: `TRANSFORM3D`, `PARENTOPTIONS`, `SPAWN`, `LIFE` + renderer body + modifiers |
| EOF list | The direct-trigger (play) list—every listed entry runs immediately when the `.efx` is called |

- Copy/Paste Entry in the add-on does not carry `Extern` or `Action` targets across different `.efx` files (export refuses dangling references). `[measured]`
- Practical caution: single entries pasted in from unrelated `.efx` files sometimes fail to draw in game, whereas duplicating existing entries inside an `.efx` that the move already plays reliably works. `[confirmed in game]`

## 2. Field Cheat Sheet

| Block.Field | Value / Meaning | Tag |
|---|---|---|
| `PARENTOPTIONS.jointNo` | `-1` = caller's bone; `30` = right hand; `47` = Dual Blades left hand; `200` = blade/tip bone; `0` = root; `1` = hips; `2` = sternum/chest | `[measured]` |
| `PARENTOPTIONS.particleUseLocal` | `1` = particles travel with the bone; `0` = stay in world space where spawned (trails, smoke) | `[measured]` |
| `PARENTOPTIONS.relationPos` / `relationRot` | `(1,1,1)` follow parent; `(2,2,2)` keep spawn position; `relationRot (0,0,0)` = ignore parent rotation (keeps ground/vault discs flat on weapon calls) | `[confirmed in game]` |
| `SPAWN` `spawnFlags = 32` + `spawnFrame = 0` | Spawns indefinitely; add a finite timer or set `spawnFlags = 0` + fixed `loopNum` for one-shot moves | `[confirmed in game]` |
| `SPAWN.spawnFrame` | Not a start delay; start delay is `emitterDelayFrame` | `[measured]` |
| `LIFE` | `appear` / `keep` / `vanish` frames; `indefiniteLifespan = 1` runs until the caller ends | `[measured]` |
| `TRANSFORM3D.resize` | Emitter scale; `0` hides the entry without breaking references | `[measured]` |
| `VELOCITY3D` | Evaluated in the **emitter's** local frame—zeroing a template's rotation can send flames sideways | `[confirmed in game]` |
| `SCALEANIM.sizeScalarAdd` | Added every frame (e.g., `+0.2`/frame inflates a flame to ~3 m wide) | `[measured]` |
| `ROTATEANIM.spin_velocity` | Degrees per 60 fps frame (`10` ≈ 0.58 s/rev); negative = clockwise viewed from the front | `[confirmed in game]` |
| `SHADERSETTINGS.blendStateType` | `0` opaque, `1` alpha, `2` additive, `3` subtract (subtract can leave unwanted dark/blue lines) | `[confirmed in game]` |
| `SHADERSETTINGS.depthBias` | `-50` draws cleanly over a glowing blade; body-attached cards: `-2` sank, `-5` clean, `-15` showed through bust; ground circles on slopes: `-100` | `[confirmed in game]` |
| `BILLBOARD` / `PLANE` `blendMode` | `0` = emissive off (brightness ignored -> faint); set `1` for glowing sprites | `[confirmed in game]` |
| `UVSEQUENCE.loopingMode` / `loopingOrientation` | `1` / `0` = steady sequential loop; `42` / `3` = play once + random flips/orientation | `[confirmed in game]` |
| `UVSEQUENCE.playSpeed` | `1.0` = 30 flipbook frames per second (verified from in-game video) | `[measured]` |
| `MESH` `tracking_flags = 4` | Billboard/camera-facing mode (flat discs vanish edge-on unless set) | `[confirmed in game]` |
| `MESH` `tracking_flags = 6` | Mesh follows the bone position but **not** its rotation (wiki EFX-Effect-Editing) | `[untested]` |
| `MESH` colour / material | `mod3Path` for mesh; texture slots named `slotpath_<set>_<hash>`; `BOOL` fields use `bool_value` | `[measured]` |
| Add-on array fields | `INT3` / `FLOAT6` properties must be written via `int3_value` / `float6_value` (writing generic fields silently leaves spread/position unchanged) | `[confirmed in game]` |

### Speed units `[measured]` (read from the EFX Editor 0.7.8 simulator, 60 fps)

Mixing these up is a silent failure: a sweep set 60x too slow sits on the empty part of its texture and looks like "the effect never shows".

| Field | Unit |
|---|---|
| `UVCONTROL.uv1_offsetAdd` / `uv2_offsetAdd`, `scaleAdd` | per **second** (whole texture = `1.0`); the `Coef` fields multiply every frame |
| `TRANSFORM3D.translation_velocity` / `rotation_velocity` / `scale_velocity` | per **second**; `_modifier` multiplies every frame |
| `RIBBONBLADE.contractionSpeed`, `flowSpeed`, `HOMING.turnRate` / `acceleration` | per **second** |
| `ROTATEANIM`, `SCALEANIM`, `VELOCITY3D.speed` / `gravity` | per **frame** |
| `SPAWN.revivalLoop` | number of rounds; **`0` = respawns forever**, one-shot effects need `1` |
| `UVCONTROL` four-value fields | `[U, U random, V, V random]` (index `2` is V, not index `1`) |

## 3. Verified Recipes

### Katana-Style Visible Blade Trail (Sword and Shield) `[confirmed in game]`
- `RIBBONBLADE` **without** `REFRACTION`.
- Two layers:
  - Body: `width = 95`, `length = 30`, `emissive = 0`
  - Core: `width = 57`, `length = 22`, `emissive = 1.5`
- Motion & life: `contractionSpeed = 0.35`, `interpolationCount = 10`, `keep = 3`, `vanish = 20` (faster values like `0.9` / `4` / `1–10` felt overly abrupt).

### Thin Glowing Blade Trail (Sword and Shield) `[confirmed in game]`
- `width = 20`; texture constant across `v` (time) with a soft bright line centred in `u` (core) plus a wider outer halo.
- Core uses additive blend (`blendStateType = 2`) with the glow preset; tinted body; tail alpha fades to `0`.

### Greatsword Full-Edge Slash Trail `[confirmed in game]`
- Attach to joint `30`, `depthBias = -50`.
- `RIBBONBLADE` extrudes **one-sided** from the attachment point along `widthDirection` (`5` = `-Z`) for `width` cm: attach at the blade tip edge and set `width` to blade length (e.g., `205` cm).
- Short lifespan (`12` / `8` frames) keeps the trail active strictly during the slash window.

### Dual Blades Multi-Layer Visible Trail `[untested]`
- Observed in studied community mods: `RIBBONBLADE` `width = 150–160`, `length = 5–10`, `emissive = 30–100`, `contractionSpeed = 2000–2500` with `maxLengthLimit = 40–350`, `lengthMode = 1`; 2–3 layers on joint `200` at staggered offsets.

### Particles Thrown Along a Weapon Swing (Petals / Leaves) `[confirmed in game]`
- Duplicate `BILLBOARD` entries inside the move's `.efx` with `relationPos/Rot = (1,1,1)`, `particleUseLocal = 0`, `constRelease = 2`, emitter shape range `(6, 0, 6, 0, 6, 0)`.
- Spread spawn timing across the swing (e.g., 2 particles every 2 frames x 6 bursts).
- Use the unlit self-lit glow preset (Section 6) so textured sprite colours do not get recoloured by lit debris shaders.

### Always-On Spinning Armour Mesh (e.g., Head-Mounted Ornament / Clock Hands) `[confirmed in game]`
- Start from a working always-on armour `.efx`.
- Use boneless `MESH` entries attached to the head joint; position/orient in game axes (`+X` = hunter's left, `+Y` up, `+Z` forward); animate rotation with `ROTATEANIM` around model `+Z`.

### Body-Attached Flipbook Flame Card `[confirmed in game]`
- Adapt a vanilla always-on eye-glow entry (e.g., from `<UNPACKED_CHUNKS>/vfx/efx/pl/pl086_0000`) into a `PLANE` fixed to sternum bone `2`.
- Single indefinite particle, custom 40-frame flipbook (`UVSEQUENCE.playSpeed = 4` -> ~0.33 s loop), `blendStateType = 1`, `blendMode = 1`, `depthBias = -5`, size ~`13 cm`.

### Radial / Expanding Ring Arrays `[measured]`
- Duplicate emitter entries with `TRANSFORM3D` Y-rotation stepped by `k * (360 / N)`, add Y spin via `ROTATEANIM`, vertical lift via `VELOCITY3D` Y, and off-centre mesh geometry + scale growth to produce an expanding ring.

## 4. Size Targets (Headless Simulator Calibration) `[measured]`

| Effect Role | Target Diameter / Span (cm) |
|---|---|
| Small puffs | `15–30` |
| Sparkles | `8–18` |
| Icons / small emblems | `12–38` |
| Slash scratches | `60–105` |
| Hand glow | `60–110` |
| Ground stamp | `80–140` |
| Finisher / finale burst | `150–260` |

Watch out for inherited growth modifiers (`SCALEANIM`) on copied vanilla glow entries: zero out growth or measure peak size over the entire lifetime.

Size is relative to the weapon: `7–13 cm` flames were invisible on a `2.4 m` greatsword. `[confirmed in game]`

## 5. Cleanup and Spawn Cost `[confirmed in game]`

- Entries left on the EOF play list with `alpha = 0`, `brightness = 0`, or black colour still allocate and simulate particles every trigger.
- Audit unused entries, remove dead entries from the play list first, and only delete entries that are both off the play list and unreferenced by any `Action`/`Subselect` block—then drop their orphaned `.tex`/`.uvs` files.
- Measured example on a single weapon build: removing 193 dead entries shrank the VFX payload from `10.7 MB` to `6.3 MB` with zero visual change.

## 6. Self-Lit Shader Preset Scan `[measured]`

Scanning 446 vanilla weapon `.efx` files shows two dominant billboard shader setups:
- **Self-lit steady alpha** (338 vanilla billboards): `blendStateType = 1`, `presetId = -1244494558`, `lightFactor = 0`, `shadowFactor = 0`, `reflectance = 0`. Keeps painted sprite colours bright and consistent across lighting conditions.
- **Plain scene-lit alpha**: `presetId = -1`, `lightFactor = 1` (dims strongly in caves and at night).
