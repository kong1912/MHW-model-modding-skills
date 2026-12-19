# Great Sword (wp00, folder wp/two) vanilla effect map

- Main table: `wp/two/epv/hm_wp00.epv3`, 74 records; 40 play weapon-specific files, the rest is ground dust, sharpening and the claw burst. `[measured]`
- `.evwp` table number (0x6C): 0 in all 44 great sword files, so every great sword uses the main table. There is no numbered class table. `[measured]`
- Who starts the records: 39 clip-called, 35 not called by any clip (28 with ID 0, 7 with an ID), 0 shell-called (this class has no shells). `[measured]`
- Clips: 230 used in `w00_00.lmt`, 105 have calls. Only 8 of the 40 weapon-specific records are reached from a clip. `[measured]`
- The blade trail, the charge flashes and the level glow on release are started by game code, not by clips.
- [how to read this](README.md)

## What you most likely want to change

Record, file, bit and trigger are `[measured]`. The tag column is for the meaning in the first column.

| What you see | Record(s) | efx file | Trigger | Tag |
|---|---|---|---|---|
| Blade trail (soft flame ribbon + refraction) | G2003 R1, bone 200, bit 2 | `wp/wp00/wp00_008` | ID 2500, no clip | `[inferred]`: entries `trail` + `dist_Blade`, endless, blade bone |
| Charge level 1 / 2 / 3 flash | G2000 R1 / R2 / R3 (bit 1), R4 / R5 / R6 (bit 2) | `wp/wp00/wp00_001` / `_002` / `_003` | IDs 4000-4002 / ID 0, code (R1 also by clips) | `[inferred]`: three files of growing size |
| Glow and trail when a charged slash is released, level 1 / 2 / 3 | G2001 R0-R15 | `wp/wp00/wp00_005` / `_006` / `_007` | ID 0, code | `[inferred]`: three files x attack bits |
| Red flare on weapon, arms and shoulders | G1007 R0 | `wp/wp00/wp00_004` | ID 4000: clips 154, 157, 160, 174, 190, 194, 196, 198, 200, 277 | `[inferred]`: top level variant of each attack |
| Glow on weapon, arms and shoulders that stays | G2003 R0, bit 1 | `wp/wp00/wp00_008` | ID 4999, no clip | event unknown |
| True Charged Slash, big final hit | G1011 R0 / R1 / R2 (bits 2 / 4 / 8) | `wp/wp00/wp00_010` | 272, 275 / 276 / 277 @26 | `[inferred]`: entries `SprVS_*`, three levels |
| Red burst with rings, lines and screen blur | G2005 R0 / R1 / R2 (bits 2 / 4 / 8) | `wp/wp00/wp00_011` | ID 0, code | three levels `[inferred]`, event unknown |
| Red body glow, blur, smoke puff, streaks | G2004 R0-R2 | `wp/wp00/wp00_012` | ID 0, code | event unknown |
| Clutch Claw weapon attack | G1010 R0-R2 | `wp/wp00/wp00_009`, `cm/cm_hm/etc/cm_claw_wp_000` | clips 342, 343 | `[inferred]`: claw file in the same group |
| Blue-violet skill aura, 3 levels | G0 R0-R2 (bits 1 / 2 / 4) | `wp/wp00/wp00_skill_000` | ID 5950, no clip | levels `[inferred]` from entry names, skill unknown |
| Wyvern Ignition burner | local table `two010` | `wp_TU/two/two010/two010_000` to `_006` | see Special tables | `[inferred]` |

### One file, several looks: the bit number

Many records pass a bit number (`EFXSubIndex` in the table), and the efx holds lists of entries per bit. The bits and lists are `[measured]`.
That the bit chooses the list is `[inferred]`, but the entry names fit exactly: bits 1 / 2 / 4 in `wp00_skill_000` hold the entries named lv1 / lv2 / lv3.
G2001 uses combined values (3 = 1+2, 5 = 1+4, 9 = 1+8, 17 = 1+16, 33 = 1+32), so it is a mask: "base list + one attack list".

Each list also has a second condition: always (-1), only state 1, or everything except state 1 (-2). `[measured]`
In `wp00_003` the "state 1" list holds the `AIR_*` entries and the "not state 1" list the `ONF_*` entries, so state 1 probably means "in the air". `[inferred]`

## Call map

ID, record, bone, bit, efx, clips and frames are `[measured]`. The last column is tagged per row.

### Weapon-specific records

| Call ID | Group/record | Bone | Bit | efx | Clips@frame or code | Move |
|---|---|---|---|---|---|---|
| 0 | G2000 R0 | -1 | -1 | (empty) | code | does nothing: charge level 0 `[inferred]` |
| 4000 | G2000 R1 | -1 | 1 | `wp/wp00/wp00_001` | 154@7 157@20 160@30 174@20 190@75 194@20 196@15 198@12 200@15 277@20 | charge level 1 flash, also the top level release `[inferred]` |
| 4001 | G2000 R2 | -1 | 1 | `wp/wp00/wp00_002` | no clip | charge level 2 `[inferred]` |
| 4002 | G2000 R3 | -1 | 1 | `wp/wp00/wp00_003` | no clip | charge level 3 `[inferred]` |
| 0 | G2000 R4 / R5 / R6 | -1 | 2 | `wp/wp00/wp00_001` / `_002` / `_003` | code | same levels, `SLD_*` entries; meaning of SLD unknown |
| 4000 | G1007 R0 | -1 | -1 | `wp/wp00/wp00_004` | same clips and frames as G2000 R1 | top level release `[inferred]` |
| 0 | G2001 R0 / R1 / R2 | -1 | 1 | `wp/wp00/wp00_005` / `_006` / `_007` | code | base list only, levels 1 / 2 / 3 `[inferred]` |
| 0 | G2001 R3 / R4 / R5 | -1 | 3 | same three files | code | `VS` = vertical slash `[inferred]` |
| 0 | G2001 R6 / R7 / R8 | -1 | 5 | same three files | code | `StrVS` = strong vertical slash `[inferred]` |
| 0 | G2001 R9 / R10 / R11 | -1 | 9 | same three files | code | `SprVS` = True Charged Slash `[inferred]` |
| 0 | G2001 R12 / R13 / R14 | -1 | 17 | same three files | code | `SprSS` = "spirit" side slash `[inferred]` |
| 0 | G2001 R15 | -1 | 33 | `wp/wp00/wp00_007` | code | `StrSS` = strong side slash, one level only `[inferred]` |
| 4999 | G2003 R0 | -1 | 1 | `wp/wp00/wp00_008` | no clip | unknown; held weapon + arm glow |
| 2500 | G2003 R1 | 200 | 2 | `wp/wp00/wp00_008` | no clip | blade trail `[inferred]` |
| 3170 | G1011 R0 | -1 | 2 | `wp/wp00/wp00_010` | 272@26 275@26 | True Charged Slash finish, lowest level `[inferred]` |
| 3171 | G1011 R1 | -1 | 4 | `wp/wp00/wp00_010` | 276@26 | same, level 2 `[inferred]` |
| 3172 | G1011 R2 | -1 | 8 | `wp/wp00/wp00_010` | 277@26 | same, level 3 `[inferred]` |
| 3300 | G1010 R0 | -1 | 1 | `wp/wp00/wp00_009` | 342@30 343@0 | Clutch Claw weapon attack `[inferred]` |
| 3301 | G1010 R1 | 30 | 2 | `cm/cm_hm/etc/cm_claw_wp_000` | 343@2 | same (shared file) `[inferred]` |
| 3302 | G1010 R2 | -1 | 2 | `wp/wp00/wp00_009` | 342@184 | same, trail part `[inferred]` |
| 0 | G2004 R0 / R1 / R2 | -1 | -1 | `wp/wp00/wp00_012` | code | unknown |
| 0 | G2005 R0 / R1 / R2 | -1 | 2 / 4 / 8 | `wp/wp00/wp00_011` | code | unknown, three levels `[inferred]` |
| 5950 | G0 R0 / R1 / R2 | -1 | 1 / 2 / 4 | `wp/wp00/wp00_skill_000` | no clip | skill aura, unknown skill |
| 3199 | G1006 R4 | -1 | -1 | `wp/wp00/wp00_190` | late in 25 attack clips, for example 152@135, 272@235 | dirt, snow or water dripping off the blade `[inferred]` from `g_dirt`, `mod_snow`, `w_wat` |

### Shared ground dust and others (all `cm/cm_hm/ground/` unless noted) `[measured]`

| Call IDs | Records | Bone | efx | Used by |
|---|---|---|---|---|
| 2000, 2001 | G1000 R0, R1 | 8 | `cm_hm_thump_000` | blade hits ground, lower levels: 128@40, 146@43 and @104, 152@40, 155@51, 272@50 ... |
| 3100, 3101 | G1000 R2, R3 | 8 | `cm_hm_thump_002` | same hit, third variant: 154@40, 157@51, 165@40, 174@52, 190@106, 277@50; 3101: 190@43 |
| 3110-3112 | G1001 R0-R2 | 8 | `cm_hm_touch_003` | blade dragging, 3-4 calls in a row: 106, 141, 158-160, 167, 270 |
| 3120-3122 | G1002 R0-R2 | 30 | `cm_hm_thump_001` | 148@60, 193@60, 194@60 |
| 3123, 3124 | G1002 R3, R4 | 30, 8 | `cm_hm_touch_000`, `_003` | 148, 193, 194 (3124 also 124@10) |
| 3130-3132 | G1003 R0-R2 | -1 | `cm_hm_thump_000` (3132: `_002`) | 163@20, 177@2 / 203@20, 209@2 / 204@20, 210@2 |
| 3140, 3141 | G1004 R0, R1 | -1 | `cm_hm_touch_003` | 132@37, 269@37 / 147@22, 191@22, 192@22 |
| 3148, 3149 | G1004 R2, R3 | 47, 30 | `cm_hm_touch_000` | 2@15, 23@15, 261@20 / 3@25, 9@25 |
| 3150, 3151 | G1005 R0, R1 | -1, 8 | `cm_hm_touch_003`, `_004` | 107@80, 271@81 / 107@106, 271@105 |
| 3160-3162 | G1016 R0-R2 | 0 | `cm_hm_touch_005`, `_001`, `cm_hm_kick_000` | 147@23 / 111@12 / 111@13 |
| 3190-3193 | G1006 R0-R3 | 30 | `cm_hm_touch_000` | footwork, almost every attack clip |
| 5996, 5999 | G1500 R1, R0 | 8, 30 | `cm_hm_touch_000`, `cm/cm_hm/etc/cm_hm_sharpen_001` | sharpening: 70, 427, 429, 430, 431, 438 |
| 0 | G50 R0, R1 | 200, 0 | `cm_hm_drop_000` | code; weapon dropped `[inferred]` from the name |

IDs that clips call but this table does not have: 4, 1000, 1002, 1010, 1050, 1060, 1100, 1101, 1230, 3195 (132), 3198 (106, 128, 270), 5997 (429, 431), 7220-7222. `[measured]`
Some belong to other tables; the 3195 and 3198 calls look like leftovers with no effect. `[inferred]`

## Moves and clips

### Three clips per attack: the charge level variants

Many attacks come as clips with equal length and equal timing, where only the IDs change. Frames and IDs are `[measured]`; "low / middle / top level" and the move names are `[inferred]`.

| Low | Middle | Top | Length | What the calls show | Likely move |
|---|---|---|---|---|---|
| 152 | 153 | 154 | 165 | one ground hit @40 (2000 / 2001 / 3100); 154 flares @7 | a charged overhead slash, which one unknown |
| 155 | 156 | 157 | 191 | one ground hit @51; 157 flares @20 | a charged overhead slash, which one unknown |
| 172 | 173 | 174 | 191 | one ground hit @52; 174 flares @20 | as above |
| 158 | 159 | 160 | 225 | blade drags @50-68 (3110 / 3111 / 3112); 160 flares @30 | a charged side slash |
| 146 | 189 | 190 | 366 | two ground hits, @43 and @104 (190: @43 and @106); 190 flares @75 between them | True Charged Slash: the only clips with two blade hits |
| 148 | 193 | 194 | 211 | heavy hit @60 from bone 30; 194 flares @20 | unknown |
| 163 | 203 | 204 | 118 | hit @20 at the character root | landing attack? weak |
| 177 | 209 | 210 | 148 | hit @2 at the character root | landing attack: ground contact right at the start |
| 272, 275 | 276 | 277 | 311 | body effect @26, ground hit @50; 277 flares @20 | True Charged Slash finish (exe names SPIRIT_VSLASH_FINISH_1/2/3_EX) |
| 147 | 191 | 192 | 157 | light touch @22 | tackle? weak |

- Clips 196 (265 frames), 198 (290) and 200 (237) only call 4000, at frames 15, 12 and 15. Clips 195, 197 and 199 have the same lengths and no calls. `[measured]` The move is unknown.
- Why 272 and 275 exist side by side with the same calls is unknown.
- Other attack clips: 128 and 165 (165 frames, one hit @40), 135 (191, hit @51), 106, 167 and 270 (193, drag @55-65), 141 (225, drag @50-68), 107 and 271 (297, touches @80 and @106). `[measured]` Moves unknown.
- Clip 111 is the kick. `[inferred]`: it calls `cm_hm_kick_000` on bone 0 at frame 13.
- Clips 342 and 343 are the Clutch Claw weapon attack; 344 (ground hit @6) is probably its landing. `[inferred]`

### Connector clips `[measured]`

The connectors show where in the number range each family lives. None of them calls a weapon-specific effect.

| Clip | From | To |
|---|---|---|
| 101, 102 | draw (抜刀), sliding attack landing, strike (横殴り) | overhead charge (振り下ろし溜め) |
| 104, 105 | moving draw, attack recoil (弾かれ) | overhead slash (振りおろし) |
| 108, 109 | dodge left / right | side slash (なぎ払い) |
| 110 | tackle (タックル), tackle Lv2, spirit side slash (闘魂薙ぎ払い) | strike, strike 2 |
| 116 | overhead slash, strong overhead slash (強振りおろし) | rising slash (斬り上げ), rising slash 2 |
| 117, 121 | overhead slash; rising slash | side slash, side slash 2 |
| 118, 120, 125, 131 | side slash; rising slash; idle to charge; sheathed dodge | overhead charge |
| 119 | side slash | rising slash |
| 134 | unknown | strike, strike 2 |
| 142, 143 | strong side slash (強なぎ払い), slinger combos | side slash 2 |
| 149 | dodge left / right, kick (キック) | tackle |
| 151 | ledge (段差) | overhead slash |
| 241, 250-254 | strong side slash, overhead slash, tackle, rising slash 2, side slash 2, strike 2 | strong charge (強溜め) |
| 260 | strong overhead slash | spirit charge (闘魂溜め) |
| 261 | tackle Lv2, slinger combos | spirit charge |
| 358, 361, 363 | slinger combos | side slash 2 |
| 359, 362, 365, 367, 368 | slinger combos | spirit charge |

### Charge chain by developer name

- Overhead charge (1013) -> overhead slash (65 VSLASH) -> strong charge (1014) -> strong overhead slash (74 STRONG_VSLASH) -> spirit charge (102 SIDE_CHARGE) -> spirit vertical slash 闘魂縦斬り (78 SPIRIT_VSLASH) -> finish (135-137). Links and names are `[measured]`.
- "Spirit vertical slash" is the True Charged Slash. `[inferred]`: it is the third and last step of the charge chain.
- All three finish nodes are named "Finish Lv1" in the graph, but the exe names are FINISH_1, _2 and _3. `[measured]` The node names look like a copy mistake. `[inferred]`

## Effect files

Colours are RGB. "slot 1" = the table's colour slot. Entry contents, bits and lifetimes are `[measured]`.
"Emissive tint" entries (`PLE*`) have a plain colour inside the file, unless noted. Which part of the body or weapon they tint is `[inferred]` from names such as `PLE_WP` and `PLE_Arm`.

**`wp/wp00/wp00_001`** (charge 1): two endless emissive tints (255,76,76), and one refraction ripple: `ONF_dist` for bit 1, `SLD_dist` for bit 2. No coloured sprite, so slot 1 is not used at all.

**`wp/wp00/wp00_002`** (charge 2): two endless tints (the first takes slot 1), refraction ripples, and for bit 1 `ONF_P_fire`, a small flame ribbon (`cm/cm_fire_901`, slot 1, 30 frames). Bit 2 is refraction only.

**`wp/wp00/wp00_003`** (charge 3): the big one, 16 entries.
- Bit 1, normal state: glow (slot 1), flash (254,153,153), two flame ribbons (slot 1), 100 sparks, refraction. Lifetimes 10-60 frames.
- Bit 1, state 1 (air): `AIR_dist`, `AIR_fire` (spawns endlessly, slot 1) and `AIR_P_fire` (endless, own colour 255,101,131).
- Bit 2: glow (slot 1), endless spark spawner (255,101,101), refraction.
- Four endless tints: two of 255,76,76, two of 254,30,30 (air list).

**`wp/wp00/wp00_004`** (top level flare): weapon tint (starts after 7 frames, fades over 25 + 25), two arm tints, two blade glows on bone 8, haze on the blade (bone 30), shoulders (71, 73) and arms (81, 83). All sprites take slot 1 (255,76,94); the tints are fixed at 255,76,76. Ends by itself, at most about 50 frames.

**`wp/wp00/wp00_005`** (release 1): two tints (30 frames) and one refraction ripple. No coloured sprite. The attack bits have no own list here, so R0, R3, R6, R9 and R12 look the same. `[inferred]`

**`wp/wp00/wp00_006`** (release 2): as above, both tints take slot 1, plus `P_trail` on bone 8: an additive electric ribbon (`cm/cm_elec_900`), white core with a slot 1 edge, 25 frames. The trail is only in the lists for bits 2, 4, 8 and 16.

**`wp/wp00/wp00_007`** (release 3): slot 1 tint, glow (slot 1), large refraction, a flame ribbon `P_flame` (slot 1; left out in state 1), a brighter `P_trail` (slot 1 edge), and one afterglow ("yoin") flame flipbook per attack bit. The five yoin entries have a fixed fire colour of 255,101,101, not a slot. Yoin lifetime 65 frames.

**`wp/wp00/wp00_008`** (trail and held glow)
- Bit 2, the trail: `trail` = additive flame ribbon (`cm/cm_fire_901`, width 17.5, 20 frames, spawns endlessly, slot 1 = 254,153,163) and `dist_Blade` = blade-shaped refraction ribbon, endless.
- Bit 1, the glow: endless weapon tint (254,163,153), arm tints, shoulder / arm haze and blade haze (slot 1, start after 30-40 frames), eight lines (255,101,101), refraction.

**`wp/wp00/wp00_009`** (claw attack)
- Bit 1: endless weapon tint (255,76,76), arm tint, haze on blade (bone 30) and arms (bones 7, 11) in slot 1, and an invisible `WP_glow010`.
- Bit 2: 20-burst flame trail on bone 30 (slot 1) and blade refraction.
- Seven entries start only by the action: a blue-orange spark (`otomo_TU/ot036/ot036_900`), glow, two rainbow rings, twinkles. `WP_glow010` probably fires them. `[inferred]`

**`wp/wp00/wp00_010`** (True Charged Slash finish)
- Bit 4: two refraction ripples, afterglow embers (200,143,143 with fire 255,92,92), a screen radial blur, an electric trail on bone 30 (edge = slot 1).
- Bit 8: electric trail, glow (slot 1), large refraction, 20 sparks (255,130,143), radial blur.
- Bit 2: **no list has this bit.** See Traps.
- In no list: the tint `PLE` (slot 1), `SprVS_yoin` and `P_flame0`.

**`wp/wp00/wp00_011`** (burst)
- Bit 4: electric core, sparks, 200 small particles, radial blur filter. Bit 8: the same kind, with its own core and particles. Bit 2: no list.
- In no list: two very bright streaks (brightness 250), `line_light`, refraction, and two mesh auras (`md_cm_etc000`).
- Nearly all colours are fixed reds. Only the two particle entries `GPUP` / `GPUP0` ask for slot 1, and the table sets no colour for it.

**`wp/wp00/wp00_012`** (red body glow): tints for body (253,67,67; about 185 frames), leg (255,153,171) and arm (254,87,114; about 305 frames), radial blur, a flash ribbon, a smoke puff, refraction, 180 ground lines (254,90,90). Colours fixed; only the smoke asks for slot 1, which the table does not set.

**`wp/wp00/wp00_190`** (dripping dirt): grey dirt sprites (`cm/cm_hahen_900`), dirt mesh, water drops; the splash `w_Normal` starts only by the action. Four lists with a "-1" bit. Most emitters spawn endlessly until the effect is stopped.

**`wp/wp00/wp00_skill_000`** (skill aura): 21 entries in lists lv1 / lv2 / lv3: blue-violet flames (`cm/cm_fire_901`), smoke, sparks, refraction impacts, and a mesh borrowed from the bow (`vfx/mod/wp/wp11/md_wp11_000`). Most entries ask for slot 1, which the table does not set, so the blues inside the file probably show. `[inferred]`

**`wp/wp00/wp00_000`**: not used by any table here. Endless refraction lines and a smoke trail. An older trail? `[inferred]`, weak

## Special tables and weapons

Three great swords carry a local table, `wp/two/<id>/epv/<id>.epv3`. Records, IDs, bits and colours are `[measured]`. The weapon names come from a community weapon list, not from the effect files.

### two010 (Wyvern Ignition family)

| Call ID | Record | Bit | efx (`wp_TU/two/two010/`) | Reading `[inferred]` |
|---|---|---|---|---|
| 4000 / 4001 / 4002 | G2000 R0 / R1 / R2 | 1 | `two010_001` / `_002` / `_003` | burner while charging, level 1 / 2 / 3 (same IDs as the main charge flashes) |
| 0 | G2001 R0 / R1 / R2 | 1 | `two010_004` / `_005` / `_006` | burner on release, level 1 / 2 / 3 |
| 5200 | G1001 R0 | -1 | `two010_000` | short spark burst (255,147,101), 8 frames |

- The flame itself is a ribbon with its own texture set (`wp_TU/two/two010/two010`). In `_001` to `_006` those flame entries start **only by actions** (`s_burner`, `l_burner`, `Main_ACT` ...).
- Colours step up: `_001` orange (255,172,142), `_002` white core with orange, `_003` white core with violet-blue (156,139,255).
- `_001` to `_003` have endless flames and lights; `_004` and `_005` end by themselves; `_006` has two endless flame ribbons, blue-violet (131,152,253) and orange (240,149,69).
- All colours are fixed in the files. Slot 1 (255,101,101) is set for `_001` to `_004` but no listed flame, smoke or muzzle entry asks for it.
- The entry lists only name the light and the smoke. The nozzle emitters (`m_muzzle`, `ms1_`, `hs1_`, `us1_` ...) are in no list.
- If the main records G2000 / G2001 still play on this weapon is unknown.

### two018 (Savage Deviljho great sword)

| ID | Record | Bit | efx (`wp/two/two018/`) | Reading |
|---|---|---|---|---|
| 0 | G100 R0 | -1 | `two018_000` | always-on dragon aura, drawn `[inferred]` |
| 0 | G900 R0 | -1 | `two018_900` | always-on aura, sheathed `[inferred]`, from the 900 number |
| 1 | G2000 R0 | 1 | `two018_001` | one-time burst: smoke, sparks, lightning `[inferred]` |
| 2 | G2000 R1 | 2 | `two018_001` | repeating smoke, spark and electricity `[inferred]` |

- Black smoke and flames plus red electricity (`cm/cm_elec_900`) and a red light. Colours are fixed: the table sets slot 1 = 180,0,0 for `_000`, but no sprite entry asks for it.
- The records sit at offset (11, 0, 39) or (11, 0, 24), so on another model the aura will be off-centre.
- `_900` has brighter electricity than `_000` (brightness 11.5 / 13.5 against 1.5) but no light.

### two030 (Safi'jiiva great sword)

Four groups of nine records, all with ID 1. The record number picks the colour (slot 1):

| R0 | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 |
|---|---|---|---|---|---|---|---|---|
| 254,44,39 red | 56,83,255 blue | 179,248,255 pale blue | 8,223,199 teal | 181,92,242 violet | 85,66,250 indigo | 254,181,75 amber | 13,141,194 sea blue | 242,97,51 orange |

| Group | efx (`wp/two/two030/`) | Content |
|---|---|---|
| G2000 | `two030_000` | calm state: two refraction hazes, two slow star flares (slot 1) |
| G2010 | `two030_001` | burst into strong aura: light, 320 particles, ribbons, cloth-like scraps ("nuno"), five auras, flares |
| G2200 | `two030_060` | short cloth scraps and particles, ends in 50 frames |
| G2900 | `two030_040` | strong aura without the burst |

- Nine colours = the nine element / status versions of the weapon. `[inferred]` R0 fire, R1 water, R2 ice fit by colour; the order of the others is unknown.
- `flare_orange*` (254,157,81) and the scraps have fixed colours, so they stay the same for all nine versions.
- Meaning of the groups (idle, skill activation, recoil ...) is `[untested]`.

## Traps and modding notes

1. **One file, two jobs.** `wp00_008` is both the blade trail (bit 2) and the held weapon glow (bit 1). `wp00_009` and `wp00_010` are shared in the same way. Entries you add must also go into the right list. `[measured]` structure, `[inferred]` behaviour
2. **Level 1 of the finish may show nothing.** G1011 R0 passes bit 2, but `wp00_010` has no list for bit 2; the same for G2005 R0 and `wp00_011`. `[measured]` That it plays empty is `[untested]`.
3. **Entries in no list.** `PLE` and `P_flame0` in `wp00_010`, `model_aura` in `wp00_011` and others are on the play list but in no bit list. If they always play or never play is `[untested]`. Do not judge your recolour by these entries first.
4. **Slot colours win over the entry colour** where the entry names a slot; change slot 1 in the table for flames and glows. The tints, the yoin afterglow and many sparks are fixed inside the efx, so a full recolour needs both. `[measured]`
5. **Slots that nobody sets or uses.** `P_line` in `wp00_008` asks for slot 2, but G2003 sets slots 1 and 3. Slot 3 is asked for by no entry of that file. `wp00_011`, `_012` and `_skill_000` ask for slot 1 without a colour in the table. `[measured]`
6. **Charge 1 and release 1 have no coloured sprite**: only tint and refraction. Recolouring slot 1 changes nothing there. `[measured]`
7. **ID 4000 hits two records** (G2000 R1 and G1007 R0). Reusing 4000 for a new effect plays both. `[measured]`
8. **Most big effects have no clip call**, so moving them in time is not possible in the lmt; 28 records have ID 0 and are addressed by group + record number. Keep those numbers when you edit the table. `[inferred]`
9. **Endless entries**: tints in `_001` to `_003`, `_008`, `_009`, `AIR_P_fire` in `_003`, the trail in `_008`. They rely on the game to stop them. Copied into a new record that nothing stops, they can stay on. `[inferred]`
10. **The main table and the `wp00_*` files are shared by every great sword.** An edit changes them all. For one weapon only, use a separate numbered table and its `.evwp` number, or a local table. `[inferred]`
11. **Wyvern Ignition flames are started by actions.** Editing only the entries that play directly changes light and smoke, not the flame. `[measured]`

## Unknown / to test in game

1. Does a blade trail change (G2003 R1, slot 1) show on every attack, and only on the trail?
2. True Charged Slash: which clips are the weak and the strong finish (272, 275, 276, 277), and does 3170 show anything at all?
3. What starts G2005 (`wp00_011`) and G2004 (`wp00_012`)? Mark each with a strong colour and try tackles, the strong charge and the finish.
4. When does ID 4999 (held weapon and arm glow) play?
5. Does bit 2 of the charge flashes (`SLD_*`, G2000 R4-R6) mean tackle, slide or the stronger charge stance?
6. Is list state 1 really "in the air"?
7. Do entries in no list play?
8. On Wyvern Ignition, do the main charge flashes play as well as the burner?
9. Which Safi'jiiva element uses which record R3-R8, and when does each group play?
10. Which moves are clips 148 / 193 / 194, 147 / 191 / 192 and 195-200?
11. Which skill starts ID 5950, and is its level really 1 / 2 / 3?
