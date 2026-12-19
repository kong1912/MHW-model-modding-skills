# Hunting Horn (wp05, folder wp/hue) vanilla effect map

- Main table: `wp/hue/epv/hm_wp05.epv3`, 12 groups, 49 records. It is the only class table. [measured]
- evwp table number (0x6C): 0 on every horn, so every horn uses this one table. [measured]
- Who starts the 49 records: 25 by clips, 10 by shells, 14 by neither (game code, or nothing). [measured]
- Only 6 of the 25 clip-called records are not shared dust or sharpening: four at clip 306, two at clip 335. [measured]
- Two horns also have a table of their own: hue017 and hue030 (see "Special tables and weapons"). [measured]
- Tags: `[measured]` = read from the files, `[inferred]` = a reading with its reason, `[untested]` = needs an in-game look. See [how to read this](README.md).

## What you most likely want to change

Record, file and trigger are measured. The "effect you see" wording is inferred from entry names, shell names and colours, unless the tag column says otherwise.

| Effect you see | Record(s) | efx | Triggered by | Tag for the first column |
|---|---|---|---|---|
| Coloured note burst on the horn (8 colours) | G2000 R0-R7 | `wp/wp05/wp05_000` | R0: call 3000, clip 306 frame 74. R1-R7: no clip | [inferred] 8 records match the 8 note colours; first entry is named `oto` (sound) |
| Big sound ring and distortion of the echo attack | G2001 R0, G2002 R0 | `wp/wp05/wp05_001`, `wp/wp05/wp05_008` | call 3000, clip 306 frame 74 | [inferred] `hamon` = ripple, `Main_Wave` |
| Glow, light and waves at the horn end, same moment | G1000 R0 | `wp/wp05/wp05_005` | call 3000, clip 306 frame 74 | [inferred] same call |
| Echo bubble, speed (pale blue) | G2011 R4 | `wp/wp05/wp05_007` | shells `wp05_float_speed`, `_M`, `_L` | [inferred] shell name |
| Echo bubble, heal (green) | G2011 R3 | `wp/wp05/wp05_007` | shells `wp05_float_heal`, `_M`, `_L` | [inferred] shell name |
| Echo bubble, stamina (yellow) | G2011 R2 | `wp/wp05/wp05_007` | shells `wp05_float_stamina`, `_M`, `_L` | [inferred] shell name |
| Echo bubble, element (red-orange) | G2011 R5 | `wp/wp05/wp05_007` | shells `wp05_float_element`, `_M`, `_L` | [inferred] shell name |
| Shockwave, blunt and dragon | G2011 R0, R1 | `wp/wp05/wp05_006` | shells `wp05_high_freq_blow*`, `wp05_high_freq_dragon*` | [inferred] shell names |
| Melody shockwave | G2010 R0 | `wp/wp05/wp05_002` | shell `music_impact`, Body | [inferred] shell name |
| Its hit on an object | G2010 R3 (record id 4) | `wp/wp05/wp05_004` | shell `music_impact`, ObjectHit | [measured] slot name |
| High-frequency melody wave | G2010 R1, R2 | `gm/gm000/gm000_113/gm000_113_00` | shells `music_high_freq`, `music_high_freq_master` | [inferred] shell names |
| Clutch claw weapon attack: red glow and trail | G1010 R0 | `wp/wp05/wp05_003` | call 3300, clip 335 frame 20 | [inferred] second call of the clip plays a file named `cm_claw_wp` |
| Claw attack, second part | G1010 R1 | `cm/cm_hm/etc/cm_claw_wp_000` | call 3301, clip 335 frame 168 | [inferred] file name |
| Three-level skill flash (blue-purple flames) | G0 R0-R2 | `wp/wp05/wp05_skill_000` | call 5950, no clip | [inferred] entries named lv1, lv2, lv3 |
| A trail on normal swings | none | none | none | [measured] no swing clip calls anything but ground dust from this table |

## Call map

### Weapon-specific records

ID, record, bone, efx, slots and trigger are [measured]. The last column carries its own tag.

| Call ID | Group/record (id) | Bone, offset | efx | Slots | Clips@frames, or who else | Move |
|---|---|---|---|---|---|---|
| 3000 | G2000 R0 (0) | 200 | `wp/wp05/wp05_000` | s1 = s2 = 150,150,150 | 306@74 | echo attack (Ex音符攻撃, EX_TONE_ATTACK) [inferred], see "Moves and clips" |
| 3001 | G2000 R1, R2, R4, R5, R6 (1, 2, 4, 5, 6) | 200 | `wp/wp05/wp05_000` | see note colours | no clip | code-side note colour [inferred] |
| 3002 | G2000 R3, R7 (3, 7) | 200 | `wp/wp05/wp05_000` | see note colours | no clip | code-side note colour [inferred] |
| 3000 | G2001 R0 (0) | 200 | `wp/wp05/wp05_001` | none | 306@74 | echo attack [inferred] |
| 3000 | G2002 R0 (0) | 200 | `wp/wp05/wp05_008` | none | 306@74 | echo attack [inferred] |
| 3000 | G1000 R0 (0) | 30, z +200 | `wp/wp05/wp05_005` | s1 = s2 = 150,150,150 | 306@74 | echo attack [inferred] |
| 3300 | G1010 R0 (0) | -1 | `wp/wp05/wp05_003` | s1 250,157,216; s2 255,51,71 | 335@20 | claw attack [inferred] |
| 3301 | G1010 R1 (1) | -1, y -60, z +10, turned 180 | `cm/cm_hm/etc/cm_claw_wp_000` | s1 255,76,94 | 335@168 | claw attack [inferred] |
| 0 | G2010 R0 (0) | -1 | `wp/wp05/wp05_002` | none | shell `music_impact` Body | melody shockwave [inferred] |
| 0 | G2010 R1 (1) | -1 | `gm/gm000/gm000_113/gm000_113_00` | none | shell `music_high_freq` Body | melody wave [inferred] |
| 0 | G2010 R2 (2) | -1 | `gm/gm000/gm000_113/gm000_113_00` | none | shell `music_high_freq_master` Body | melody wave [inferred] |
| 2000 | G2010 R3 (4) | -1 | `wp/wp05/wp05_004` | none | shell `music_impact` ObjectHit | shockwave hit [inferred] |
| 0 | G2011 R0 (0) | -1 | `wp/wp05/wp05_006` | none | 3 shells `wp05_high_freq_blow*` | blunt shockwave [inferred] |
| 0 | G2011 R1 (1) | -1 | `wp/wp05/wp05_006` | none | 3 shells `wp05_high_freq_dragon*` | dragon shockwave [inferred] |
| 0 | G2011 R2 (2) | -1 | `wp/wp05/wp05_007` | s1 254,220,125; no s2 | 3 shells `wp05_float_stamina*` | bubble [inferred] |
| 0 | G2011 R3 (3) | -1 | `wp/wp05/wp05_007` | s1 174,239,144; s2 125,208,86 | 3 shells `wp05_float_heal*` | bubble [inferred] |
| 2000 | G2011 R4 (4) | -1 | `wp/wp05/wp05_007` | s1 183,228,255; s2 184,224,255 | 3 shells `wp05_float_speed*` | bubble [inferred] |
| 2000 | G2011 R5 (5) | -1 | `wp/wp05/wp05_007` | s1 254,124,94; s2 255,95,58 | 3 shells `wp05_float_element*` | bubble [inferred] |
| 5950 | G0 R0, R1, R2 (0, 1, 2) | -1 | `wp/wp05/wp05_skill_000` | none | no clip | unknown skill; other melee classes have the same call ID with their own `skill_000` file |

ID 2000 on three shell records is not in any clip of this weapon, so it does not change how they start. [measured]

### Note colours (group 2000, all `wp/wp05/wp05_000`)

Values are [measured]. Note names are [inferred] from the colour alone: eight records, and the weapon has eight note colours.

| Record | Call ID | Slot 1 (particles, trails) | Slot 2 (horn glow) | Note |
|---|---|---|---|---|
| R0 | 3000 | 150,150,150 | 150,150,150 | white |
| R1 | 3001 | 200,125,251 | 200,125,251 | purple |
| R2 | 3001 | 252,129,129 | 252,129,129 | red |
| R3 | 3002 | 90,254,117 | 90,254,102 | green |
| R4 | 3001 | 85,112,252 | 55,62,255 | blue |
| R5 | 3001 | 160,234,252 | 121,216,246 | light blue |
| R6 | 3001 | 255,148,80 | 254,118,68 | orange |
| R7 | 3002 | 216,203,112 | 118,109,48 | yellow |

Five records share ID 3001 and two share 3002. Code therefore probably picks the record by group and record number, not by call ID. [inferred: one ID cannot single out a colour]

### Shared ground dust and sharpening

Group, files and clips are [measured]. All sit on bone 30 except 5996 (bone 8) and G50.

| Call IDs | Records | efx (all in `cm/cm_hm/`) | Clips@frames |
|---|---|---|---|
| 2100 | G1100 R0 | `ground/cm_hm_thump_000` | 105@56 106@56 123@48 170@64 180@60 203@36 |
| 2101 | G1100 R1 | `ground/cm_hm_thump_002` | 103@88 112@60 149@60 |
| 2120 | G1101 R0 | `ground/cm_hm_thump_000` | 306@20 307@46 |
| 2103-2105 | G1100 R3-R5 | `ground/cm_hm_touch_004` | 146@6; 176@72; 180@30 183@44 185@44 |
| 2110, 2111, 2113, 2116, 2118 | G1100 R6, R7, R9, R12, R14 | `ground/cm_hm_touch_003` | 2110: 101 103 106 115 117 120 208 307; 2111: 102 108 124 145 212 251 252; 2113: 170; 2116: 191; 2118: 160 |
| 2114, 2115 | G1100 R10, R11 | `ground/cm_hm_touch_005` | 2114: 123 124 163 165 207; 2115: 132 135 166 173 175 176 186 196 |
| 2117 | G1100 R13 | `ground/cm_hm_touch_001` | 124@62 125@46 |
| 2200 | G1100 R15 | `ground/cm_hm_drop_000` | 113 114 116 125 131 133 134 136 139 173 186 190 191 203 |
| 2201 | G1100 R16 | `ground/cm_hm_touch_000` | 2@21 3@21 460@20 460@28 |
| 5996 | G1100 R17 | `ground/cm_hm_touch_000` | 70 427 429 430 431 |
| 5997 | G1100 R18 | `ground/cm_hm_drop_000` | 70@20 429@20 431@30 |
| 5999 | G1500 R0 | `etc/cm_hm_sharpen_001` | 70@38 429@38 431@38 438@20 |
| 2102, 2112 | G1100 R2, R8 | `ground/cm_hm_thump_000`, `ground/cm_hm_touch_003` | no clip calls them |
| 0 | G50 R0 (bone 200), R1 (bone 0) | `ground/cm_hm_drop_000` | no clip calls them |

## Moves and clips

### Clips that fire weapon-specific effects

| Clip | Length | Calls | Move |
|---|---|---|---|
| 306 | 198 frames | frame 20: 2120 (thump); frame 74: 3000 (four records at once) [measured] | Echo attack, Ex音符攻撃 = EX_TONE_ATTACK [inferred: connector 307 leads into this move, and 306 and 307 are the only clips that call 2120] |
| 335 | 323 frames | frame 20: 3300; frame 168: 3301 [measured] | Clutch claw weapon attack, probably CLAW_EM_STICK_ATTACK [inferred: file name `cm_claw_wp`; several other melee classes also use clip 335 for 3300/3301] |

### Performances have no effect calls of their own

- No clip from a performance start, loop or encore connector calls a weapon-specific effect. At most they raise dust. [measured]
- These performance connectors call nothing at all in the table: 118, 119, 121, 122, 126-129, 142, 143, 204, 205, 209, 210, 211. [measured]
- So the visible part of playing comes from code (note colours, G2000) and from the shells. [inferred: nothing else in the table is left]
- The clip numbers of the performance moves themselves are unknown. The graph gives only their action numbers:

| Performance moves (exe names) | Action numbers | Tag |
|---|---|---|
| PLAY_FRONT_BEGIN, PLAY_SIDE_BEGIN, PLAY_BACK_BEGIN and variants (演奏開始 = start playing) | 75-80 | [measured] |
| PLAY_BEGIN_LEVER_FRONT / BACK / LEFT / RIGHT, PLAY_BEGIN_AIR | 81-85 | [measured] |
| PLAY_FRONT_LOOP, PLAY_SIDE_LOOP, PLAY_BACK_LOOP (演奏中 = playing) | 87, 88, 89 | [measured] |
| PLAY_END, PLAY_AIR_LAND | 90, 91 | [measured] |
| PLAY_W_* (重演奏 = layered performance) | 92-97 | [measured] |
| PLAY3_W_* and PLAY3_LINK_W_* (３音重演奏 = three-note layered performance) | 98-102, 103-106 | [measured] |

### Connector clips

Clip to move links are [measured]. "Draw attack" is 前方攻撃（移動抜刀）, "jump landing" is ジャンプ着地攻撃.

| Clip | From -> to | Table calls |
|---|---|---|
| 113 | draw attack / jump landing -> side performance start (横演奏開始) | 3: 2200 |
| 114 | slam (叩きつけ, STRIKE) -> performance start, front; also into 前方演奏開始 | 3: 2200 |
| 116 | back attack (後方攻撃) -> side performance start | 3: 2200 |
| 118 | front performance family -> performance end (演奏終了) | none |
| 119 | back performance family -> performance end | none |
| 121 | front performance loop or three-note link -> three-note layered performance | none |
| 122 | back performance loop -> three-note layered performance, neutral | none |
| 126, 127 | front performance loop -> layered performance right, left | none |
| 128, 129 | back performance loop -> layered performance right, left | none |
| 130 | recoil (弾かれ) -> right swing (右ぶん) | none |
| 131 | slam -> right swing | 3: 2200 |
| 132 | slam -> left swing (左ぶん) | 13: 2115 |
| 133 | slam / draw attack / jump landing -> hilt stab (柄攻撃) | 8: 2200 |
| 134 | slam -> draw attack | 20: 2200 |
| 135 | slam -> back attack | 3: 2115 |
| 136 | draw attack / jump landing -> slam, right swing, left swing; those or slam -> double-tone attack (連音攻撃) | 3: 2200 |
| 142, 143 | front / back performance loop -> layered performance, back | none |
| 151 | ledge climb (段差登り) -> draw attack | none |
| 163, 165, 166 | slam / draw attack or jump landing / back attack -> performance start, right | 40: 2114 / 46: 2114 / 6: 2115 |
| 173, 175, 176 | same three sources -> performance start, left | 53: 2115 and 54: 2200 / 42: 2115 / 20: 2115 and 72: 2104 |
| 183, 185, 186 | same three sources -> performance start, back | 44: 2105 / 44: 2105 / 16: 2115 and 58: 2200 |
| 191 | idle and most attacks -> performance start, front | 44: 2116, 50: 2200 |
| 204, 205 | front / back performance loop -> layered performance, front | none |
| 207 | slam -> side performance start | 16: 2114 |
| 209, 210, 211 | side / front / back performance loop -> layered performance, neutral | none |
| 307 | draw attack / jump landing -> echo attack (Ex音符攻撃) | 17: 2110, 46: 2120 |

### Other dust clips, best guesses

- 160, 170, 180, 190: performance starts right, left, back, front. [inferred: connectors 163-166, 173-176, 183-186 and 191 lead to those four moves in the same order]
- 196: link from back attack to front performance start. [inferred: the graph has a node named 繋ぎ196 = "link 196"]
- 101 and 102: two mirrored side swings, so probably the left and right swing. [inferred: their dust records 2110 and 2111 are turned -80 and +80 degrees]. Which is which: unknown.
- 70, 429, 431, 438: sharpening. [inferred: they call `cm_hm_sharpen_001`]
- 103, 105, 106, 108, 112, 115, 117, 120, 123, 124, 125, 139, 145, 146, 149, 203, 208, 212, 251, 252, 427, 430, 460: unknown.

## Shells

Files are in `hm/wp/wp05/shell/data/`. All 21 shells are listed; none has child shells or a model of its own. All links are [measured].

| Shell(s) | Slot | Table record | efx |
|---|---|---|---|
| `wp05_float_stamina`, `_M`, `_L` | Body | G2011 id 2 | `wp/wp05/wp05_007` |
| `wp05_float_heal`, `_M`, `_L` | Body | G2011 id 3 | `wp/wp05/wp05_007` |
| `wp05_float_speed`, `_M`, `_L` | Body | G2011 id 4 | `wp/wp05/wp05_007` |
| `wp05_float_element`, `_M`, `_L` | Body | G2011 id 5 | `wp/wp05/wp05_007` |
| `wp05_high_freq_blow`, `_M`, `_L` | Body | G2011 id 0 | `wp/wp05/wp05_006` |
| `wp05_high_freq_dragon`, `_M`, `_L` | Body | G2011 id 1 | `wp/wp05/wp05_006` |
| `music_impact` | Body | G2010 id 0 | `wp/wp05/wp05_002` |
| `music_impact` | ObjectHit | G2010 id 4 (= R3) | `wp/wp05/wp05_004` |
| `music_high_freq` | Body | G2010 id 1 | `gm/gm000/gm000_113/gm000_113_00` |
| `music_high_freq_master` | Body | G2010 id 2 | `gm/gm000/gm000_113/gm000_113_00` |

- `float` shells are the floating echo bubbles. [inferred: name, endless entries in the efx, four buff-like names]
- `_M` and `_L` are probably size versions. They use the same record as the plain file, so a new look applies to all three. [inferred size, measured record]
- Which melody or attack spawns which shell: unknown, it is not in these files.

## Effect files

Contents are [measured]. "Looks like" words are [inferred] from entry names and texture names. Lifetimes are appear/hold/vanish frames.

### wp/wp05/wp05_000: note burst
- 10 entries, all play. Rings and aura sprites (`cm/cm_etc_000`, `cm/cm_fire_901`), a short flash `GL2`, two thin additive ribbons (`add_trail`, `add_trail_s`), and a glow of the horn itself (`PE`, 0/10/30).
- Colour: sprites, flash and thin ribbons take slot 1; the horn glow takes slot 2.
- `dis_trail` (2/80/0) and `ONF_dist` are refraction. `dis_trail0` is a smoke ribbon with no slot link in the listing.
- Nothing runs forever.

### wp/wp05/wp05_001: sound ring
- 6 entries, all play. Two meshes `md_cm_etc000` (black and grey, 0/0/30 and 0/0/27), two refraction rings (`dist_hamon`, `dist_imp0`), a blue glow on joint 30 (90,117,187), and a horn glow (215,222,233).
- The blue glow is linked to slot 1 and the horn glow to slot 2, but the table sets no slots here.
- The two meshes have loop count 0, so they probably repeat until the effect is stopped. [inferred]

### wp/wp05/wp05_002: melody shockwave (`music_impact`)
- 14 entries, all play. Dome or wave meshes, grey smoke (`cm/cm_smoke_900`), sparks, a white point light (0/6/10), a strong flash, and two refraction sprites (`dist_af`, `dist_in`).
- Mostly white, grey and black. `glow1` carries a pink fire colour (254,137,254) and is linked to slot 1; the smoke colour of `in_black` is too. The table sets no slots.

### wp/wp05/wp05_003: claw attack
- 15 entries, 8 play directly. Player glow (`PLE_WP`, `PLE_Arm`, both 255,76,76), a refraction ribbon `dist_Blade0` on joint 30 (0/39/20), heat smoke on the horn and on joints 7 and 11 (named left and right arm), and a red ribbon `trail0200` (255,99,61, slot 1).
- Runs forever: `PLE_WP` (25/1/25).
- Action 0 starts 7 more entries: rainbow and twinkle sprites (`WP_niji`, `WP_ring_niji`, `WP_twink`, `WP_anml`, `MO_twi_center`, `MO_glow`) and `blue_anaml`. `WP_glow010` has a life trigger pointing at action 0, so it probably starts them. [inferred]
- The table sets slot 2, but no entry in the listing uses it.

### wp/wp05/wp05_004: shockwave hit
- 8 entries, all play. Warm point light (254,227,183), scatter debris mesh, ground-chunk mesh `md_cm_swap000` (linked to slot 6, which the table does not set), flash, smoke, a small shock ring, one refraction sprite.
- Colours come from the entries. `glow1` is linked to slot 1, not set.

### wp/wp05/wp05_005: horn-end glow of the echo attack
- 11 entries, all play. The same `oto`, `aura`, `aura0`, `GL2` and `ONF_dist` set as `wp05_000` (slot 1), plus endless sparks `AF_GPU_red` (slot 1), a ground-plane wave `0_PLG_wave`, and two more refraction sprites.
- Fixed colours, not from slots: the wave (124,208,255), the point light (255,191,191), the player glow `PE` (white).
- Runs forever: `1_LIGHT` (75/5/25, joint 3) and `PE` (0/1/30). Endless spawning: sparks, wave and refraction sprites.

### wp/wp05/wp05_006: blunt and dragon shockwave
- 23 entries, 17 play directly. Flashes, dark smoke, dark red planes (`in_aura` 70,0,0; `in_aura0` 242,0,0), red glows, a ground decal from `cm/cm_light_000`, 50 short spark ribbons, two refraction sprites, and a `SHOVEL` block (400 x 300 x 400), which probably pushes grass or ground. [inferred from its name]
- Action 0 is named `dragon_act` and starts black and red sparks, black and red fire and red lightning (`cm/cm_elec_900`).
- The directly played entry `ACT_dummy0` has a life trigger pointing at action 0. So the dragon part may play for the blunt shockwave too. [inferred] [untested]
- Several entries are linked to slot 1. The table sets none for R0 or R1.
- Nothing runs forever.

### wp/wp05/wp05_007: echo bubble
- 16 entries, 12 play directly. Swarms of tiny sparks (`TF_GPU`: 200 per burst, 3 bursts), drifting ribbons, two wave entries from `cm/cm_light_000`, a flash, a large glow, a white point light.
- Colour: nearly all visible entries take slot 1. No entry in the listing takes slot 2 (the decal and the light have number fields that we cannot tie to a slot).
- Fixed colours: start smoke `tuthi_smoke` (224,235,254), point light (white).
- Runs forever: `Emitter0`, light `PL`, `glow0` (10/2/4), refraction `DIS` (0/1/30), and `Decal` once started. Sparks, ribbons and one wave spawn without end.
- Action 0 starts a ground decal (`cm/cm_smoke_000`) and three more spark entries. `Emitter0` has a life trigger pointing at it, so it probably starts them. [inferred]
- `PL` is marked master-only. [measured] Other players may not see that light. [inferred from the name]

### wp/wp05/wp05_008: ripple and droplets
- 3 entries, all play, all spawn without end. Two speck entries (`tubu` = grains, linked to slot 1, not set by the table) and a pink-white wave plane `Main_Wave` (255,201,201, 5/0/40, no slot link).

### wp/wp05/wp05_skill_000: three-level skill flash
- 21 entries, all listed as directly played, named by level (`lv1_`, `lv12_`, `lv23_`, `lv3_`). Two meshes from the bow folder (`vfx/mod/wp/wp11/md_wp11_000`), flame ribbons (`cm/cm_fire_901`), spark ribbons, blue smoke, horn glow, refraction.
- Blue to purple in the entries (for example 109,74,215 and 10,76,237), nearly all linked to slot 1. The table sets no slots.
- R0, R1 and R2 are identical in the table, so the level is chosen elsewhere. [inferred]

### gm/gm000/gm000_113/gm000_113_00: high-frequency wave
- 14 entries, 13 play directly. Two sphere meshes (`md_gm000_113_00`, 5/0/60 and 5/0/110), 30 stone chunks, ripples, sparks, flash. Action 0 starts a ground decal.
- `forDecal` has a collision block, so the decal probably appears where it touches the ground. [inferred]
- White. A few entries are linked to slot 1, not set by this table.
- This is a stage-object file (`gm`), not a horn file.

## Special tables and weapons

| Weapon | Table | Records | What it adds |
|---|---|---|---|
| hue017 | `wp/hue/hue017/epv/hue017.epv3` | G100 R0 -> `wp/hue/hue017/hue017_000` (s1 180,0,0); G900 R0 and G901 R0 -> `wp/hue/hue017/hue017_900` | black smoke, red lightning and red sparks on the horn |
| hue030 | `wp/hue/hue030/epv/hue030.epv3` | G2000 R0-R8 -> `hue030_000`; G2010 R0-R8 -> `hue030_001`; G2900 R0-R8 -> `hue030_040`; G2100 R0 -> `hue030_060` (all in `wp/hue/hue030/`) | flares and auras in nine colours, plus an eye flare |

All rows above are [measured].

- `hue017_000`: 14 entries, reds written in the entries (255,0,0 and 255,51,51), a red blinking light (255,35,35). No entry links to slot 1, so the table's 180,0,0 probably does nothing. [measured entries, inferred result]
- `hue017_900`: 9 entries, a lighter version: darker reds, no point light, no large lightning. [measured]
- `hue030_000`: refraction shimmer and 7 blinking flares on joint 1, slot 1, endless. [measured]
- `hue030_001`: the same flares plus a burst (ribbons, sparks, flash) and 10 endless auras, with a light. [measured]
- `hue030_040`: the same flares and auras without ribbons and light. [measured]
- `hue030_060`: 4 orange-red eye flares on joint 100, fixed colours. [measured]
- The nine hue030 colours are the same in all three groups: 254,44,40; 56,83,255; 179,248,255; 8,223,199; 181,92,242; 85,66,250; 254,181,75; 13,141,194; 242,97,51. [measured] They may stand for five elements and four ailments. [inferred: nine colours, red first] [untested]
- hue030 is the only horn whose evwp value at 0x64 is 1; all others have 0. [measured]
- What starts each group (drawn, sheathed, attack): unknown. No main-table clip data covers these tables.

## Traps and modding notes

1. One efx, four bubbles. Editing colours inside `wp05_007` hits all four. Change slot 1 in G2011 R2-R5 to recolour them one by one. [measured]
2. One efx, eight notes. `wp05_000` is shared the same way; its colours live in G2000 R0-R7, slots 1 and 2. [measured]
3. Echo attack colour is spread out. Call 3000 plays four records. Slots reach `wp05_000` and part of `wp05_005`; the blue glow in `wp05_001`, the pink-white wave in `wp05_008` and the blue wave in `wp05_005` are entry colours. [measured]
4. Blunt and dragon shockwave share `wp05_006` and have no slots. To tell them apart, give R0 or R1 its own file. [measured]
5. Shell slots use the record ID, not the position. In group 2010 the ID 4 record is the fourth one (R3); there is no ID 3. Keep the IDs when you add or remove records. [measured]
6. Records with ID 0 (G2010 R0-R2, G2011 R0-R3, G50) are not reachable by a clip call. The G2010 and G2011 ones are started by shells. [measured]
7. Refraction entries (`dis_trail`, `dist_Blade0`, `DIS`, `dist_in` and so on) only bend the picture. Recolouring them should do nothing. [inferred from the refraction block]
8. `gm000_113_00` belongs to a stage object. Editing it may change that object too; point G2010 R1 and R2 at a copy instead. [inferred from its folder]
9. There is no swing trail to recolour. A new one needs a new call in the swing clips or an always-on effect. [inferred from the empty swing clips]
10. `wp05_007`, `wp05_005` and `wp05_003` have entries that run forever. If you copy them to a one-time call, give those entries an end. [inferred from the endless-life flag]
11. Slot links without a slot in the table (`wp05_001`, `002`, `004`, `006`, `008`, `skill_000`) are an easy way to recolour: add slot 1 to the record. Result [untested].

## Unknown / to test in game

- [ ] Does a note played in a performance show G2000 R1-R7, and at which moment?
- [ ] Is clip 306 the echo attack, and does it always use the white record R0?
- [ ] Which bubble has which colour: stamina yellow, heal green, speed pale blue, element red-orange?
- [ ] Does the blunt shockwave also show the red lightning of `dragon_act`?
- [ ] Which melodies spawn `music_impact`, `music_high_freq` and `music_high_freq_master`?
- [ ] Are `_M` and `_L` shells visibly larger, although they use the same record?
- [ ] Does adding slot 1 to G2011 R0 and R1 recolour the shockwaves?
- [ ] Which skill calls 5950, and how is its level chosen?
- [ ] What starts each hue030 colour and hue017 group (drawn, sheathed, element)?
- [ ] Clip numbers of the performance moves and of the plain attacks.
