# Sword and Shield (wp01, folder wp/one) vanilla effect map

[How to read this](README.md)

- Main call table: `wp/one/epv/hm_wp01.epv3` (12 groups, 51 records). `[measured]`
- Record starters: 36 by clips, 15 by no clip (none of the 15 has call ID 0), 0 by shells. `[measured]`
- No clip means game code starts it, or nothing does. The files do not say which.
- One alternate class table exists: `hm_wp01_01.epv3`, picked by `one030`. It swaps a ground file and adds three `wp_TU/wp01_01` files on four records (see the special tables section). `[measured]`
- Two weapons have local tables: `one017` and `one035`. `[measured]`
- The main table has no sword trail record and no thrust trail. The only trail-like clips are the claw/rush family (3401-3404) and the skill. `[measured]`

**Bones used here**

| Bone | What it carries in the data | Tag |
|---|---|---|
| 30 | the weapon glow/trail records (3000, 3300, 3302, 3401, 5999) and hand-touch dust (3190, 3191, 3199) | `[measured]`; weapon bone `[inferred]` from the `PLE_WP` entries |
| 47 | the shield side: trail copies (3402, 3404) and thump copies (2002, 2003, 3192, 3193) | `[measured]`; shield role `[inferred]` from the bone-47 copies of bone-30 records |
| 8 | sharpening hand touch (5996) and forward thumps (2000, 2001) | `[measured]` |
| 48 | landing dust record 2101 | `[measured]` |
| 0, 1, 2 | the three joints used by `wp01_003`'s body glow and inward ribbons (WP/Body entries) | `[measured]` joints; role `[inferred]` from the `PLE_Body`/`PLE_WP` names |
| 200 | the drop/pickup and ground-dust slot | `[measured]` |
| -1 | plays at the effect's own position (front of the hunter often uses an offset) | `[measured]` |

## What you most likely want to change

| Effect you see | Record | File | Started by | Tag |
|---|---|---|---|---|
| Red glow on the arms and sword at the start of a swing | G1000 R0, ID 3000 | `wp/wp01/wp01_000` | clip 110 @52 | call `[measured]`, look `[inferred]` from entries |
| Red flash, trail and light on a later swing | G1000 R1, ID 3001 | `wp/wp01/wp01_001` | clip 112 @3 | same |
| Big red body/weapon aura, reference to "blue" action sprites | G1010 R0 / R2, ID 3300 / 3302 | `wp/wp01/wp01_002` | clip 335 @70 / @10 | call `[measured]`, move `[inferred]` |
| Claw effect at the end of that move | G1010 R1, ID 3301 | `cm/cm_hm/etc/cm_claw_wp_000` | clip 335 @110 | call `[measured]` |
| Red charge/aura around the body and weapon (rush or dash attack) | G1011 R0, ID 3400 | `wp/wp01/wp01_003` | clips 344, 345, 346, 347, 348 | call `[measured]`, move `[inferred]` |
| Red trails, sparks, flash, heat and radial blur | G1011 R1-R4, IDs 3401-3404 | `wp/wp01/wp01_004`, `wp01_005` | clips 341-348 | call `[measured]` |
| Ground dust and small impact when the shield or sword hits low | G1001/G1002/G1004/G1005/G1009, IDs 20xx/21xx/319x | shared `cm/cm_hm/ground/*` plus `wp01_099` | many clips | call `[measured]` |
| Weapon-skill aura / blue-violet flame (three levels) | G0 R0-R2, ID 5950 | `wp/wp01/wp01_skill_000` | no clip | skill `[inferred]` from the file name |
| Custom weapon effects for `one017` | local G100/G101/G900/G901 | `wp/one/one017/one017_*` | unknown | local table `[measured]` |
| Nine-colour custom aura for `one035` | local G20xx/G29xx | `wp/one/one035/one035_*` | unknown | local table `[measured]` |

## Call map

Weapon-specific rows first; everything is `[measured]`, and the last column is `[inferred]` unless noted.

| ID | Record | Bone | Position | File | Clip @ frame | Move |
|---|---|---|---|---|---|---|
| 3000 | G1000 R0 | 30 | 0, 0, 0 | `wp/wp01/wp01_000` | 110 @52 | unknown swing; red start flare |
| 3001 | G1000 R1 | -1 | 0, 0, 0 | `wp/wp01/wp01_001` | 112 @3 | unknown swing; red trail and flash |
| 3300 | G1010 R0 | 30 | 0, 0, 0 | `wp/wp01/wp01_002` | 335 @70 | claw/rush finish; slots 1 = 250,157,216 and 2 = 255,51,71 |
| 3301 | G1010 R1 | -1 | 20, 0, 62 | `cm/cm_hm/etc/cm_claw_wp_000` | 335 @110 | claw start; slot 1 = 255,154,154 |
| 3302 | G1010 R2 | 30 | 0, 0, 0 | `wp/wp01/wp01_002` | 335 @10 | same move, earlier copy of the aura |
| 3400 | G1011 R0 | -1 | 0, 0, 0 | `wp/wp01/wp01_003` | 344 @90, 345 @85, 346 @45, 347 @85, 348 @45 | rush/aura start; red body glow |
| 3401 | G1011 R1 | 30 | 0, 0, 57 | `wp/wp01/wp01_004` | 341 @20, 342 @30, 347 @19 | red trail variant; slot 1 = 255,101,101 |
| 3402 | G1011 R2 | 47 | 0, 0, 0 | `wp/wp01/wp01_004` | 347 @6, 348 @5 | same pair, shield side; slot 1 = 255,101,101 |
| 3403 | G1011 R3 | -1 | 0, 0, 0 | `wp/wp01/wp01_005` | 341 @1, 347 @1, 348 @2 | short red sparks/lightning burst; slot 1 = 255,101,101 |
| 3404 | G1011 R4 | 47 | 0, 0, 0 | `wp/wp01/wp01_004` | 341 @22 | shield-side trail copy; slot 1 = 255,101,101 |
| 5999 | G1500 R0 | 30 | 10, 0, 20 | `cm/cm_hm/etc/cm_hm_sharpen_001` | 70 @40, 429 @38, 431 @38, 438 @20 | sharpening |
| 5996 | G1500 R1 | 8 | 0, 0, 50 | `cm/cm_hm/ground/cm_hm_touch_000` | 70, 427, 429, 430, 431 | sharpening hand touch |
| 3900 | G2500 R0 | 200 | 0, 0, 0 | `wp/wp01/wp01_099` | no clip | unknown; ground-dust file |
| 5950 | G0 R0 / R1 / R2 | -1 | 0, 0, 0 | `wp/wp01/wp01_skill_000` | no clip | weapon skill level 1 / 2 / 3 |
| 5950 | G50 R0 | 200 | 0, 0, -20 | `cm/cm_hm/ground/cm_hm_drop_000` | no clip | drop/pickup dust |
| 5951 | G50 R1 | -1 | 0, 0, 0 | `cm/cm_hm/ground/cm_hm_drop_001` | no clip | drop/pickup dust |

### Shared ground dust (files under `cm/cm_hm/ground/`)

| IDs | Records | Bone | Files | Clips |
|---|---|---|---|---|
| 2000-2003 | G1001 R0-R3 | 8 or 47, offset +40/+80 forward | `cm_hm_thump_000`, `cm_hm_thump_002`; 2003 also plays `wp01_099` | 2000: 151 @7, 160 @50; 2001: 112 @49, 125 @17; 2002: no clip; 2003: 155 @2 |
| 2020-2035, 2100-2102 | G1002 R0-R18 | -1, mostly at (0, 150, 50-200) forward | `cm_hm_touch_001/003/004`, `cm_hm_land_002` | 2020-2035: clips 101-106, 116, 118-123, 135-138, 141, 146; 2100: 103 @20, 119 @16; 2101: 118 @19; 2102: 122 @21, 123 @18 |
| 2110 | G1004 R0 | -1, offset (0, 0, 120) | `cm_hm_thump_000` | 145 @2 |
| 2040-2043 | G1005 R0-R3 | -1 | `cm_hm_touch_005/003`, `cm_hm_thump_001` | 2040: 344 @20 and @24; 2041: 344 @59; 2042: no clip; 2043: 360 @44 |
| 3190-3199 | G1009 R0-R4 | 30 or 47 | `cm_hm_touch_000` | 3190: 460 @20, 462 @14; 3199: 2 @5, 3 @15, 9 @10, 110 @55/@62/@69; 3191-3193: no clip |

### IDs the clips call but this table lacks

`[measured]`: 4, 1000, 1001, 1002, 1010, 1011, 1050, 1060, 1100, 1230, 5500, 5501, 5997, 7224, 7236. For example 5500 is called by clips 103, 112, 118, 119, 122, 123, 160 and 345-348; 5997 by 429 and 431. Another table may answer them; from this table they play nothing.

## Moves and clips

### Connector clips (`[measured]` clip to move)

| Clip | Between |
|---|---|
| 111 | backstep to rising slash (バックステップ => 斬り上げ) |
| 113 | backstep to draw on a slope or while moving (バックステップ => 抜刀(坂道下り) / 抜刀(移動)) |
| 124 | unknown source to rising slash (=> 斬り上げ) |

### Clips that fire effects (clip data `[measured]`, move names `[inferred]`)

| Clip | Length | Calls | Likely move and why |
|---|---|---|---|
| 110 | 155 | 3000 @52, 3199 @55/@62/@69 | unknown; the longest weapon-swing clip here, red start flare then foot dust |
| 112 | 129 | 3001 @3, 2001 @49, 5500? | unknown; early trail on the sword and a late ground thump |
| 335 | 273 | 3302 @10, 3300 @70, 3301 @110 | claw/rush finisher: claw file and hold loop at the end |
| 341-348 | 121-216 | 3400/3401/3402/3403/3404 | rush/dash family: all five aura variants fire within this block |
| 344 | 209 | 2040 @20 and @24, 2041 @59, 3400 @90 | longest aura clip: two dust touches then aura |
| 360 | 49 | 2043 @44 | unknown short move with a thump |
| 460, 462 | 251, 227 | 3190 @20 / @14 | unknown long moves, weapon touch dust only |
| 70, 427, 429, 430, 431, 438 | 67-151 | 5999 and/or 5996 | sharpening: the sharpen file and hand touch |
| 2, 3, 9 | 21-59 | 3199 | short moves; weapon touch dust |
| 101-106, 116, 118-123, 135-138, 141, 145, 146, 151, 155, 160 | various | shared ground dust (G1001/G1002/G1004/G1005) | ordinary swings/landings: ground touch only |

### Charge, rush and claw in detail

- **Rush / dash family.** Across clips 341-348 every record of G1011 (3400-3404) is called, and only clip 344 calls dust from G1005 (2040 twice, 2041). The two records on bone 47 (3402, 3404) are the shield copy. `[measured]` The exe list has `RUSH0_SHIELD_BASH` (125/126), `RUSH3_SHIELD_UPPER` (127/128), `RUSH4_CONST_STAB` (129/130) and `RUSH5_CONST_STAB_*` (131-134); the graph has rush nodes only from "rush 3rd hit" onward. `[measured]` names
- **Claw.** Exe names `CLAW_UPPER_START` (65), `CLAW_ATTACK_LOWER` (43), `CLAW_EM_STICK_ATTACK` (42) exist, and clip 335 calls the claw file. `[measured]` Clip 335 is 273 frames long, so it is probably a mounted/clutch-claw sequence, not a normal combo swing. `[inferred]`
- **Charge slash in the move graph.** Node 7 is 溜め斬り (charged slash), exe `CHARGE_SLASH` (91), and node 4 is バックステップ → `BACKSTEP_TO_CHARGE` (90). No clip-called record is tied to that node by the data; candidates for its visual are 3000/3001 and the rush records. `[inferred]`
- **Shield moves.** Nodes 11, 38, 39 are 盾攻撃 / 盾攻撃3 / 盾フィニッシュ (shield attack 1-3) and node 12 is バックナックル (`TACKLE`). They have no dedicated effect record; only shared ground thumps are available in this table. `[measured]`

## Shells

None with effect slots. No shell entry is listed for the Sword and Shield. `[measured]`

## Effect files

Contents are `[measured]`. Lifetimes are appear/keep/vanish frames. "Slot N" means an entry reads a colour slot from the table.

### Red swing and aura

- **`wp01_000`** 9 entries, plays all. Red emissive `PLE` (255,51,51) and red glow sprites (`glow02` and `heat` run forever), two shoulder/arm sprites on joints 70/81, a refraction smoke puff (`dist`), a flash and a spark ribbon (`tsubu`, uses `epvcolor_0`). Textures `cm_light_000`, `cm_smoke_900`, flow maps `cm_flow_008/009`.
- **`wp01_001`** 10 entries. Red point light at the weapon (`LIGHT`, joint 30, asks slot 2), red `PLE`, glow, flash, heat smoke, a `GPUP` spark ribbon, `trail_line` ribbon on `cm_elec_900` with `cm_flow_008`, `trail_fire` ribbon on `cm_fire_901`, plus `heat_dist` (a second refraction smoke on the hand that runs forever) and `IMP_dist` (refraction burst). Three ribbons use `epvcolor_0`; `glow` uses `correctColorNo` 1.
- **`wp01_002`** 14 entries, but only 7 play directly: 3 red emissives (`PLE_WP`, `PLE_Arm`, `PLE_WP0`, all 255,76,76), `WP_heat` smoke (slot 1), `WP_glow0`, and `INV_L_ARM`/`INV_R_ARM` red arm sprites on joints 7 and 11 (slot 1). The other 7 are action-only: `blue_anaml` (uses `otomo_TU/ot036/ot036_900` texture), `WP_anml`, `WP_niji`, `WP_twink`, `WP_ring_niji`, `MO_twi_center`, `MO_glow`. Despite the entry name "blue", its own colours are white/violet/orange and it uses no slot. `[measured]`, name is misleading `[inferred]`
- **`wp01_003`** 7 entries. Red body and weapon emissives (251,54,54 and 251,66,66), two inward ribbons/sprite on joints 0/1, `mul0` ribbon with fire/smoke blue (80,66,254) that runs forever, brown smoke `smk` (slot 1) and `dis_in` refraction. Textures `cm_etc_000`, `cm_fire_901`, `cm_smoke_900`.
- **`wp01_004`** 14 entries in two selectable sets plus one separate radial blur bit. Set 1: light (runs forever, slot 2), `GPUP`, `trail_line`, `trail_fire`, `glow`, `flash`, `heat`. Set 2: copies `GPUP0`, `trail_line0`, `trail_fire0`, `glow0`, `flash0`, `heat0` and light. `FIL_Radial` is `nEffect::RadialBlurFilterBehavior` (`MASTERONLY`, slot 1). Red/orange ribbons use `cm_elec_900` and `cm_fire_901`; sparks use `cm_light_000`; flash uses `flow_009`. Ribbons take `epvcolor_0`; glows take `correctColorNo` 1.
- **`wp01_005`** 7 entries in one set. Red `PLE` (253,50,70) runs forever, `tubu` spark ribbon (20x10, `cm_light_000`), `elec` lightning billboard (`cm_elec_900`), `in`/`in_ribbon` inward ribbons (`cm_etc_000`), `mul`/`mul0` with fire/smoke blue-violet (80,66,254), `mul0` runs forever. Its only recorded bit is the 7-entry set.
- **`wp01_099`** 4 entries. `dist_Blade` is a refraction `RIBBONBLADE` (path `cm_flow_009`, life 0/1/10 forever) plus three grey smoke puffs `g_smk`, `g_smk0`, `g_smk00` (12x1, `cm_smoke_900#3`; `g_smk00` alpha 180). It is the ground/impact dust used by 2003 and the no-clip record 3900.
- **`wp01_skill_000`** 21 entries, selectable by level: bit 1 (level 1) has 5 entries, bit 2 (level 2) has 9, bit 4 (level 3) has 12. All sit on joint 1. Two purple meshes (`lv2_mesh`, `lv3_mesh`, `md_wp11_000`, read slots 1 and 2), blue-violet parent emissives (`lv12_lim`, `lv3_lim`), spark ribbons (`cm_spark_900`), flame ribbons (`cm_fire_901`), smoke/refraction (`cm_smoke_900`, `cm_flow_009`), two impacts (`lv2_impact`, `lv3_impact`, `cm_light_000#8`). `lv123_GPU_fall` appears in all three levels; 12 ribbons read `epvcolor_0`.
- **`wp_TU/wp01_01/wp01_01_100`** 45 entries for `one030`'s alternate table. Water ripples (`w_NM_hamon01/02`), water sheets (`cm_liquid_900`), dirt/snow debris meshes (`md_cm_dirt000`, `wood000`, `leaf000`, `stone000`), and two `MhEffectDecalBehavior` ground decals in action `ACT_DECAL` (`m_decal`, `d_decal`, slot 3 and slot 1). `wp01_01_101` is 10 entries of the same water/dirt family. `wp_TU/wp01_01/wp01_01_300` is 5 entries: `DIS` refraction, `ring`, `quen`/`guen_t` orange mesh `md_wp01_01_000` and `SHOVEL`; four entries run forever. `[measured]` The names `quen` and `SHOVEL` point to the Witcher crossover sword and shield. `[inferred]`

### Local-table files (no clip data)

- **`one017_000`** 12 entries, **`one017_001`** 15 entries, **`one017_900`** 21 entries: black smoke, black aura and ash, red/black `GPU`, small and large electric bolts, sparks and refraction. Textures `cm_elec_900`, `cm_etc_000`, `cm_fire_901`, `cm_smoke_900`, `cm_flow_009`. `one017_900` has two sets: bit 1 (`GPU_RED0`, `Black_ASH2`, `1_dist1`, `Black_smk0`, `Black_AURA1`, `Black_ASH3`, `S_ELEC1`, `L_ELEC1`, `3_spark0`) and bit 2 (`1_dist0`, `Black_smk`, `Black_AURA`, `Black_AURA0`, `Black_ASH0`, `Black_ASH`, `L_ELEC0`, `L_ELEC`, `3_spark`, `GPU_RED`, `GPU_RED2`, `1_dist`). The table sets slot 1 to 180,0,0 on `one017_000`/`_001`; the files use only own `correctColorNo` colours. `[measured]`
- **`one035_000`** 1 entry, **`one035_010`** 1, **`one035_001`** 8, **`one035_011`** 6, **`one035_040`** 5, **`one035_050`** 5: aura/glow (`Aura_center`, `aura_trail`, `aura_yoin`, `aura_imp`, `flare`, `gpu`, `LIGHT`, `Dist_center`) on `cm_light_000`, `cm_etc_000`, `cm_fire_901`, `cm_flow_000/008`. The table's nine colour variants per group all point at one file per pair, so the colour difference is in the slots, not in the file. `[measured]`

## Special tables and weapons

### Alternate class table `hm_wp01_01.epv3` (`one030`)

| Record | Main table | `hm_wp01_01` | Tag |
|---|---|---|---|
| G1005 R0 | `cm_hm_touch_005` | `cm_hm_touch_001` | `[measured]` |
| G1550 R0 / R1 | absent | `wp_TU/wp01_01/wp01_01_100` / `wp01_01_101` on bone 0 | `[measured]` |
| G2550 R0 / R1 | absent | `wp_TU/wp01_01/wp01_01_300` | `[measured]` |
| G50 R1 | `cm_hm_drop_001` | none | `[measured]` |

No clip call for G1550/G2550 appears in the main table dump; their trigger is unknown. `[measured]`

### Local table `one017`

Records: G100 R0 → `one017_000` (slot 1 = 180,0,0); G101 R0 → `one017_001` (slot 1 = 180,0,0); G900 and G901 R0 → `one017_900` (two sets, see above). No clip calls these groups in the main table; what starts them is unknown. `[measured]`

### Local table `one035`

Nine records per group (R0-R8) with nine colours on slot 1: 254,44,40 · 56,83,255 · 179,248,255 · 8,223,199 · 181,92,242 · 85,66,250 · 254,181,75 · 13,141,194 · 242,97,51. Groups map in pairs to files: G2000/G2001 → `one035_000`/`_010`, G2010/G2011 → `_001`/`_011`, G2900/G2901 → `_040`/`_050`. `[measured]` What starts each group is unknown. `[measured]`

## Traps and modding notes

- **One table for all Sword and Shields.** Editing `hm_wp01.epv3` or any `wp01_*` file affects every weapon except `one030` (alternate table), `one017` and `one035` (local tables). `[measured]`
- **No weapon trail in the main table.** Swings only get ground dust; only the claw family (`wp01_002`/`003`/`004`/`005`) and the skill produce red trails. Adding a trail to normal swings means adding a record and a call. `[inferred]`
- **ID 3300 and 3302 share `wp01_002`.** 3302 plays bit 2 (`PLE_WP0` only) and 3300 plays bit 1 (6 entries); a change to the file hits both. `[measured]`
- **ID 5950 points at one file for all three skill levels.** Level selection is by the bit mask (1/2/4), so swapping in a one-set file would show the same thing at every level. `[untested]`
- **Entry colours vs slots.** `wp01_002`, `_003`, `_004`, `_005` mostly use own colours; slots are read by only a few entries (`correctColorNo`, `epvcolor_0`, `decal_epv_color_slot`). Recolouring the record's slot will not recolour the whole effect. `[measured]`
- **Files that run forever.** `wp01_000` (`glow02`, `heat`, `PLE`), `wp01_001` (`heat_dist`, `PLE`), `wp01_002` (`PLE_WP`, `PLE_WP0`), `wp01_003` (`mul0`), `wp01_004` (`LIGHT`), `wp01_005` (`PLE`, `mul0`) and `wp01_099` (`dist_Blade`). A copy on an always-on record would never stop; the game must stop them when the clip ends. `[inferred]`
- **Slots in `wp01_002` only reach the entries tagged slot 1.** G1010 R0 (3300) sets both slot 1 (250,157,216) and slot 2 (255,51,71), but in `wp01_002` only five entries read a slot (`correctColorNo 1`: `WP_heat`, `WP_anml`, `MO_glow`, `INV_L_ARM`, `INV_R_ARM`); nothing reads slot 2, and the emissives and `blue_anaml` keep their own colours. Recolouring slot 2 alone changes nothing visible. `[measured]`
- **`wp_TU` files are large selectable sets.** `wp01_01_100` has 45 entries and 48-bit selectors in its action lists; do not assume every entry shows on every ground type. `[inferred]`

## Unknown / to test in game

1. Which move uses clip 110 (3000) and clip 112 (3001)? Do they belong to a charge or rush?
2. Does clip 335 show the claw (`wp01_002` + `cm_claw_wp_000`), and when do its `act` entries (twinkle/rainbow ring) appear?
3. Which ground/charge moves call 3401-3404, and does the shield side (bone 47 copies) match the sword?
4. What starts `wp01_099` from record 3900 (ID 3900, bone 200, no clip)?
5. What starts the local tables `one017` and `one035`, and do their red/black and nine-colour slots change the visible aura?
6. Does `one030` use the `wp_TU` water/dirt and `quen`/`SHOVEL` effects?
7. Does the skill file change look between level 1, 2 and 3 as the sets suggest?
8. Do entries whose slot is empty fall back to their own colours?
