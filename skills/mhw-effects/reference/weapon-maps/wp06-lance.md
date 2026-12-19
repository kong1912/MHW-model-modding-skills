# Lance (wp06, folder wp/lan) vanilla effect map

[How to read this](README.md)

- Main call table: `wp/lan/epv/hm_wp06.epv3` (12 groups, 30 records). It is the only class table. `[measured]`
- Table number in use (evwp 0x6C): 0 for all 32 lances and all 32 shields, so every lance shares this table. `[measured]`
- Who starts the records: 17 by clips (8 play Lance files, 9 play shared files), 13 by no clip (5 of them have ID 0). Shells start none: the one Lance shell, `clawConstShotWp06`, has no effect slots. `[measured]`
- "No clip" means game code starts it, or nothing does. The files do not say which.
- Two weapons also have a local table: `lan017` and `lan031`. `[measured]`
- The Lance table has no swing or thrust trail record. The clip-called Lance files are charge, shield glow, claw and ground dust. `[measured]`

**Bones used here** (positions and parents read from the models)

| Bone | What it is | Tag |
|---|---|---|
| 30 | attachment point under hand bone 8; the lance hangs here | parent `[measured]`, lance `[inferred]`: the entry named `PLE_WP` plays from a record on 30 |
| 47 | attachment point under the other hand, bone 12; the shield hangs here | parent `[measured]`, shield `[inferred]`: entries named `sub_WP_*` sit on 47 |
| 17 / 21 | the two toe joints, at floor level | `[measured]` |
| 8 / 37 | hand / a finger joint of the same hand (the bone 30 side) | `[measured]` |
| 0, 1, 2 | body root, pelvis area, spine above it | `[measured]` |
| 1, 2, 3 on the lance model | base, 10 units out, 120 units out (the far end) | `[measured]` |

Left/right: `wp06_007` labels joint 7 `L_ARM` and joint 11 `R_ARM`. That puts bone 30 on the side Capcom calls left. This page says "lance bone" and "shield bone" to avoid the question.

## What you most likely want to change

| Effect you see | Record | File | Started by | Tag |
|---|---|---|---|---|
| Red charge build-up on the body | G1000 R0, ID 2000 | `wp/wp06/wp06_004` | clip 120 @24 | call `[measured]`, look `[inferred]` from entries |
| Purple shield barrier during the charge | G2000 R1, ID 2000 | `wp/wp06/wp06_001` | clip 120 @24 (same ID) | same |
| Purple shield glow while guarding in a stance | G1001 R0, ID 3200 | `wp/wp06/wp06_008` | clips 120, 360, 361, all @0 | same |
| Red burst at the lance on charge release | G1000 R1, ID 2001 | `wp/wp06/wp06_005` | clip 121 @3 | move `[inferred]` |
| Flash in front of the hunter (best guess: guard or counter hit) | G2000 R0, ID 0 | `wp/wp06/wp06_000` | no clip | trigger `[inferred]`, `[untested]` |
| Orange shield flash | G1000 R2, ID 2002 | `wp/wp06/wp06_006` | no clip | trigger unknown |
| Red body aura, weaker / stronger with radial blur (best guess: rush) | G2001 R0 / R1, ID 0 | `wp/wp06/wp06_002` / `wp06_003` | no clip | trigger `[inferred]`, `[untested]` |
| Blue-purple shield dome and decal | G2002 R0 / R1, ID 0 | `wp/wp06/wp06_010` / `wp06_011` | no clip | trigger unknown |
| Counter claw: red arms and lance | G1030 R0, ID 3300 | `wp/wp06/wp06_007` | clip 335 @24 | move `[inferred]` |
| Counter claw: later claw effect | G1030 R1, ID 3301 | `cm/cm_hm/etc/cm_claw_wp_000` | clip 335 @122 | move `[inferred]` |
| Blue flames on the lance, three levels | G0 R0-R2, ID 5950 | `wp/wp06/wp06_skill_000` | no clip | skill `[inferred]` from the file name |

## Call map

Everything in the two tables is `[measured]`, except the last column, which is `[inferred]` unless it says otherwise.

### Lance effects

| ID | Record | Bone | File | Clip @ frame | Move |
|---|---|---|---|---|---|
| 0 | G2000 R0 | 0, offset (0, 25, 100) | `wp06_000` | no clip | guard/counter flash: placed one step in front of the body |
| 2000 | G2000 R1 | -1 | `wp06_001` | 120 @24 | charge hold |
| 0 | G2001 R0 | 1 | `wp06_002` | no clip | possibly rush stage 1 |
| 0 | G2001 R1 | 2 | `wp06_003` | no clip | possibly rush stage 2 (adds radial blur) |
| 2000 | G1000 R0 | 1 | `wp06_004` | 120 @24 | charge hold |
| 2001 | G1000 R1 | 1 | `wp06_005` | 121 @3 | charge release thrust |
| 2002 | G1000 R2 | 47 | `wp06_006` | no clip | unknown; on the shield bone |
| 3200 | G1001 R0 | 30 | `wp06_008` | 120 @0, 360 @0, 361 @0 | charge hold and power guard |
| 3300 | G1030 R0 | 30 | `wp06_007` | 335 @24 | counter claw start; slot 1 = 250,157,216, slot 2 = 255,51,71 |
| 3301 | G1030 R1 | -1, offset (0, 0, 31) | shared `cm_claw_wp_000` | 335 @122 | counter claw; slot 1 = 255,76,94 |
| 0 | G2002 R0 | -1 | `wp06_010` | no clip | unknown; a shield/guard effect by its entries |
| 0 | G2002 R1 | -1 | `wp06_011` | no clip | unknown; partner of the one above |
| 3100 | G1300 R0 | 17 | `wp06_100` | 102 @13, 154 @20, 177 @8 and @41, 178 @1 | footfall, toe 17 |
| 3101 | G1300 R1 | 21 | `wp06_100` | 101 @50, 102 @30, 104 @10 and @40, 154 @35, 173 @53, 177 @20 | footfall, toe 21 |
| 3107 | G1300 R6 | -1 | `wp06_110` | 28 @26 | heavy ground hit; move unknown |
| 5950 | G0 R0 / R1 / R2 | -1 | `wp06_skill_000` | no clip | skill, level 1 / 2 / 3 |

ID 2000 is shared by two records, so one call in clip 120 plays `wp06_001` and `wp06_004` together. `[measured]`

### Shared ground, sharpen and drop effects

| IDs | Records | Bone | Files (under `cm/cm_hm/`) | Clips |
|---|---|---|---|---|
| 2100 | G1200 R0 | -1, 130 in front | `ground/cm_hm_thump_001` | 121 @20 |
| 2201 | G1200 R1 | 37 | `ground/cm_hm_walk_002` | no clip |
| 3102 | G1300 R2 | -1, 130 in front | `ground/cm_hm_touch_001` | no clip |
| 2105, 3104, 3110 | G1300 R4, G1300 R3, G1301 R0 | 30, -1, 30 | `ground/cm_hm_touch_003` | 2105: 104 @30, 107 / 135 / 136 @28; 3104: 118 @12; 3110: 120 @31, 122 @2 |
| 3106 | G1300 R5 | 30, 150 along the lance | `ground/cm_hm_touch_004` | 105 @23, 110 @36, 112 @10, 116 @3, 122 @15, 130 @40, 131 and 132 @24, 133 and 134 @10, 142 @20, 143 @16, 149 @10, 174 @10, 175 @28, 461 @23 |
| 5996 | G1300 R7 | 8 (hand) | `ground/cm_hm_touch_000` | 70, 111, 113, 117, 118, 176, 427, 429, 430, 431 |
| 5997 | G1300 R8 | 30 | `ground/cm_hm_drop_000` | 70 @30, 429 @20, 431 @30, 463 @47 |
| 5999 | G1500 R0 | 30 | `etc/cm_hm_sharpen_001` | 70, 429, 431 @38; 438 @20 |
| 5950, 5951 | G50 R0, G50 R1 | 200, -1 | `ground/cm_hm_drop_000`, `ground/cm_hm_drop_001` | no clip |

### IDs the clips call but this table lacks

`[measured]`: 4, 1000, 1001, 1010, 1011, 1012, 1020, 1021, 1022, 1023, 1050, 1100, 1102, 1230, 3006 (121 @26), 3108 (112 @8), 3201 (360 @20), 7221, 7231.

Another table may answer them. From this table they play nothing.

## Moves and clips

### Connector clips (clip to move link is `[measured]`)

| Clip | Between | Table calls |
|---|---|---|
| 108 | sweep 1 to mid thrust 2; sweep 2 to mid thrust 3 (なぎ払いto中段) | none |
| 109 | sweep 1 to high thrust 2; sweep 2 to high thrust 3 (なぎ払いto上段) | none |
| 113 | shield bash to mid thrust 1 (盾殴りtoスタブ) | 5996 @2 |
| 122 | charge to high thrust 1 (溜めto上段) | 3110 @2, 3106 @15 |
| 123 | cancel into high thrust 1 (キャンセル上段) | none |
| 124 | cancel into mid thrust 3 (キャンセル中段) | none |
| 148 | after a step climb to mid thrust 1 (`StepUpStab`) | none |
| 163 | rush to sliding rush (スラ突進開始) | none |
| 179 | advancing thrust to mid thrust 2 (前進突きto突き) | none |
| 180 | advancing thrust to high thrust 2 (前進突きto突き) | none |

The graph gives no source move for 113, 122, 123 and 124. For 113 and 122 the source comes from the node name.

### Clips that fire effects (clip data `[measured]`, move names `[inferred]`)

| Clip | Length / loop start | Calls | Likely move and why |
|---|---|---|---|
| 101 | 61 / no loop | 3101 @50 | rush start (突進開始): sits before the looping run 102 |
| 102 | 35 / 0 | 3100 @13, 3101 @30 | rush loop: whole clip loops and the feet alternate |
| 104 | 59 / no loop | 3101 @10, 2105 @30, 3101 @40 | unknown; two footfalls plus a weapon touch |
| 120 | 181 / 150 | 3200 @0, 2000 @24, 3110 @31 | charge (カウンター溜め): ends in a hold loop; 3110 is shared with the measured charge connector 122 |
| 121 | 141 / no loop | 2001 @3, 2100 @20 | charge release thrust: next clip after the hold, red burst, then a ground thump |
| 360 | 62 / no loop | 3200 @0 | power guard start (強G開始): leads into 361 and shares its shield glow |
| 361 | 123 / 0 | 3200 @0 | power guard loop: same length and full loop as clip 301, a likely normal guard loop |
| 335 | 186 / 155 | 3300 @24, 3301 @122 | counter claw start and hold: claw file name, hold loop at the end |
| 28 | 56 / no loop | 3107 @26 | unknown; a strong landing or ground hit |
| 70, 429, 431 | 143, 151, 151 / no loop | 5997, 5999, 5996 | sharpening: the sharpen file plays |
| 438 | 67 / no loop | 5999 @20 | short sharpening: same file |
| 154, 173, 177, 178 | 41, 59, 61, 71 / no loop | 3100 and 3101 | unknown footwork |
| 105, 131-134, 142, 143 | 107 each / no loop | 3106 | unknown; same length, so probably one family |
| 107, 135, 136 | 143 each / no loop | 2105 @28 | unknown; same length and frame, so probably one family |
| 110, 112, 116, 130, 149, 174, 175, 461 | various | 3106 | unknown; lance end touches the ground |
| 111, 117, 118, 176, 427, 430, 463 | various | 5996, 3104 or 5997 | unknown |

### Charge, rush, guard and claw in detail

- **Charge.** The shield glow starts at frame 0. The red build-up and the barrier start 24 frames later. The hold loop starts at frame 150, past both calls. `[measured]`
- **Rush.** The clips call only foot dust. If the red auras `wp06_002` and `wp06_003` belong to the rush, game code adds them. `[inferred]` The rush-loop footsteps are 17 frames apart. `[measured]`
- **Guard hits.** The graph has three normal guard reactions (GリアクションS/M/L) and three power guard reactions (強Gリアクション小/中/大). No clip-called record is tied to them. The guard flash must be code-called or come from another table. Candidates here: `wp06_000`, `wp06_006`, `wp06_010`. `[inferred]`
- **Counter thrusts.** The graph separates small (カウンターS), medium (カウンターM) and large (カウンターLガード, guard only). No file or record carries those names. `[measured]`
- **Counter claw.** Exe names run from `COUNTER_CLAW_START` (160) to `COUNTER_CLAW_STICK` (164). Only clip 335 calls claw effects. Clip 336 (108 frames), probably the end, calls none. Clip numbers `[measured]`, names `[inferred]`.

## Shells

None with effects. `clawConstShotWp06` is the only Lance shell and has no effect slots. `[measured]`

## Effect files

Contents are `[measured]`. Lifetimes are appear/keep/vanish frames. "Slot N" means the entry takes a colour slot from the table. Only records 3300 and 3301 fill slots in the main table.

### Guard, shield and charge

- **`wp06_000`** 16 entries, short. Light, sprite flashes, spark ribbons, two refraction hazes, grey smoke. Textures `cm_light_000`, `cm_spark_900`, `cm_smoke_000`, `cm_smoke_900`, `cm_hahen_000`. Own colours: blue-white, violet (232,127,255), orange sparks. `IMP_spark` asks for slot 1, which the record leaves empty. The last haze starts at frame 14.
- **`wp06_001`** 15 entries. Violet shield barrier: shared ring mesh `md_cm_etc000`, ribbons, a flat `cm_light_000` plane on bone 47, three hazes, purple light (160,145,253). Runs on: shield rim glow `PLE_sub` (152,128,255), the light, `sub_WP_dis`, `sub_WP_aura`. `GPU_hotal00` (sparks, slot 1) starts only by action.
- **`wp06_004`** 14 entries. Red charge: body glow (254,89,89), leg glow (188,86,112), inward ribbons from `cm_etc_000`, flame ribbons `cm_fire_901`, sparks, two hazes. Runs on: `loop_set` and flame `mul0`. Its smoke colour is blue (80,66,254) under a red main colour. `GPU_hotal0` and `smk` ask for slot 1.
- **`wp06_005`** 6 entries, up to 75 frames. Red release: mesh `md_wp11_000` on bone 30 (glow 188,0,0), inward sprites, two glows, arm glow (255,75,75) and a second emissive (255,113,113). The mesh comes from the `wp11` (Bow) folder.
- **`wp06_006`** 4 entries. Orange shield flash: shield glow (255,177,105) for 50 frames and short ribbons on bone 47. `life_control_DUMMY` runs on but draws nothing. Spark ribbons `r_000001` start only by action.
- **`wp06_008`** 3 entries, all run on. Shield rim glow (152,128,255), one haze, and violet aura sprites (182,158,249) from `cm_smoke_900`, all for the shield.
- **`wp06_010`** 8 entries. Blue-violet dome: mesh `md_wp01_01_000` on bone 47 (glow 142,150,255 at rate 1000), a ground decal, decal mesh `md_gm000_113_00`, purple light (126,123,254), ribbons, one haze. Runs on: `SCR_LIGHT`, a glow of (98,87,254) aimed at the same part number as the other shield glows.
- **`wp06_011`** 3 entries. Two blue ring meshes (`md_cm_etc000`) and violet smoke ribbon `sn_GPU`, which keeps spawning. `sn_GPU` is in a selectable set that the record does not name.

### Red body auras

- **`wp06_002`** 7 entries, about 50 frames. Two red body glows (230,115,115 and 220,125,125, both slot 1), four rising `md_cm_etc000` ring meshes (255,83,103), inward sprites.
- **`wp06_003`** 16 entries. The same idea, stronger: five ring meshes (255,117,154), smoke, ribbons, sprites, and a screen radial blur lasting about 26 frames. Body glows and `glow1` ask for slot 1.

### Counter claw

- **`wp06_007`** 16 entries in selectable sets. Record 3300 asks for set 1: lance glow, arm glow, both arm auras, heat smoke.
  - Set 2 holds a second lance glow and the ribbon `trail0200`. No main-table record asks for it.
  - The mesh `Emitter` is in neither set, so it probably plays either way. `[inferred]`
  - `PLE_WP` (255,76,76) runs on. Seven sprites (rainbow ring, twinkle, glow) start only by action.
  - Slot 1 colours the heat and arm auras. Nothing in this file uses slot 2.

### Skill

- **`wp06_skill_000`** 21 entries on the lance model's joint 3. Blue-violet flame ribbons (`cm_fire_901`), sparks (`cm_spark_900`), smoke, meshes `md_wp11_000`, refraction impacts.
  - R0 / R1 / R2 ask for set 1 / 2 / 4. The sets hold the `lv1` / `lv2` / `lv3` entries: 5, 9 and 12 of them.
  - Nearly all coloured entries ask for slot 1. The records leave it empty.

### Ground

- **`wp06_100`** 56 entries. Footfall dust for every surface: dirt, leaves, wood, stone, snow, ice, water, mud, lava. 20 selectable sets, so one step should show only a few entries. `[inferred]`
- **`wp06_110`** 35 entries. Bigger ground hit: debris meshes, wave meshes, dust, water, long-lasting ground decals (about 400 frames for the longest), one refraction ring. 18 selectable sets.
- **`wp06_101`, `wp06_102`** Ground dust and water (22 and 11 entries). No table listed on this page uses them.

## Special tables and weapons

No other class table exists. `[measured]` The evwp value at 0x64 is 1 for `lan009` and `lan017` and 0 for the rest; what it does for lances is unknown.

In both tables below no record has a clip-call ID listed, and what starts each group is unknown. File contents are `[measured]`.

### `lan017`: black smoke and red lightning

| Record | File | Contents |
|---|---|---|
| G100 R0 | `wp/lan/lan017/lan017_000` | full set; uses joint 4, which this lance has (83 units out) and `sld017` lacks, so it is the lance effect `[inferred]` |
| G101 R0 | `lan017_001` | smaller set with no joint 4, so probably the shield `[inferred]` |
| G900 R0 / G901 R0 | `lan017_900` | darker version; asks for set 1 (lance part) / set 2 (shield part) |
| G2000 R0 / R1 | `lan017_002` | set 1 is a burst; set 2 keeps spawning |

Textures: `cm_elec_900`, `cm_smoke_900`, `cm_fire_901`. Most entries in `_000`, `_001` and `_900` spawn without end.

### `lan031`: nine colours

Each group has records R0-R8. They play the same file and change only slot 1:

| R | Slot 1 | R | Slot 1 | R | Slot 1 |
|---|---|---|---|---|---|
| 0 | 254,44,40 | 3 | 8,223,199 | 6 | 254,181,75 |
| 1 | 56,83,255 | 4 | 181,92,242 | 7 | 13,141,194 |
| 2 | 179,248,255 | 5 | 85,66,250 | 8 | 242,97,51 |

| Group | File | Contents |
|---|---|---|
| G2000 / G2001 | `lan031_000` / `lan031_010` | idle flares and haze; lance (joint 3) / shield (joint 1) |
| G2010 / G2011 | `lan031_001` / `lan031_011` | the same plus flame aura |
| G2900 / G2901 | `lan031_040` / `lan031_050` | looping flares and aura plus one-shot copies that show at once |
| G2100 | `lan031_060` | one-shot burst: light, flame trail, sparks |
| G2101 | `lan031_070` | the same without the light, plus grey and dark cloth-like wisps |
| G2201 | `lan031_071` | cloth-like wisps and sparks |

Lance/shield split is `[inferred]`: the shield model has no joint 3. The colours probably mark elements or states, but the table does not name them.

## Traps and modding notes

- **One table for all lances.** Editing `hm_wp06.epv3` or any `wp06_*` file changes every lance. `[measured]`
- **ID 2000 plays two files.** Recolour both `wp06_001` (violet) and `wp06_004` (red) to change the charge. `[measured]`
- **`wp06_008` serves three clips.** A change made for the charge also shows on 360 and 361. `[measured]`
- **Empty colour slots.** Several files ask for slot 1 but their records set none. The entry colour probably shows. Adding a slot to the record should recolour those entries only. `[untested]`
- **`wp06_skill_000` is one file for three levels.** Removing an entry affects every level that lists it: `lv123_GPU_fall` is in all three sets. `[measured]`
- **Selectable sets.** "Plays 56 entries" does not mean 56 show at once. Keep the set number in the record when you swap a file, or the new file may show nothing. First part `[inferred]`, second `[untested]`.
- **Haze entries ignore recolouring.** `dis`, `dis_in`, `dis_barrier`, `dist_imp` and similar are refraction. No whole main-table file is refraction only. `[measured]`
- **The shield glow follows the shield model, not a texture.** It is an emissive rim (`PLE_sub`). `[measured]` A custom shield should still light up. `[untested]`
- **`lan017` ignores its slot colour.** The table sets 180,0,0, but no entry in its files reads a slot. Edit the red inside the files. `[measured]`
- **`lan031` is the opposite.** Flares and auras take slot 1, so recolour in the table. The dark wisps keep their own colour. `[measured]`
- **Endless entries need a stop.** `wp06_001`, `wp06_004` and `wp06_008` have entries with no end. The game must stop them when the clip ends. A copy on an always-on record would stay. `[inferred]`
- **No thrust trail to recolour.** To give thrusts a trail you must add a record and a call. `[inferred]`

## Unknown / to test in game

1. Block a hit normally, then with power guard. Which of `wp06_000`, `wp06_006`, `wp06_010` shows?
2. Rush for a few seconds. Do `wp06_002` and then `wp06_003` appear?
3. Hold the charge, then release it. Does clip 121 play, with the red burst and thump?
4. Does the shield glow on 360 and 361 match power guard?
5. Counter claw: when does the action part of `wp06_007` (rainbow ring, twinkle) fire? On a successful counter?
6. What starts `wp06_010` and `wp06_011`?
7. Which skill starts `wp06_skill_000`? Every weapon class has the same kind of three-level file under ID 5950.
8. Which move is clip 28, the only user of `wp06_110`?
9. Do entries with an empty slot 1 keep their own colour?
10. What starts the local groups of `lan017` and `lan031`, and when?
