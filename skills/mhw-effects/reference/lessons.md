# Effect Lessons: Symptom -> Cause -> Fix

Evidence tags match [SKILL.md](../SKILL.md): `[confirmed in game]`, `[measured]`, `[untested]`.
Rejected hypotheses are preserved deliberately—they represent real wasted test rounds to avoid repeating.

## 1. Symptom Table

| Symptom | Real Cause | How to Confirm | Fix | Tag |
|---|---|---|---|---|
| Effect never shows | Entry not on EOF play list / `.epv3` record not called / broken path / `.evwp` table number not set | Dump `.epv3`, check `.evwp` byte `0x6C`, verify all asset paths exist | Enable Direct Trigger; fix `.epv3` path; set `.evwp` `0x6C` | `[confirmed in game]` |
| Blade trail invisible | Ribbon attached to `jointNo = -1` in a one-shot attack call (never moves -> zero length) | Read `PARENTOPTIONS.jointNo` | Set `jointNo = 30` (right hand) or `200` (blade) | `[confirmed in game]` |
| Trail white / see-through haze | Vanilla trail entry uses a `REFRACTION` block (or a pasted ribbon kept it) | Check entry blocks for `REFRACTION` | Use `RIBBONBLADE` without `REFRACTION` | `[confirmed in game]` |
| Trail stuck on / endless particles | Copied always-on entry kept `indefiniteLifespan = 1`, or `spawnFlags = 32` with `spawnFrame = 0` | Inspect `LIFE` and `SPAWN`; check simulator "alive at end" | Set finite `keep`/`vanish` frames and finite spawn timer | `[confirmed in game]` |
| Recolour does not take | EPV colour slots in call tables (`hm_wpNN.epv3`, local `.epv3`) or `EXTERN` tables override entry colours | Dump `.epv3` colour slots and `.efx` extern tables | Recolour the EPV slots and extern tables via the add-on | `[confirmed in game]` |
| Blocky / sparkly sprite at distance | Effect `.tex` has only 1 mip level | Inspect `.tex` header mip count (`u32@20`) | Build from a full-mip vanilla `.tex` template | `[confirmed in game]` |
| Pale rectangle around sprite or ribbon | Additive entry (`blendStateType = 2`) with non-black RGB where alpha = `0` | Check RGB values of `alpha == 0` pixels | Premultiply RGB by alpha (black where transparent) | `[confirmed in game]` |
| Still a pale block after mips + premultiply | Static single image swapped onto vanilla flipbook flame streaks | A/B isolate with a colours-only version of the vanilla `.efx` | Keep the vanilla flipbook texture and recolour only | `[confirmed in game]` |
| Sprite "rotates" or flips randomly | `UVSEQUENCE` has `loopingMode = 42` / `loopingOrientation = 3` (random) | Inspect `UVSEQUENCE` fields | Set `loopingMode = 1`, `loopingOrientation = 0` | `[confirmed in game]` |
| Faint sprite | `BILLBOARD`/`PLANE` `blendMode = 0` (emissive off; brightness ignored) | Inspect renderer `blendMode` | Set `blendMode = 1` | `[confirmed in game]` |
| Sprite colours wrong (e.g., white petals look orange) | Copied entry kept a lit debris shader preset | Compare `SHADERSETTINGS` with a working self-lit entry | Copy `SHADERSETTINGS` from the self-lit glow preset | `[confirmed in game]` |
| Particles drop in a single vertical column | Array fields (`INT3`/`FLOAT6`) were not written via `int3_value`/`float6_value`; debris parent options remained | Dump `PARENTOPTIONS` and `EMITTERSHAPE` | Write arrays with `int3_value` / `float6_value` | `[confirmed in game]` |
| Glow shifts drastically between day and night | Alpha entry uses lit preset (`presetId = -1`) or weak emissive | Compare `SHADERSETTINGS` against steady vanilla glows | Use self-lit glow preset (`presetId = -1244494558`, `lightFactor = 0`) + stronger emissive | `[confirmed in game]` |
| Entire weapon glows continuously | Always-on `PARENTEMISSIVE` entry, or weapon CMM texture has alpha = `255` | Dump `.efx` entries; decode CMM alpha channel | Take `PARENTEMISSIVE` off play list; set CMM to RGBA `(0,0,0,0)` | `[confirmed in game]` |
| Effect `MESH` never draws | Exported VFX `.mod3` has group count `0` | Read `.mod3` header group count | Export the parent `xxx.mod3` collection (not `LOD ALL`) | `[confirmed in game]` |
| Ground/vault disc tilts or stands upright on some moves | `relationRot = (1,1,1)` on a weapon-bone call follows weapon rotation | Inspect `.epv3` bone and `PARENTOPTIONS.relationRot` | Set `relationRot = (0,0,0)` (or attach to root joint `0`) | `[confirmed in game]` |
| New effect in `.epv3` `path2` never plays; moved vanilla dust disappears | `path2` slot did not spawn on that record | Diff `.epv3` record against vanilla | Keep vanilla paths in `path0`, add custom `.efx` in `path1` | `[confirmed in game]` |
| Old effect still appears after removing it from zip | Mod manager left deleted files behind in `<MHW_DIR>/nativePC` | Hash `<MHW_DIR>/nativePC` against mod zip | Back up and delete leftovers, then restart the game | `[confirmed in game]` |
| Fade/play timing changed after export | EFX Editor `recalc_timl_length` left enabled (default ON) | Diff `.efx` fields against vanilla | Re-export with `recalc_timl_length=False`, `auto_sort_attributes=False` | `[measured]` |
| Headless simulator renders blank for a working effect | Sim multiplies by `brightness = 0` or colour byte 4 = `0` | Compare sim preview against in-game clip | Treat `0` brightness / `0` alpha-pad as `1` / `255` in preview scripts | `[measured]` |
| Custom parser prints shifted entry names | Label table stores `Actions` first, then main bodies including root | Compare parser output against add-on UI names | Align parser with Actions-first label layout | `[measured]` |
| Rotation / offset lands on wrong axis | `FLOAT6` order is `(x, xj, y, yj, z, zj)` (index `2` = Y, not index `1`) | Dump `FLOAT6` array | Write Y to index `2` | `[confirmed in game]` |
| Armour effect doubled when wearing full set | Both vanilla full-set `f_bodyNNN.epv3` group `101` and per-piece plugin fired | Count active instances with full set equipped | Move plugin's `.epv3` to a non-vanilla path | `[confirmed in game]` |
| Effect shows only sometimes | The move fires a different record under a buff / charge level / spirit level / powered kinsect | Note the state in the clip; test by adding a marker to each candidate call | Put the effect on every call that state uses | `[confirmed in game]` |
| Effect recolour works on some parts but not others | Colours are painted into the texture itself (tint only multiplies) | Open every texture the entry uses | Paint the texture white/grey and tint per entry | `[confirmed in game]` |
| Whole weapon glows after adding a colour mask | Colour-mask texture made solid instead of transparent like vanilla | Compare the mask's alpha with the vanilla mask | Keep the mask transparent where nothing should glow | `[confirmed in game]` |
| Effect faces the wrong way on some swings | Entry is glued to the weapon bone's axis, not world/hunter | Step through clip frames and watch whether it turns with the blade | Change `relationRot` / attach joint, not shader flags | `[confirmed in game]` |
| Flames/trail invisible after "spreading them out" | Same spawn count spread over a wider band, or particles too small for the weapon | Compare particle size with weapon length | Keep spawn tight or raise count; scale to the weapon | `[confirmed in game]` |
| Weapon turns into a checkerboard after moving it to another weapon number | Zip used the slot's vanilla `.mrl3` / number-named texture folder | Check `.mrl3` and texture paths for the old number | Ship own `.mrl3` + number-free texture folder | `[confirmed in game]` |

| Own `MESH` effect draws a vanilla picture, looks flat | Pasted entry kept its `MATERIAL` block, which overrides the mesh's own `.mrl3` | List the entry's blocks | Delete the `MATERIAL` block from the pasted entry | `[measured]` |
| Scrolling or sweeping texture never appears | `UVCONTROL.offsetAdd` was set as if it were per frame (it is per second) and life ended on the empty half | Compare `offsetAdd x life / 60` with the sweep you need | Multiply the speed by 60, or shorten the sweep | `[measured]` |
| Slash shapes look like still pictures popping in | Crescents drawn as camera-facing sprites that only fade | Step through a clip | Use ribbons or `MESH` pieces with a texture sweep and staggered starts | `[confirmed in game]` |
| Trail is a solid black or opaque band | Dark layer used alpha blend with a dark colour (negative emissive does not save it) | Check `blendStateType` of each trail layer | Use additive layers only, thin and bright | `[confirmed in game]` |
| Impact lost its punch after silencing vanilla entries | The screen blur (`PTBEHAVIOR`) and `REFRACTION` entries were taken off the play list too | Compare the play list with vanilla | Keep those entries, silence only the sprites and ribbons | `[measured]` |

## 2. Rejected Guesses (Do Not Repeat)

- **"Files can't snap an effect to the ground"**: false. Vanilla dust `.efx` already contain a ground-finder raycast part; copying it put the Insect Glaive vault circle on the terrain. Search vanilla for a mechanism before saying impossible. `[confirmed in game]`
- **Flame fixes that only changed renderer and brightness** (3 failed rounds): the cause was in fields never checked (parent angle tracking, emitter rotation jitter, rotation velocity, `UVSEQUENCE` random orientation, blend). Dump **all** fields of the broken entry next to a working vanilla one before editing. `[confirmed in game]`

- **"Blade ribbons cannot draw in Greatsword attack calls"**: false—the ribbon was on `jointNo = -1`. Moving it to joint `30` made the trail render immediately. `[confirmed in game]`
- **"Headless simulator sizes are ~20x too small for cotton/cloud entries"**: false—the huge grey clouds in the test clip were vanilla dust particles; simulator cm measurements are within ~20%. `[measured]`
- **Frostcraft pale-block trap**: adding mips (guess 1) and premultiplying alpha (guess 2) both failed; round 3 isolated with a colours-only vanilla `.efx` and proved the fault was swapping a still image onto a vanilla flipbook. **Rule**: after two failed guesses, stop tweaking and run an A/B isolation build. `[confirmed in game]`
- **"`pb1_EFXSubIndex = -1` records ignore `path1`"**: refuted by scanning 1,209 vanilla `.epv3` files (109 such records actively use `path1`). `[measured]`
- **"Kinsect custom table is broken"**: kinsect `.epv3` table calls only fire while the kinsect is powered—test with a powered kinsect before debugging files. `[confirmed in game]`

## 3. Weapon and Armour Class Notes

- **Greatsword**: some vanilla slots (e.g., `two010` Wyvern Ignition) have a local `.epv3` while others (e.g., `two017`) do not. Shared `wp00_*` recolours affect every Greatsword; use a private table (`hm_wp00_XX.epv3`) for weapon-specific VFX. Only `two010_006` (Lv3 trail) fires on True Charged Slash. `[confirmed in game]`
- **Sword and Shield**: private tables (`hm_wp01_XX.epv3`) cleanly isolate trails and skills; Frostcraft uses `wp01_skill_000`; Perfect Rush maps to group `1011` records (all three hits share records without a per-hit split). To map unknown moves, place a distinct tinted marker sparkle in each candidate record's free `path1` slot and record a short move-list clip. `[confirmed in game]`
- **Dual Blades**: private table via `.evwp` `0x6C`; per-swing IDs `5500` (right) / `5501` (left); `.evwp` `0x68` controls hold type (`1` = gauntlet style attached to forearm bones `7`/`11`, never flips). `[measured]`
- **Insect Glaive**: vault ground circles work via a ground-finder raycast locator with `relationRot = (0,0,0)`; kinsects support custom motion sets via `.evwp` `0x64` + custom `.lmt`; kinsect `.mod3` groups `10` (perched), `20` (flying), and `21` (wings) are toggled by the game. `[confirmed in game]`
- **Armour**: always-on chest/head effects use `f_bodyNNN.epv3` group `101` (plane on sternum bone `2`, or spinning `MESH` on head joint); use a SharpPluginLoader plugin when per-piece triggering is needed. `[confirmed in game]`
- **Critical hits**: `common/epv/cm_hitmark.epv3` is global across all weapons; note that its `MhPointLightBehavior` entry actively lights the surrounding scene. `[measured]`

## 4. Design Guidelines (Optional)

- Author custom textures and layouts when a bespoke visual motif clearly improves the weapon or character; keep clean recolours of vanilla flipbooks/streaks where vanilla motion already reads best.
- Use vanilla `.efx` files primarily for safe engine ranges and call hookups rather than blindly copying visual style.
- For companion weapon audio (`.epvsp` / `.nbnk`), prioritize clear combat impact readability first and layer thematic audio as a subtle tail.
