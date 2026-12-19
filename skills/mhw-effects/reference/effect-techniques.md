# Effect Techniques for Any Weapon or Armour (general, from the Long Sword study)

Evidence tags match [SKILL.md](../SKILL.md). **Every technique on this page is `[untested]`** for general use: the numbers come from reading five Long Sword effect mods file by file ([longsword-mods-study.md](longsword-mods-study.md)), not from our own in-game tests. Promote an item to `[confirmed in game]` only after one isolated in-game test on a real build, and note which weapon class it was tested on.

Use this page for the **look** (layers, textures, timing, animation). Use [SKILL.md](../SKILL.md) and [rules-and-values.md](rules-and-values.md) for the **mechanics** (which call fires, joints, finite life, texture rules), which always win when they disagree.

## 1. Plan the Effect Before Building

1. Write a short **timeline** per move, in 60 fps frames: wind-up -> flash -> main shape -> afterglow -> fade. Example from a big cut: charge star `0–36`, flash at the hands `3–23`, main slash pieces `26–76`, shards `28–45`, final burst `49`. `[untested]`
2. Give each phase its own entries (or its own `.efx` per `.epv3` record when the move has several records, like the Helm Breaker phases). `[untested]`
3. Decide **colour roles** first: dark base, mid tone, bright core, and an optional dark rim. Never put one hue on everything. `[untested]` (a blanket recolour looking flat is `[confirmed in game]`)

## 2. Layering

| Technique | How | Tag |
|---|---|---|
| Stack thin layers instead of one wide strip | 3–5 `RIBBONBLADE` (or `MESH`) layers on the same bone: edge, core, tint, dark rim, sparkle. Thin widths (~25) with fast snap-back (`contractionSpeed` 250–1500) | `[untested]` |
| Bright core | Additive (`blendStateType 2`), high emissive (100–250) | `[untested]` |
| Tint layer | Low emissive (~10), wider, carries the theme colour | `[untested]` |
| **Dark rim / depth layer** | A layer with **negative emissive** (-6 on trails, -25 on big mesh pieces) draws darker than the scene and gives contrast in bright areas. Keep it additive like the studied mods: our one try with alpha blend (`blendStateType 1`) and a dark colour drew a solid black band in game | `[untested]` |
| Same mesh, many materials | Repeat one effect mesh as several entries, each with a different material and emissive rate (1, 7, 15, 20, 45, 150...), so glow, void, rim and sparkle sit on one shape | `[untested]` |
| Sparkle dust | Hundreds of tiny particles (5–20 cm, high brightness) around the main shape; tiny is fine because there are many | `[untested]` |

## 3. Textures

| Technique | How | Tag |
|---|---|---|
| Paint white/grey shapes, colour in the entry | Crescents, rings, 4-point stars, cracks, shards, noise, soft bands in greyscale; colour comes from the entry/slot, so one texture serves many layers | `[untested]` (painted colours ignoring tint is `[confirmed in game]`) |
| Flipbooks for change over time | 2x2 / 4x4 sheets for crescent dissolve, cracks, shards; big fire flipbooks up to 64 frames | `[untested]` |
| Long strips for ribbons and meshes | Wide or tall strips (4096x256, 2048x256, 256x8192) so the texture is not stretched along the trail | `[untested]` |
| Gradient masks | Alpha-gradient textures fade the ends of meshes and ribbons instead of a hard cut | `[untested]` |
| Colour ramps | 512x512 gradient textures to map brightness to colour | `[untested]` |
| Formats | BC7 sRGB (31) for colour, BC7 linear (30) for masks/data; full mip chain; black RGB where alpha = 0 on additive | sRGB/mips/black-RGB rules `[confirmed in game]`, linear-mask format `[untested]` |
| Colour pictures only when colour is the content | e.g. a nebula or a painted fire flipbook | `[untested]` |

## 4. Timing

| Technique | How | Tag |
|---|---|---|
| Staggered life | Spawn pieces together but give lives of different lengths (e.g. 39–50 frames) so they vanish one after another | `[untested]` |
| Staggered delays | Thin cut lines with delays `0–17` frames read as a fast flurry | `[untested]` |
| Delayed aftermath | Shards or a shatter that start late (e.g. +85 frames) sell a "delayed" hit | `[untested]` |
| Finite everything | Every one-shot entry gets a finite spawn and life | `[confirmed in game]` |

## 5. Animation

| Technique | How | Tag |
|---|---|---|
| Scrolling textures | `UVCONTROL` `uv1_offsetAdd` `0.1–3.0` per **second** with tiling (`4–12`) makes flowing energy on a still mesh | `[untested]` |
| Effect meshes for big shapes | Big moves are `MESH` pieces (crescent bands, rings, plates), with billboards only as accents | `[untested]` |
| Reuse vanilla effect meshes | Barriers, floating stones, discs from vanilla `vfx/mod` can be reused instead of modelling | `[untested]` |
| Cut lines | Many thin `RIBBON`s (width ~5, emissive ~100) plus one long thin refraction plane | `[untested]` |
| Always-on flowing shapes | Ribbon/curl meshes around a blade or body with very high emissive (200–10000) and end-fade masks | `[untested]` |

## 6. Light and Screen

| Technique | How | Tag |
|---|---|---|
| Light flashes | Point-light behaviour at the hands or on the main shape lights the scene for a moment | `[untested]` (crit sparks' point light is `[measured]`) |
| Screen effects | `PTBEHAVIOR` entries for blur, black-and-white, colour light, scar decals. Use rarely: they affect the whole screen | `[untested]` |

## 7. Colour Slots

- Table colour slots multiply. Dark slot values (e.g. `64–170, 0, 0`) give deep colours; bright values give neon. `[untested]`

## 8. Test Plan to Promote These

Test one technique at a time on a private table (never shared files), with a clip per test:
1. Negative-emissive dark rim on an existing trail (smallest change, biggest expected gain).
2. Thin 3-layer trail stack vs current trail.
3. One `MESH` crescent with 3 materials and staggered life on one big move.
4. `UVCONTROL` scrolling on an always-on mesh.

Record the result here and change the tag.
