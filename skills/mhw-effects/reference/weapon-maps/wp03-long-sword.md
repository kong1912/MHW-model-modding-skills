# Long Sword (wp03, folder wp/swo) vanilla effect map

- Main table: `wp/swo/epv/hm_wp03.epv3`, 69 records, 31 of them play weapon-specific files (the rest is ground dust, sharpening and the claw burst). `[measured]`
- `.evwp` table number (0x6C): every long sword and scabbard file has 0, so all of them use the main table. No numbered class table exists. `[measured]`
- Who starts the records: 39 clip-called, 30 not called by any clip (9 with ID 0, 21 with an ID; game code or nothing), 0 shell-called. `[measured]`
- Clips: 164 used in `w03_00.lmt`, 68 fire something from this table, but only 7 (306-311, 335) fire weapon-specific effects. `[measured]`
- The trail, the gauge glow, the spirit body flashes and the Helm Breaker family are all code-side: no clip calls them, so a clip tells you nothing about when they play.
- [how to read this](README.md)

## What you most likely want to change

| What you see | Record(s) | efx file | Trigger | Tag |
|---|---|---|---|---|
| Blade trail (pinkish core + refraction) | G2500 R0, bone 200 | `wp/wp03/wp03_000` | ID 0, code | file/record `[measured]`; "main trail" `[inferred]` (endless ribbon, trail group, blade bone) |
| Spirit gauge blade glow: white / yellow / red | G2001 R0 / R1 / R2 | `wp/wp03/wp03_010` / `_011` / `_012` | ID 0, code | files `[measured]`; levels `[inferred]` (3 records, glow colours white, orange, red) |
| Red body flash and sparks (some spirit event) | G2002 R0, G2012 R0 | `wp/wp03/wp03_020` | ID 0, code | event unknown |
| Same flash plus sparks left on the weapon | G2003 R0 | `wp/wp03/wp03_030` | ID 0, code | event unknown |
| Spirit Helm Breaker streaks, sparks, screen blur | G2005 R0-R3 | `wp/wp03/wp03_050` (a different part per record) | IDs 3500, 3501, 3900, 3500; code | parts `[measured]`; move `[inferred]` |
| Streaks appearing over 20 frames (delayed hits?) | G2006 R0 | `wp/wp03/wp03_060` | ID 3500, code | move `[inferred]`, weak |
| Blue-violet burst with mesh, light, smoke trails | G2004 R0 | `wp/wp03/wp03_040` | ID 3900, code | event unknown |
| Special Sheathe glint at the scabbard | G1012 R0, R1 | `wp/wp03/wp03_002` | clip 306@32, 306@76 | move `[inferred]` |
| Special Sheathe blue body aura | G1011 R0 + G2007 R0 | `wp/wp03/wp03_005` | clip 306@74 | move `[inferred]` |
| Iai Slash trail | G1012 R2 (bone 47) | `wp/wp03/wp03_003` | clip 307@10, 307@28 | move `[inferred]` |
| Iai Spirit Slash trail | G1012 R3 (bone 30) | `wp/wp03/wp03_003` | clips 308-311@12 | move `[inferred]` |
| Iai Spirit Slash flash, by gauge level | G1012 R4 / R5 / R6 / R7 | `wp/wp03/wp03_004` (a different part per record) | clips 308 / 309 / 310 / 311 | parts `[measured]`; levels `[inferred]`, strong |
| Clutch Claw weapon attack | G1010 R0, R1 | `wp/wp03/wp03_001`, `cm/cm_hm/etc/cm_claw_wp_000` | clip 335@50, 335@88 | move `[inferred]` |
| Blue-violet skill aura, 3 levels | G0 R0-R2, G1 R0-R2 | `wp/wp03/wp03_skill_000` | ID 5950, code | which skill: unknown |

**Read this first: one file, several looks.** Some records pass a bit number (`EFXSubIndex` in the table) and the efx holds lists of entries per bit.
Records with -1 pass no bit. So "this record plays wp03_050" is only half the story: the bit decides which entries. Bits and lists are `[measured]`;
that the bit selects the list is `[inferred]`, but the entry names fit exactly (bit 1/2/4 in `wp03_skill_000` = entries named lv1/lv2/lv3).

## Call map

Weapon-specific records. ID, record, bone, bit, efx, clips and frames are `[measured]`; only the last column is tagged per row.

| Call ID | Group/record | Bone | Bit | efx | Clips@frame or code | Move |
|---|---|---|---|---|---|---|
| 0 | G2500 R0 | 200 | -1 | `wp/wp03/wp03_000` | code | blade trail `[inferred]` |
| 0 | G2001 R0 | -1 | -1 | `wp/wp03/wp03_010` | code | gauge white `[inferred]` |
| 0 | G2001 R1 | -1 | -1 | `wp/wp03/wp03_011` | code | gauge yellow `[inferred]` |
| 0 | G2001 R2 | -1 | -1 | `wp/wp03/wp03_012` | code | gauge red `[inferred]` |
| 0 | G2002 R0 | -1 | -1 | `wp/wp03/wp03_020` | code | unknown (see Foresight below) |
| 0 | G2012 R0 | -1 | -1 | `wp/wp03/wp03_020` | code | unknown; same file and colours as G2002 |
| 0 | G2003 R0 | -1 | -1 | `wp/wp03/wp03_030` | code | unknown |
| 3900 | G2004 R0 | -1 | -1 | `wp/wp03/wp03_040` | code | unknown |
| 3500 | G2005 R0 | -1 | 1 | `wp/wp03/wp03_050` | code | Helm Breaker `[inferred]` |
| 3501 | G2005 R1 | -1 | 2 | `wp/wp03/wp03_050` | code | Helm Breaker, the cut `[inferred]` |
| 3900 | G2005 R2 | -1 | 4 | `wp/wp03/wp03_050` | code | Helm Breaker; the bit 4 list is one empty entry |
| 3500 | G2005 R3 | -1 | 8 | `wp/wp03/wp03_050` | code | Helm Breaker, fullest version `[inferred]` |
| 3500 | G2006 R0 | -1 | -1 | `wp/wp03/wp03_060` | code | Helm Breaker follow-up hits? `[inferred]`, weak |
| 3300 | G1010 R0 | -1 | 1 | `wp/wp03/wp03_001` | 335@50 | Clutch Claw weapon attack `[inferred]` |
| 3301 | G1010 R1 | 30 | - | `cm/cm_hm/etc/cm_claw_wp_000` | 335@88 | same (shared file) |
| 3302 | G1010 R2 | -1 | 2 | `wp/wp00/wp00_009` | no clip | unused here by any clip; other weapon classes do call their own 3302 from a clip |
| 3000 | G1011 R0 | 0 | -1 | `wp/wp03/wp03_005` | 306@74 | Special Sheathe ready `[inferred]` |
| 3000 | G2007 R0 | 0 | -1 | `wp/wp03/wp03_005` | 306@74 | duplicate ID: same file again |
| 3010 | G1012 R0 | 47 | 1 | `wp/wp03/wp03_002` | 306@32 | Special Sheathe `[inferred]` |
| 3011 | G1012 R1 | 47 | 1024 | `wp/wp03/wp03_002` | 306@76 | Special Sheathe glint `[inferred]` |
| 3012 | G1012 R2 | 47 | 1 | `wp/wp03/wp03_003` | 307@10, 307@28 | Iai Slash trail `[inferred]` |
| 3013 | G1012 R3 | 30 | 2 | `wp/wp03/wp03_003` | 308@12 309@12 310@12 311@12 | Iai Spirit Slash trail `[inferred]` |
| 3014 | G1012 R4 | 47 | 1 | `wp/wp03/wp03_004` | 307@4, 308@10 | Iai Slash, and Iai Spirit Slash with no gauge level `[inferred]` |
| 3015 | G1012 R5 | -1 | 2 | `wp/wp03/wp03_004` | 309@12 | Iai Spirit Slash, level 1 (white) `[inferred]` |
| 3016 | G1012 R6 | -1 | 4 | `wp/wp03/wp03_004` | 310@10 | Iai Spirit Slash, level 2 (yellow) `[inferred]` |
| 3017 | G1012 R7 | -1 | 8 | `wp/wp03/wp03_004` | 311@12 | Iai Spirit Slash, level 3 (red) `[inferred]` |
| 5950 | G0 R0 / R1 / R2 (ids 0, 1, 2) | -1 | 1 / 2 / 4 | `wp/wp03/wp03_skill_000` | code | skill aura level 1 / 2 / 3 `[inferred]` (entry names) |
| 5950 | G1 R0 / R1 / R2 (ids 10, 11, 12) | -1 | 1024 / 2048 / 4096 | `wp/wp03/wp03_skill_000` | code | the file has no list for these bits; result unknown |

Table colours (slots), `[measured]`:

| Record | Slot 1 | Slot 2 | Does the efx read it? |
|---|---|---|---|
| G2500 | 255,101,117 | - | no entry of `wp03_000` reads a slot |
| G2001 R0 / R1 / R2 | 127,127,127 / 120,120,58 / 255,51,51 | - | no entry of `_010`-`_012` reads a slot |
| G2002, G2003, G2012 | 255,101,117 | 255,101,117 | yes, partly |
| G2005 R0-R3 | 153,153,254 | 153,153,254 | no entry of `wp03_050` reads a slot (it is red, the table says blue) |
| G2004, G2006 | stored with slot number 0 (153,153,254) | - | the efx asks for slot 1 (and 2 in `_040`), which the table does not fill |
| G1010 R0 | 250,157,216 | 255,51,71 | slot 1 only |
| G1010 R1 | 255,76,94 | - | shared file, not checked |
| G1012 R5-R7 | 254,129,129 | - | yes, partly |
| G1011, G2007, G0, G1 | none | none | `_005` and `_skill_000` ask for slot 1 anyway |

Shared dust and utility records, summary (`[measured]`):

| Call IDs | Group | efx | Clips |
|---|---|---|---|
| 2000-2020 | G1000 R0-R20 | `cm/cm_hm/ground/cm_hm_touch_003`, `_touch_004`; 2001 = `cm_hm_thump_000`, 2020 = `cm_hm_thump_001` | 101-104, 106-110, 127, 128, 140, 149, 154-156, 158, 170, 174, 307-311; 2001, 2012-2015, 2017 have no clip |
| 3190-3199 | G1005 R0-R9 | `cm/cm_hm/ground/cm_hm_touch_000`; 3199 = `cm_hm_land_000` | foot dust in most attack and connector clips; 3191, 3192 have no clip |
| 2030, 2031 | G1006 R0, R1 | `cm_hm_slide_000`, `cm_hm_touch_003` | 2030: 308-311@12; 2031: 307@11, 308@28 |
| 5996, 5999 | G1500 R1, R0 | `cm_hm_touch_000`, `cm/cm_hm/etc/cm_hm_sharpen_001` | sharpening `[inferred]` from the file name: 70, 429, 431 (both), 427, 430 (5996), 438 (5999) |
| 0 | G50 R0, R1 | `cm/cm_hm/ground/cm_hm_drop_000` (bones 200, 0) | code |

## Moves and clips

Clips that fire weapon-specific effects (clip, length and calls `[measured]`):

| Clip | Frames | Weapon effect calls | Move |
|---|---|---|---|
| 306 | 272 | 32: 3010, 74: 3000 (two records), 76: 3011 | Special Sheathe, 居合斬り開始 (`IAIGIRI_START`, action 98) `[inferred]`: effects sit on bone 47 and come right before the 307-311 set |
| 307 | 138 | 4: 3014, 10: 3012, 28: 3012 | Iai Slash, 居合斬り (`IAIGIRI_V`, action 101) `[inferred]`: the one clip with the trail twice and no level variants |
| 308 | 177 | 10: 3014, 12: 3013 | Iai Spirit Slash, 居合気刃 (`IAIGIRI_H`, action 102), no gauge level `[inferred]` |
| 309 | 177 | 12: 3013, 12: 3015 | same, level 1 (white) `[inferred]` |
| 310 | 177 | 10: 3016, 12: 3013 | same, level 2 (yellow) `[inferred]` |
| 311 | 177 | 12: 3013, 12: 3017 | same, level 3 (red) `[inferred]` |
| 335 | 105 | 50: 3300, 88: 3301 | Clutch Claw weapon attack (`CLAW_EM_STICK_ATTACK`, action 42) `[inferred]`: plays the shared claw file |

Why 308-311 are the levels: four clips of equal length, the same trail call, and bits 1/2/4/8 select entries named `LV0_PT`, `Lv1_PTL`, `LV2_PT`, `LV3_PT`.

Not findable from the clips:

- **Normal slashes and spirit combo** (気刃斬1-3 = Spirit Blade 1-3, 気刃大回転斬り = Spirit Roundslash, `KIJIN_*` actions 67-78): their clips fire dust only. Their look comes from the code-called trail, gauge glow and body flashes. Clip numbers: unknown.
- **Foresight Slash** (見切り, `BACK_STEP_ATTACK`, action 86): no record or clip can be tied to it. Its shell `mikiri` has no effect slots. G2002, G2003 and G2012 (body flashes) are candidates for a success flash `[untested]`.
- **Spirit Helm Breaker**: the graph chain is 必殺攻撃 (`FINISH_ATTACK`, 87) -> 必殺駆け上がり run-up (`FINISH_STEP`, 89) -> 必殺駆け上がりジャンプ jump (`FINISH_STEP_JUMP`, 90) -> 必殺空中攻撃 air attack (`FINISH_AIR_ATTACK`, 91) -> 必殺着地 landing (`FINISH_LAND`, 92); the jump can also go straight to the landing `[measured]`. `FINISH_ATTACK_EX` (88) is in the exe list but not in the graph `[measured]`. Clip numbers: unknown; no clip calls 3500, 3501 or 3900.

Connector clips (clip -> between which moves, `[measured]`):

| Clip | From -> to | Calls here |
|---|---|---|
| 111 | step slash 踏込斬り / moving draw 移動抜刀 -> fade slash 斬り下がり | none |
| 114 | recoil 弾かれ -> step slash | none |
| 117 | special draw / Spirit Blade 1 特抜(気刃斬1 -> fade slash | 5: 3196 |
| 118 | special draw / Spirit Blade 1 -> spirit thrust 気刃突き | none |
| 119 | thrust 突き -> rising slash 斬り上げ | 10: 3196 |
| 120 | thrust or spirit thrust -> fade slash | 10: 3198 |
| 121 | spirit thrust -> Spirit Blade 2 気刃斬2 | 10: 3196 |
| 122 | Spirit Blade 2, or the spirit + slinger group 気刃スリまとめ -> fade slash | none |
| 123 | rising slash or spirit rising slash 気刃斬り上げ -> fade slash | none |
| 124 | spirit rising slash -> Spirit Blade 3 気刃斬3 | 15: 3196 |
| 125 | rising slash or spirit rising slash -> vertical slash 縦斬り | 20: 3196 |
| 129 | dodge F/R/B/L 回避 -> step slash | 10: 3196 |
| 131 | idle 2 待機２ or ledge climb with blade out 段登(抜刀) -> step slash | 20: 3196 |
| 132, 152 | ledge climb with blade out -> special draw / Spirit Blade 1 | 132@20: 3196; 152@5: 3198 |
| 357, 367 | Iai Spirit Slash -> Helm Breaker 必殺攻撃 | none |
| 358 / 359 / 360 | Iai Slash -> vertical slash / thrust / fade slash | none |
| 361 / 362 | Iai Slash -> right / left moving slash 右移動斬り / 左移動斬り | none |
| 363 / 364 | Iai Slash -> Spirit Blade 1 / Helm Breaker | none |
| 365 / 366 | Spirit Blade 1 / 2 + slinger shot 気刃スリ -> Spirit Blade 2 / 3 | none |

## Shells

15 shell files in `hm/wp/wp03/shell/data`, all with **no effect slots** `[measured]`:

| Shells | Size | Likely use (from the names, `[inferred]`) |
|---|---|---|
| `finish_delay_hit_{white,yellow,red}`, each also `_last` and `_shake` (9 files) | 1872 B | Helm Breaker delayed hits |
| `iaikijin_delay_hit_{white,yellow,red}` | 1872 B | Iai Spirit Slash delayed hits |
| `iaikijin`, `iaigiri`, `mikiri` | 640 B | Iai Spirit Slash, Iai Slash, Foresight |

So in vanilla these shells carry hits, not visuals. The Iai flash comes from `wp03_004` through the clips.

## Effect files

Entry contents, colours, textures and lifetimes are `[measured]`. "Fixed" = colour written in the entry. Life = fade in / hold / fade out frames.

- **`wp/wp03/wp03_000`** (trail): 2 endless blade ribbons. `dist` = refraction haze, width 150, fade 5 (`cm_smoke_900#9`). `add` = additive core, width 50, fade 30, strength 10 (`cm_elec_900#3`), fixed fire colour 255,101,101. No slot is read.
- **`wp/wp03/wp03_001`** (claw attack; bit 1): weapon glow (endless) and arm glow in fixed 255,76,76; heat smoke on the blade (bone 30) and both arms (joints 7, 11) in slot 1. The flash group (rings, rainbow discs, twinkle, centre glow) is started by one action. The ribbon `trail0200` and the refraction `dist_Blade0` are in the bit 2 list, which no record here asks of this file.
- **`wp/wp00/wp00_009`** (G1010 R2): the Great Sword's near copy of `_001`. Bit 2 = only `trail0200` (slot 1, width 14) and the refraction ribbon. No long sword clip calls it.
- **`wp/wp03/wp03_002`** (Special Sheathe): bit 1 = white weapon glow plus an emitter that starts the action group (rainbow disc, aura, flares). Bit 1024 = two small pale flashes, 12-43 frames. All colours fixed (white, pale violet).
- **`wp/wp03/wp03_003`** (Iai trails): 2 endless refraction ribbons, width 150; bit 1 = length 6, bit 2 = length 10. **Refraction only, no colour.**
- **`wp/wp03/wp03_004`** (Iai flashes, 34 entries), by bit:
  - bit 1 (level 0): white weapon glow (reads slot 1, the record sets none), then action `Action00`: rainbow disc, blue-white glows, one large flare 98,151,252 (marked slot 1).
  - bit 2 (level 1): glow 255,114,114, an anamorphic flash, then after 32 frames `LV1_ACT`: thin core ribbon (life 110), line, rainbow disc, 300 sparks, streak. Line, sparks and streak read slot 1.
  - bit 4 (level 2): glow 254,160,32 (orange), then after 32 frames `LV2_ACT`: spark streaks, core, line (fixed 250,83,83), discs, 300 sparks, refraction streak. `WP_glow` also starts the weapon flash group `Action`.
  - bit 8 (level 3): the same content as level 2 (`LV3_ACT` has the identical list), but glow 255,32,32 and a **radial blur screen filter** (life 10/0/40).
- **`wp/wp03/wp03_005`** (Special Sheathe aura): dark blue body and leg glow (marked slot 1, none set), refraction burst, 100 blue particles 125,123,251, flame-like ribbons 80,115,243 and 116,144,246. Over in about 60 frames.
- **`wp/wp03/wp03_010` / `_011` / `_012`** (gauge): identical apart from one colour. An endless weapon glow (fixed 255,255,255 / 254,140,25 / 255,51,51) and an endless mesh `vfx/mod/wp/wp03/md_wp03_000` with white emissive at rate 255. Same mesh for all three levels.
- **`wp/wp03/wp03_020`** (body flash): body and leg glow (slot 1), round glow (slot 2), short flash (slot 1), 8 flame ribbons (slot 2), 100 sparks fixed 255,101,101, refraction burst. About 50 frames.
- **`wp/wp03/wp03_030`**: the same entries as `_020` plus `P_yoin`: 40 spark streaks on the weapon (bone 30), delay 22, fixed 255,101,101.
- **`wp/wp03/wp03_040`** (blue-violet burst): point light, mesh `vfx/mod/wp/wp03/md_wp03_001` (50 frames), weapon glow and flash (slot 1), smoke, 5 shock planes, 200 fixed 153,153,254 sparks, smoke and refraction trails. Up to 60 frames.
- **`wp/wp03/wp03_050`** (Helm Breaker family, 19 entries, all red or colourless, all fixed), by bit:
  - bit 1 (ID 3500): 10 sparks, core ribbon (life 100), broad glow streak, refraction burst.
  - bit 2 (ID 3501): **radial blur filter**, blade-tip (bone 200) sparks, glow streak and heat planes, refraction streak, and `KIRI_PT`, which starts 3 thin core streaks (action `ACT_KIRI`; kiri = cut).
  - bit 4 (ID 3900): one empty dummy, draws nothing.
  - bit 8 (ID 3500): heat planes on bone 200, 20 sparks, core, two glow streaks, 8 flashes on joint 101, 10 shock ribbons, refraction burst.
- **`wp/wp03/wp03_060`**: an emitter that lives 20 frames and starts all 6 visible entries by action `ACT_PT`: glow streak, up and down flame streaks, fire puffs, sparks; 3-20 frames each. Entry colour 255,101,101, all marked slot 1.
- **`wp/wp03/wp03_skill_000`** (skill aura, all on joint 1), by bit:
  - bit 1 = lv1: body glow, falling sparks, one flame ribbon, a soft cloud.
  - bit 2 = lv2: adds 1 mesh `vfx/mod/wp/wp11/md_wp11_000` (a Bow effect mesh), more flames, refraction, an impact ring.
  - bit 4 = lv3: adds its own mesh, big flames, 4 impact ribbons, longer glow.
  - Blue to violet (for example 62,96,243 and 109,74,215); most entries are marked slot 1, but the table sets no colour.
- **`wp/wp03/wp03_100`**: 2 ground decals. No long sword table uses it.

## Special tables and weapons

No numbered class tables. Four weapons have their own local table in `wp/swo/<id>/epv/` (all records ID 0, so code-started) `[measured]`. When each group plays is `[inferred]` or unknown:

| Weapon | Records | efx | What it is |
|---|---|---|---|
| swo018 | G100 R0; G900 R0, G901 R0 | `wp/swo/swo018/swo018_000`; `swo018_900` | Black smoke, red electricity, red sparks and ash, refraction; many emitters loop without end. `_000` also has a red light. Colours fixed: the table's slot 1 (180,0,0) is read by nothing. G100 = drawn and G900/G901 = sheathed states is a guess `[untested]` |
| swo019 | G2000 R0, R1 (bits 1, 2) | `wp/swo/swo019/swo019_000` | Cyan electricity. Bit 1 = 3 lightning entries only; bit 2 = the full set with sparks and floating lights. Fixed colours |
| swo020 | G2000 R0, R1 (bits 1, 2) | `wp/swo/swo020/swo020_000` | Red twin of swo019 plus black-red smoke. Bit 1 = 3 lightning entries. Its endless `LIGHT` entry is in neither bit list. Fixed colours |
| swo035 | G2000, G2010, G2200, G2900, each R0-R8 | `wp/swo/swo035/swo035_000`, `_001`, `_060`, `_040` | One look in 9 colours; the record picks the colour |

swo035 slot 1 per record, same in all four groups `[measured]`: R0 254,44,39; R1 56,83,255; R2 179,248,255; R3 9,239,218; R4 181,92,242; R5 85,66,250; R6 254,181,75; R7 13,141,194; R8 242,97,51.
What picks the record (element or similar) is unknown. `_000` = looping flares and refraction; `_001` = the same idea with a burst, light and auras; `_040` = loop plus a one-time burst; `_060` = cloth-like scraps (`nuno` = cloth) and coloured sparks. In `_060` only the sparks take the slot colour.

## Traps and modding notes

1. **Editing table colours does nothing for the trail, the gauge glow or `wp03_050`.** No entry in those files reads a slot. Recolour inside the efx. `[measured]` (no slot use), effect in game `[untested]`
2. **`wp03_050` looks blue in the table and is red in the file.** Trust the file. `[measured]`
3. **G2004 and G2006 store their colour with slot number 0**, while their efx asks for slot 1 (`_040` also slot 2). To drive them from the table, set the slot numbers as well. `[measured]`, result `[untested]`
4. **The Iai trail has no colour.** `wp03_003` is refraction only; to colour it, add an additive ribbon like `add` in `wp03_000`, and put it in the right bit list (1 = Iai Slash, 2 = Iai Spirit Slash). `[measured]` + `[inferred]`
5. **`wp03_004` and `wp03_050` are shared by several records.** A change to a common entry (`P_glow0` in bits 1 and 8 of `_050`, `WP_glow` in bits 4 and 8 of `_004`) shows in more than one case. The clean split is one file copy per record. `[measured]`
6. **A new entry must also go into the bit list**, not only the play list, in `_001`, `_002`, `_003`, `_004`, `_050`, `_skill_000`, swo019 and swo020. Otherwise it may not show. `[inferred]`
7. **Levels 2 and 3 of the Iai Spirit Slash use the same entries.** Yellow and red differ only in the glow colour and the blur; a colour per level needs separate entries or a slot colour per record (R6 and R7 both have 254,129,129 now). `[measured]`
8. **Duplicate IDs fire together:** 3000 twice (`wp03_005` doubled), 3500 three times (G2005 R0, R3, G2006 R0), 3900 twice. Whether code starts them by ID or by record is unknown. `[measured]` / `[untested]`
9. **The three gauge files share one mesh**, so a change to `md_wp03_000` changes all levels. `[measured]` That mesh is a straight strip sized for a vanilla blade, so on a curved or shorter custom sword the gauge glow sticks out past the blade `[confirmed in game]`; give such a sword its own glow mesh cut from its blade.
10. **The skill aura borrows a Bow mesh** (`md_wp11_000`); do not edit that mesh in place. `[measured]`
11. **Editing the main table hits every long sword.** All 0x6C numbers are 0; for one weapon, give its sword and scabbard `.evwp` a new number with its own table. `[measured]` / `[inferred]`

## Unknown / to test in game

- [ ] Which event starts G2002, G2012 (`_020`) and G2003 (`_030`): gauge level up, Foresight success, Iai success, Roundslash? Give each a different colour.
- [ ] Helm Breaker: when do 3500, 3501 and 3900 play, and is G2006 (`_060`) the delayed hits? Does R0 against R3 mean miss against hit?
- [ ] What is `wp03_040` (blue-violet burst, ID 3900)?
- [ ] Do `_040` and `_060` show their entry colours, given that slot 1 is not filled?
- [ ] Does the bit really hide the other entries (for example, is G2005 R2 invisible)?
- [ ] Confirm clips 308-311 = gauge level none / white / yellow / red.
- [ ] Which skill plays `wp03_skill_000`, and does G1 (bits 1024-4096) show anything?
- [ ] swo018: which group is drawn and which is sheathed. swo035: what picks the record 0-8.
