# Charge Blade (wp09, folder wp/caxe) vanilla effect map

[How to read this](README.md)

- Main call table: `wp/caxe/epv/hm_wp09.epv3` (33 groups, 171 records, 1,225 entries, 59 effect files). `[measured]`
- 256 clips are used with this weapon; they make 97 calls. 37 records are called by clips, 134 are not (60 of those have call ID 0, started by group and record number from code). `[measured]`
- Alternate class table `wp_TU/wp09_01/epv/hm_wp09_01.epv3` is picked by weapon `caxe009`; it has its own `wp_TU/wp09_01/` files for many records. `[measured]`
- Local tables: `caxe017`, `caxe030` and `caxe032` in `wp/caxe/*/epv`. `[measured]`
- Shells live in `hm/wp/wp09/shell/data`. Sword-mode normal shells list no effect slot; the explosions point back into table groups 2001-2008. `[measured]`
- The move graph has 145 nodes (`wp09_action.fsm`). `[measured]`

## What you most likely want to change

| Effect you see | Record | File | Started by | Tag |
|---|---|---|---|---|
| Sword mode glowing edge and lightning trails | G2000 R0-R5, ID 0 | `wp/wp09/wp09_000` | no clip | `[measured]`; sword `[inferred]` |
| Arm glow / shield charge on sword mode | G2016 R0-R5, ID 0 | `wp/wp09/wp09_002` | no clip | `[measured]` |
| Sword boost flash (purple/pink, light) | G1010 R0, ID 3302 | `wp/wp09/wp09_001` | clip 335 @20 | `[measured]`; move `[inferred]` |
| Small lightning hits, six colour versions | G2002 R0-R5, ID 0 | `wp09_020`-`_025` | no clip | `[measured]` |
| Axe elemental bursts, six colour versions | G2003 R0-R5, ID 0 | `wp09_030`-`_035` | no clip | `[measured]` |
| Ground splash / shattered debris under the discharge | G2007 / G2008 R1-R5, ID 0 | `wp09_020`-`_025` | no clip | `[measured]` |
| Shield thrust / charged sword glow | G2009 R0-R5, IDs 0, 4000-4004 | `wp09_060`-`_065` | no clip | `[measured]` |
| Super discharge forward lightning storm | G2012 R0-R17, IDs mixed | `wp09_060`-`_065` | no clip | `[measured]` |
| Big red/blue discharge wave along the weapon | G2014 R0-R5, IDs 0, 4000-4004 | `wp/wp09/wp09_080` | no clip | `[measured]` |
| Blue-white charged slash on the weapon | G2017 R0-R5, ID 0 | `wp/wp09/wp09_204` | no clip | `[measured]` |
| Phial / charge explosion on the axe | G2004 R0, ID 0 | `wp/wp09/wp09_040` | no clip | `[measured]`; axe `[inferred]` |
| Blue-white heat and steam on the weapon | G2005 / G2010 R0, ID 0 | `wp/wp09/wp09_050` | no clip | `[measured]` |
| Big chain lightning on the weapon | G2006 R0-R5, ID 0 | `wp/wp09/wp09_070` | no clip | `[measured]` |
| Green shockwave + electric columns | G2011 R0, ID 4000 | `wp/wp09/wp09_036` + `cm_hm_thump_002` | no clip | `[measured]` |
| Ground debris / ice / rock burst | G1160 / G1161 R0-R7, ID 3150-3167 | `wp09_101`, `_102` + `cm_hm_touch_*` | clips 337 @7 etc. | `[measured]` |
| Sliding guard / slide dust | G1000, G1001 | shared `cm_hm_touch_*` / `cm_hm_thump_*` | clips 101-135, 143-251 | `[measured]` |
| Sharpening sparks | G1500 R0-R2, IDs 5999, 5998, 5996 | shared `cm_hm_sharpen_001`, `cm_hm_touch_000` | clips 70, 71, 427, 429-431, 438 | `[measured]` |
| Shield / charge Aura (ESP-like) | G0 R0-R2, G1 R0-R2, ID 5950 | `wp/wp09/wp09_skill_000` | no clip | `[measured]` |
| Morphing sword glow near the blade | G2500 R0-R1, ID 3900 | `wp/wp09/wp09_099` | no clip | `[measured]` |
| Custom effects for `caxe017`, `caxe030`, `caxe032` | local tables | `wp/caxe/caxe*/` | unknown | `[measured]` |

## Call map

All columns except the move guess are `[measured]`. "No clip" means no clip in this weapon's file calls that ID.

| ID | Record | Bone | Position | File | Clip @ frame | Move guess |
|---|---|---|---|---|---|---|
| 3000 | G1000 R0 | 8 | 0, 0, 60 | `cm/cm_hm/ground/cm_hm_touch_003` | 101 @24 | sword attack ground touch |
| 3001 | G1000 R1 | -1 | 0, 100, 100 | `cm/cm_hm/ground/cm_hm_touch_004` | 102 @10 | sword attack ground touch |
| 3002 | G1000 R2 | -1 | -10, 100, 80 | `cm/cm_hm/ground/cm_hm_touch_003` | 103 @35 | sword attack ground touch |
| 3003 | G1000 R3 | -1 | 70, 100, 100 | `cm/cm_hm/ground/cm_hm_touch_004` | 105 @15, 106 @31 | sword attack ground touch |
| 3004 | G1000 R4 (id 6) | 8 | 0, 0, 50 | `cm/cm_hm/ground/cm_hm_touch_003` | 105 @33/37, 123 @76/78, 124 @51, 126 @76/78, 250 @33 | multi-hit sword move |
| 3005 | G1000 R5 (id 5) | 247 | 0, 0, 0 | `cm/cm_hm/ground/cm_hm_touch_005` | 108 @16 | long sword move |
| 3006 | G1000 R6 (id 3) | 8 | 0, 0, 110 | `cm/cm_hm/ground/cm_hm_thump_002` | no clip | ground thump |
| 3007 | G1000 R7 (id 4) | 8 | 0, 0, 80 | `cm/cm_hm/ground/cm_hm_touch_004` | 166 @10 | low ground touch |
| 3008 | G1000 R8 (id 8) | 8 | 0, 0, 80 | `cm/cm_hm/ground/cm_hm_touch_003` | 133 @22 | low ground touch |
| 3009 | G1000 R9 (id 9) | 8 | 0, 0, 130 | `cm_hm_thump_002` + `wp/wp09/wp09_100` | no clip | thump + 6 smoke puffs |
| 3100 | G1001 R0 | 8 | 0, 0, 160 | `cm/cm_hm/ground/cm_hm_touch_004` | no clip | ground touch |
| 3101 | G1001 R1 | 8 | 0, 0, 150 | `cm/cm_hm/ground/cm_hm_touch_004` | 167 @6, 337 @7 | ground touch |
| 3102 | G1001 R2 | 8 | 0, 0, 100 | `cm/cm_hm/ground/cm_hm_touch_003` | 143 @40/45 | ground touch |
| 3103 | G1001 R3 | 8 | 0, 0, 110 | `cm/cm_hm/ground/cm_hm_touch_003` | 144 @45, 150 @30, 251 @30 | ground touch |
| 3104 | G1001 R4 | 8 | 0, 0, 150 | `cm/cm_hm/ground/cm_hm_touch_004` | no clip | ground touch |
| 3105 | G1001 R5 | 8 | 0, 0, 150 | `cm/cm_hm/ground/cm_hm_thump_001` | 150 @111 | ground thump |
| 3106 | G1001 R6 | 8 | 0, 0, 250 | `cm/cm_hm/ground/cm_hm_thump_001` | 134 @75, 145 @72, 147 @65 | ground thump |
| 3107 | G1001 R7 (id 8) | 8 | 0, 0, 200 | `cm/cm_hm/ground/cm_hm_touch_005` | 135 @44, 144 @20/150/195 | ground touch |
| 3108 | G1001 R8 (id 7) | 30 | 0, 0, 220 | `cm/cm_hm/ground/cm_hm_thump_001` | 135 @51, 340 @70 | ground thump |
| 3109 | G1001 R9 (id 9) | 8 | 0, 0, 160 | `cm/cm_hm/ground/cm_hm_thump_001` | 136 @38 | ground thump |
| 3110 | G1001 R10 (id 10) | 8 | 0, 0, 180 | `cm/cm_hm/ground/cm_hm_touch_005` | 144 @85, 150 @30, 251 @30 | ground touch |
| 3300 | G1002 R0 (id 1) | 47 | 0, 0, 30 | `cm/cm_hm/ground/cm_hm_touch_004` | no clip | small ground touch |
| 3190 | G1003 R0 | 8 | 0, 0, 180 | `cm/cm_hm/ground/cm_hm_touch_000` | 222 @40 | ground touch |
| 3191 | G1003 R1 | 8 | 0, 0, 180 | `cm/cm_hm/ground/cm_hm_touch_000` | 134, 135, 138, 139, 147, 155-158, 160, 223 | many sword/axe clips |
| 3192 | G1003 R2 | 8 | 0, 0, 30 | `cm/cm_hm/ground/cm_hm_touch_000` | 104 @40 | ground touch |
| 3193 | G1003 R3 | 8 | 0, 0, 30 | `cm/cm_hm/ground/cm_hm_touch_000` | 2 @14, 106 @60, 120 @20, 151 @105, 152 @20 | early ground touch |
| 3194 | G1003 R4 | 47 | 0, 0, 120 | `cm/cm_hm/ground/cm_hm_touch_000` | 161 @10 | ground touch |
| 3195 | G1003 R5 | 47 | 0, -25, 0 | `cm/cm_hm/ground/cm_hm_touch_000` | 3 @40, 9 @50, 36 @40, 37 @40, 114/115 @35, 132 @27/87, 367 @35 | moving / slide / slinger clips |
| 3198 | G1003 R6 (id 7) | 8 | 0, 0, 75 | `cm/cm_hm/ground/cm_hm_touch_000` | no clip | ground touch |
| 3199 | G1003 R7 (id 8) | 47 | 0, 0, 30 | `cm/cm_hm/ground/cm_hm_touch_000` | 108 @50/69 | ground touch |
| 3301 | G1010 R0 (id 1) | -1 | 0, 50, 20 | `cm/cm_hm/etc/cm_claw_wp_000` | 335 @162 | clutch claw; slot 1 = 255,76,94 |
| 3302 | G1010 R1 (id 0) | -1 | 0, 0, 0 | `wp/wp09/wp09_001` | 335 @20 | clutch claw; slot 1 = 250,157,216, slot 2 = 255,51,71 |
| 3150 | G1150 R0 | -1 | 85, 19, 196 | `cm/cm_hm/ground/cm_hm_thump_001` | 340 @53 | ground thump |
| 3151 | G1150 R1 | -1 | 0, 0, 0 | `cm/cm_hm/ground/cm_hm_touch_003` | 340 @58 | ground touch |
| 3160 | G1160 R0 | -1 | 109, 0, 177 | `cm_hm_touch_004` + `wp09_101` | no clip | ground debris |
| 3161 | G1160 R1 | -1 | -200, 0, 72 | `cm_hm_touch_004` + `wp09_101` | no clip | ground debris |
| 3162 | G1160 R2 | -1 | 118, 0, 240 | `cm_hm_touch_004` + `wp09_101` | no clip | ground debris |
| 3163 | G1160 R3 | -1 | 0, 0, -234 | `cm_hm_touch_003` + `wp09_102` | no clip | ground debris |
| 3164 | G1160 R4 | -1 | 27, 0, 309 | `cm_hm_touch_004` + `wp09_101` | no clip | ground debris |
| 3165 | G1160 R5 | -1 | -124, 0, 237 | `cm_hm_touch_004` + `wp09_101` | no clip | ground debris |
| 3166 | G1160 R6 | -1 | 224, 0, 177 | `cm_hm_touch_004` + `wp09_101` | no clip | ground debris |
| 3167 | G1160 R7 | -1 | 109, 0, 177 | `wp/wp09/wp09_101` | 337 @7 | ground debris (also G1161 R7, same ID) |
| 3200 | G1200 R0 | 8 | 0, 0, 0 | `wp/wp09/wp09_060` | 104 @5 | discharge glow; slot 1 = 255,204,127 |
| 3201 | G1200 R1 | 8 | 0, 0, 0 | `wp/wp09/wp09_060` | no clip | discharge glow; slot 1 = 255,204,127 |
| 3202 | G1200 R2 | 8 | 0, 0, 0 | `wp/wp09/wp09_060` | 105 @0 | discharge glow; slot 1 = 255,204,127 |
| 3203 | G1200 R3 | -1 | 0, 0, 25 | `wp/wp09/wp09_100` | 105 @14 | smoke puffs |
| 3204 | G1200 R4 | -1 | 0, 0, 0 | `wp/wp09/wp09_100` | 105 @35, 107 @30, 250 @30 | smoke puffs |
| 5999 | G1500 R0 | 8 | 20, 0, 50 | `cm/cm_hm/etc/cm_hm_sharpen_001` | 70 @38, 429 @38, 431 @38, 438 @20 | sharpening |
| 5998 | G1500 R1 | 8 | 70, 0, 130 | `cm/cm_hm/etc/cm_hm_sharpen_001` | 71 @38 | sharpening |
| 5996 | G1500 R2 | 8 | 0, 0, 50 | `cm/cm_hm/ground/cm_hm_touch_000` | 70, 71, 427, 429, 430, 431 | sharpening ground dust |
| 5950 | G0 R0-R2; G1 R0-R2 | -1 | 0, 0, 0 | `wp/wp09/wp09_skill_000` | no clip | skill aura levels 1-3 |
| 5950 | G50 R0 | 200 | 0, 0, 0 | `cm/cm_hm/ground/cm_hm_drop_000` | no clip | drop dust |
| 5951 | G50 R1 | 0 | 0, 0, 0 | `cm/cm_hm/ground/cm_hm_drop_001` | no clip | drop dust |

### Records with an ID but no clip call

- **4000-4004** appear on G2009 R1-R5 (`wp09_061`-`_065`), G2012 R1-R5, R6-R11, R13-R17 (`wp09_060`-`_065`), G2013 R1-R5 (`wp09_060`-`_065`), G2014 R1-R5 (`wp09_080`, slot 1 colours) and G2011 R0 (`wp09_036` + ground thump). One ID can sit on many records. `[measured]`
- **5000** G1200 R5 (bone 200, `wp09_201`); **5001-5003** G1200 R6-R8 (bone 200/200/7, `wp09_200`); **5004** G1200 R9 (`wp09_070`); **5005** G1200 R10 (`cm_hm_touch_000`). `[measured]`
- **5010** G1210 R0 (`wp09_202`); **5011** G1210 R1 (`wp09_203`); **8000** G2012 R0 (`wp09_060`, slot 1 = 255,204,127); **3201** G2015 R0 (`wp09_060`, slot 1 = 255,204,127); **3900** G2500 R0-R1 (bone 200, `wp09_099`). `[measured]`
- Empty/no-file IDs: 3009 (`wp09_100` is filled), 3300 has only shared touch. `[measured]`

### ID 0 records (started by group and record number from code)

| Group | Records | File(s) | Slot / note |
|---|---|---|---|
| G2000 | R0-R5 | `wp09_000` | 44 entries; sword glow, six blocks of element looks |
| G2001 | R0-R5 | `wp09_010` | 6 billboards, six elements |
| G2002 | R0-R5 | `wp09_020`-`_025` | 6 explosion files (19/16/19/17/18/20 entries) |
| G2003 | R0-R5 | `wp09_030`-`_035` | 6 axe burst files (52-61 entries) |
| G2004 | R0 | `wp09_040` | 1 model glow, bone 47 |
| G2005 | R0 | `wp09_050` | 5 entries, heat/steam on mesh `md_wp09_000` |
| G2006 | R0-R5 | `wp09_070` | 26 entries, pos z -60 |
| G2007 | R0-R5 | `wp09_020`-`_025` | same files as G2002, ID 0 |
| G2008 | R0-R5 | `wp09_020`-`_025` | same files as G2002, ID 0; each R1-R5 sets slot 1 |
| G2009 | R0 | `wp09_060` | slot 1 = 255,204,127; R1-R5 have IDs 4000-4004 |
| G2010 | R0 | `wp09_050` | same as G2005 |
| G2011 | R0 | `wp09_036` + `cm_hm_thump_002` | ID 4000; bone 2 |
| G2012 | R0-R17 | `wp09_060`-`_065` | IDs 8000, 4000-4004, 0; bone -1 only |
| G2013 | R0-R5 | `wp09_060`-`_065` | R0 ID 0 slot 1 = 255,204,127 |
| G2014 | R0-R5 | `wp09_080` | bone 8, pos z 130, ID 0 / 4000-4004 |
| G2015 | R0 | `wp09_060` | ID 3201, slot 1 = 255,204,127 |
| G2016 | R0-R5 | `wp09_002` | sword/axe glow, two colour slots per record |
| G2017 | R0-R5 | `wp09_204` | bone 200, slot 1 per element (R1-R5 = 152,254,165) |
| G2500 | R0-R1 | `wp09_099` | bone 200, ID 3900 |

### IDs clips call that this table lacks

`[measured]`: 4, 1000, 1002, 1050, 1100, 1101, 1230, 5500, 5501, 5505-5508, 5997, 7224, 7231, 7233. Examples: 1000 is called by 20 clips, 1100 by 20 clips, 5500 by 12 clips.

## Moves and clips

The move graph has 145 nodes. Weapon names (plain translations) and their main nodes `[measured]`:

| Nodes | Japanese name | Plain meaning |
|---|---|---|
| 1-3 | 剣：斬り下し / 斬り上げ / 斬り払い | sword down slash / rising slash / sweep |
| 4, 5, 6 | 剣：溜め / 失敗 / 成功 | sword charge / failed / success |
| 10, 11, 22 | 盾突き / ガード開始 / 盾強化 | shield thrust / guard start / shield boost |
| 12, 15, 16, 17, 18, 19 | 斧：叩き付け / 斬り上げ / 斬りおろし / ジャブ / ぶん回し / 解放斬り | axe slam / axe up / axe down / axe jab / axe swing / axe discharge |
| 21, 31 | ビンリロード / ミス＿ビンリロード | bottle reload / missed bottle reload |
| 42, 48, 63 | 斧：空中斬り / 剣：空中斬り / 斧:ジャンプ攻撃着地 | axe air slash / sword air slash / axe jump landing |
| 60, 115 | 超解放斬り / 斧：解放斬り後半 | super discharge / discharge second half |
| 72-82 | 納刀スラ / スラ斬り / スラガループ / スラループ / スラストップ / スラから走り / スラから昇龍 | sheathed slide / slide slash / guard-slide loop / slide loop / stop / to run / to rise |
| 85, 87 | 斧兜割り / 剣兜割り | axe helm split / sword helm split |
| 94, 95 | 剣ビン溜め / 剣ビン溜め成功斬り | sword bottle charge / charged sword slash |
| 111 | 味方アッパー | ally upper |
| 117 | 斧：属性充填斬り | axe charged element slash |
| 134, 135 | 斧：空中解放斬り / 斧：超空中解放斬り | axe air discharge / super air discharge |
| 144 | クロー張り付き攻撃着地 | clutch claw stick attack landing |

Connector clips (`[measured]` clip number -> move): 110/111 -> sword charge; 112 -> sword sweep; 116/117 -> sword up / axe jab; 118/119 -> sword morph sweep; 120 -> axe discharge / super discharge; 121/122 -> shield thrust; 128-131 -> sword sweep/axe slam/reload; 138/139 -> axe up / axe jab chain; 149/152/153 -> axe discharge / super discharge; 155-158 -> axe swing / up / slam; 160 -> axe slam; 162 -> axe slam; 164/165/169/170 -> air slashes; 172 -> axe slam; 223 -> axe down; 367/368 -> guard-to-slinger combos; 375-378 -> slinger combos; 379/381/382 -> axe jab / up / dash.

Clips that call an effect (call frames are `[measured]`; move labels `[inferred]`):

| Clip | Length | Calls @ frame | Likely move |
|---|---|---|---|
| 2 | 45 | 3193 @14 | short sword move |
| 3, 9, 36, 37 | 99-152 | 3195 @40 or @50 | running / sliding |
| 70, 71, 427, 429-431, 438 | 67-151 | 5996, 5999, 5998, and 5997 (missing) | sharpening |
| 101 | 83 | 3000 @24 | sword slash |
| 102, 103 | 81, 107 | 3001 @10, 3002 @35 | sword slash |
| 104 | 115 | 3200 @5, 3192 @40 | charged slash |
| 105 | 115 | 3202 @0, 3203 @14, 3004 @33/35, 3204 @35, 3003 @15 | combo attack |
| 106, 107 | 83, 115 | 106: 3003 @31, 3193 @60; 107: 3204 @30, 3004 @33 | combo attack |
| 108 | 105 | 3005 @16, 3199 @50/69 | long attack |
| 114, 115 | 101, 105 | 3195 @35 | slide |
| 120 | 39 | 3193 @20 | shield thrust to axe discharge connector |
| 123, 124, 126 | 183, 136, 186 | 3004 @76/78, 3004 @51, 3004 @76/78 | axe swing combos |
| 132, 133, 136 | 167, 196, 143 | 132: 3195 @27/87; 133: 3008 @22; 136: 3109 @38 | axe moves |
| 134, 135 | 186, 176 | 134: 3106 @75, 3191 @45/75; 135: 3108 @51, 3107 @44, 3191 @10/160 | big axe strikes |
| 138, 139, 143-145, 147, 150, 151 | 41-207 | 3191, 3102, 3107, 3110, 3103, 3106, 3193 | axe slam / discharge chain |
| 152, 155-158, 160 | 41-63 | 3191 @15 or @20, 3193 @20 | connector / axe swing |
| 161, 166, 167 | 45, 59, 55 | 3194 @10, 3007 @10, 3101 @6 | ground touch |
| 222, 223 | 103, 41 | 3190 @40, 3191 @10 | axe slam |
| 250, 251 | 115, 143 | 250: 3204 @30, 3004 @33; 251: 3103 @30, 3110 @30 | axe attack |
| 335 | 201 | 3302 @20, 3301 @162 | clutch claw |
| 337, 340 | 101, 193 | 337: 3101 @7, 3167 @7; 340: 3150 @53, 3151 @58, 3108 @70 | ground / claw move |
| 367 | 85 | 3195 @35 | guard-to-slinger combo |

## Shells

Shells are in `hm/wp/wp09/shell/data/*.shlp`. All rows `[measured]`. Slot syntax is `table[group, record] -> file`. Only Body slots are listed; no GroundHit or WallHit effect slot was found.

| Shell definition | Body slot | Children |
|---|---|---|
| `caxe_00_axe_normal` | `hm_wp09[2001, 0]` -> `wp09_010` | `_explode` |
| `caxe_00_axe_normal_explode` | `hm_wp09[2007, 0]` -> `wp09_020` | - |
| `caxe_01_axe_finish` | `hm_wp09[2001, 0]` -> `wp09_010` | `_explode` |
| `caxe_01_axe_finish_explode` | `hm_wp09[2002, 0]` -> `wp09_020` | - |
| `caxe_02_swd_normal` | no effect slot | `_explode` |
| `caxe_02_swd_normal_explode` | `hm_wp09[2008, 0]` -> `wp09_020` | - |
| `caxe_03_axe_super_finish_explode` | `hm_wp09[2003, 0]` -> `wp09_030` | - |
| `caxe_04_swd_koatu_explode` | `hm_wp09[2007, 0]` -> `wp09_020` | - |
| `caxe_10_axe_normal`, `_explode` | same as `caxe_00` | - |
| `caxe_11_axe_finish`, `_explode` | same as `caxe_01` | - |
| `caxe_12_swd_normal`, `_explode` | same as `caxe_02` | - |
| `caxe_13_axe_super_finish_explode` | `hm_wp09[2003, 0]` -> `wp09_030` | - |
| `caxe_14_swd_koatu_explode` | `hm_wp09[2007, 0]` -> `wp09_020` | - |
| `caxe_20_axe_super_finish` | no effect slot | - |

- All axe/phial explosions route through only three files: `wp09_010` (small burst), `wp09_020` (explosion), `wp09_030` (super explosion). `[measured]`
- "swd" normal shells have no Body effect; the explosion child does the visual. `[measured]`

## Effect files

Entry counts and names are `[measured]`. "Forever" = no end frame. Lifetimes are appear/keep/vanish frames.

### Sword and charge files

- **`wp09_000`** 44 entries: 18 ribbons, 11 billboards, 6 point-light behaviors, 5 model-glow dummies, 4 planes; 21 forever. Six colour/element blocks: orange (254,224,153 / 254,82,25), blue (76,112,255), grey (155,167,201), red (254,25,25), water (`cm_liquid_900#1/#6`), frost planes (`cm_liquid_900#6`, flow 009), green (153,254,153). Textures `cm_elec_900#1/#2`, `cm_fire_901#3`, `cm_light_000#1/#3`; point lights read `decal_epv_color_slot`.
- **`wp09_001`** 14 entries: 9 billboards, 2 model glows, ribbonblade `dist_Blade0` (bone 30, smoke/flow texture), dummy; action `Action` starts six glow polymorphs `WP_glow`, `WP_anml`, `WP_niji`, `WP_twink`, `WP_anml0`, `anaml`; `PLE_WP` forever. Colours 255,76,76 (red) and highlight 255,152,222; one `epvcolor_0` entry.
- **`wp09_002`** 46 entries: 17 billboards, 13 ribbons, 6 model glows, 6 meshes, 2 planes, 1 light, 1 dummy; many forever; joints -1, 0, 2, 200, 3, 4; two EXTERN tables; debris mesh `md_wp09_000`, elements orange/blue/grey/red/frost. Reads `decal_epv_color_slot` and `epvcolor_0` on a few entries.
- **`wp09_010`** 6 billboards on `cm_elec_900#1`, one per element: orange, fire (253,112,52), blue (103,140,253), grey (163,170,193), red (255,51,51), green (153,254,153).
- **`wp09_036`** 4 entries: two lights (`cm_light_000#2`), two billboards (153,254,153 green elec); used with the ground thump at G2011 R0.
- **`wp09_040`** 1 entry: model glow `Ext_PLE` (black RGB, bone 47) with EXTERN table, forever.

### Explosion and discharge files

- **`wp09_020`-`_025`** (19 / 16 / 19 / 17 / 18 / 20 entries): point-light timers `HIGH_PT`, `LOW_PT`, action `ACT_HIGH` and `ACT_LOW`, radial blur filter (`Filter`, reads slot), smoke, ribbon fire, black smoke, spark ribbons, lightning emitter, shockwave distortion, flash. Variants: 020 orange, 021 orange-red (254,70,25), 022 blue (101,140,255), 023 water (`cm_liquid_900`), 024 frost (`PLG_frost3`, `md_cm_ice000_000`, joint 2), 025 red fire (255,51,51). Slots `decal_epv_color_slot` on light/filter, `correctColorNo` on some.
- **`wp09_030`-`_035`** (52 / 59 / 54 / 52 / 60 / 61 entries): big axe discharge debris. Action `ACT_PT` plays everything; 26-29 ribbons, 9-17 billboards, 6-7 point lights, 3-6 meshes, 2 planes, 2 dummies; `md_cm_dirt000`, `md_cm_wave002`, `md_cm_ice000_000`, water/lava/dirt/stone textures, `cm_elec_900`, `cm_fire_901`, smoke. `_032` adds `ACT_LIGHTNING` -> `A_P_spark`. `decal_epv_color_slot` on 6-7 entries per file; `correctColorNo` on 2 in 031/035. 030/034 use frost meshes, 032/035 lightning.
- **`wp09_060`** 43 entries: sword/axe charge chain; 19 billboards, 14 ribbons, 4 model glows, 3 parent-emissive, 3 point lights; joints -1, 101, 2, 200, 201, 30, 70, 8, 81; 9 forever; two EXTERN tables; hands/arms glow `1_L_Shoulder`, `1_L_Arm`; textures fire/elec/light/flow.
- **`wp09_061`-`_065`** (30 / 24 / 28 / 30 / 31 entries): element colour versions of a charged state; action `Action` -> `1_PT_GPUP`; `1_ACT_FIRE` -> `1_P_heat`, `10_blur`, `1_PT_fire`; 4-6 forever each; two EXTERN tables; `_061` orange 254,82,25, `_062` blue (101,140,255), `_063` water (liquid textures), `_064` frost (planes, liquid 900), `_065` red fire (254,24,24). Joints -1, 101, 2, 200, 201, 8; two decal slots each.
- **`wp09_070`** 26 entries: 13 billboards, 8 ribbons, 5 point lights; unchanging effects for 6 colour records (`31_sonic`, `31_tsubu`, `31_core`, `0_Light`-`5_Light`, `GPUP`, `flash`, `elec`); five light slots + `epvcolor_0` on `0_GPUP`; `correctColorNo` on two flashes.
- **`wp09_080`** 49 entries: 18 ribbons, 13 billboards, 10 point lights, 3 lightning emitters, 2 dummies, 2 planes, 1 mesh (`md_cm_ice000_000`, joint 2); actions `1_ACT_FIRE` -> three `1_PT_*` entries and `5_ACT_RYU` -> three `5_PT_*` entries; 10 light/decal slots; red/blue/green/water/frost palettes.
- **`wp09_099`** 1 ribbonblade `dist_Blade` (bone -1, smoke/flow, forever).
- **`wp09_200`** 14 entries: 6 billboards, 5 ribbons, 3 light behaviors; light/light02/light03 slots, `correctColorNo` on `glow`; orange spark burst.
- **`wp09_201`** 2 entries: ribbon `P_trail` + mesh `mod`, model `md_cm_cartridge00`, joint 8; actions `Action` -> `P_trail`, `ground` -> `cm/cm_hm/ground/cm_hm_touch_000`; `mod` forever.
- **`wp09_202`** 4 entries: 2 ribbons, 1 light, 1 light behavior; slot `light`; orange sparks.
- **`wp09_203`** 4 entries: 3 ribbons, 1 light behavior; slot `light`; pinkish `hinoko` spark ribbons.
- **`wp09_204`** 5 entries: action `Action` -> `light03`, `spark03`, `GPUP_01`, `GPUP_02`; joint 200; slot `light03`, `correctColorNo` on `spark03`; blue-white charge (255,203,124 / 255,148,102 / 64,81,253).

### Ground debris and smoke files

- **`wp09_100`** 6 billboards (`g_smk*`) on `cm_smoke_900#3`; greys 255/180/200 alpha.
- **`wp09_101`** 20 entries: 6 point-light behaviors, 4 meshes, 4 billboards, 3 dummies, 3 ribbons; actions `Action`/`Action0`/`Action1` -> `H_decal0`/`H_decal2`/`H_decal3`; ice `md_cm_ice000_002`, rock/wood/dirt meshes, decal slots, `epvcolor_0` on three spark lines. Texture lists include `cm_hahen_900/901`, `cm_spark_900`, `cm_light_000`.
- **`wp09_102`** 18 entries: 7 point lights, 4 meshes, 4 billboards, 3 ribbons; 7 decal slots; same ice/stone/wood/dirt family, `sn_snow_s`/`SN_dirt`; no actions.
- **`wp09_skill_000`** 52 entries: 32 ribbons, 12 billboards, 4 meshes (`md_wp11_000`), 4 parent-emissive; joints -1, 1, 200, 3, 4; four groups by names `lv1_*`, `lv2_*`, `lv3_*`; blue-violet palette (62,96,243 / 106,164,250); slots `epv_color_slot1/2` on mesh entries, `correctColorNo` on 10, `epvcolor_0` on 32 ribbons; all burst, few forever.

### Alternate-table files (`wp_TU/wp09_01/`)

- **`wp09_01_000`** 3 entries (2 mesh `md_wp09_01_000`, 1 light, all forever, red glow 255,22,22); **`_001`** 9 entries (lightning, arm glows, mesh `md_wp09_000`, blue-violet); **`_002`** 8 entries (purple-blue light, actions); **`_003`** 14 entries (smoke/explosion mix, bone 11); **`_004`** 9 entries (like _001, red/blue); **`_005`** 10 entries (arm glow, mesh `md_wp09_01_000` / `md_wp09_000`); **`_006`** 6 entries (actions `trail_magic`/`GPU_magic`, red). `[measured]`
- **`wp09_01_040`** 1 black model glow (forever); **`_050`** 5 entries (like `wp09_050`); **`_060`** 15 entries, **`_061`-`_065`** 19/14/17/18/20 entries (trimmed versions of `wp09_060`-`_065`, red/blue/water/frost/red); **`_099`** 4 entries (two ribbonblades, `AXE_Lightning` emitter, mesh); **`_101`** 23 entries / **`_102`** 21 entries (ground debris, blue element sparks); **`_103`** 6 entries (planes/mesh/ribbon, red glow); **`_202`** 3 entries (blue `CH2_MOD`); **`_204`** 4 entries; **`_skill_000`** 42 entries (like `wp09_skill_000` with joints only 1). `[measured]`

## Special tables and weapons

### Alternate class table `hm_wp09_01.epv3`

Picked by weapon `caxe009` (its `.evwp` 0x6C field). It replaces the main table for all its records and points at `wp_TU/wp09_01/` files. Main differences `[measured]`:

- G2004 R0 -> `_040`; G2005 R0 and G2010 R0 -> `_050`; G2012 R0-R17 -> `_060`-`_065` (bone 30 instead of -1); G2017 R0-R5 -> `_204` (bone -1; R1-R5 slot 1 = 0,217,120); G2500 R0-R1 -> `_099`; G1160/G1161 R0-R7 -> `_101`/`_102`; G1201 R0-R8 added -> `_006`/`_001`/`_002`/`_003`/`_004`/`_005` (bones -1, 30, 30, 30, 30, 11, 30, 30); G0/G1 R0-R2 -> `_skill_000`; G1210 R0 -> `_202`, R1 empty; G2201 R0 added -> `_000` (slot 1 = 255,204,127); G1011 R0 added -> `_103` (slot 1 = 255,76,94, slot 2 = 255,51,71); G50 R1 changes `drop_001` to `drop_000`; G1200 R5-R10 become empty. `[measured]`

### Local tables

| Table | Records | What it points at |
|---|---|---|
| `caxe017` | G201 R0 (bone 200) | `wp/caxe/caxe017/caxe017_000`, slot 1 = 180,0,0 |
| `caxe030` | G1500 R0-R2 -> `caxe030_000`; R3-R4 -> `caxe030_001` (bone 2) | glow on one weapon |
| `caxe032` | G2000 -> `_000`, G2001/G2011 -> `_010`, G2010 -> `_002`, G2020 -> `_001`, G2021 -> `_011`, G2900 -> `_040`, G2901 -> `_050` | nine colours on slot 1, R0-R8 in each group |

- `caxe032` palette for R0-R8 in every group: 254,44,40 · 56,83,255 · 179,248,255 · 8,223,199 · 181,92,242 · 85,66,250 · 254,181,75 · 13,141,194 · 242,97,51. The same nine colours appear in `gun031`, `hbg025` and `lbg026`, so probably one per element/status. `[measured colours; meaning inferred]`
- No clip in `hm_wp09.epv3` calls the local-table groups; when they play is unknown. `[measured]`

## Traps and modding notes

1. **One table drives every Charge Blade** except `caxe009`, which switches to the `_01` alternate table. Editing `hm_wp09.epv3` does nothing for `caxe009` on the replaced records. `[measured]`
2. **Element variants share structure and sometimes files.** `wp09_020`-`_025`, `_030`-`_035`, `_061`-`_065` and the `_01` trims are near-copies; changing one hue or entry needs the same edit in all six if you want it everywhere. `[measured]`
3. **Record IDs repeat.** 4000-4004 sit on records in G2009, G2011-G2014. 3301/3302 share clip 335; 3167 is on both G1160 R7 and G1161 R7. Check every record before changing an ID or adding a clip call. `[measured]`
4. **ID 0 groups are code-started.** G2000-G2009, G2016, G2017 and G2500 records all have ID 0. No clip calls them, yet they contain most sword/axe visuals. Do not expect to find a clip for them. `[measured]`
5. **`wp09_101` / `_102` are terrain effect files.** 20 and 18 entries with many decal slots and mesh `md_cm_ice000_002`, stone, wood and dirt; any edit should cover all terrain lists or some grounds will differ. `[inferred]`
6. **Forever entries.** 21 in `wp09_000`, 9 in `wp09_060`, 4-6 in `wp09_063`-`_065`, 5 in `wp09_001`, 3 in `wp09_050`, 1 in `wp09_040`/`_099`/`_201`, etc. Moving one to a clip call may leave it running. `[measured; result untested]`
7. **Action-gated files.** `wp09_001`, `_020`-`_025`, `_030`-`_035`, `_061`-`_065`, `_080`, `_101`, `_102`, `_201`, `_204` have entries hidden behind an action; leave the timer/action entries in place or the visible part stays off. `[measured]`
8. **Slot use is sparse.** Most entries carry fixed colours; only a handful read `decal_epv_color_slot`, `epvcolor_0`, `correctColorNo`, `epv_color_slot1/2`. Recolouring a table slot alone will not recolour a whole burst. `[measured]`
9. **Shell explosions use only three files.** Any shield/axe phial explosion points at `wp09_010`, `_020` or `_030`. Changing those three changes every phial explosion; changing another burst file does not. `[measured]`
10. **IDs called but absent.** Clip calls for 4, 1000, 1002, 1050, 1100, 1101, 1230, 5500, 5501, 5505-5508, 5997, 7224, 7231, 7233 find no row here. Adding a row with one of those IDs would make those clips start your effect. `[measured; effect untested]`
11. **Skill aura is one shared file for six records** (G0 and G1 R0-R2). Masks/names `lv1`, `lv2`, `lv3` select levels inside `wp09_skill_000`; check the masks in the raw bits before editing.
12. **G2012/G2013/G2014 repeat the same `wp09_060`-`_065`/`_080` files across many records.** Editing one file changes all those records at once. `[measured]`

## Unknown / to test in game

1. Which record plays for each element? Do G2000 R0-R5 map to fire, water, thunder, ice, dragon, blast/status in order?
2. Which moves use G2002 vs G2003 (small bursts vs axe bursts), and when do G2007/G2008 sets appear?
3. What are `wp09_040` (model glow on bone 47), `wp09_050` (mesh heat) and `wp09_099` (morph glow)? Which animations call them?
4. What starts the long sword charge chain `wp09_060`-`_065` and the big wave `wp09_080`? Do they show during the actual SAED or only with a charged shield/sword?
5. Does call ID 4000 start every record that has it (G2009/G2011-G2014), or only one per situation?
6. Which weapon is `caxe009`, and do its `_01` files show different colours?
7. Which weapons use local tables `caxe017`/`caxe030`/`caxe032`, and does the nine-colour palette change with element?
8. When do the shockwave trails `wp09_202`/`_203` (IDs 5010/5011) play?
9. Does `wp09_201` (cartridge mesh) follow a phial-load animation? It has `ground` and `Action` actions.
10. Does the skill file show different levels 1-3, and when does it trigger?
11. Do `wp09_101`/`_102` debris meshes show on all ground types or only some?
12. Why do clips call IDs absent from the table (e.g. 1000, 1100, 5500); does adding a record there work?
