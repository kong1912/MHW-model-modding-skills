# Hammer (wp04, folder wp/ham) vanilla effect map

- Main call table: `wp/ham/epv/hm_wp04.epv3`, 17 groups, 58 records. [measured]
- Table numbers in use (weapon `.evwp`, byte 0x6C): 0 = main table (31 of the 34 weapon ids ham001-ham034), 1 = ham018, 2 = ham029, 3 = ham030. Six more weapons have a local table on top: ham017, 020, 021, 024, 025, 034. [measured]
- Who starts the 58 records: 30 by clips, 28 by no clip (12 of those have ID 0, 16 have an ID that no hammer clip fires). No shell plays an effect. [measured]
- Of the 23 records that play hammer-specific files, only 2 are fired by clips (IDs 4000 and 3300). Charge glow, charged-hit effects and the buff aura are all outside the clips. [measured]
- The other clip-called records are ground dust, sharpening sparks and the clutch claw effect, all shared files. [measured]

[how to read this](README.md). Tags: `[measured]` read from files, `[inferred]` my reading, `[untested]` needs a look in game. "Loops until stopped" means the entry has loop count 0 or an indefinite lifespan.

## What you most likely want to change

| effect you see | record(s) | efx file | trigger | tag |
|---|---|---|---|---|
| Charge: streaks while charging | G2000 R0 | wp/wp04/wp04_000 | code, ID 0 | link measured, meaning inferred (all four entries loop; three spawn presets inside) |
| Charge level glow 1 / 2 / 3 | G2000 R1 / R2 / R3 | wp/wp04/wp04_001 / 002 / 003 | code, ID 0 | link measured, levels inferred (each file is bigger than the last) |
| Swing trail and burst of a charged attack, level 1 / 2 / 3 | G2001 R0-R9 | wp/wp04/wp04_005 / 006 / 007 | code, ID 0 and 5000-5005 | link measured, levels inferred (same 3-step growth) |
| Power Charge buff: red weapon, red arms, aura, trail | G2002 R0, R1 | wp/wp04/wp04_008 | code, ID 0 | link measured, "buff" inferred (weapon glow never ends by itself, body and arms flash once) |
| Wind-up flash on arms and hammer before some big hits | G1010 R0 | wp/wp04/wp04_004 | ID 4000 in 6 clips | link measured, meaning inferred |
| Clutch claw weapon attack | G1020 R0, R1 | wp/wp04/wp04_009 + cm/cm_hm/etc/cm_claw_wp_000 | IDs 3300, 3301 in clip 340 | link measured, move inferred (file name "claw") |
| Ground scrape with debris and two haze trails | G2003 R0 | wp/wp04/wp04_160 | ID 3161, no clip | link measured, move unknown |
| Blue 3-level burst (skill) | G0 R0-R2 | wp/wp04/wp04_skill_000 | ID 5950, no clip | link measured, Frostcraft inferred (blue, three levels, every weapon class has this ID) |
| Bits flying off at every swing (two weapons only) | G1200 R0 | wp_TU/wp04_01/wp04_01_200, wp/wp04_02/wp04_02_200 | ID 5500 in most attack clips | measured |
| Dust and thump on the ground | G1000-G1009 | cm/cm_hm/ground/* (shared) | clips | measured |

## Call map

All `[measured]` except the last column, which carries its own tag.

### Hammer-specific effects

| call ID | group / record | bone | efx | colour slots | clips@frames or trigger | move |
|---|---|---|---|---|---|---|
| 0 | G2000 R0 | -1 | wp/wp04/wp04_000 | s1=255,101,101 | code | charging streaks [inferred] |
| 0 | G2000 R1 | -1 | wp/wp04/wp04_001 | s1=255,101,101 | code | charge level 1 [inferred] |
| 0 | G2000 R2 | -1 | wp/wp04/wp04_002 | s1=255,101,101 | code | charge level 2 [inferred] |
| 0 | G2000 R3 | -1 | wp/wp04/wp04_003 | s1=255,101,101 | code | charge level 3 [inferred] |
| 0 | G2001 R0 / R1 / R2 | -1 | wp/wp04/wp04_005 / 006 / 007 | s1=255,101,101 | code | charged attack level 1 / 2 / 3 [inferred] |
| 0 | G2001 R3 | -1 | wp/wp04/wp04_007 | s1=255,101,101 | code | unknown, same file as R2 |
| 5000 / 5001 / 5002 | G2001 R4 / R5 / R6 | -1 | wp/wp04/wp04_005 / 006 / 007 | s1=255,101,101 | no clip | unknown second set of the same three |
| 5003 / 5004 / 5005 | G2001 R7 / R8 / R9 | -1 | wp/wp04/wp04_005 / 006 / 007 | s1=255,101,101 | no clip | unknown third set of the same three |
| 0 | G2002 R0 and R1 | -1 | wp/wp04/wp04_008 | s1=255,178,178 s3=255,101,101 | code | Power Charge buff [inferred]; why two records: unknown |
| 3161 | G2003 R0 | -1 | wp/wp04/wp04_160 | none | no clip | unknown |
| 4000 | G1010 R0 | -1 | wp/wp04/wp04_004 | s1=255,76,94 s2=255,51,71 | 106@35 116@20 186@62 240@40 242@20 244@35 | big-hit wind-up [inferred] |
| 3300 | G1020 R0 | 30 | wp/wp04/wp04_009 | s1=250,157,216 s2=255,51,71 | 340@18 | claw weapon attack [inferred] |
| 3301 | G1020 R1 | -1 | cm/cm_hm/etc/cm_claw_wp_000 (shared) | s1=255,154,154 | 340@121 340@126 | claw weapon attack [inferred] |
| 3302 | G1020 R2 | 30 | wp/wp04/wp04_009 | none | no clip | unknown |
| 5950 | G0 R0, R1, R2 | -1 | wp/wp04/wp04_skill_000 (three times) | none | no clip | skill burst [inferred] |

### Shared dust and sharpening

| call IDs | group | bones | efx (under cm/cm_hm) | clips |
|---|---|---|---|---|
| 2000, 2001 | G1000 R0, R1 | 30, 8 | ground/cm_hm_thump_000 | 2000: 104@48 341@2; 2001: 102@57 103@57 108@57 112@52 |
| 3101 (3100 = no clip) | G1000 R3 (R2) | 8 (30) | ground/cm_hm_thump_002 | 106@73 |
| 2002, 2003, 2004 | G1000 R4-R6 | -1 | ground/cm_hm_touch_003 | 2002: 116@10 116@60 117@2; 2003: 111@37 113@28; 2004: 122@28 136@28 |
| 3111, 3120, 3130, 3131 | G1001-G1003 | -1 | ground/cm_hm_thump_001 | 134@13; 135@19 182@20 182@50; 111@40 113@31; 122@33 136@33 |
| 3110, 3140, 3151 | G1001 R0, G1004 R0, G1005 R1 | -1 | ground/cm_hm_thump_000, 001, 000 | no clip |
| 3142 | G1004 R1 | 8 | ground/cm_hm_touch_003 | 101, 104, 105, 114, 115, 186, 202 |
| 3150 | G1005 R0 | -1 | ground/cm_hm_thump_002 | 168@6 179@2 |
| 3152 | G1005 R2 | -1 | ground/cm_hm_thump_000 | 153@5 167@6 |
| 3160 | G1006 R0 | 8 | ground/cm_hm_thump_002 | 186@97 198@34 200@33 202@104 |
| 3161 | G1006 R1 | -1 | ground/cm_hm_thump_001 | no clip (same ID as G2003 R0) |
| 3162 | G1006 R2 | 8 | ground/cm_hm_thump_000 | 191@71 193@28 |
| 3190-3197, 3199 | G1009 | 8, 30, 47 | ground/cm_hm_touch_000 | small contact dust, about 60 clips |
| 5996, 5997, 5999 | G1500 | 8, 30, 30 | ground/cm_hm_touch_000, ground/cm_hm_drop_000, etc/cm_hm_sharpen_001 | 70, 427, 429, 430, 431, 438 |
| 0 | G50 R0, R1 | 200, 0 | ground/cm_hm_drop_000 | code |

Clips also fire IDs 4, 1000, 1010, 1012, 1050, 1100, 1101, 1230, 7220, 7226 and 7227. No record in the hammer tables has them. [measured]
ID 5500 is in many clips too; the main table has no record for it, but tables 01 and 02 do (see Special tables).

## Moves and clips

The files do not link attack clips to attack names. Only connector clips have a measured move. "Swing frames" below are the frames of ID 5500. Reading them as the swings is [inferred]: they sit a few frames before the ground thump in the heavy clips.

### Clips with hammer-specific or heavy ground effects

Calls are `[measured]`; the last column is tagged.

| clip | length | heavy calls | swing frames (5500) | move |
|---|---|---|---|---|
| 102, 103 | 175 | thump 000 @57 | 46 | unknown; both clips have the same calls |
| 104 | 202 | thump 000 @48 | 19 | unknown |
| 106 | 277 | 4000 @35, thump 002 @73 | 15, 68 | unknown two-swing finisher |
| 108 | 175 | thump 000 @57 | 47 | unknown |
| 111 / 113 | 166 / 157 | thump 001 @40 / @31 | 44 / 33 | unknown, look like a pair |
| 116 | 129 | 4000 @20, touch 003 @10 @60 | 16, 58, 110 | unknown |
| 120 | 97 | light dust only | 22, 43, 62, 79 | unknown; four evenly spaced swings, so the charged spin is a candidate [inferred] |
| 122, 136 | 108 | thump 001 @33 | 35 | unknown; both clips have the same calls |
| 152, 153 | 115, 95 | 152: touch 000 @5; 153: thump 000 @5 | none | landing after a jump attack [inferred: impact at frame 5, and connectors 154-156 all start at such landings] |
| 167, 168, 179 | 95, 95, 268 | thump 000 @6; thump 002 @6; thump 002 @2 | none | landings [inferred: impact in the first frames] |
| 182 | 183 | thump 001 @20 @50 | 20 | unknown |
| 186 | 333 | 4000 @62, thump 002 @97 | 27, 60, 98 | unknown three-swing finisher |
| 202 | 340 | thump 002 @104 | 40, 64, 100 | unknown; same shape as 186 but without 4000 |
| 191, 193 | 227, 166 | thump 000 @71 / @28 | 16, 65 / 20 | unknown |
| 198, 200 | 204 | thump 002 @34 / @33 | 22 / 23 | unknown |
| 240, 242, 244 | 342, 215, 218 | 4000 @40 / @20 / @35 | 66 / 45 / 64, 130 | unknown; no ground dust from this table |
| 340 | 186 | 3300 @18, 3301 @121 @126 | none | CLAW_EM_STICK_ATTACK, weapon attack while clinging [inferred: claw effect file] |
| 341 | 268 | thump 000 @2 | none | CLAW_EM_STICK_ATTACK_LAND [inferred: follows 340, impact at frame 2] |
| 70, 427-431, 438 | various | sharpening sparks 5999, touch, drop | none | sharpening [inferred: file name "sharpen"] |

### Connector clips (move link measured)

| clip | from -> to | hammer-table calls |
|---|---|---|
| 109 | side swing, bounce start, bounce attacks 1-3 (BOUNCE_ATK1-3), SPIN_ATTACK1 -> VSWING2 | 3196@5 |
| 110 | side swing, SPIN_ATTACK1 -> charge (standing) | 3195@10 |
| 112 | VSWING1, jump attack landing, sliding jump spin landings -> VSWING2 | 3195@20, 2001@52 |
| 118 | SPIN_ATTACK1 -> VSWING2 | 3196@10 |
| 121 | WALK_ON (moving draw upswing) -> BOUNCE_START | 3196@30 |
| 132 | upswing, SPIN_ATTACK3, WALK_ON, WALK_WP_ON2, CATTACK1 (and its buff / add versions), CATTACK2_BUFF, SPIN, SPIN_ATTACK2, BOUNCE1-4, claw attack landing -> charge | 3196@12 |
| 140 | VSWING1, VSWING2, CATTACK2, CATTACK3, FESTA7, BOUNCE_START, BOUNCE_ATK1-3, BOUNCE_FINISH, sliding jump landings, claw attack landing -> charge | 3196@30 |
| 141 | CATTACK1 -> side swing | 3196@15 |
| 142 | ? -> side swing (source not in the graph) | none |
| 143 | CATTACK2, CATTACK2_BUFF -> side swing | 3196@20 |
| 144 | upswing, SPIN_ATTACK3 -> charge | 3196@35 |
| 154 | landing of charged jump attack 1 -> CATTACK1_ADD | 3195@25 |
| 155 | landing of charged jump attack 2 -> CATTACK2 or CATTACK2_BUFF | 3195@10 |
| 156 | landing of charged jump attack 3 -> SPIN_ATTACK3 | 3190@15, 3195@25 |
| 203 | SPIN_ATTACK1 -> BOUNCE_START | 3196@40 |

None of these connectors fires a hammer-specific effect. [measured]

### Charge, buff and Big Bang in the move graph

Names: 溜め = charge, バフ = buff, 跳ね = bounce. Actions and links are `[measured]`; matches to the in-game move names are `[inferred]`.

- **Charge levels.** Standing: CATTACK1 (92, 溜め攻撃I), CATTACK2 (93), CATTACK3 (94). Moving: SPIN (95), then SPIN_ATTACK1-3 (97-99). In the air: JCATTACK1-3 (100-102). So the game has three levels, which fits three glow files and three attack files.
- **Buff.** BUFF (126, バフ) can be entered from standing charge, moving charge, charge slide and the charged-jump landing, among others. Its only exit in the graph is CSLINGER_SHOOT (134, the slinger shot while charging); BUFF_TO_CRUN (127) is only in the exe list. With the buff, three attacks have their own action: CATTACK1_BUFF_ADD (129), CATTACK2_BUFF (130) and FESTA7 (131, 溜め攻撃IIISP, "charge attack III special"). That these need the buff is inferred from the names for 129 and 130; for 131 it is only a guess from its place in the list.
- **Big Bang.** This is the BOUNCE family: BOUNCE_START (77, 跳ね縦振り) -> BOUNCE1 (82) -> BOUNCE_ATK1 (78) -> BOUNCE2 (83) -> BOUNCE_ATK2 (79) -> BOUNCE3 (84) -> BOUNCE_ATK3 (80) -> BOUNCE4 (85) -> BOUNCE_FINISH (81, 跳ねフィニッシュ). BOUNCE5 (86) exists in the exe list only. The BOUNCE1-4 steps are named 跳ね返り, "rebound".
- No record is labelled for Big Bang, and the files do not say which clips are its hits. Do not assume that one efx is "the Big Bang effect". [measured absence; clips unknown]

## Shells

The class has one shell, `clawConstShotWp04`, with no effect slots. Nothing to edit here. [measured]

## Effect files

Everything in this section is `[measured]` unless tagged. "Player glow" = PLEMISSIVE entry, "weapon glow" = PARENTEMISSIVE entry. "Haze" = REFRACTION, which bends the picture behind it. Life is appear/keep/vanish in frames.

### Charge and charged attacks

- **wp/wp04/wp04_000** (charging, 4 entries, all loop until stopped): one haze ribbon `EXT_trial`; one smoke ribbon `EXT_SLIDE_trail` (cm_smoke_900, own colour 255,127,127, brightness 9); flame sprites `EXT_AIR_fire` and flame ribbons `distline` (cm_fire_901#6, colour from slot 1; `distline` starts at frame 45). It holds three spawn tables with three presets each, so the amount of particles can be switched from outside. That these are the charge levels is [inferred].
- **wp/wp04/wp04_001** (3 entries): two player glows that never end, own colour 255,76,76; one haze flash (life 0/10/40). Slot 1 is set by the record but nothing in the file uses it.
- **wp/wp04/wp04_002** (6 entries): two endless player glows (slot 1), a glow sprite (cm_light_000#2, slot 1, scale 0.4), small flame ribbons (cm_fire_901#6, slot 1), a haze flash, and a short flash with its own pink 254,153,153.
- **wp/wp04/wp04_003** (8 entries): two endless player glows with their own colour 255,76,76; glow sprite scale 0.8 and one big flame ribbon `P_fire` (cm_fire_901#3), both slot 1; own-colour parts: flash, a flame burst `fire` (cm_fire_901#4, 255,101,101), sparks `P_tsubu` (254,153,153); a large haze flash (scale 3.9).
- **wp/wp04/wp04_005** (4 entries): two short player glows (0/0/30, own colour 255,51,71), haze flash, three smoke trail ribbons `P_trail` on joint 8 from frame 8 (cm_smoke_900, life 0/5/15, slot fields 1 and 2).
- **wp/wp04/wp04_006** (7 entries): as 005 with glow 255,76,76, a larger haze flash, and three groups of lingering flame puffs `GRD_yoin`, `AIR_yoin`, `VSPIN_yoin` (yoin = afterglow; cm_fire_901#7, slot 1, life 0/15/50).
- **wp/wp04/wp04_007** (10 entries): strongest. Player glow now takes slot 1 and starts at frame 5. `P_trail` is lightning (cm_elec_900#1, smoke colour from slot 1) instead of smoke. Adds a glow flash and a flame ribbon `P_chain` (both slot 1) and four puff groups; `SPIN_yoin` on joint 8 repeats 12 times. All four puff groups start on every call.

### Buff, wind-up, claw

- **wp/wp04/wp04_008** (buff, 9 entries): endless weapon glow `PLE_WP`, own colour 254,163,153. Arm and body glow once (30/10/50, slot 1). Eight rising flame ribbons `P_line` (cm_fire_901#6, 255,101,101). From frame 35-45 the weapon part starts: haze pops, heat sprites `WP_heat` (slot 1), and two things that loop until stopped: thin smoke `etc_smk` (own colour 255,204,204) and two trail ribbons `trail` (cm_fire_901#6, own colour 255,204,204). So the lasting look is `PLE_WP` + `etc_smk` + `trail`, and all three use entry colours, not slots.
- **wp/wp04/wp04_004** (8 entries): three player glows on arms and weapon (own colour 255,76,76, about 35-50 frames); glow sprites at both shoulders (joints 73, 71) and both arms (83, 81), and heat puffs on joint 30, all slot 1. Slot 2 is set but not used by any listed entry. Nothing endless.
- **wp/wp04/wp04_009** (16 entries, 9 play directly): endless weapon-side player glow `PLE_WP` (255,76,76) plus two short ones; a haze blade trail `dist_Blade0` (RIBBONBLADE, joint 30, width 125); two flame trail ribbons `trail0200` (slot 1, 20 repeats); heat and arm sprites (slot 1). `WP_glow010` is an invisible helper on joint 30 with a particle-life trigger; the 7 action-only entries (rainbow glints "niji", twinkle, ring, a burst that uses the texture set otomo_TU/ot036/ot036_900) belong to action 0. That the helper starts them is [inferred].

### Ground scrape and skill

- **wp/wp04/wp04_160** (23 entries, 3 play directly): an invisible `S_RAYCAST` that looks for the ground every 12 frames and can start action `ACT_RAYCAST`: 20 entries of debris meshes (dirt, wood, leaf, stone), dust, water, mud, lava and snow. Which ones play by surface is [inferred]. Two endless ribbons on joint 8: `P_trail01` is haze, `P_trail02` is grey flame-texture smoke (204,204,204). No slots.
- **wp/wp04/wp04_skill_000** (21 entries, all play directly): blue and violet burst with names lv1, lv2, lv3 (mesh vfx/mod/wp/wp11/md_wp11_000, flame ribbons cm_fire_901#5, sparks cm_spark_900#0, haze, impact flash). Entries would take slot 1, but the record sets no slot, so the entry colours are what the file offers. Nothing endless. How the game picks a level is unknown.

### Table variants

- **wp_TU/wp04_01/wp04_01_003**: same 8 entries as wp04_003, plus an endless helper `eye_effect` on joint 30 and four action-only entries: black smoke and red light (228,0,0; noroi = curse).
- **wp_TU/wp04_01/wp04_01_008**: wp04_008 without `etc_smk`; weapon parts sit on joint 30; adds green curse smoke (80,115,59 and 91,171,103, blend mode 8) and the same eye helper, with a short blade trail in its action.
- **wp_TU/wp04_01/wp04_01_200**: small drifting spores "cotton" (dark green 79,91,46 and grey 169,169,169; cm_etc_000#4), life 10/20/20.
- **wp/wp04_02/wp04_02_008**: wp04_008 without arm glow, body glow and `P_line`; adds white smoke (cm_smoke_900#3). A looping smoke, another smoke puff and one haze pop are action-only.
- **wp/wp04_02/wp04_02_200**: liquid drops (nikujiru = meat juice): a blade-shaped splash, splash sprites (cm_liquid_900#2) and droplets (255,229,218).
- **wp/wp04_03/wp04_03_000**: wp04_008 without arm glow, body glow and `P_line`; adds seven endless invisible `m_muzzle` points from frames 45-47 and two actions, `s_beam` and `l_beam` (small / large): pink-red beam flashes.
- **wp/wp04_03/wp04_03_001** (35 entries, 20 direct): the beam itself: two point lights (252,89,125 short and 229,39,70 endless), lens flares, impact streaks, and endless beam ribbons in the `s_beam` / `l_beam` actions (179,16,33 and similar). No slots on the record.

## Special tables and weapons

### Class tables (picked by the weapon's .evwp) [measured]

Each is a copy of the main table with one record added (59 records). All other records still point at the files above.

| table | weapon | charge level 3, G2000 R3 | buff, G2002 R0 | buff, G2002 R1 | added record |
|---|---|---|---|---|---|
| hm_wp04_01 | ham018 | wp_TU/wp04_01/wp04_01_003 | wp_TU/wp04_01/wp04_01_008 | wp_TU/wp04_01/wp04_01_008 | G1200 R0, ID 5500, bone 30: wp_TU/wp04_01/wp04_01_200 |
| hm_wp04_02 | ham029 | main file | wp/wp04_02/wp04_02_008 | main file wp04_008 | G1200 R0, ID 5500, bone 30: wp/wp04_02/wp04_02_200 |
| hm_wp04_03 | ham030 | main file | wp/wp04_03/wp04_03_000 | main file wp04_008 | G1600 R0, ID 5510, bone -1: wp/wp04_03/wp04_03_001 |

- ID 5500 is clip-called: for example 101@16, 104@19, 106@15 and @68, 116@16 @58 @110, 120@22 @43 @62 @79, 186@27 @60 @98. So ham018 and ham029 throw their bits at those frames of nearly every attack.
- ID 5510 is in no hammer clip, so ham030's beam is started by code. On which hit is unknown.

### Local weapon tables (wp/ham/<id>/epv/<id>.epv3)

These come on top of the class table. Records, files and colours are `[measured]` (effect files dumped directly, the raw sheet only lists them). Table IDs are 0 or 1, which no hammer clip fires, so code starts them. What each group stands for (always on, drawn, hit) is unknown unless tagged.

| weapon | group / record | efx | what it is |
|---|---|---|---|
| ham017 | G100 R0 (s1=180,0,0) | wp/ham/ham017/ham017_000 | black smoke, black aura, red lightning, red dots and ash around the head, looping; opens with a red point light and spark flash. Nothing uses the slot |
| ham017 | G900 R0, G901 R0 | wp/ham/ham017/ham017_900 | same loop without the opening light and flash; both groups play one file |
| ham017 | G2000 R0 | wp/ham/ham017/ham017_001 | red lightning burst with black smoke; a few sparks keep looping |
| ham020 | G2900 R0 | wp/ham/ham020/ham020_000 | blue lightning on joints 100, 51, 53: opening flash, then looping sparks, glow and an endless point light (49,192,192) |
| ham021 | G2900 R0 | wp/ham/ham021/ham021_000 | same idea in red (point light 192,49,49) with black and red smoke |
| ham024 | G2900 R0 | wp/ham/ham024/ham024_000 | golden lightning burst, point light, and an endless mesh vfx/mod/wp/ham/ham024/md_ham024_000; action `END_ACT` (sparks) |
| ham024 | G2901 R0 (s1=255,178,178 s3=255,101,101) | wp/ham/ham024/ham024_001 | short golden burst from frame 38-45 |
| ham025 | G2900 R0 | wp/ham/ham025/ham025_000 | as ham024, larger, endless mesh md_ham025_000, two looping lightning entries and looping haze |
| ham025 | G2901 R0 | wp/ham/ham025/ham025_001 | short golden burst from frame 30-50 |
| ham034 | G2000 R0-R8 | wp/ham/ham034/ham034_000 | looping light flares and haze on joint 1; nine records, one file, nine slot 1 colours |
| ham034 | G2010 R0-R8 | wp/ham/ham034/ham034_001 | same plus an opening burst: point light, flame trail, aura, red-orange "eye" flares with their own colour |
| ham034 | G2300 R0 | wp/ham/ham034/ham034_070 | orange aura and haze, own colours, aura and haze loop |
| ham034 | G2900 R0-R8 | wp/ham/ham034/ham034_040 | flares, aura and haze on joint 100, coloured by slot 1 |

- ham024_001 and ham025_001 start at about the same frame as the weapon part of the buff file (35-45), and G2901 of ham024 carries the same two slots as G2002. So G2901 is probably an addition to the Power Charge buff. [inferred]
- ham034 slot 1 colours, R0 to R8: 254,44,40 / 56,83,255 / 179,248,255 / 8,223,199 / 181,92,242 / 85,66,250 / 254,181,75 / 13,141,194 / 242,97,51. In G2900, R3 is 12,192,172 instead. [measured] Nine colours suggest one per element or ailment. [inferred]
- If you build on one of these six weapons, its local effects stay even when you give it a private class table. Keep, empty or replace the local table as well. [inferred from the two being separate files]

## Traps and modding notes

1. **Slot recolours are only half the job.** In wp04_001, 003, 004, 005 and 006 the player glow has its own red (255,76,76 or 255,51,71). Changing slot 1 leaves arms and weapon red. In wp04_002 and 007 the glow does follow slot 1. [measured]
2. **The lasting buff look ignores the slots.** `PLE_WP`, `etc_smk` and `trail` in wp04_008 use entry colours; the slots reach only the arm and body flash and the heat puffs. [measured]
3. **Slots that point at nothing.** G2002 sets slots 1 and 3, but the file asks for 1 and 2. G2000 and G2001 set only slot 1, while ribbons in wp04_000, 005 and 006 also ask for slot 2. What the game uses for an unset slot is [untested].
4. **Two buff records.** G2002 R0 and R1 play the same file. Tables 02 and 03 change only R0, so ham029 and ham030 can still play the vanilla file through R1. Change both. [measured; when R1 plays is unknown]
5. **One file, many records.** wp04_005, 006 and 007 are used three times each or more in the main table (007 four times), and by all three special tables. Editing the file changes every hammer; use a private table for one weapon. [measured]
6. **ID 3161 hits two records** (G2003 R0 scrape and G1006 R1 thump). One call should play both. ID 5950 hits three records with the same file. [measured; double play untested]
7. **No clip plays a plain swing trail in the main table.** Normal attacks fire dust, and in six clips the wind-up flash 4000. A trail on every swing needs a new record: ID 5500 is already in the swing clips, so a private table with a 5500 record works the way ham018 and ham029 do. [measured for the data; own build untested]
8. **Haze cannot be recoloured.** The `dist` entries, `EXT_trial`, `P_trail01` and `dist_Blade0` only bend the background. For a visible colour change the flame, smoke and glow entries next to them. [measured entry type; result untested]
9. **Endless entries.** The player glows in wp04_001-003 and 009, the weapon glow in 008, the two trails in 160 and all of wp04_000 rely on code to stop them. Do not copy them into a clip-called file without giving them a finite life. [measured lifetimes; risk inferred]
10. **Wind-up flash 4000 is shared by six clips**, so it cannot be changed for one of them with the efx alone. [measured]

## Unknown / to test in game

- [ ] Hold the charge through levels 1, 2, 3: which of wp04_000-003 appears at each, and does 000 stay on throughout?
- [ ] Use Power Charge, then sheathe, draw and get hit: is the aura wp04_008, and when does it use R1 instead of R0?
- [ ] Which charged attacks play 005 / 006 / 007 from R0-R3, and what starts IDs 5000-5005?
- [ ] Play Big Bang to the finish: note the clip numbers and whether 4000 flashes (clips 106 and 186 are the first to check).
- [ ] Which moves are clips 116, 240, 242 and 244?
- [ ] What starts ID 3161 (ground scrape wp04_160)? A slide or a low spin is worth trying first.
- [ ] Does ID 5950 belong to Frostcraft?
- [ ] ham030: on which hits do the small and the large beam fire?
- [ ] Local tables: when do G100, G900, G901, G2000, G2300 and G2900 play (drawn, sheathed, hit)?
- [ ] What does an unset slot do to the colour of the ribbons that ask for slot 2?
