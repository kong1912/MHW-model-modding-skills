# Gunlance (wp07, folder wp/gun) vanilla effect map

[How to read this](README.md)

- Main call table: `wp/gun/epv/hm_wp07.epv3` (23 groups, 101 records). `[measured]`
- Record starters: 22 by clips, 79 by no clip (63 of those have call ID 0). One of the no-clip records (G2500 R0, ID 0) is also called by the shell slot `ride_fullburst_smoke`. `[measured]`
- No clip means game code starts it, or nothing does. A record with ID 0 is started by group/record number from code.
- No alternate class table exists: section 8 is empty. `[measured]`
- Two weapons have local tables: `gun017` and `gun031`. `[measured]`
- Shell files (`hm/wp/wp07/shell/data/*.shlp`) mostly list **no effect slots**; only the mounted full burst smoke links a class record (`hm_wp07[2500, 0]` → `wp07_006`), and pile bunker shells reuse shared impact effects. `[measured]`

**Bones used here**

| Bone | What it carries in the data | Tag |
|---|---|---|
| 30 | most weapon effects: shot flare, claw, sharpening, big shell bursts | `[measured]`; weapon bone `[inferred]` |
| -1 | shell bursts and generic effects at their own position | `[measured]` |
| 0 | shell burst variants on `wp07_020` (R0, R3, R6), two ground-dust records (2101, 2102) and drop dust (`G50`) | `[measured]` |
| 8 | ejected shell casing (3002) and sharpening hand dust (5996) | `[measured]` |
| 2 | slinger spark records 5000 / 5001 and one dust | `[measured]` |
| 37 | one walking dust copy (2201) | `[measured]` |
| 200, 201 | the drop/pickup dust and the big body aura records | `[measured]` |

## What you most likely want to change

| Effect you see | Record | File | Started by | Tag |
|---|---|---|---|---|
| Big red/orange aura and sparks around the hunter | G2000 R0, ID 0 | `wp/wp07/wp07_000` | no clip | `[measured]` |
| Aura with blue-white flashes and radial blur | G2001 R0-R2, ID 0 | `wp/wp07/wp07_001` | no clip | `[measured]` |
| Aura with blue core and smoke | G2002 R0, ID 0 | `wp/wp07/wp07_002` | no clip | `[measured]` |
| Blue/purple launch flash and smoke (two sizes) | G2003 / G2004 R0-R2, ID 0 | `wp07_007`, `_008`, `_009` | no clip | `[measured]` |
| Blue-violet shot flame | G2005 R0, ID 0 | `wp07_004` (plus `wp07_005` action smoke) | no clip | `[measured]` |
| Shell burst clouds of increasing size, seven steps | G2007 R0-R20, ID 0 | `wp07_020`, `_023`, `_026` | no clip | `[measured]`; size steps `[inferred]` |
| Second shell burst family, seven steps | G2008 R0-R20, ID 0 | `wp07_021`, `_024`, `_027` | no clip | `[measured]`; size steps `[inferred]` |
| Small shell impact smoke, three steps | G2009 R0-R8, IDs 0 or 7000-7002 | `wp07_022`, `_025`, `_028` | no clip | `[measured]` |
| Smoke on the mounted full burst | G2500 R0, ID 0 | `wp07_006` | shell `ride_fullburst_smoke` Body | `[measured]` |
| Shell casing ejected during rapid fire | G1010 R0, ID 3002 | `wp07_030` | clip 306 @66 | `[measured]` |
| Wyvern's Fire charge flame on the weapon | G1001 R0-R3, IDs 3500, 3010-3012 | `wp07_200`, `_201`, `_202`, `_013` | clips 101-103, 145, 179, 182 (3500 no clip) | `[measured]` |
| Ejected shell casing and red/orange charge sparks | G1000 R0/R1, IDs 3000/3001 | `wp07_011` / `_012` | clips 104, 127, 138, 152, 170-172 (R0 only; R1 no clip) | `[measured]` |
| Ground slam / quick reload blast | G1100 R0-R14, many IDs | shared ground dust + `wp07_110`/`_111` | clips 12-15, 19-21, 70, 101-182, 427-438 | `[measured]` |
| Slinger pile / bomb sparks | G1900 R0/R1, IDs 5000/5001 | `wp07_500` / `_501` | clip 171 @180 (R0 only; R1 no clip) | `[measured]` |
| Weapon skill (three levels) | G0 R0-R2, ID 5950 | `wp/wp07/wp07_skill_000` | no clip | skill `[inferred]` from name |
| Custom effects for `gun017`, `gun031` | local groups | `wp/gun/gun017/*`, `gun031/*` | unknown | local tables `[measured]` |

## Call map

Everything is `[measured]` except the move note, which is `[inferred]`.

| ID | Record | Bone | Position | File | Clip @ frame | Move |
|---|---|---|---|---|---|---|
| 3000 | G1000 R0 | 30 | -10, 0, 80 | `wp/wp07/wp07_011` | 104 @28, 127 @22, 138 @30, 152 @20, 170 @86, 171 @86, 172 @86 | heavy charge or Wyvern's Fire; one casing mesh (runs forever) |
| 3001 | G1000 R1 | 30 | 0, 0, 0 | `wp/wp07/wp07_012` | no clip | unknown; small flash, spark ribbon and light |
| 3500 | G1001 R0 | 30 | 0, 0, 30 | `wp/wp07/wp07_200` | no clip | unknown; orange weapon glow and sparks |
| 3011 | G1001 R1 | 30 | 0, 0, 0 | `wp/wp07/wp07_201` | 145 @24, 179 @24, 182 @24 | unknown long clip; black/white smoke ribbons |
| 3012 | G1001 R2 | 30 | 0, 0, 200 | `wp/wp07/wp07_202` | 101 @5, 102 @5, 103 @5 | unknown; forward smoke |
| 3010 | G1001 R3 | 30 | 0, 0, 200 | `wp/wp07/wp07_013` | 145 @32, 179 @0, 182 @0 | same long clip; smoke and sparks far forward |
| 3002 | G1010 R0 | 8 | 20.9, -10, -2.6 | `wp/wp07/wp07_030` | 306 @66 | shell casing mesh on the hand (single dummy entry) |
| 3300 | G1020 R0 | 30 | 0, 0, 195 | (empty) | no clip | empty slot |
| 3301 | G1020 R1 | 30 | 0, 0, 100 | `cm/cm_hm/etc/cm_claw_wp_000` | 335 @112 | clutch claw; slot 1 = 255,76,94 |
| 3302 | G1020 R2 | 30 | 0, 0, 180 | `wp/wp07/wp07_032` | 335 @150 | same clip; small flame puff |
| 5999 | G1500 R0 | 30 | 0, -12, 10 | `cm/cm_hm/etc/cm_hm_sharpen_001` | 70 @38, 429 @38, 431 @38, 438 @20 | sharpening |
| 2100 | G1100 R0 | -1 | 0, 50, 150 | `cm/cm_hm/ground/cm_hm_thump_002` | no clip | ground thump |
| 2101 | G1100 R1 | 0 | 50, 20, 50 | `cm_hm_touch_000` | 106 @32, 109 @32 | ground dust |
| 2102 | G1100 R2 | 0 | 0, 0, 0 | `cm_hm_touch_003` | 143 @60 | long slide/guard clip dust |
| 2110 | G1100 R3 | 30 | 0, 0, 100 | `cm_hm_drop_000` | 106 @34, 109 @49, 135 @16, 136 @10 | dust after reload/shell |
| 2120-2122 | G1100 R4-R6 | -1 | around 0, 50, 0 | `cm_hm_walk_002` | clips 12-15, 19-21 | walking dust |
| 2201 | G1100 R7 | 37 | 0, 0, 120 | `cm_hm_walk_002` | 101 @3 | walking dust |
| 3100 | G1100 R8 | -1 | 0, 120, 0 | `wp07_110` | 108 @2 | special ground debris (42 entries, water/rock) |
| 3101 | G1100 R9 | -1 | 0, 40, 0 | `wp07_111` | 108 @10 | second debris detail |
| 3106 | G1100 R10 | 30 | 0, 20, 100 | `cm_hm_touch_004` | 105-107, 109, 111, 112, 116, 117, 123, 144, 181 | many thrust / reload / guard clips |
| 3601 | G1100 R11 | -1 | 0, 100, 70 | `cm_hm_land_000` | no clip | landing dust |
| 3600 | G1100 R12 | -1 | 0, 100, 100 | `cm_hm_land_002` | no clip | landing dust |
| 5996 | G1100 R13 | 8 | 0, 0, 40 | `cm_hm_touch_000` | 70, 427, 429, 430, 431 | sharpening hand dust |
| 5997 | G1100 R14 | 30 | 0, 0, 100 | `cm_hm_drop_000` | 70, 429, 431 | sharpening dust |
| 2130 | G1101 R0 | 30 | 0, 0, 0 | `cm_hm_land_000` | 306 @40 | landing/smoke puff (306 is the 215-frame special clip) |
| 5000 | G1900 R0 | 2 | 0, 20, 0 | `wp/wp07/wp07_500` | 171 @180 | slinger pile or bomb spark burst |
| 5001 | G1900 R1 | 2 | 0, 20, -5 | `wp/wp07/wp07_501` | no clip | single spark ribbon |
| 5950 | G0 R0/R1/R2 | -1 | 0, 0, 0 | `wp/wp07/wp07_skill_000` | no clip | weapon skill level 1 / 2 / 3 |
| 5950 | G50 R0 | 0 | 0, 0, 100 | `cm_hm_drop_000` | no clip | drop dust |
| 5951 | G50 R1 | 0 | 0, 0, 0 | `cm_hm_drop_001` | no clip | drop dust |

### ID 0 records (started by group/record number from code)

| Group | Records | File(s) | Slot / note |
|---|---|---|---|
| G2000 | R0 | `wp07_000` | 15 entries, point light reads `decal_epv_color_slot` |
| G2001 | R0-R2 | `wp07_001` | 20 entries, same file for all three |
| G2002 | R0 | `wp07_002` | 11 entries, blue core |
| G2003 | R0-R2 | `wp07_007` / `_008` / `_009` | bits 2 (full sets) |
| G2004 | R0-R2 | `wp07_007` / `_008` / `_009` | bits 1 (tiny `PL_after_smoke` + `DIS_BL` set only) |
| G2005 | R0 | `wp07_004` | 5-entry blue-violet shot puff |
| G2007 | R0-R20 | `wp07_020` (R0-R6), `_023` (R7-R13), `_026` (R14-R20) | bits 2, 4, 8, 16, 32, 64, 128 = levels 1-7 |
| G2008 | R0-R20 | `wp07_021` (R0-R6), `_024` (R7-R13), `_027` (R14-R20) | bits 2...128 = levels 1-7 |
| G2009 | R0-R2 (IDs 7000/7001/7002), R3-R8 (ID 0) | `wp07_022` (R0-R2), `wp07_025` (R3-R5), `wp07_028` (R6-R8) | bits 1, 2, 4 = three small steps |
| G2010 | R0 | `wp07_005` | 5 entries, 2 direct plus 3 in `Action` |
| G2020 | R0 | `wp07_031` | 9 entries, same layout as `wp07_002` |
| G2500 | R0 | `wp07_006` | 4 entries, shell `ride_fullburst_smoke` |

### IDs the clips call but this table lacks

`[measured]`: 4, 1000, 1010, 1011, 1012, 1020, 1021, 1022, 1023, 1050, 1100, 1102, 7220, 7223, 7231, 7951. For example 1000 is called 16 times by 15 clips, 1011 by 12 clips, 7231 5 times by 3 clips (460-462).

## Moves and clips

### Connector clips (`[measured]` clip to move)

| Clip | Between |
|---|---|
| 113 | the four basic thrusts to guard thrust (G突き1) |
| 122 | landing / recoil / reload-slinger to charged shelling or shelling; shelling to shelling chain |
| 124, 125 | angled / upward shelling to the matching shelling chain |
| 131 | rising slash / dash upper / draw / jump attack to slam |
| 132 | shelling / charged shelling / quick reload to charged shelling |
| 133, 134 | angled / upward charged shelling to charged shelling chain |
| 135, 136 | slam to Wyvern's Fire / guard thrust 1 |
| 137 | dash upper / draw / jump attack to charged shelling or dash shelling |
| 139-142 | charged shelling between up, skew and normal |
| 147 | full burst to wide sweep |
| 148 | ledge climb moves to dash rising thrust |
| 152 | dash rising thrust to jump reload slam |
| 310 | reload slinger pile to pile stab |

### Clips that fire effects (clip data `[measured]`, move names `[inferred]`)

| Clip | Length | Calls | Likely move |
|---|---|---|---|
| 70, 427, 429-431, 438 | 67-151 | 5999 and/or 5996, 5997 | sharpening (whetstone) |
| 101, 102, 103 | 85-95 | 3012 @5, and in 101 2201 @3 | shelling family: forward smoke at the shell |
| 104 | 109 | 3000 @28 | full burst or Wyvern's Fire |
| 105-107, 111, 112 | 45-107 | 3106 @10 (107: @29) | thrust / guard thrust / reload moves; light dust only |
| 108 | 171 | 3100 @2, 3101 @10 | long dash or sliding move; big water/rock debris |
| 109 | 119 | 2101, 3106, 2110 | dash rising thrust |
| 116, 117, 123 | 47 each | 3106 @2 | quick reload / no-ammo / idle-adjacent |
| 127, 138, 170-172 | 91-354 | 3000, 5000 (171) | charged shelling and long chains; aura tracks on the weapon |
| 135, 136 | 65, 31 | 2110 | slam to Wyvern's Fire or guard thrust |
| 143 | 187 | 2102 @60 | slide / sliding guard |
| 145, 179, 182 | 191-205 | 3011 @24, 3010 @32 on 145 and @0 on 179/182 | long special clip (306-style and two 3xx clips) |
| 152 | 39 | 3000 @20 | dash rising thrust to jump reload slam |
| 306 | 215 | 2130 @40, 3002 @66 | long special move: landing smoke then casing eject |
| 335 | 359 | 3301 @112, 3302 @150 | clutch claw |

### Shelling in detail

- **Shell files do not carry the shell visuals.** `shot_*`, `charge_shot_*`, `ryuugeki_*`, `fullburst_*`, `ride_fullburst_*` all say "no effect slots" except `ride_fullburst_smoke` (`hm_wp07[2500, 0]` → `wp07_006`). The big burst files `wp07_020`-`_028` are ID 0 records, so game code must start them by group/record (G2007 / G2008 / G2009). `[measured]`
- **Seven-step families.** G2007 and G2008 each hold 21 records: three files × seven bit-masked sets, from `1-1` up to `7-7`. This looks like two shell burst families (for example normal vs charged, or ground vs direct hit) with seven size levels. `[inferred]`
- **Three-step small family.** G2009 has nine records in three files with bits 1, 2, 4, and the first three records carry IDs 7000-7002. `[measured]`
- **Pile bunker shells** reuse the shared `gm018_050` explosive model and `cm_slinghit_000/001` ground/wall hits (`pilebunker_hit`, `pilebunker_miss`, `slinger_pilebunker_*`). They do not point at `wp07_*` files. `[measured]`
- **Wyvern's Fire (`ryuugeki_*`)** lists no effect slots, so the weapon-side charge effect comes from clips G1000/G1001 (`wp07_200`, `_201`, `_202`, `_013`, `wp07_011`) rather than from the shell. `[inferred]` from clip timings.
- **Wide sweep and full burst** (`強薙ぎ払い`, `フルバースト`, `空中フルバ`) are nodes 42, 10, 70; no dedicated record names them, so they rely on the ID 0 burst families and the shared dust. `[measured]`

## Shells

All rows `[measured]`. Slot syntax is `table[group, record] -> file`.

| Shells | Body / hit slots | Notes |
|---|---|---|
| `shot_normal`, `_radiation`, `_scatter`; `charge_shot_*`; `ryuugeki_*` | no effect slots | visual must come from code/ID 0 groups |
| `fullburst_*`, `ride_fullburst_*` | no effect slots, except `ride_fullburst_smoke` Body `hm_wp07[2500, 0]` → `wp07_006` | full burst explosion handled elsewhere |
| `pilebunker` | no effect slots; children `pilebunker_hit`, `pilebunker_miss` | model `gm018_050` |
| `pilebunker_hit` | ObjectHit `gm018_050[2002, 0]` → `gm018_050_05` | child `pilebunker_bomb` |
| `pilebunker_miss` / `_bounce`, `pilebunker_preshot`, `pilebunker_reload` | GroundHit `gm018_050[2002, 1]` → `cm_slinghit_000`; WallHit `[2002, 2]` → `cm_slinghit_001` | shared slinger impacts |
| `slinger_pilebunker` / `_bomb*` / `_hit` / `_miss*` / `_reload` | Body `gm018_050[2004/2005, ...]` → `gm018_050_09/10`, `cm_bom_000`; GroundHit/WallHit → `cm_slinghit_000/001` | explosive slinger pile bunker |

## Effect files

Contents are `[measured]`. Lifetimes are appear/keep/vanish frames; "forever" means no end frame.

### Aura and shot files

- **`wp07_000`** 15 entries, all direct: a forever dummy `Extern1`, a point-light behavior `Extern10` (forever, reads `decal_epv_color_slot`), three ribbons (`Extern` flame on `cm_fire_901#3`, spark ribbon `light` on `cm_spark_900#0`, heat ribbon `P_dist_heat` on `cm_light_000#23`), ten billboards (blue flash, white-violet smoke, fire, sparks). Mostly blue/violet (172,173,255 / 135,142,251) with orange highlights; two entries (`Extern0`, `shovel`) also read `correctColorNo`.
- **`wp07_001`** 20 entries: `RadialBlurFilterBehavior` on `fil` (`MASTERONLY`, reads slot), point light, grey-brown smoke clouds (`cm_smoke_900`), flame billboards (`cm_fire_901`), spark ribbon `tubu`, shockwave `0_distort`, one billboard on joint 47. Red-orange and grey palette.
- **`wp07_002`** 11 entries: a forever dummy `Extern`, a forever point-light behavior `Extern0` (reads `decal_epv_color_slot`), and a forever flame ribbon `shovel` (`cm_fire_901#3` with `cm_flow_009`); then `light` ribbon, heat-distortion billboard `P_dist_heat` (`cm_light_000#1`), blue core ribbon `in_b` (64,30,184), `dis`, `in_fire` and `heat_core0` billboards, `st_core0/1`. `in_fire`, `heat_core0` and `st_core0` carry `correctColorNo`; `shovel` does not read a slot.
- **`wp07_004`** 5 entries: dark smoke `g_blksmk01`, refractive `dist_in`, spark ribbon `heat_core0`, orange glows `glow0`/`glow1`. Only `glow1` reads `correctColorNo`.
- **`wp07_005`** 5 entries: `NW_EMITTER` dummy + `dist` (forever, refractive smoke); three action-only smoke entries (`P_smoke`, `AB_smoke`, `MUL_smoke`) in action `Action`, all smoke on `cm_smoke_900`.
- **`wp07_031`** 9 entries: same layout as `wp07_002` with two forever (`Extern`, `Extern0`).
- **`wp07_032`** 5 entries: small white-orange puff `PL_bom`, `PL_flash_in`, `r_`, `dis`, `0_smoke`; used by 3302 (claw clip).
- **`wp07_011`** 1 mesh: `Emitter`, model `md_cm_cartridge00`, runs forever, with action `ground` pointing at `cm/cm_all/ground/cm_act_900`. This is the ejected shell casing record 3000.
- **`wp07_012`** 3 entries: point light, spark billboard `spark02` on joint 30, spark ribbon `hinoko0`.
- **`wp07_013`** 3 entries: smoke ribbons `P_smoke00`, `AB_smoke`, explosive spark `AF_spark`.
- **`wp07_030`** 1 mesh: `ACT_dummy`, model `md_gm018_050_000`, runs forever (casing/ball dummy on the hand).

### Shell burst sets

- **`wp07_007`** 18 entries: `Trg_ball_shovel` dummy, point light `MH_LIGHT` (slot), dark smoke (`cm_smoke_900`), flame billboards on `cm_fire_900`/`cm_fire_901`, heat smoke ribbons on `cm_spark_900`, `DIS_BL`/`DIS_BL0` refraction shockwaves, two glows (`glow1`, `glow10`). Bit-2 list has 6 entries; bit-1 list has only `PL_after_smoke`, `DIS_BL`.
- **`wp07_008`** 24 entries: same family plus `P_dist_heat` (forever), `G1_PL_r_fire` on `cm_fire_901#3`, `GPU_spark` ribbons, extra flash and heat entries. Bit 2 = 6 entries; bit 1 = 2 entries.
- **`wp07_009`** 20 entries: adds `GPU_spark`, `PL_bom1`, `DIS_BL0` action set; heavier flame/smoke; 17 direct + 3 action entries.
- **`wp07_020`** 55 entries: `Trg_ball_shovel`, `shell_l` action → `wp07_900` (file not present), grey smoke billboards (`cm_smoke_900`), orange fire (`cm_fire_900`/`901`), `G3_MH_LIGHT` point light, glow, muzzle flash, and numbered burst groups `1-1`, `2-1`..`2-2`, `3-1`..`3-3`, `4-1`..`4-4`, `5-1`..`5-5`, `6-1`..`6-6`, `7-1`..`7-7` (each a billboard shape burst on joint 30). 3 entries read `decal_epv_color_slot`.
- **Bit mask on the burst files.** For `wp07_020`: bit 2 → `1-1`; bit 4 → `2-1`, `2-2`; bit 8 → `3-1`..`3-3`; bit 16 → `4-1`..`4-4`; bit 32 → `5-1`..`5-5`; bit 64 → `6-1`..`6-6`; bit 128 → `7-1`..`7-7`. So G2007 R0-R6 select a one-to-seven-billboard burst shape each. Other bit lists exist in the file (`bit 6`, `24`, `224`) that no main-table record names. How those combine with the default entries is not fully clear. `[measured]` masks; combination `[inferred]`
- **`wp07_021`** 58 entries: same idea with `IMP_P_spark`, `spark01`, `glow`, extra `IMP_smoke`; `shell_l` → `wp07_901`.
- **`wp07_022`** 24 entries: simpler set `h-1`..`h-5`, `b-1`..`b-5`, `5-100`..`5-500`; `shell_l` → `wp07_902`; slot on `Emitter`.
- **`wp07_023`**, **`_026`**, **`_025`**, **`_024`**, **`_027`**, **`_028`** are near-duplicates of `_020`, `_022`, `_021` with slight changes (for example `_023` bit 128 includes `G3_L_smoke` and `IMP_smoke1`; `_027` uses `2_heat_smoke`). Treat them as one big family: edit all six if you change a shared look. `[measured]`
- **`wp07_006`** 4 entries: point light (slot), thick smoke `smoke`, `hinoko` and `hinoko_t` sparks; used by the full burst smoke shell.
- **`wp07_110`** 42 entries: ground debris. Three action-only (`m_decal` in `Action`), 31 billboards, 6 debris meshes (`md_cm_dirt000`, `wood000`, `leaf000`, `stone000`, `md_cm_scatter000_000`), 3 water ripple planes (`w_NM_hamon01/02` on `cm_flow_008`), water sheets (`cm_liquid_900`, `cm_liquid_000`), smoke. One decal slot.
- **`wp07_111`** 9 entries: ripple `hamon_af`, heavy cylinder smoke/water (`hevy_cil*` on `cm_liquid_900/000`, `cm_flow_007/009`), `mod_s` mesh `md_cm_scatter000_000`.
- **`wp07_200`** 6 entries: orange weapon emissive `PLE_Wepon` (forever, 255,139,87), `md_wp11_000` mesh, `in_b` spark ribbon, `dist` billboard, `hinoko0`. Own colours only.
- **`wp07_201`** 5 entries: back smoke ribbons `bk_r_smoke*`, `bk_smoke_2/20` with flow maps only (no textures other than `cm_smoke_900`).
- **`wp07_202`** 2 entries: `P_smoke00` ribbon and `smoke` billboard (orange 255,111,29 fire).
- **`wp07_500`** 5 entries: `Emitter` ribbon, `tubu` sparks, `smoke_in` on `cm_smoke_000`, `light` (slot). Orange-white palette.
- **`wp07_501`** 2 entries: `light` (slot) + spark `NR_spark` on `cm_spark_000#1`.
- **`wp07_skill_000`** 23 entries, selectable by level: bit 1 → 6 entries, bit 2 → 12, bit 4 → 13. Two meshes (`lv2_mesh`, `lv3_mesh`, `md_wp11_000`, read slots 1 and 2), blue-violet emissives/ribbons (`lv12_lim`, `lv3_lim`, `lv123_GPU_fall`, `lv1_GPU`, `lv23_GPU`, `lv3_GPU`), inverses, fire/impact billboards, smoke. 12 ribbons read `epvcolor_0`; colours 62,96,243 and 106,164,250.

### Local-table files

- **`gun017_000`** (G100 R0, s1 180,0,0), **`gun017_001`** (G101 R0, s1 180,0,0), **`gun017_900`** (G900/G901, two bits: bit 1 = 16 entries, bit 2 = 11 entries, all black ash/aura/smoke, red GPU sparks, small and large electric bolts). No clip in the main table calls these groups. `[measured]`
- **`gun031`**: nine colours on slot 1 across R0-R8 in every group: 254,44,40 · 56,83,255 · 179,248,255 · 8,223,199 · 181,92,242 · 85,66,250 · 254,181,75 · 13,141,194 · 242,97,51. G2000 → `gun031_000`, G2001 → `_010`, G2010 → `_001`, G2011 → `_011`, G2900 → `_040`, G2901 → `_050`. `[measured]`

## Special tables and weapons

No alternate class table exists (section 8 empty). `[measured]`

### Local table `gun017`

G100 R0 → `gun017_000` (slot 1 = 180,0,0); G101 R0 → `gun017_001` (same slot); G900/G901 R0 → `gun017_900` with bit 1 / bit 2 (see above). What starts them is unknown. `[measured]`

### Local table `gun031`

Nine-colour palette groups G2000/G2001, G2010/G2011, G2900/G2901, each R0-R8 pointing at one file per group with slot 1 carrying the colour. What starts them is unknown. `[measured]`

### Files present but not used by the main table

`wp07_003`, `wp07_029`, `wp07_203`, and the `shell_l` targets `wp07_900`, `wp07_901`, `wp07_902` are referenced by names or actions but have no entry in section 10; `wp07_003`, `_029`, `_203` are listed as unused files in the effect folder. `[measured]`

## Traps and modding notes

- **One class table for every Gunlance.** Editing `hm_wp07.epv3` or a `wp07_*` file affects every Gunlance except `gun017` and `gun031`. `[measured]`
- **Shells have almost no effect slots.** The visible shell bursts must come from the ID 0 records G2007/G2008/G2009. Searching the shell `.shlp` files for effect names will not find them. `[measured]`
- **`wp07_003`, `_029`, `_203` exist on disk but no record uses them.** Do not assume deleting them is safe without a game test, but editing them will change nothing in this table. `[measured]`
- **Bits 128 show as `-128`.** In the bits file G2007 R6, G2008 R6 and G2009 entries show negative signed bytes; they are the top bit (`128`), not "no bit". `[measured]`
- **G2003 and G2004 share files.** Same three files (`wp07_007/008/009`), but G2004 plays only bit 1 (`PL_after_smoke` + `DIS_BL`, 2 entries) and G2003 plays bit 2 (the larger listed set: 6 entries on `_007`/`_008`, 4 on `_009`). Changing the file changes both; changing a record bit only changes one. `[measured]`
- **Radial blur is a filter.** `wp07_001` entry `fil` is `RadialBlurFilterBehavior` with `MASTERONLY`; it draws nothing without the rest. `[measured]`
- **Forever entries.** `wp07_000` (`Extern1`, `Extern10`), `wp07_002` (`Extern`, `Extern0`, `shovel`), `wp07_005` (`dist`), `wp07_008` (`P_dist_heat`), `wp07_011` (`Emitter`), `wp07_030` (`ACT_dummy`), `wp07_200` (`PLE_Wepon`). They rely on the game stopping them. `[inferred]`
- **Skill levels share one file.** ID 5950 points at `wp07_skill_000` for R0-R2; level selection is the bit mask (1/2/4), so a one-set replacement would show the same effect at all three levels. `[untested]`
- **Colour slots are mostly optional.** Many big burst entries carry own colours; only `G3_MH_LIGHT`, `MH_LIGHT`, `Emitter`, `G1_PL_smoke` etc. read `decal_epv_color_slot` and a few use `correctColorNo`. Recolouring the record slot alone will not recolour the whole burst. `[measured]`

## Unknown / to test in game

1. Which group/record does each shell type use (G2007 vs G2008)? Is it normal vs charged, or impact vs explosion?
2. Do the seven steps (bits 2-128) match shell levels/sizes (normal, charged, full burst)?
3. Which shell triggers `ride_fullburst_smoke` and G2500?
4. Which move is clip 306 (casing 3002 @66, landing smoke 2130)? Does it look like a full burst or Wyvern's Fire?
5. Does clip 104 (3000) correspond to full burst or Wyvern's Fire, and what starts 3001?
6. Do the local tables `gun017` and `gun031` belong to unique Gunlances, and do their aura colours show?
7. Does the skill file change visually between levels 1, 2 and 3?
8. Do the 45-entry/42-entry ground debris files (`wp07_110/111`) show all rocks/water on every surface, or only some?
9. Is the empty slot on ID 3300 (G1020 R0) superseded by 3302, or does it appear in game?
