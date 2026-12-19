# Dual Blades (wp02, folder wp/sou) vanilla effect map

- Main table: `wp/sou/epv/hm_wp02.epv3`, 14 groups, 55 records. `[measured]`
- evwp 0x6C table numbers in use: 0 (almost every weapon), 1 (sou017), 2 (sou029), 3 (sou033), 4 (sou036). `[measured]`
- 39 records are called by clips, 16 are not (game code calls them, or nothing does). No shell uses an effect slot. `[measured]`
- Most clip calls are shared ground dust. Only three weapon-specific records are called by clips: 3200, 3300 and 3302. Demon Mode itself is started by code. `[measured]`
- Bones: 30 = right blade, 47 = left blade, 200 = blade area, -1 = no bone set. The numbers are `[measured]`; their meaning comes from the project's bone notes.
- [how to read this](README.md)

## What you most likely want to change

Trigger and file are `[measured]`; what the effect means in play is `[inferred]` from file names, entry names and contents.

| Effect you see | Record | efx file | Trigger |
|---|---|---|---|
| Demon Mode start: red body, arm and blade glow, flash, flames | G2001 R0 (ID 2002) | `wp/wp02/wp02_000` | code; no clip calls it |
| Steady red body glow, no burst | G2002 R0 (ID 2002) | `wp/wp02/wp02_010` | code; no clip calls it |
| Red smoke on body, shoulders, arms | G2003 R0 (ID 3800) | `wp/wp02/wp02_002` | code; no clip calls it |
| Red streaks on the demon dodge | G2001 R1 (ID 3200) | `wp/wp02/wp02_001` | clips 20, 21, 22, 39, 312-315 @0 |
| Claw move: weapon and arm glow with heat | G1030 R2 (3302), R0 (3300) | `wp/wp02/wp02_003` | clip 335 @8 and @80 |
| Claw flash on the weapon | G1030 R1 (3301) | `cm/cm_hm/etc/cm_claw_wp_000` (shared) | clip 335 @114 |
| Blade trail (air distortion only, no colour) | G2500 R0/R1 (3900, 3901) | `wp/wp02/wp02_099` | code; no clip calls it |
| Blue-violet flames in three levels (a skill) | G0 R0-2, G1 R0-2 (5950) | `wp/wp02/wp02_skill_000` | code; no clip calls it |
| A coloured effect on every swing | none in the main table | - | clips already fire IDs 5500 and 5501, see Traps |

## Call map

### Weapon-specific records `[measured]`, last column `[inferred]`

| Call ID | Group/record (id) | Bone | efx | Slots | Clips@frames, or code | Move |
|---|---|---|---|---|---|---|
| 2002 | G2001 R0 (0) | -1 | `wp/wp02/wp02_000` | s1=255,101,101 | no clip calls it | Demon Mode on: burst plus endless glow |
| 2002 | G2002 R0 (0) | -1 | `wp/wp02/wp02_010` | s1=255,101,101 | no clip calls it | glow only; which state is unknown |
| 3800 | G2003 R0 (0) | -1 | `wp/wp02/wp02_002` | s1=255,101,101 | no clip calls it | unknown (candidates: Demon Mode ending, Archdemon) |
| 3200 | G2001 R1 (1) | -1 | `wp/wp02/wp02_001` | s1=255,101,101 | 20@0 21@0 22@0 39@0 312@0 313@0 314@0 315@0 | demon dodges, see below |
| 3300 | G1030 R0 (0) | 30 | `wp/wp02/wp02_003` | s1=250,157,238 s2=255,51,71 | 335@80 | claw move |
| 3301 | G1030 R1 (1) | 30 | `cm/cm_hm/etc/cm_claw_wp_000` | s1=255,154,154 | 335@114 | claw move |
| 3302 | G1030 R2 (2) | 30 | `wp/wp02/wp02_003` | none | 335@8 | claw move |
| 3900 | G2500 R0 (0) | 200 | `wp/wp02/wp02_099` | none | no clip calls it | blade trail, one of two |
| 3901 | G2500 R1 (1) | 200 | `wp/wp02/wp02_099` | none | no clip calls it | blade trail, the other |
| 5950 | G0 R0-R2 (0-2) | 200 | `wp/wp02/wp02_skill_000` | none | no clip calls it | skill, first set |
| 5950 | G1 R0-R2 (10-12) | 200 | `wp/wp02/wp02_skill_000` | none | no clip calls it | skill, second set |

3900/3901 and the two 5950 groups look like one per blade because they come in matching pairs `[inferred]`. Which is left and which is right is unknown: both sit on bone 200.

### Shared dust and other common effects `[measured]`

All paths start with `cm/cm_hm/`.

| Call IDs | Group | Bone | efx | Clips |
|---|---|---|---|---|
| 2000, 2001, 2004 | G1001 R0, R1, R4 | 47, 30, 30 | `ground/cm_hm_touch_004` | 150@14, 150@24, 149@3 |
| 2002 | G1001 R2 | -1 | `ground/cm_hm_thump_000` | no clip calls it (third record sharing ID 2002) |
| 2003, 2007 | G1001 R3, R7 | 1 | `ground/cm_hm_touch_003` | 2003: 118@10 121@10 128@10 139@10 154@3 158@3; 2007: 129@10 129@33 |
| 2005, 2006 | G1001 R5, R6 | -1 | `ground/cm_hm_touch_004` | 139@122 |
| 2020-2034 | G1002 R0-R14 | -1 | `ground/cm_hm_touch_003` | attack clips 101-129; 2031 and 2033 are not called by any clip |
| 2035 | G1002 R15 | -1 | `ground/cm_hm_touch_004` | 110@13 112@26 |
| 2036, 2037 | G1002 R16, R17 | 30, 47 | `ground/cm_hm_touch_004` | 2036: 106@19 108@28; 2037: 107@20 109@27 122@14 |
| 2038 | G1002 R18 | -1 | `ground/cm_hm_touch_003` | 123@15 124@20 130@17 |
| 2200, 2201 | G1080 R0, R1 | 30, 47 | `ground/cm_hm_touch_001` | 104@33 111@33, then 121@49 (2200) and 121@51 (2201) |
| 2202, 2203 | G1080 R2, R3 | 30, 47 | `ground/cm_hm_touch_001` | 18@19, 18@21 |
| 3140, 3141 | G1004 R0, R1 | 47, 30 | `ground/cm_hm_touch_000` | 151@7 |
| 3190, 3191 | G1009 R0, R1 | 47, 30 | `ground/cm_hm_touch_000` | 18, 23, 46, 460, 461, 463 (both); 102@35 (3191 only) |
| 3201 | G2001 R2 (id 3) | -1 | `ground/cm_hm_land_000` | 20@0 21@0 22@0 39@10 |
| 5999 | G1500 R0 (id 1) | 30 | `etc/cm_hm_sharpen_001` | 70@38 74@38 429@38 431@38 438@20 |
| 5996 | G1500 R1 (id 0) | 8 | `ground/cm_hm_touch_000` | 70, 74, 427, 429, 430, 431 (2-3 times each) |
| 0 | G50 R0, R1 | 200 | `ground/cm_hm_drop_000` | code only (ID 0) |

### IDs the clips fire but the main table lacks `[measured]`

| Call ID | Fired by | Which table answers it |
|---|---|---|
| 5500 | nearly every attack clip, 101-158, 170-172 and others | tables 01 and 03: G1200 R0, bone 30 (right blade) |
| 5501 | the same family of clips | tables 01 and 03: G1200 R1, bone 47 (left blade) |
| 5510 | 20@1 21@1 22@1 39@1 | table 02: G1200 R0, bone -1 |
| 1000, 1001, 1010, 1012, 1050, 1100, 1230 | many movement and attack clips | no dual blades table |
| 4, 2100, 2101, 5997 | 428, 436; 18@13; 429@20, 431@30 | no dual blades table |

## Moves and clips

### Connector clips `[measured]`

| Clip | From | To |
|---|---|---|
| 120 | KIJIN_CHAIN, 鬼人連斬 (demon chain slashes) | KIJIN_FINISH, 鬼人連斬フィニッシュ (its finisher) |
| 332 | right spin slashes: 右回転斬り, 鬼人右回転斬り (demon), 右二回転斬り (double) | KIJIN_COMBO_CLAW_SHOT, コンボクロー (combo claw) |
| 333 | left spin slashes: 左回転斬り, 鬼人左回転斬り (demon), 左二回転斬り (double) | KIJIN_COMBO_CLAW_SHOT, コンボクロー (combo claw) |

None of these three clips fires a record in the main table. `[measured]`

### Clips that fire weapon-specific effects

Calls are `[measured]`, move readings are `[inferred]`.

| Clip | Length | Calls | Likely move and why |
|---|---|---|---|
| 20, 21, 22 | 37 | 3200@0, 3201@0, 5510@1 | demon dodges: three equal clips with red streaks and landing dust. The names KIJIN_DODGE_L/R/B exist; which clip is which is unknown |
| 39 | 61 | 3200@0, 5510@1, 3201@10 | another demon dodge or step; exact move unknown |
| 312, 313, 314 | 116 | 3200@0 | KIJIN_COMBO_SHOT_DODGE family (demon slinger-burst dodge). Four clips match four names (F/L/R/B); 308-311 are a similar set without 3200, so probably the normal version |
| 315 | 126 | 3200@0 | same family |
| 335 | 131 | 3302@8, 3300@80, 3301@114 | a combo claw move: it plays the shared claw effect and is numbered just after connectors 332/333. Exact move unknown |

### Swing pattern in the main attack clips

Frames are `[measured]`. 5500 = right blade, 5501 = left blade.

| Clip | Length | Right blade (5500) | Left blade (5501) | Likely move `[inferred]` |
|---|---|---|---|---|
| 101 | 59 | 9 | 18 | unknown |
| 102 | 89 | 34 | 9 | unknown |
| 103 | 125 | 41 | 6, 45 | unknown |
| 104 | 101 | 26 | 24 | unknown |
| 106 | 77 | 19 | 26 | a spin slash: 106/107 mirror each other's dust (bone 30, then 47) |
| 107 | 73 | 28, 33 | 16, 22 | the opposite spin |
| 108 | 127 | 22, 28 | 31, 36 | a second, longer mirrored spin pair with 109; maybe the double spins |
| 109 | 127 | 33, 37 | 23, 27 | the opposite of 108 |
| 110 | 65 | 10, 14 | - | unknown |
| 111 | 269 | 25, 68, 84, 122, 143, 196, 204 | 23, 78, 110, 150, 157, 204 | Blade Dance (RANBU, 乱舞): by far the longest of 101-130, with the most swings |
| 112 | 77 | 4, 28 | - | unknown |
| 113 | 81 | - | 6, 26 | unknown |
| 114 | 74 | 12 | 8 | unknown |
| 118 | 129 | 13, 19, 52 | 21, 26, 38 | unknown |
| 119 | 47 | 14 | 16 | KIJIN_CHAIN: sits just before connector 120 |
| 121 | 129 | 28, 54 | 19, 40, 54 | KIJIN_FINISH: sits just after connector 120 |
| 122 | 66 | - | 11, 16, 20 | unknown |
| 123 | 70 | - | 12, 15 | unknown |
| 124 | 65 | 9 | 9 | unknown |
| 125 | 75 | - | 5, 8, 14 | unknown |
| 126 / 127 | 99 | 24 / 18 | 16 / 28 | a mirrored pair, move unknown |
| 128 | 96 | 27 | 31 | unknown |
| 129 | 163 | 9, 38, 76 | 14, 32, 82 | unknown |
| 130 | 64 | 14 | 24 | unknown |
| 170, 171, 172 | - | 6, 29, 62, 92, 163, 193 | 8, 29, 53, 94, 166, 185, 201 | three clips with identical swing timing, move unknown |

Other clips worth knowing:
- 70, 74, 429, 431, 438 fire the sharpening effect 5999, so they are sharpening clips. `[inferred]` from the file name
- 2, 18, 23, 24, 46, 131, 135, 139, 145-151, 153-158, 221-223 also fire 5500 and/or 5501. `[measured]` Their moves are unknown.

## Shells

Two shells exist, `clawConstAtkWp02` and `clawConstShotWp02`. Neither has an effect slot. `[measured]`

## Effect files

Everything in this section is `[measured]` unless tagged. "Life" is fade-in / hold / fade-out in frames. "Slot 1" means the colour comes from the table record.

### Main table

**`wp/wp02/wp02_000`** - 12 entries, all play at once.
- Endless glow: PLE_ARM, PLE_BODY and PLE_WP light up the model itself, colour 255,76,76 in the entry, no slot. They run forever, so something must stop them.
- Burst: `flash` (additive sprite, slot 1, life 0/1/10), `glow` (slot 2, 0/5/30), `dist` (refraction haze, 0/10/20).
- Flames: ribbons P_fire, P_chain, P_line use slot 1 (P_line also slot 2), texture sheet `cm/cm_fire_901`, fade 25-30.
- Thin red lines: GRD_line, AIR_line (255,76,76) and P_tsubu (255,51,51) use entry colours, brightness 100, sheet `cm/cm_light_000`.

**`wp/wp02/wp02_001`** - one additive ribbon entry (P_line, 8 pieces, fade 25), sheet `cm/cm_fire_901`. White in the entry; colour from slot 1, second colour from slot 2. A small version of P_line in `wp02_000`.

**`wp/wp02/wp02_002`** - 7 additive sprite entries. Smoke (`cm/cm_smoke_900`) on body, shoulders and arms takes slot 1, fade 10-40. `right` and `left` (6 sprites each, `cm/cm_fire_901`, fade 80) have a fixed colour 254,89,89.

**`wp/wp02/wp02_003`** - 14 entries: 7 play, 7 wait for action 0 (`Action`).
- Playing: PLE_WP0 and PLE_WP (model glow 255,76,76, forever), PLE_Arm (same colour, 6/0/20), WP_heat and both INV arm sprites (`cm/cm_smoke_900`, slot 1), and WP_glow0 (DUMMY, draws no sprite).
- Action only: blue_anaml, WP_anml, WP_niji, WP_twink, WP_ring_niji, MO_twi_center, MO_glow (star, ring and rainbow flashes). WP_anml and MO_glow take slot 1.
- MO_twi_center and MO_glow are marked MASTERONLY, so other players probably do not see them `[inferred]`.
- No entry reads slot 2, although record 3300 sets it.

**`wp/wp02/wp02_010`** - one endless model glow, 255,76,76 in the entry, starts over 10 frames. It ignores the slot colour in its record.

**`wp/wp02/wp02_099`** - one blade ribbon (RIBBONBLADE, width 100, length 5), refraction only, sheet `cm/cm_smoke_900`, runs forever.

**`wp/wp02/wp02_skill_000`** - 21 entries, all on the play list, named by level: lv1, lv2, lv3 and shared ones (lv12, lv23, lv123).
- Two meshes borrowed from the bow (`vfx/mod/wp/wp11/md_wp11_000`), flame ribbons (`cm/cm_fire_901`), spark ribbons (`cm/cm_spark_900`), smoke, refraction haze and impact flashes, plus a glow on the parent model.
- Entry colours are blue to violet (for example 109,74,215 and 62,96,243). 18 of 21 entries can take slot 1; lv23_dist, lv2_impact and lv3_impact cannot. The main table sets no slot.
- How the game picks the level is unknown: all six records call the same file.

### Table variants

- **`wp_TU/wp02_01/wp02_01_200`** (table 01): tiny pale puffs, 2 sprite entries, sheet `cm/cm_etc_000`, white, life 10/20/20.
- **`wp_TU/wp02_01/wp02_01_skill_000`** (used by table **02**, not 01): the skill file with most entries doubled, the copies scaled to 0.4-0.65; 41 entries, attached to joint 1 instead of 200. Same colour family.
- **`wp_TU/wp02_02/wp02_02_001`** (table 02): teal and cyan version of the dodge streaks, 9 entries. Endless model glow `Extern` 60,255,206, a short glow 0,233,229 (0/4/6), five additive ribbons (119,255,243 and 139,255,244, sheet `cm/cm_etc_000`), a spray of thin lines (75,255,203) and a refraction sprite. The ribbons read slot 2 as second colour; nothing reads slot 1.
- **`wp/wp02_03/wp02_03_200`** (table 03): cotton puffs. One mesh (`vfx/mod/wp/sou/sou033/md_sou033_000`, life 2/31/27) plus two cream sprite entries.

### Files of single weapons

- **`wp/sou/sou016/sou016_000`** and **`sou016_001`**: 16 entries each with the same make-up, placed differently. Black smoke and aura, red lightning (`cm/cm_elec_900`), red sparks, dark ash and a short blink light. Smoke, aura, ash and small lightning loop until stopped. Colours are in the entries (255,0,0 / 255,51,51 / black).
- **`wp/sou/sou016/sou016_900`**: 25 entries. The looping part of both files in one, darker red (about 170-197,0,0), without the opening flash.
- **`wp_TU/sou/sou017/sou017_000`**: one looping feather sprite (`umou` = feather), cream white, life 10/20/20.
- **`wp/sou/sou034/sou034_000`**: 24 looping sprites on joint 1: 16 blinking flares (slot 1) and 8 refraction hazes.
- **`wp/sou/sou034/sou034_001`**: 46 entries. The same flares plus aura flames (`cm/cm_fire_901`) and a one-time burst of lights, sparks and trails. Coloured entries take slot 1.
- **`wp/sou/sou034/sou034_020`**: 44 entries, close to `_001`: brighter flares (up to 13), fewer sparks (30 instead of 40), shorter after-glow (30 instead of 45).
- **`wp/sou/sou034/sou034_040`**: 52 entries of flares, aura and haze, half looping and half one-time, attached to the caller's bone instead of joint 1.

Shared files that are only listed here, not described: `cm_claw_wp_000`, `cm_hm_sharpen_001`, `cm_hm_drop_000`, `cm_hm_land_000`, `cm_hm_thump_000`, `cm_hm_touch_000/001/003/004`.

## Special tables and weapons

### Class tables `[measured]`

| Table | Weapon | What changes against the main table |
|---|---|---|
| `hm_wp02_01` | sou017 | adds G1200 R0/R1 (IDs 5500/5501, bones 30/47): white puffs on every swing |
| `hm_wp02_02` | sou029 | ID 3200 becomes `wp02_02_001` (teal); adds G1200 R0 (ID 5510, bone -1) with the same file; all six skill records use `wp02_01_skill_000` on bone -1; sharpening offsets moved |
| `hm_wp02_03` | sou033 | adds G1200 R0/R1 (IDs 5500/5501, bones 30/47): cotton on every swing |
| `hm_wp02_04` | sou036 | same effects; only the two sharpening offsets move |

- Tables 01, 02 and 03 also change slot 1 of record 3300 from 250,157,238 to 250,157,216, and raise the dust of 2005/2006 from 50 to 150. `[measured]`
- The table number is set only in the main evwp (`sou017.evwp` and so on). The right-hand evwp files (`sou_r017.evwp` and so on) all hold 0. `[measured]`
- On sou029 both 3200 (frame 0) and 5510 (frame 1) start the teal file in clips 20, 21, 22 and 39, so it plays twice, one frame apart. `[measured]` from the calls; the look is `[untested]`
- Demon Mode (G2001 R0, G2002 R0, G2003 R0) is the same in all five tables, so no vanilla weapon has its own Demon Mode colour through these tables. `[measured]`

### Local weapon tables `[measured]`

| Table | Groups | Content |
|---|---|---|
| `wp/sou/sou016/epv/sou016.epv3` | G100, G101 | `sou016_000` and `sou016_001`, slot 1 = 180,0,0; ID 0 |
| | G900, G901 | `sou016_900`, at the same offsets as G100 and G101; ID 0 |
| `wp/sou/sou017/epv/sou017.epv3` | G100, G101 | `sou017_000` on bone 200; ID 0 |
| `wp/sou/sou034/epv/sou034.epv3` | G2000, G2001 | `sou034_000`, nine records each, one colour per record |
| | G2010, G2011 | `sou034_001`, the same nine colours |
| | G2020, G2021 | `sou034_020`, the same nine colours |
| | G2900, G2901 | `sou034_040`, the same nine colours |

- The paired groups (100/101, 2000/2001 ...) are probably one per blade. `[inferred]` from matching pairs
- sou034 colours for R0-R8: 254,44,40 / 56,83,255 / 179,248,255 / 8,223,199 / 181,92,242 / 85,66,250 / 254,181,75 / 13,141,194 / 242,97,51. `[measured]` They look like one colour per element or state `[inferred]`; which is which is unknown.
- All 72 records of sou034 carry the same call ID, 1, and no clip fires ID 1, so code picks the group and record. First part `[measured]`, second part `[inferred]`.

### Hold type `[measured]`

evwp 0x68 is not 0 on these weapons, which can change where a hand effect sits:
- 1: sou004, 011, 023, 024
- 2: sou008, 015, 016, 033
- 3: sou005, 009, 028
- 4: sou013, 014, 020 (only their main evwp files hold 4)

Type 1 is the gauntlet kind in the project notes; the others are unknown.

## Traps and modding notes

1. **Demon Mode red is not in the table.** The body, arm and blade glow (255,76,76) is written in `wp02_000` and `wp02_010`. Changing the slot colour recolours only the flash and flames; the glow and thin red lines stay red. Edit the efx. `[measured]`
2. **ID 2002 belongs to three records:** G2001 R0, G2002 R0 and the dust G1001 R2. No clip fires it. Firing it from a custom clip would match all three. `[measured]`; the result is `[untested]`
3. **The normal blade trail has no colour.** `wp02_099` only bends the picture behind it, so a recolour does nothing. A coloured trail needs a new entry. `[measured]`
4. **The hooks for a per-swing effect already exist.** Clips fire 5500 for the right blade and 5501 for the left; the main table just has no record. Add them the way tables 01 and 03 do: G1200 R0 on bone 30, R1 on bone 47. Likewise 5510 for the demon dodges, as in table 02. `[measured]`
5. **Two slot colours do nothing.** Slot 2 of record 3300 is never read by `wp02_003`. Slot 1 of the teal records in table 02 is never read by `wp02_02_001`. `[measured]`
6. **Some entries ask for an empty slot.** `wp02_000` and `wp02_001` read slot 2, but the records set only slot 1. Record 3302 and the skill records set no slot. What the game uses then is `[untested]`.
7. **`wp02_003` plays twice in clip 335**, at frame 8 without slot colours and at frame 80 with them. One edit to the file changes both. `[measured]`
8. **Endless entries need a stop.** `wp02_000`, `wp02_003`, `wp02_010`, `wp02_099` and `wp02_02_001` contain entries that run forever. If you move one to a new call, check that it ends. `[measured]`; the result is `[untested]`
9. **Folder number is not table number.** `wp02_01_skill_000` sits in the 01 folder but is used by table 02. `[measured]`
10. **Give a custom weapon its own table** by setting 0x6C in the main `souNNN.evwp`. Editing `hm_wp02.epv3` or `wp/wp02/*` changes nearly every dual blades weapon. `[measured]` from who uses table 0

## Unknown / to test in game

- [ ] When do `wp02_000`, `wp02_010` and `wp02_002` play: Demon Mode on, Archdemon Mode, Demon Mode off?
- [ ] What colour appears when an entry reads an unset slot?
- [ ] Does a record for 5500/5501 added to a custom table show on every swing, on the right blade?
- [ ] Which of 3900/3901 is the right blade, and are the trails on all the time or only during attacks?
- [ ] Which skill starts ID 5950, and how is the level chosen?
- [ ] Which move is clip 335, and what fires action 0 of `wp02_003`?
- [ ] Direction of clips 20, 21, 22 and 312-315, and what clip 39 is.
- [ ] Names of attack clips 101-130 and the long set 170-172.
- [ ] What picks the colour record on sou034, and when G2010, G2020 and G2900 play.
