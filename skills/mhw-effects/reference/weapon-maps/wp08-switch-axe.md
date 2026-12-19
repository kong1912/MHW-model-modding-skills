# Switch Axe (wp08, folder wp/saxe) vanilla effect map

- Main call table: `wp/saxe/epv/hm_wp08.epv3`, 30 groups, 158 records. `[measured]`
- Every `saxe*` and `bs_saxe*` weapon reads 0 at evwp 0x6C, so all of them use the main table; there is no second class table. `[measured]`
- Clip-called records: 45 (12 play a weapon-specific effect, 33 only shared effects). Records with a real ID that no clip calls: 27. Records with ID 0 (game code, by group + record): 86. `[measured]`
- Shell-called: one of the ID 0 records, `G2008 R0` (the shell `swd_stab_finish`). `[measured]`
- Short version: the sword-form phial glow, the discharge and its explosions are **not** in the clips. They are code-called and exist in six colour versions, one per phial type. The clips hold the reload, wild swing, big axe slam and clutch claw effects.
- See [how to read this](README.md).

Tags: `[measured]` = read from the files. `[inferred]` = our reading, reason given. `[untested]` = needs a look in game.
`[wiki]` = a move name from the community wiki's Switch Axe clip-number table. The clip number and its calls are measured, but the name is the wiki's, not something the game files say. Where the files contradict it, the page says so.

## What you most likely want to change

| Effect you see | Records | efx | Trigger | Tag for the meaning |
|---|---|---|---|---|
| Plain swing trail (a ripple in the air, no colour) | G2500 R0 (ID 3900, bone 200) | wp/wp08/wp08_099 | code | `[inferred]` single blade-ribbon entry that runs forever |
| Phial glow on the blade with a thin coloured trail | G2000 R0-5 and G2003 R0-5 | wp/wp08/wp08_000, 010, 020, 030, 040, 050 | code | `[inferred]` mesh and trail that stay on forever, one file per colour |
| Charged-up blade: heat, steam, flames (element discharge) | G2001 R0-5, G2004 R0-11 | wp/wp08/wp08_001, 011 ... 051 | code (R0 and G2004 R6 carry ID 4000) | `[inferred]` heat/steam entries, plus an extra stage started by an action |
| Big discharge explosion | G2002 R0-11, G2005 R0-17 | wp/wp08/wp08_002, 012 ... 052 | code | `[inferred]` fireballs, lights, radial blur |
| Blade powering up: electricity and steam at the bin | G2006 R0-5 | wp/wp08/wp08_003, 013 ... 053 | code | `[inferred]` 30 short sparks, then a glow that stays; fits entering the amped state |
| Small coloured phial bursts | G2007 R0-5, G2010 R0-5 | wp/wp08/wp08_300, wp08_500 | code | `[inferred]` one-shot bursts, six slot colours |
| Explosion where the discharge finisher hits | G2008 R0-5 | wp/wp08/wp08_400 | shell for R0, code for the rest | shell link `[measured]`; R1-5 `[inferred]` |
| Power-up flash over the hunter (pink-red) | G2009 R0 | wp/wp08/wp08_056 | code | `[inferred]` body, arm, leg and weapon glow plus aura; fits the axe power-up |
| Lasting red glow on the powered axe | G2011 R0-1 | wp/wp08/wp08_054 | code | `[inferred]` same slot colours as the wild swing and big slam, mesh stays forever |
| Wild swing sparks and glow | G2009 R1 (ID 3050) | wp/wp08/wp08_055 | clip 118 | clip `[measured]`, name `[wiki]` |
| Wild swing dust around the feet | G1005... no: G1004 R0 (ID 3140) | wp/wp08/wp08_102 | clip 118 | clip `[measured]`, name `[wiki]` |
| Big axe overhead slam | G1050 R0-1 (3500, 3501), G1007 R3 (3173) | wp/wp08/wp08_058, 059, 057 | clip 315 | clip `[measured]`, name `[wiki]` |
| Zero sum discharge into the claw | G1050 R2-3 (3502, 3503) | wp/wp08/wp08_060, 061 | clip 340 | clip `[measured]`, name `[wiki]` |
| Clutch claw weapon glow | G1010 R0 (3300) | wp/wp08/wp08_024 | clips 335, 336 | clip `[measured]`, names `[wiki]` |
| Reload: cartridge and smoke | G1200 R0-3 (3200-3203) | wp/wp08/wp08_201, 202, 200 | clips 114, 115, 116 and others | clip `[measured]`, names `[wiki]` |

## The six phial colours

The second-to-last digit of the file name is the phial type; the last digit is the stage (0 steady glow, 1 charged, 2 explosion, 3 power-up). Records R0 to R5 follow the same order. File order and colours are `[measured]`; which phial each one is, is `[inferred]` from colour alone.

| Order | Files | Trail colour (stage 0) | Blade light, stage 1 | Blade light, stage 3 | Slot 1 in G2007 and G2010 | Slot 1 in G2008 | Likely phial |
|---|---|---|---|---|---|---|---|
| R0 | 000-003 | 255,99,61 orange | 254,47,25 | 254,48,25 | 255,91,51 | 255,81,51 | Power |
| R1 | 010-013 | 89,165,89 green | 128,254,128 | 102,254,102 | 132,173,132 | 108,146,108 | unknown: Power Element or Exhaust |
| R2 | 020-023 | 255,51,51 red | 254,25,25 | 254,24,24 | 204,50,50 | 255,51,51 | Dragon |
| R3 | 030-033 | 101,178,255 light blue | 76,208,255 | 91,140,214 | 124,178,232 | 95,127,159 | unknown: Power Element or Exhaust |
| R4 | 040-043 | 239,239,143 yellow | 255,193,101 | 255,193,101 | 224,187,132 | 165,135,89 | Paralysis |
| R5 | 050-053 | 116,91,214 violet | 101,101,255 | 91,91,214 | 128,112,193 | 102,102,204 | Poison |

## Call map

### Phial effects (all bone -1, no clip calls them) `[measured]`

Sets of six records, always in phial order.

| Group / records | ID | Position | efx | Slots set by the table |
|---|---|---|---|---|
| G2000 R0-5 | 0 | 0,0,0 | wp08_000, 010 ... 050 | none |
| G2001 R0-5 | R0 = 4000, rest 0 | 0,0,0 | wp08_001, 011 ... 051 | none |
| G2002 R0-5 | 0 | 0,0,0 | wp08_002, 012 ... 052 | none |
| G2002 R6-11 | 0 | 0,0,200 | same six | none |
| G2003 R0-5 | 0 | 0,0,0 | wp08_000, 010 ... 050 | none |
| G2004 R0-5 | R0 = 4000, rest 0 | 0,0,0 | wp08_001, 011 ... 051 | none |
| G2004 R6-11 | R6 = 4000, rest 0 | 0,0,0 | same six again | none |
| G2005 R0-5 | 0 | 0,0,0 | wp08_002, 012 ... 052 | only R0: s1 = 255,80,61 |
| G2005 R6-11 | 0 | 50,0,150 | same six | none |
| G2005 R12-17 | 0 | 0,0,200 | same six | none |
| G2006 R0-5 | 0 | 0,0,0 | wp08_003, 013 ... 053 | none |
| G2007 R0-5 | 0 | 0,0,0 | wp08_300 for all six | s1, see the colour table |
| G2008 R0-5 | 0 | 0,0,0 | wp08_400 for all six | s1, see the colour table |
| G2010 R0-5 | 0 | 0,0,0 | wp08_500 for all six | s1, see the colour table |

G2000-2002 and G2003-2005 are two complete copies of "steady, charged, explosion". They probably separate two states or two kinds of discharge (for example normal against amped, or ground against zero sum) `[inferred]` from the repeat; which is which is unknown.

### Other weapon-specific records

| ID | Group/record | Bone | efx | Slots | Clips@frames or code | Move |
|---|---|---|---|---|---|---|
| 0 | G2009 R0 | 0 | wp/wp08/wp08_056 | s1 255,105,105; s2 213,107,107 | code | axe power-up flash `[inferred]` |
| 3050 | G2009 R1 | 0 | wp/wp08/wp08_055 | s1 253,152,168; s2 254,126,150 | 118@2, 118@40 | Wild Swing Loop `[wiki]` |
| 0 | G2011 R0, R1 | -1 | wp/wp08/wp08_054 | s1 253,152,168; s2 254,126,150 | code | lasting powered-axe glow `[inferred]` |
| 3140 | G1004 R0 | -1 | wp/wp08/wp08_102 | none | 118@0 | Wild Swing Loop `[wiki]` |
| 3173 | G1007 R3 | 47 | wp/wp08/wp08_057 + cm/cm_hm/ground/cm_hm_thump_002 | none | 315@84 | Axe Big Overhead Slash `[wiki]` |
| 3500 | G1050 R0 | 30 | wp/wp08/wp08_058 | s1 253,152,168; s2 254,126,150 | 315@67 | Axe Big Overhead Slash `[wiki]` |
| 3501 | G1050 R1 | 30 | wp/wp08/wp08_059 | same | 315@82 | Axe Big Overhead Slash `[wiki]` |
| 3502 | G1050 R2 | 47 | wp/wp08/wp08_060 | same | 340@20 | ZSD to Clutch `[wiki]` |
| 3503 | G1050 R3 | -1 | wp/wp08/wp08_061 | same | 340@56 | ZSD to Clutch `[wiki]` |
| 3300 | G1010 R0 | -1 | wp/wp08/wp08_024 | s1 255,107,107; s2 255,51,71 | 335@63, 336@14 | ZSD Climb; Clutch Attack Axe `[wiki]` |
| 3301 | G1010 R1 | -1 | cm/cm_hm/etc/cm_claw_wp_000 | s1 255,76,94 | 336@140 | Clutch Attack Axe `[wiki]` |
| 3302 | G1010 R2 | -1 | wp/wp00/wp00_009 | s1 255,76,94; s2 255,51,71 | no clip calls it | unknown (a Great Sword folder file) |
| 3200 | G1200 R0 | 83 | wp/wp08/wp08_201 | none | 114@47 | Reload 1 `[wiki]` |
| 3201 | G1200 R1 | -1 | wp/wp08/wp08_202 | none | 125@5, 202@5, 205@5, 208@5, 242@5 | 125 Discharge Finish, 242 ZSD Strong Knockback `[wiki]`; 202, 205, 208 clutch discharge endings `[inferred]` (they follow wiki clips 200-201 and fire the same puff) |
| 3202 | G1200 R2 | 8 | wp/wp08/wp08_200 | none | 114@109 | Reload 1 `[wiki]` |
| 3203 | G1200 R3 | 47 | wp/wp08/wp08_200 | none | 115@19, 116@21 | Air Reload, Ledge Reload `[wiki]` |
| 5000 | G1100 R0 | 201 | wp/wp08/wp08_200 | none | no clip calls it | unknown; the effect is a metal spark flash |
| 5001 | G1100 R1 | 3 | wp/wp08/wp08_200 | none | no clip calls it | unknown; same file |
| 3900 | G2500 R0 | 200 | wp/wp08/wp08_099 | none | no clip calls it | swing ripple `[inferred]` |
| 5950 | G0 R0-2, G1 R0-2 | -1 | wp/wp08/wp08_skill_000 | none | no clip calls it | skill effect `[inferred]` from the file name; every class table in this set has a skill_000 file |

All columns except "Move" are `[measured]`.

### Shared effects (summary) `[measured]`

| IDs | Records | What | Clips |
|---|---|---|---|
| 3190-3199 | G1009 R0-9 | light ground touch (cm_hm_touch_000, 3191 uses touch_005) | most moves, connectors and walks |
| 3120-3124 | G1002 | touch_003/004, thump_001 | 102, 103, 104, 118, 144, 156, 181, 189 (3123: no clip) |
| 3130-3136 | G1003 | touch_001/003/004, thump_001 | 146, 178, 235, 237, 239 (3130, 3131, 3133, 3135, 3136: no clip) |
| 3150-3154 | G1005 | touch_003/004, thump_000 | 149, 153 (3152-3154: no clip) |
| 3160-3166 | G1006 | touch_003/004 | 120, 232, 233, 234, 236, 260, 270, 272 |
| 3170-3172 | G1007 R0-2 | drop_000, touch_004, thump_001 | 315; 3171 also 181 |
| 3100 | G1000 R1 | cm_hm_thump_001 | 101@66 |
| 3101 | G1000 R2 | empty record, plays nothing | no clip |
| 2000, 3110-3112 | G1000 R0, G1001 | thump_000, touch_003/004 | no clip |
| 5998, 5999 | G1500 R1, R0 | cm/cm_hm/etc/cm_hm_sharpen_001 | 5998: 70@38; 5999: 71, 429, 431 @38 and 438@20 |
| 5996 | G1500 R2 | cm_hm_touch_000 | 427, 429, 430, 431 |
| 0 | G50 R0-1 | cm_hm_drop_000 | code |

Clips also fire 14 IDs this table does not have (4, 1000, 1002, 1010-1012, 1050, 1100, 1230, 5997, 7231, 7232 and others in the same families). They are handled by another table or do nothing here; which one is unknown. `[measured]` that they are absent.

## Moves and clips

### Clips that fire weapon-specific effects

| Clip (frames) | Name | Calls |
|---|---|---|
| 114 (141) | Reload 1 `[wiki]` | 3200@47 cartridge, 3202@109 spark |
| 115 (101) | Air Reload `[wiki]` | 3203@19 |
| 116 (71) | Ledge Reload `[wiki]` | 3203@21 |
| 118 (81) | Wild Swing Loop `[wiki]` | 3140@0 dust, 3050@2 and @40 sparks, ground touch @12 and @53 |
| 125 (187) | Discharge Finish `[wiki]` | 3201@5 smoke |
| 202, 205, 208 (140, 128, 140) | clutch discharge endings `[inferred]` | 3201@5 smoke, ground touch @52 |
| 242 (121) | ZSD Strong Knockback `[wiki]` | 3201@5 smoke |
| 315 (205) | Axe Big Overhead Slash `[wiki]` | 3500@67, 3501@82, 3173@84, plus ground dust from @30 to @162 |
| 335 (121) | ZSD Climb `[wiki]` | 3300@63 |
| 336 (233) | Clutch Attack Axe `[wiki]` | 3300@14, 3301@140 |
| 340 (203) | ZSD to Clutch `[wiki]` | 3502@20, 3503@56 |

Clip numbers, lengths and calls are `[measured]`.
For clip 335, the exe has an action `SWORD_BOTTLE_STAB_CLAW_TO_STICK` (133); a climb that starts from the claw would explain why it fires a claw effect `[inferred]`.

### Attack clips with only ground dust (names all `[wiki]`, dust calls `[measured]`)

- **Axe:** 101 Overhead Slash (thump 3100@66), 102 Side Slash (3122@40, @45), 103 Rising Slash (3120@30), 104 Forward Slash (3120@32), 109 Rising to Overhead connector, 112 Unsheathe to Side Slash, 113 Wild Swing to Overhead, 181 New Axe Fade Slash (3171@30, 3124@50, @54, @58), 189 Roll Morph to Axe (3124@38).
- **Sword:** 120 and 236 Sword Overhead Slash / Downward Swing (3164@42), 146 Double Swing (3134@50, @75, @80), 178 and 235 Heavenward Flurry (3134@69, @110, @114), 232 and 260 Right Rising Slash (3160@37, 3165@43), 233 and 270 Left Rising Slash (3161@22, 3162@26), 234 and 272 Bridging Slash (3163@27, 3166@31).
- **Morphs:** 140 Reload to Sword (axe to sword), 141 Sword to Axe, 144 Wild Swing Morph (3124@12, @20, @30, @55, then thump 3121@92), 156 Sword to Fade Axe (3124@58), 184 Walk Morph Slash.
- **Discharge:** 122 Discharge Thrust (only 3195 ground touch), 243 ZSD Strong Knockback Land, 245 Weak Discharge Land.
- Several pairs have identical length and calls: 120 = 236, 146 = 239, 178 = 235, 232 = 260, 233 = 270, 234 = 272. `[measured]` A change made by clip has to cover both.

### Clips that fire nothing from this table `[measured]` (names `[wiki]`)

123 Discharge Loop, 124 "Discharge to ZSD climb", 126 "Thrust to Right Rising Slash", 150 Jump Axe Attack, 154 Air Sword Attack, 157 ZSD initiate?, 158 Morph to Axe Jump Attack, 162 Aerial Discharge?, 164 Rising Slide Slash, 165 Slide Axe Attack, 179 Quick Thrust, 193 Unsheathe to Reload, 200 Clutch Discharge Thrust, 201 Clutch Discharge Loop, 241 ZSD Climb, 244 Weak Discharge Clutched.
351 Claw Recovery Axe and 355 Claw Recovery Sword only fire 1000 and 1100, which this table does not have.

So the whole discharge loop and zero sum climb have **no** effect call in their clips; whatever you see there comes from code-called records. `[measured]` for the clips.

### Connector clips, measured in the move graph

Names are translations of the developers' names. Japanese is given at first use.

| Clip | From | To |
|---|---|---|
| 105 | axe overhead (斧斬りおろし) or axe slide draw (斧スライディング抜刀) | axe side slash (斧斬り払い) |
| 108 | forward roll (回避(F)) | axe rising slash (斧斬り上げ) |
| 110 | axe jump slash landing (斧ジャンプ斬り着地) | axe side slash |
| 111 | axe rising slash | axe overhead |
| 113 | bounced off (弾かれ) | axe overhead |
| 117 | axe rising slash, or sword back-step axe slash (剣バクステ斧斬り) | wild swing loop (斧ループ斬り) |
| 124 | air discharge stab (剣ジャンプ解放突き), or sword double slash (剣２連斬り) | discharge stab (剣解放突き) |
| 126 | heavenward double slash (剣昇龍２連斬り) | sword rising slash (剣斬り上げ) |
| 134 | sword double slash | discharge stab |
| 135, 136 | wild swing loop | axe overhead |
| 137 | sword overhead (剣斬りおろし) | sword double slash |
| 148 | wild swing loop, or its slinger combo | wild swing finish (斧ループフィニッシュ) |
| 151 / 152 | stepping off a ledge (段差) | axe side slash / sword overhead |
| 155 | sword double slash | sword overhead |
| 159 | sword-form jump (剣ジャンプ) | axe jump slash (斧ジャンプ斬り) |
| 170-174, 176 | axe attacks: 170 overhead, 171 side, 172 rising, 173 stab (斧突き) and fade slash, 174 dash slash (斧ダッシュ斬り), 176 jump landing | sword overhead (morph) |
| 179 | heavenward double slash | discharge stab |
| 182 | axe idle and most axe attacks | wild swing loop |
| 183 | sword idle, ledge, roll, step | sword double slash |
| 184 | axe idle and most axe attacks | sword dash overhead (剣:ダッシュ斬りおろし) |
| 185 / 186 | unknown (no source in the graph) | axe side slash / sword overhead |
| 187 / 188 | sword back-step axe slash | axe side slash / sword overhead |
| 190 | sword overhead, heavenward double slash, weak stick-finish landing (剣：突きコンスト着地（任意）) | axe side slash |
| 261 / 262 | sword rising slash | sword double slash / axe side slash |
| 271 / 273 / 274 | sword right rising slash (剣右斬り上げ) | sword overhead / axe side slash / a node with the same name, exe `SWORD_FORWARD_DOWN_SLASH` |
| 314 | wild swing loop | wild swing finish, right (斧ループフィニッシュ右) |
| 370-375 | powered-axe slinger combo (斧強化スリンガーコンボ), front after a slash or left after a morph slash | overhead, stab, wild swing, fade slash, sword overhead, sword dash overhead |
| 376-381 | the same combo, the other directions | the same six, same order |

Clips 134 and 174 are named in the graph but are not in this class's clip file (`w08_00.lmt`). `[measured]`

### Where the wiki and the measured connectors disagree

| Clip | Wiki says | The move graph says |
|---|---|---|
| 109 | Rising to Overhead connector | that link uses clip **111**. 109 is in no connector node, so its use is unknown |
| 113 | Wild Swing to Overhead | used after **bouncing off**; wild swing to overhead is 135 and 136 |
| 117 | Reload 2 | rising slash or back-step axe slash to **wild swing loop** (25 frames) |
| 124 | Discharge to ZSD climb | air discharge stab, or double slash, **into the discharge stab** (19 frames) |
| 126 | Thrust to Right Rising Slash | from the **heavenward double slash**, not the thrust; the end move (sword rising slash) roughly agrees |

Partly different: 179 "Quick Thrust" is the connector from the heavenward double slash into the discharge stab. 184 "Walk Morph Slash" is a 47-frame connector from nearly any axe state into the sword dash overhead, not the slash itself; 144 may be that slash `[inferred]` (wiki name plus its late heavy thump).
The two agree on 105 (Overhead to Side).
Treat the question-marked wiki names (157, 162) as unknown.

## Shells

| Shell | Slot | Plays |
|---|---|---|
| swd_stab_finish | Body: record 999,999 | nothing |
| swd_stab_finish | ObjectHit: hm_wp08 G2008 R0 | wp/wp08/wp08_400 (orange) |
| swd_bottle_awake_1 | none | nothing |

`[measured]` The file only names R0, the first phial colour. The other five colours exist in the table, so code must shift the record by phial type `[inferred]`.

## Effect files

Everything in this section is `[measured]` unless tagged. Paths are `wp/wp08/...`. Times are frames as appear/hold/fade.

### Phial family (last digit = stage)

- **wp08_000 / 010 / 020 / 030 / 040 / 050, steady glow.** 7 entries. Glow mesh `vfx/mod/wp/wp08/md_wp08_000` on joint 4 (forever), two heat-haze sprites on joint 200 (forever) and a haze puff, two flame-texture trail ribbons (cm_fire_901) and small spark ribbons (cm_light_000) on joint 200 that keep respawning. The mesh, trails and sparks take slot 1. Trail brightness 20 and 10.
- **wp08_001 / 011 / 021 / 031 / 041 / 051, charged blade.** 21 entries (051 has 20), 15 start directly (051: 14).
  - Start burst: flash, two flame ribbons (cm_fire_901), 50x3 sparks.
  - Forever: glow mesh, light on the parent model (PARENTEMISSIVE, joint 2), `SuperHeat` glow ribbon 375 long, `bin_heat` at brightness 255 on joint 202, heat haze. Steam (cm_smoke_900) and embers keep respawning.
  - Only by the action `Action`: shock ring, extra haze, thicker steam, embers and `fire` (cm_fire_901). This looks like the "longer you hold it" stage `[inferred]`.
  - Only `SuperHeat` and `fire` take slot 1; the rest is fixed in the file.
  - Differences: 051 has no flash; in 041 the flash and embers sit on joint 200 instead of 4.
- **wp08_002 / 012 / 022 / 032 / 042 / 052, explosion.** 17 entries (022 has 18: an extra teal glow 112,193,193). All start directly, nothing runs forever. Radial blur screen filter, three point lights, flame and bomb flipbooks (cm_fire_900, cm_fire_901), 600 + 300 spark ribbons, smoke up to 170 frames (cm_smoke_900), refraction blast. Slot 1 only reaches the smoke half of `flame02`, `flame` and `black`, plus the smoke's fire colour in 002. Everything else is fixed.
- **wp08_003 / 013 / 023 / 033 / 043 / 053, power-up.** 6 entries. 30 electric sparks (cm_elec_900) and 30 steam puffs on joint 202, one every 2 frames; heat planes on joint 4; a blinking glow at the bin. The glow mesh and the parent light then stay forever. The mesh and heat planes take slot 1.

### Phial bursts (one file, coloured by slot 1)

- **wp08_300.** 8 entries, but only the trigger `HIGH_PT` starts directly; flash, side and core flames, sparks and bomb sprite come from its action. Nearly all take slot 1. Over in about 30 frames.
- **wp08_400.** 10 entries, again only `HIGH_PT` starts directly. Light, black smoke, 300 sparks, fire, bomb flipbook, smoke plume (up to 100 frames). Flames and sparks take slot 1; the two smoke entries and the light do not.
- **wp08_500.** 11 entries, all direct. Flash at brightness 255, side/core flames, bomb sprites front and back, 100 sparks, smoke, refraction blast. Nearly all take slot 1.

### Powered axe and big moves (pink-red)

- **wp08_054.** Arm and body glow, weapon light 254,41,18 (forever), glow mesh scaled 1.7 (forever), and a 53-frame mesh flash. Only `PLE_Body` takes slot 1; both meshes and the weapon light are fixed red.
- **wp08_055.** Weapon, arm and body glow (30-60 frames), haze on joint 30 (forever), an electric trail ribbon (cm_elec_900), two sets of sparks (orange, fixed). Glows and trail take slot 1. Slot 2 is set by the table but nothing uses it.
- **wp08_056.** Glow on body, legs, arms and weapon from slot 1. Aura, flash, rising lines and small sparks from slot 2 (cm_etc_000, cm_light_000, cm_fire_901). Most entries are white inside the file, so the table slots are the real colour.
- **wp08_057.** 4 entries: glow (asks for slot 1, but record 3173 sets none), two orange spark sets, one spark sprite (cm_spark_900).
- **wp08_058.** Two glow meshes (fixed red 230,40,11), haze on joint 30 (forever), electric trail (slot 1), sparks.
- **wp08_059.** The slam blast: weapon glow, point light, ground smoke (up to 110 frames), embers, fire and speed lines. The lines use a texture from a Great Sword folder (`wp_TU/two/two010/two010`). **No entry uses a slot**, so the pink slots on record 3501 do nothing.
- **wp08_060.** A weapon burst: light, two heat ribbons (slot 1; one at brightness 255), haze, 150 sparks, flash. Four entries, steam and bin heat, wait for an action.
- **wp08_061.** Same family on joint 47: heat ribbon and flame ribbon (slot 1), steam (cm_smoke_900), three large spark sets (150, 180, 160), flash, long flame ribbon.

### Small parts

- **wp08_024.** Clutch claw glow. Weapon glow 255,76,76 (forever, fixed), arm glow, refraction blade ribbon on joint 30, heat sprites on the weapon and both arms (joints 7 and 11), trail ribbon. Seven flash entries wait for an action. Slot 1 colours heat and trail; slot 2 is unused. **wp/wp00/wp00_009** is the same build, with one hold time (`WP_glow010`) of 20 frames instead of 50.
- **wp08_099.** One refraction blade ribbon (cm_smoke_900, width 125), forever. No colour at all.
- **wp08_102.** Three dust sprites (cm_smoke_900) and two debris sprites (cm_hahen_901) that keep respawning. Grey, fixed.
- **wp08_200.** Short metal spark flash: light, glow (asks for slot 1, but none of its 4 records set it), smoke, orange sparks (cm_spark_900). Three entries keep respawning.
- **wp08_201.** The thrown cartridge: mesh `vfx/mod/cm/md_etc/md_cm_cartridge00/md_cm_cartridge00` with collision. Two actions: a smoke trail, and the shared landing dust `cm/cm_hm/ground/cm_hm_land_001`.
- **wp08_202.** One smoke sprite on joint 47 that keeps respawning.
- **wp08_skill_000.** 21 entries on joint 1 named for levels 1-3 (`lv1_`, `lv23_` ...). Blue-violet flame ribbons (cm_fire_901), glow mesh `vfx/mod/wp/wp11/md_wp11_000`, refraction impacts. Flames and meshes take slot 1, but the table sets none. All 21 entries start directly, so something outside the file must pick the level `[inferred]`.

## Special tables and weapons

- **saxe016** has its own table `wp/saxe/saxe016/epv/saxe016.epv3`: one record, G200 R0, ID 0, s1 = 180,0,0 -> `wp/saxe/saxe016/saxe016_000`. 20 entries: red lightning (cm_elec_900), black aura and ash, black smoke, red specks, haze, mostly on joints 3 and 5. Many keep respawning, so it reads as an always-on aura `[inferred]`. Colours are fixed red/black; no entry takes a slot. `[measured]`
- **saxe026** has its own table `wp/saxe/saxe026/epv/saxe026.epv3`: 5 groups x 9 records, all with ID 1. The nine records are the same efx in nine slot 1 colours. `[measured]`

| Group | efx | What it is `[measured]` |
|---|---|---|
| G2000 | saxe026_000 | soft flares (cm_light_000) and haze on joint 200, respawning |
| G2010 | saxe026_002 | burst after a 35-frame delay, then flares and aura from frame 60 |
| G2020 | saxe026_001 | the same idea, starting at frame 12 |
| G2200 | saxe026_060 | about 30 frames of cloth-like scraps (`nuno` = cloth) and coloured specks on joint 3 |
| G2900 | saxe026_040 | flares and aura at once, with a stronger start |

The nine colours, R0 to R8 `[measured]`: 254,44,40; 56,83,255; 179,248,255; 8,223,199; 181,92,242; 85,66,250; 254,181,75; 13,141,194; 242,97,51. What picks the record is unknown; weapon element is a fair guess only because there are red, blue, ice-white, violet and yellow ones `[inferred]`.

## Traps and modding notes

1. **The plain swing trail has no colour.** wp08_099 is refraction only, so recolouring it does nothing. Add a coloured ribbon instead. `[measured]`
2. **A full phial recolour is four files per phial type**, and three shared files (300, 400, 500) that get their colour from the table slots in G2007, G2008 and G2010. Doing one part leaves mixed colours. `[measured]`
3. **The explosions stay partly orange in every phial colour.** `impbom01` and `impbom02` in 012, 022, 032, 042 and 052 all keep an orange-red fire colour (255,79,61 and 253,81,62). Change them too if you want a clean recolour. `[measured]`
4. **Slots alone will not recolour the phial family.** Only a few entries in stages 1 and 2 read slot 1. Edit the entries. `[measured]`
5. **The glow mesh is red inside all twelve stage 0 and stage 3 files** (255,61,61) and asks for slot 1, but those records set no slot. What colour the game shows then is `[untested]`.
6. **Stage 3 and stage 1 have entries that never end by themselves** (mesh, light, heat). Game code must stop them. If you call these files from a clip they may stay on. Lifetimes `[measured]`, result `[untested]`.
7. **ID 4000 sits on three records** (G2001 R0, G2004 R0, G2004 R6), all playing wp08_001. Reusing that ID for something else would start all three `[inferred]`. All six skill records share ID 5950 in the same way.
8. **86 records have ID 0** and are found by group and position. Do not reorder, insert or delete records in G2000-G2011, G50. `[measured]` IDs, `[inferred]` risk.
9. **Do not delete `HIGH_PT` in wp08_300 and wp08_400.** It is the only entry that starts; everything visible hangs on its action. `[measured]`
10. **Pink slots that do nothing:** record 3501 (wp08_059 reads no slot), and slot 2 everywhere except wp08_056. `[measured]`
11. **wp08_200 is shared** by two reload calls (3202, 3203) and two code-called records (5000, 5001). Changing the file changes all four. `[measured]`
12. **Entry names in wp08_058 and wp08_061 are shifted by one.** Both files have an outside-reference block that takes the first label, "Extern", so the real name of an entry is the label shown on the next one (in 058 the mesh shown as "Extern" is `Mesh0`, the haze shown as "Mesh00" is `dist_heat`). Go by entry content, not by label. `[inferred]` from the contents and matching name hashes in both files.
13. **saxe026 group numbers do not follow file numbers:** G2010 plays `_002` and G2020 plays `_001`. `[measured]`
14. **saxe026 groups reuse the main table's group numbers** (2000, 2010) with other meanings. Keep the two tables apart. `[measured]`

## Unknown / to test in game

1. Which phial is green (R1) and which is light blue (R3): Power Element or Exhaust. Equip one of each and discharge.
2. What separates G2000-2002 from G2003-2005 (normal or amped sword, ground or zero sum discharge). Give one set a loud colour.
3. Which of the three explosion positions in G2005 (0,0,0 / 50,0,150 / 0,0,200) belongs to the normal finisher, the early weak finish and the zero sum finish.
4. When G2006 (power-up) plays: on every morph, or only when the sword becomes amped.
5. Whether G2007 and G2010 are phial bursts on ordinary sword hits, amped hits, or the weak finish.
6. Whether wp08_055 shows in a wild swing without the axe power-up. The clip always calls it.
7. Whether G2009 R0 is the axe power-up flash and G2011 the glow that follows; and why G2011 has two identical records.
8. What calls 5000 and 5001 (metal sparks at joints 201 and 3); morphing is one possibility.
9. The shown colour of the glow mesh when no slot is set.
10. What picks one of the nine saxe026 colours, and when each of its five groups plays.
11. What clip 109 is for, and the real moves of wiki clips 157 and 162.
