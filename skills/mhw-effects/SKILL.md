---
name: mhw-effects
description: Build, recolour, fix, or review Monster Hunter World Iceborne visual effects (.efx files, .epv3 call tables, weapon trails/glows, always-on armour effects, and per-piece effect plugins). Use whenever a task touches VFX/EFX, EPV3, EVWP table numbers, effect textures/.uvs, or an effect that does not show, has the wrong colour, or never stops.
---

# MHW Effects (`.efx` / `.epv3`)

Evidence tags: `[confirmed in game]` = verified live in Monster Hunter World: Iceborne; `[measured]` = verified in files, renders, or the headless simulator; `[untested]` = wiki, other mods, or theory.
Placeholders: `<MHW_DIR>` = game install directory, `<WORKSPACE>` = local working directory, `<UNPACKED_CHUNKS>` = unpacked vanilla game chunks, `<MODS_CACHE>` = mod manager staging cache.
Related skills: `mhw-mod-workflow` (backup, review, install, report), `mhw-toolchain` (headless Blender & EFX Editor rules), `mhw-file-formats` (byte layouts), `mhw-textures-paint` (`.tex` formats, sRGB), `mhw-troubleshooting`.

Reference files:
- [reference/rules-and-values.md](reference/rules-and-values.md): field values, recipes, size targets, units, and self-lit shader scans.
- [reference/lessons.md](reference/lessons.md): symptom -> cause table, rejected guesses, and weapon/armour class notes.
- [reference/longsword-mods-study.md](reference/longsword-mods-study.md): how five strong Long Sword effect mods are built (layered trails, `MESH` big moves, call map incl. Helm Breaker phases, shells, textures, shared hit marks).
- [reference/effect-techniques.md](reference/effect-techniques.md): the Long Sword study turned into general techniques for any weapon or armour (layering, textures, timing, animation, light). All `[untested]` until proven in game.
- [reference/weapon-maps/](reference/weapon-maps/README.md): vanilla effect map of each of the 14 weapon classes: call IDs, records, clips and frames, shells, what every effect file contains.
- [MHW EFX Editor](../mhw-toolchain/reference/addons/mhw-efx-editor.md): exact `efx.*` / `epv.*` / `uvs_*` Blender operators, pure-Python `efx_format` / `epv_format` / `efx_format.sim` API, `EFXFieldItem` backing slots, and headless export/popup caveats.
- [MHW Anim Tools](../mhw-toolchain/reference/addons/mhw-anim-tools.md): `mhw_anim_tools.inspect_lmt` and `import_selected_attached_timl` for inspecting `.lmt` TIML `EffectParameter1` call IDs.

## 1. How an Effect Gets Played

1. Nothing registers an `.efx`. The game loads a path when a caller invokes it; `nativePC/<same path>` overrides the vanilla file. `[measured]`
2. Callers: `[measured]`

| Caller | File | Notes |
|---|---|---|
| Weapon class call table | `wp/<class>/epv/hm_wpNN[_MM].epv3` | Records hold up to 4 `.efx` paths + bone ID + position + 8 EPV colour slots |
| Weapon model -> which table | `wp/<class>/<id>/mod/<id>.evwp`, `uint32` at byte `0x6C` | `0` = `hm_wpNN.epv3`, `31` = `hm_wpNN_31.epv3`. Same byte for kinsects (`wp/mus`, `hm_wp10mus_NN.epv3`); `0x74` is **not** it (`0` in all 29 vanilla kinsects, while the `0x6C` values `0`-`5` match the six vanilla kinsect tables exactly) |
| Weapon local table | `wp/<class>/<id>/epv/<id>.epv3` | Always-on / draw / sheathe groups (only some weapon slots have one) |
| Armour piece table | `pl/f_equip/plNNN_NNNN/body/epv/f_bodyNNN.epv3` | Record `101` = always on while the **full set** is worn |
| Animation | `.lmt` clip TIML `EffectParameter1` (`KeyFrameNN` + `WorkNoNN` = call ID) | Inspect TIML tracks via `mhw_anim_tools.inspect_lmt` / `import_selected_attached_timl` ([MHW Anim Tools](../mhw-toolchain/reference/addons/mhw-anim-tools.md)) |
| Shell (projectile / explosion) | `hm/wp/wpNN/shell/data/*.shlp` | Slots (body, muzzle, ground / wall / object hit...) name a call table + group + record ID directly, no call ID. Arrows, bowgun shots, horn bubbles, phial explosions ([layout](../mhw-file-formats/reference/anim-fx-vis.md)) |
| Game code | IDs never found in any `.lmt` clip (e.g., Dual Blades `2002`, `3800`, `3900/3901`, `5950`) | Hardcoded triggers (e.g., Demon Mode, trail enable, Frostcraft) |

3. A new `.evwp` table number gives that weapon a **private table**: only weapons whose `.evwp` references that number play the custom effects. Proven on Sword and Shield (tables `31`, `19`) and Insect Glaive kinsects (`31`). `[confirmed in game]`
4. A new table requires both `hm_wpNN_XX.epv3` and `wp/<class>/sound/hm_wpNN_XX.epvsp` (a byte copy of the vanilla `.epvsp` works). `[confirmed in game]` Whether a missing `.epvsp` breaks sounds is `[untested]`.
5. One call ID can match multiple records; a single call fires all matching records. `[measured]` (data structure) / firing all in one play is consistent with testing `[untested as a single isolated test]`.
6. An `.efx` plays every entry on its direct-trigger (EOF / play) list each time it is called. Entries off the play list run only when an Action invokes them. `[confirmed in game]`
   - **One file, several looks (`EFXSubIndex` / `Subselect`):** some `.epv3` records pass a bitmask (`EFXSubIndex`, e.g., `1 / 2 / 4 / 8`; `-1` = no bit) to select a specific `Subselect` entry list inside the `.efx` (for example `wp03_skill_000` lv1/lv2/lv3 or Helm Breaker `wp03_050` phases). Check the `Bit` column in [reference/weapon-maps/](reference/weapon-maps/README.md) before assuming a record plays the whole file. `[measured]`
7. Shared vanilla files (`wp00_*` Greatsword, `wp01_*` Sword and Shield, `hm_wp00.epv3`) affect **every** weapon of that class. Use a private table and dedicated texture/efx folder for single-weapon effects. `[confirmed in game]`
8. Critical-hit sparks (`cm_critical_000`, table `common/epv/cm_hitmark.epv3`) are shared across all weapons; a single-weapon crit override is not possible with file replacements alone. `[measured]`
9. Armour `.epv3` record ID `2000` appears as a per-piece effect in vanilla `pl087` data; whether it plays per piece on custom builds is `[untested]`. Per-piece armour effects can be achieved with a plugin (Section 6).

## 2. Workflow (Every EFX Edit)

1. **Start from vanilla**: find a vanilla `.efx` in `<UNPACKED_CHUNKS>` close to the target visual style and renderer type. Never rebuild from another mod's already-patched `.efx` when you can start from clean vanilla files. `[measured]`
   - **Look it up first**: keep a local *vanilla effect library* (an index of every vanilla `.efx` with a short headless-sim preview and a settings summary) and a *cookbook* (vanilla effect parts grouped by look: fire, smoke, glow, liquid, debris, electricity, sparks, with typical counts, life, speed, textures, colours, tracking and colour-layer mixes). Search both before designing a new effect, then copy a real game part for the mechanics. `[measured]`
   - **Search vanilla before calling something impossible**: many "can't be done with files" cases already exist in vanilla. Example: an effect that must sit on the ground while the hunter is airborne works by copying the ground-finder part from vanilla run/walk/draw dust `.efx` (it raycasts ~3–5 m straight down and spawns its children on the terrain, slopes and steps included). `[confirmed in game]`
2. **Map the call first**: confirm which `.epv3` table, group, record, and call ID fire on the target move (inspect `.epv3` via `epv_format.EPVFile` / `bpy.ops.epv.import_epv` and `.lmt` TIML tracks via `mhw_anim_tools.inspect_lmt` in [MHW Anim Tools](../mhw-toolchain/reference/addons/mhw-anim-tools.md), or place tinted marker sparkles in free path slots during an in-game test clip). If no record fires on that move, a file-only effect cannot trigger there. `[measured]`
   - **Which record is this move?**: look the class up in [reference/weapon-maps/](reference/weapon-maps/README.md) first: call IDs, records, clips and shells are read from the files for all 14 classes. Move names marked `[inferred]` there, and calls made by game code, still need the **marker method** in game: (1) give the weapon a private table (Section 3.1); (2) put one small marker sparkle with a different tint (and, if you have many records, a different size) into the free `path1` slot of each candidate record, keeping `path0` vanilla; (3) record one clip of the move list; (4) write down which tint shows on which move. Then save the call map in this skill. `[measured]` (method proven on Sword and Shield; other classes `[untested]`)
   - **Buffs and states switch calls**: the same move can fire a different record under a buff, a charge level, spirit level, or a powered kinsect. When an effect shows only sometimes, check which state the clip was in before changing files. `[confirmed in game]`
   - **Confirm the target visual first**: before fixing "the orange thing" or "the trail", get a still or a clip frame of exactly which effect is meant. A vague name has led to fixing the wrong effect (it was a kinsect powder cloud, not a mark). `[confirmed in game]`
3. **Edit through MHW EFX Editor** ([addon guide](../mhw-toolchain/reference/addons/mhw-efx-editor.md)): run headless Blender (`blender -b`) with `bpy.ops.efx.import_efx` -> edit `EFXFieldItem` backing slots (`byte1_value`, `int3_value`, `float6_value`) / `efx.copy_entry` & `efx.paste_entry` / `efx.eof_toggle_entry` -> `bpy.ops.efx.validate` -> `bpy.ops.efx.export_efx` -> re-import, or use its zero-`bpy` `efx_format` / `epv_format` libraries. Avoid raw hand byte edits on `.efx` binaries. In interactive Blender (`0.7.7`+), the **Batch Edit** panel syncs fields across multiple selected same-type attributes, and `0.7.8` **Use Color Editor → Darken** mode helps author dark-rim/void layers. `[measured]`
4. **Export flags**: always call `bpy.ops.efx.export_efx(..., recalc_timl_length=False, auto_sort_attributes=False)` (both default to `True`). Leaving them enabled rewrites TIML durations (e.g., 40 -> 26 frames) and reorders blocks. With both disabled, an unedited vanilla file round-trips byte-identical except for `double_buffer` growth. `[measured]`
5. **RIBBONBLADE flowmap quirk**: `enableFlowmap`, `flowOnce`, and `flowReverse` are `'B'`-backed (`BYTE1` -> `item.byte1_value`); if UI edits fail to persist (e.g., path-only opaque fallback), patch them post-export via `efx_format` (`EFXFile.parse` -> `AttrBlock.decode()` / `.encode()`). `[measured]`
6. **Hide instead of deleting vanilla entries**: deleting entries (`efx.delete_entry`) in vanilla `.efx` files leaves dangling `Subselect`/`Action` references and triggers `popup_menu` in `efx.export_efx`, crashing headless Blender. Instead, remove the entry from the direct-trigger play list (`bpy.ops.efx.eof_toggle_entry`, preferred, saves particle spawns) or set `TRANSFORM3D.resize = 0` (or bypass UI popups by calling `blender_efx.io_tree.export_efx_tree(root_col, recalc_timl_length=False)` directly). An empty 72-byte `.efx` cleanly silences a vanilla call. `[measured]`
7. **Prepare textures properly**: full mip chain, BC7 sRGB (`format 31`), and premultiplied RGB (black RGB wherever alpha = 0) for additive entries; see Section 5.
8. **Validate before shipping**: verify that all `.uvs`/`.tex`/`.mod3` paths inside `.efx` and `.epv3` resolve cleanly, effect textures are power-of-2 with full mip chains, additive textures have black RGB at alpha 0, alpha borders are clean, and simulated sizes fall within target cm bounds. Diff the edited `.efx`/`.epv3` field-by-field against vanilla. `[measured]`
9. **Preview and install**: render a preview check (Section 7), review the frames yourself, then follow `mhw-mod-workflow` for backup, install, and reporting.
10. **Clean up mod-manager leftovers**: when removing files from a rebuilt mod zip (especially shared `wp00_*` files), mod managers often leave the previously deployed files inside `<MHW_DIR>/nativePC`. Compare deployed hashes against the zip, back up and remove leftovers, and restart the game (loaded effects persist in memory). `[confirmed in game]`

## 3. Weapon Effects: What Works

1. **Private table per weapon**: copy the vanilla class table to `hm_wpNN_XX.epv3`, repoint its records to custom `.efx` files under a dedicated folder, copy `hm_wpNN.epvsp` to `hm_wpNN_XX.epvsp`, and set `.evwp` byte `0x6C = XX`. All custom effects become exclusive to that weapon. `[confirmed in game]`
2. **Reuse existing move calls**: point existing `.epv3` records at your `.efx` files—no animation edits needed. Adding a brand-new call ID to a move requires editing TIML tracks in `.lmt` `[untested]`, and spawning trails on moves with no call at all requires a runtime plugin `[measured]`.
3. **Attach moving effects to the weapon bone**: use right hand joint `30`, Dual Blades left hand joint `47`, or blade bone `200` (when the record sits on it). Ribbons attached to joint `-1` in a one-shot attack call never move -> zero length -> invisible. `[confirmed in game]`
4. **Visible blade trails**: use `RIBBONBLADE` **without** a `REFRACTION` block. Vanilla Sword and Shield / Dual Blades trails are refraction haze (appear white/see-through). See [reference/rules-and-values.md](reference/rules-and-values.md) for verified trail recipes. `[confirmed in game]`
5. **RIBBONBLADE texture axis mapping**: texture **rows (`v`) = time** (the ribbon steps through rows over its life); **columns (`u`) = across blade width**. Small shapes like leaves or flowers painted into a ribbon smear along the swing—spawn them as particles instead. Calibrate UV alignment with a 4-colour horizontal/vertical band test texture before painting final art. `[confirmed in game]`
6. **Lifespan on pasted entries**: entries copied from always-on files keep `indefiniteLifespan = 1`. In one-shot attack calls, always assign a finite life (`keep`/`vanish` frames) or they will never stop playing. `[confirmed in game]`
7. **Recolours that "don't take"**: EPV colour slots in call tables (`hm_wpNN.epv3`, local `*.epv3`) and `EXTERN` tables inside the `.efx` override emitter entry colours—recolour those too. `[confirmed in game]`
8. **Whole-set recolour heuristic**: replace every saturated RGBA field (`max(R,G,B) - min(R,G,B) > 30`) with the theme colour while keeping alpha intact; leave neutral white, grey, and black untouched. `[measured]`
9. **Vanilla flame flipbooks**: colour-only recolours of vanilla flame `.efx` files look crisp; swapping a vanilla flame flipbook texture for a single still image turns streaks into a pale block. `[confirmed in game]`
10. **Unwanted full-weapon glow**: always-on `PARENTEMISSIVE` entries illuminate the entire weapon through its emissive mask—a weapon without an EM mask glows completely. Take that entry off the play list. Also never write CMM texture alpha = `255` on weapon textures (CMM alpha drives self-glow). `[confirmed in game]`
11. **Kinsects**: `.evwp` `0x6C` sets the effect table and `0x64` sets the motion set index; kinsect table calls play **only when the kinsect is powered**. `[confirmed in game]`
12. **Hitboxes**: weapon hitboxes are controlled by per-class collision files and do not change with model length. `[measured]`
13. **Look quality**: strong weapon effects are layered (thin additive trail layers, a negative-emissive dark layer, `MESH` slash pieces with staggered life, hundreds of tiny sparks), painted as white shapes coloured per entry. Recolouring or re-texturing vanilla flashes alone looks flat. See [reference/longsword-mods-study.md](reference/longsword-mods-study.md) and the general version [reference/effect-techniques.md](reference/effect-techniques.md). `[measured]`
14. **Rename-proof weapon mods**: a weapon zip that relies on the vanilla `.mrl3` of its slot, or keeps textures in a folder named after the weapon number, breaks (e.g., turns into a checkerboard) when someone moves it to another weapon number. Ship the weapon's own `.mrl3` and put its textures (and effect textures) in a folder with **no weapon number** in the name (e.g., `wp/<mod-name>-rod/`). Adding a number-bound `.mrl3` alone makes renaming worse. `[confirmed in game]`
15. **Scale effects to the weapon**: flames or sparks of `7–13 cm` vanish on a `2.4 m` greatsword. Spreading the same particle count over a wider band also made a trail invisible; raise the count or keep the spawn tight. `[confirmed in game]`

## 4. Armour Effects (Always On, Body Attached)

1. Body `.epv3` (`f_bodyNNN.epv3`) records in group `101` play while the full armour set is equipped; record bone `-1` defers to the `.efx` entry's own `jointNo`. Copy a working vanilla body `.epv3` and swap paths (keep path lengths identical if hex-patching, or re-export cleanly via the add-on). `[confirmed in game]`
2. A HelmFace slot port must name its body `.epv3` to match the target armour ID (e.g., `f_body105.epv3` for `pl105_0000`). `[measured]`
3. **Coordinate space**: game axes (`+X` = the hunter's **left**, which is the viewer's right when looking at the hunter's front; `+Y` up, `+Z` forward), units in **centimetres**. `FLOAT6` order is `(x, x_jitter, y, y_jitter, z, z_jitter)`. `ROTATEANIM.spin_velocity` is in degrees per 60 fps frame; negative = clockwise when viewed from the front. `[confirmed in game]` Other speeds are per **second**: see the unit table in [rules-and-values.md](reference/rules-and-values.md).
4. **Effect meshes (`MESH` entries)**: draw a boneless VFX `.mod3`. Export the parent `xxx.mod3` collection (not a `LOD ALL` sub-collection) so the mod3 group table is populated; group count `0` never draws. `[confirmed in game]` A `MESH` entry pasted from vanilla usually carries a `MATERIAL` block that **overrides the textures of your own `.mrl3`**: remove that block, or the mesh draws the vanilla picture. `[measured]`
5. **Preventing body clipping**: tune `SHADERSETTINGS.depthBias` in small steps (e.g., chest flame card: `-2` sank into the chest, `-15` bled through the bust, `-5` sat cleanly). Attach to the bone that actually skins that region (e.g., sternum bone `2`, not twisting neck bone `3`). `[confirmed in game]`
6. Two mods writing the same `f_bodyNNN.epv3` path cannot be active simultaneously. `[measured]`

## 5. Textures and Flipbooks for Effects

| Rule | Why | Tag |
|---|---|---|
| Full mip chain; build from a mipmapped vanilla `.tex` template (e.g., `<UNPACKED_CHUNKS>/vfx/dds/cm/cm_hahen/cm_hahen_005_BM.tex`, 512 px, 10 mips) | A 1-mip texture looks blocky and sparkles at distance | `[confirmed in game]` |
| Additive (`blendStateType 2`) textures: RGB must be black `(0,0,0)` wherever alpha = `0` | Additive ignores alpha; non-black transparent texels glow as a pale rectangle | `[confirmed in game]` |
| `UVSEQUENCE`: `loopingMode = 1`, `loopingOrientation = 0` for a steady flipbook loop | `42` = play once + random flips; orientation `3` = random -> sprite appears to rotate/flip | `[confirmed in game]` |
| `blendMode = 1` on `BILLBOARD` / `PLANE` | `blendMode = 0` disables emissive and ignores brightness -> faint sprite | `[confirmed in game]` |
| `RGBFIRE` textures: flame in Green channel, smoke in Red/Blue; tint comes from the block | Keep emitter body colour white and tint via `RGBFIRE` | `[measured]` |
| Broken texture/UVS path draws a solid plain square | Shell heredocs can eat backslashes in paths; validate paths with a script | `[confirmed in game]` |

Build flipbook `.uvs` files through MHW EFX Editor's lossless pure-Python writer (`efx_format.uvs.UVSFile`) or `bpy.ops.efx.uvs_import` / `uvs_export` / `uvs_gif_to_png` ([MHW EFX Editor](../mhw-toolchain/reference/addons/mhw-efx-editor.md)) so sequence counts and UV rects stay exact. `[measured]`

## 6. Per-Piece Armour Effects (SharpPluginLoader)

1. Vanilla armour group `101` only plays when the full armour set is equipped. A lightweight SharpPluginLoader plugin can play an `.epv3` while a single chosen piece (`body`/`arm`/`wst`/`leg`) is worn and end it when removed. `[confirmed in game]`
2. Move the `.epv3` **off** the vanilla `f_bodyNNN.epv3` path to a custom path; otherwise wearing the full set triggers both the game's native group-101 copy and the plugin's copy (doubled effect). `[confirmed in game]`
3. Always terminate effects with `sMhEffect::endEffect(handle, 5)`. Calling a virtual stop method on the inner effect object fails to clean up and causes effect instances to pile up. `[confirmed in game]`
4. Never invoke virtual RTTI/type queries (`GetDti()` / `Is()`) on raw scanned memory—invalid pointers cause uncatchable native access violations. Use safe memory reads (`ReadProcessMemory`) and validate by model path strings. `[confirmed in game]`

## 7. Previews and Review

1. **Headless simulation**: MHW EFX Editor ships a zero-`bpy` particle engine (`efx_format.sim`: `Simulator`, `SimScene`, `from_efx_file`, 30 registered behavior modules — see [MHW EFX Editor](../mhw-toolchain/reference/addons/mhw-efx-editor.md)) useful for static checks, timing, and approximate scale before booting the game. `[measured]`
2. **Scale accuracy**: simulated billboard and ribbon sizes match in-game centimetres within ~20%. Billboards below `6 cm` are barely readable; above `150 cm` they obscure the hunter. `[measured]`
3. **Brightness/alpha quirk**: the simulator multiplies colour by `brightness` and reads colour byte 4 as alpha, so in-game-visible entries with `brightness = 0` or alpha pad byte `0` appear invisible in the sim unless normalized to `1` / `255` for preview. `[measured]`
4. **Unmodelled behaviour**: game lighting, auto-exposure, bloom, EPV slot tinting (unless explicitly applied), `MESH` item scale, ground-snapped locators, and exact ribbon width calibration are not faithfully modelled offline. Judge final look from in-game video clips. `[measured]`
   - **Animated preview script (in-house, optional)**: a wrapper around `efx_format.sim` that plays the effect on the **real attack animation** (`.lmt`), fires entries at the frames the `.epv3`/TIML calls them, applies EPV colour-slot tints, reads real textures/flipbooks and adds a glow pass, then writes a clip per move and a plain report (never shows, wrong joint or place, size, colour after tint, lifetime, spawn-forever). Calibrated against in-game clips: timing, attach joint and tint matched; still wrong were the always-on blade glow shell (squeezed around the hand) and charge glow (drawn as a ball). Use it to catch wrong colour/place/size/never-shows; judge the feel in game. `[measured]`
5. **Day vs. night consistency**: alpha-blended entries with `presetId = -1` dim dramatically at night. For a steady, self-lit coloured sprite, use alpha blend (`blendStateType = 1`) + glow preset (`presetId = -1244494558`) + `lightFactor = 0`, `shadowFactor = 0`, `reflectance = 0`. Reserve additive blending for white/bright energy elements. Lit debris shader presets recolour sprites (e.g., white petals turn orange). `[confirmed in game]`

## 8. Known Gaps

- Vanilla armour record `2000` per-piece behaviour on custom builds; `MESH` item scale semantics; exact in-game meaning of `brightness = 0`. `[untested]`
- Adding brand-new call IDs to moves via `.lmt` TIML edits. `[untested]`
- Headless VFX previews lack game lighting/bloom and accurate `MESH` item scale. `[measured]`
- Custom `.epvsp` sound chains for special Sword and Shield moves remain unverified in game. `[untested]`
- Upstream note: `cece8258/mhwi-modding (MIT)` focuses on meshes, materials, and physics and marks `.efx` internals as unanalysed—use this skill for VFX work.
