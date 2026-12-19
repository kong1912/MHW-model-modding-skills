# Bow (wp11, folder wp/bow) vanilla effect map

[How to read this](README.md)

- Main call table: `wp/bow/epv/hm_wp11.epv3` (23 groups, 86 records). It is the only class table. `[measured]`
- Record starters: 16 by clips, 70 by no clip (59 of those have call ID 0), and many by shells. `[measured]`
- No clip means game code starts it, or nothing does. A record with ID 0 is started by group/record number (often from a shell or code).
- Three weapons use local tables: `bow018`, `bow024`, `bow030`. `[measured]`
- Almost all visible effects are charge/arrow auras and coating/explosion effects tied to shells or ID 0; only ten clips call the table directly. `[measured]`

**Bones used here**

| Bone | Where it appears | Tag |
|---|---|---|
| 30 | charge-shot records 3002 and 3011, plus ground dust 2110-2114 | `[measured]`; weapon bone `[inferred]` from bow trail entries |
| 47 | claw/swing records 3300-3302 on the bow/arm side, and dust 2104-2106 | `[measured]` |
| 0 | bow spark file 3003 (`wp11_060`) and dust 2103 | `[measured]` |
| 7 | arm spark file `wp11_022` (3010) | `[measured]` |
| 2 | step dust 3100 and 3101 | `[measured]` |
| 20 | ground dust 3110 | `[measured]` |
| 200, 201 | drop dust (`G50`) | `[measured]` |
| -1 | plays at the effect or shell position (most records) | `[measured]` |

## What you most likely want to change

| Effect you see | Record | File | Started by | Tag |
|---|---|---|---|---|
| Red aura around the hunter/bow | G2000 R0-R2, ID 0 | `wp/bow/wp11/wp11_000` / `_001` / `_002` | no clip | code/shell `[inferred]` |
| Red weapon/arm charge glow (three variants) | G2001 R0-R2, ID 0 | `wp11_004` / `_005` / `_006` | no clip | code `[inferred]` |
| Arrow flight glow and smoke | G2020 R0/R1, ID 0; G2022 R0, ID 0 | `wp11_010` / `_011`; `wp11_014` | no clip; `wp11_014` also by ordinary and `bow_exSlinger_arrow` shell Body | `[measured]` |
| Arrow impact with six colour variants | G2021 R0-R5, ID 0 | `wp11_012` | no clip | colour slots on `s1` `[measured]` |
| Power shot ("gosya") / normal arrow impact flame | shells `bow_00_quick_0`, `bow_01_normal_*`, `bow_02_gosya_*` | `wp11_014`, `wp11_100`, shared `cm_slinghit_000/001` | shell Body/GroundHit/WallHit | `[measured]` |
| Charged "konshin" shot big flame and shock | shells `bow_04_konshin_*` | `wp11_015`, `wp11_018`, `wp11_102`, `wp11_103` | shell Body/GroundHit/WallHit/ObjectHit | `[measured]` |
| Arc shot ("kyokusya") falling projectiles | `bow_03_kyokusya_1..4` have no effect slots | none | shell | `[measured]` |
| Slinger boosted arrow / twin shot | shells `bow_exSlinger*` | `wp11_021`, `wp11_018`, `wp11_102`, `wp11_103` | shell | `[measured]` |
| Red claw/close-combat slash | G1033 R0-R2, IDs 3300-3302 | `wp11_020` + `cm_claw_wp_000` | clip 335 | call `[measured]` |
| Ground dust while dodging/stepping | G1100, IDs 2103-2106, 2110-2114, 3100-3102, 3110 | `cm_hm_touch_000/001/003` (3102 is empty) | clips 110, 111, 112, 114, 136, 160, 161, 162; no clip | `[measured]` |
| Weapon skill (three levels) | G0 R0-R2, ID 5950 | `wp/bow/wp11/wp11_skill_000` | no clip | skill `[inferred]` from name |
| Local weapon effects | `bow018`, `bow024`, `bow030` | `wp/bow/bow0xx/...` | unknown | local tables `[measured]` |

## Call map

All rows are `[measured]` for ID, record, bone, position, file and clip; the move note is `[inferred]` unless stated.

### Calls with a clip ID or a non-zero ID

| ID | Record | Bone | Position | File | Clip @ frame | Move |
|---|---|---|---|---|---|---|
| 3002 | G1000 R0 | 30 | 0, 0, 0 | `wp/bow/wp11/wp11_054` | 161 @2, 162 @2 | charged shot: radial blur filter |
| 3003 | G1000 R1 | 0 | 0, 50, 0 | `wp11_060` | 160 @20 | charged shot: sparks |
| 3010 | G2007 R0 | -1 | 0, 0, 0 | `wp11_016` | 306 @20 | unknown; sparks/heat |
| 3010 | G1031 R0 | 7 | 19, 13, 0 | `wp11_022` | 306 @20 | same ID; second spark file on arm joint |
| 3011 | G1031 R1 | 30 | 0, 0, 0 | `wp11_050` | 306 @100 | unknown; smoke/flash |
| 3001 | G2007 R1 | -1 | 0, 0, 0 | `wp11_017` | no clip | unknown; big heat/spark effect |
| 3300 | G1033 R0 | 47 | 0, 0, -15 | `wp11_020` | 335 @50 | claw: slot 1 = 250,157,216, slot 2 = 255,51,71 |
| 3301 | G1033 R1 | 47 | 0, 0, 36 | `cm/cm_hm/etc/cm_claw_wp_000` | 335 @111 | claw second hit; slot 1 = 255,76,94 |
| 3302 | G1033 R2 | 47 | 0, 0, 0 | `wp11_020` | 335 @4 | claw start; slot 1 = 255,76,94, slot 2 = 255,51,71 |
| 3100 | G1100 R0 | 2 | 0, 20, -100 | `cm/cm_hm/ground/cm_hm_touch_003` | 161 @2 | step/landing dust |
| 3101 | G1100 R1 | 2 | 0, 20, -100 | `cm/cm_hm/ground/cm_hm_touch_003` | 162 @6 | step/landing dust |
| 3102 | G1100 R2 | -1 | 0, 0, 0 | (empty) | no clip | empty record |
| 2103 | G1100 R3 | 0 | 0, 50, 0 | `cm_hm_touch_003` | 160 @29 | dodge/position dust |
| 2104 | G1100 R4 | 47 | -230, 0, -50 | `cm_hm_touch_001` | 160 @36 | dust far to the side |
| 2105, 2106 | G1100 R5, R6 | 47 | 0, 0, 100 / 0, 0, 0 | `cm_hm_touch_001` / `_000` | no clip | code dust |
| 3110 | G1100 R7 | 20 | 0, 0, 0 | `cm_hm_touch_001` | 136 @10 | dust |
| 2110 | G1100 R8 | 30 | -60, 0, 100 | `cm_hm_touch_003` | 110 @12, 111 @12 | dust at the bow |
| 2111 | G1100 R9 | 30 | 200, 0, 0 | `cm_hm_touch_003` | 112 @12 | dust ahead of the bow |
| 2112 | G1100 R10 | 30 | -50, 0, -150 | `cm_hm_touch_003` | no clip | dust behind |
| 2113 | G1100 R11 | 30 | 10, 0, -100 | `cm_hm_touch_003` | 114 @22 | dust behind the bow |
| 2114 | G1100 R12 | 30 | -20, 0, 0 | `cm_hm_touch_003` | no clip | dust at the bow |
| 5950 | G0 R0 / R1 / R2 | -1 | 0, 0, 0 | `wp/bow/wp11/wp11_skill_000` | no clip | weapon skill level 1 / 2 / 3 |
| 5950 | G50 R0 | 200 | 0, 0, 0 | `cm/cm_hm/ground/cm_hm_drop_001` | no clip | drop dust |
| 5951 | G50 R1 | 201 | 0, 0, 0 | `cm/cm_hm/ground/cm_hm_drop_000` | no clip | drop dust |

### ID 0 records (started by group/record number from code or shells)

| Group | Records | File(s) | Slots | Likely role |
|---|---|---|---|---|
| G2000 | R0 / R1 / R2 | `wp11_000` / `_001` / `_002` | none | red aura family (mesh `md_wp11_000`, light, fire/smoke ribbons) |
| G2001 | R0 / R1 / R2 | `wp11_004` / `_005` / `_006` | none | red emissive on weapon/arm, inward aura, arm fire |
| G2002, G2003, G2004 | R0-R3 each | `wp11_050` (R0), `wp11_051` (R1), `wp11_052` (R2), `wp11_053` (R3) | none | impact haze/smoke/shockwave variants |
| G2005 | R0-R5 | `wp11_013` | R2 s2=255,222,54; R3 s2=60,38,255; R4 s2=210,180,255; R5 s2=71,26,0 | one red glow entry; four colour variants |
| G2006 | R0-R3 | `wp11_054` (R0), `wp11_055` (R1-R3) | none | radial blur + impact glow/smoke |
| G2008 | R0-R11 | `wp11_021` (+ `gm/gm000/gm000_xxx/gm000_xxx_10` on R1-R6, R8-R11) | R0 s1=165,165,165; R7 s1=255,121,64; R10 s1=255,80,80 | coating/ammo hit: 14 action sets (11 coating `AC_*` plus `Action`, `Action1`, `OBJ`) inside one 47-entry file |
| G2009 | R0 | `wp11_018` | s1=165,165,165 | orange sparks |
| G2010 | R0 | `wp11_065` | none | 10 forever ribbons/gradient glow (likely charge/aim) |
| G2020 | R0 / R1 | `wp11_010` / `wp11_011` | none | arrow trail smoke + bounce debris |
| G2021 | R0-R5 | `wp11_012` | R1 s1=255,100,100; R2 s1=255,233,164; R3 s1=75,51,116; R4 s1=77,83,83; R5 s1=192,126,91 | one impact file in six colours |
| G2022 | R0 | `wp11_014` | none | arrow glow ribbons (bone 0, pos 0, 0, 70) |
| G2023 | R0 / R1 | `wp11_015` / `wp11_018` | none | charged-shot flame / sparks on hit |
| G2100 | R0 | `wp11_120` | none | 47-entry ground impact with 9 surface action sets |
| G2100 | R1, R3 | `cm/cm_all/ground/cm_slinghit_000` (R1) / `cm_slinghit_001` (R3) + `wp11_100` | none | shell ground/wall hit flames |
| G2100 | R2 | `wp11_102` + `cm/cm_hm/ground/cm_hm_land_002` | none | shell ground hit (konshin/fire/multihit) |
| G2100 | R4 | `wp11_103` | none | shell wall hit |
| G2500 | R0 | `wp11_019` | none | mesh `gm018_030` arrow model with `ACT_BASE` entry |

### IDs the clips call but this table lacks

`[measured]`: 1000, 1001, 1010, 1011, 1012, 1020, 1021, 1022, 1023, 1050, 1100, 1101, 1102, 1230, 7231. For example 1022 is called by 2, 28, 110-112, 214-217; 1230 by 18, 19, 20, 176.

## Moves and clips

### Connector clips

None recorded for the Bow. `[measured]`

### Clips that fire effects (clip data `[measured]`, move names from the graph `[inferred]`)

| Clip | Length | Calls | Likely move and why |
|---|---|---|---|
| 110, 111, 112 | 87 each | 2110 (110, 111), 2111 (112) | unknown group; the three same-length clips each call one foot dust, likely a charged step family (graph has `CHARGE_STEP_FRONT/BACK/LEFT/RIGHT`) |
| 114 | 87 | 2113 @22 | same family, step back/right |
| 136 | 96 | 3110 @10 | unknown; dust at joint 20 |
| 160 | 209 | 3003 @20, 2103 @29, 2104 @36 | long shot/draw-like clip: sparks then two dust touches; the graph has `SHOOT_KONSHIN_READY`/air draw moves |
| 161, 162 | 101, 153 | 3002 @2 + 3100 @2 / 3101 @6 | charged shot: radial blur on the shot, plus step dust |
| 306 | 289 | 3010 @20 + 3010 @20 (G2007 R0 and G1031 R0), 3011 @100 | long special move: sparks at start, smoke/flash at frame 100 |
| 335 | 196 | 3302 @4, 3300 @50, 3301 @111 | claw/close-range combo: same pattern as Sword and Shield (claw file at the end) |

### Charge and shot notes

- **Charge steps.** The graph has four charge-step nodes (2, 3, 6, 7) using `CHARGE_STEP_FRONT/BACK/LEFT/RIGHT` (85-88). Clips 110, 111, 112, 114 are all 87 frames and call only ground dust; that matches four step directions. `[inferred]`
- **Draw/charge aura.** The red aura files `wp11_000`/`_001`/`_002` and arm glows `wp11_004`/`_005`/`_006` are all ID 0. The action list has `IDLE_TO_CHARGE`, `MOVE_TO_CHARGE`, `CHARGE_IDLE`, `CHARGE_WALK` (69-72) and the graph has an air-charge node (`AIR_CHARGE`, 101), so game code probably picks them by charge stage; the table does not name the stage. `[inferred]`
- **Power shot and arc shot.** Shell names use `gosya` (剛射, power shot) and `kyokusya` (曲射, arc shot). Arc-shot shells `bow_03_kyokusya_1..4` have **no effect slots**; the four splash children point at `[999, 0]` → none. `[measured]`
- **Konshin shot.** Among the ordinary arrow shells, `bow_04_konshin_*` is the only one with an `ObjectHit` slot (the exSlinger shells also have one), and it calls `wp11_015` and `wp11_018`. `[measured]`

## Shells

Merged rows; everything is `[measured]`. Slot `[group, record-index] → file` (the record-index is the `idN` shown in the call table, not the R number).

| Shells | Body | GroundHit | WallHit | ObjectHit |
|---|---|---|---|---|
| `bow_00_quick_0`, `bow_01_normal_1..4`, `bow_02_gosya_1..4`, `bow_02_wallrun_5`, `bow_05_wallclimb_3..4`, `bow_exSlinger_arrow` | `[2022, 0]` → `wp11_014` | `[2100, 1]` → `cm_slinghit_000` + `wp11_100` | `[2100, 11]` → `cm_slinghit_001` + `wp11_100` | — |
| `bow_04_konshin_1..4` | `[2023, 0]` → `wp11_015` | `[2100, 2]` → `wp11_102` + `cm_hm_land_002` | `[2100, 12]` → `wp11_103` | `[2023, 1]` → `wp11_018` |
| `bow_03_kyokusya_1..4` | no effect slots | — | — | — |
| `bow_03_kyokusyaChild_1..4` | `[999, 0]` → none | — | — | — |
| `bow_exSlinger`, `bow_exSlinger_fire` | `[2008, 0]` → `wp11_021` | — | — | `[2009, 0]` → `wp11_018` |
| `bow_exSlinger_MultiHit` | `[2008, 8]` → `wp11_021` + `gm000_118_10` | `[2100, 2]` → `wp11_102` + `cm_hm_land_002` | `[2100, 12]` → `wp11_103` | `[2023, 1]` → `wp11_018` |

Models: ordinary/quick/gosya/wallrun/wallclimb shells use `Assets/gm/gm018/gm018_030/mod/gm018_030`; konshin and exSlinger use `gm018_033`; kyokusya uses `gm018_031`. `bow_exSlinger_fire` lists child `slinger_04_hit`. `EmReflect` is `hm_wp11[?]` → None on every shell that lists it. `[measured]`

## Effect files

Contents are `[measured]`. Lifetimes are appear/keep/vanish; "forever" means no end frame.

### Charge / arrow aura

- **`wp11_000`** 4 entries: red `PE` emissive (225,74,74) forever, `MHLIGHT` point light forever (reads `decal_epv_color_slot`), `MOD_aura` mesh `md_wp11_000` forever, `R_aura` ribbon. Textures `cm_etc_000`, `cm_flow_009`, mesh `md_wp11_000`.
- **`wp11_001`, `wp11_002`** 16 entries each: `PE`, `bh_light` and `MOD_aura` run forever; the 3 action-only entries (`aura_chain1`, `aura100`, `aura_chain10`) hold additional aura chains. Pink/red palette (234,65,65 etc.), meshes `md_wp11_000` and `md_cm_etc000`, smoke/ribbons.
- **`wp11_004`, `wp11_005`, `wp11_006`** 7 entries each: weapon and arm emissives (`PLE_wp`, `PLE_arm`; two run forever in `_005`/`_006`, three in `_004`), `MOD_aura` mesh, `l_arm_fire`, inward aura, `inv_light`. Red (220,99,99 / 158,41,41). `_005` and `_006` look identical in the entry summary.
- **`wp11_065`** 10 entries, all forever: `Light` point light (slot), six gradient ribbons `P_grad01-06`, two line ribbons `P_line`/`P_line2`, and `decal`; textures `cm_light_000`, `cm_flow_009`; 8 ribbons use `epvcolor_0`. A persistent glowing aim/charge marker.
- **`wp11_013`** 1 entry: red billboard glow `guid_m00` (color 218,77,77, `cm_light_000#1`). Used by G2005 R0-R5.
- **`wp11_012`** 10 entries: white-blue smoke, sparks, one mesh `mod` (`md_wp11_000`), three `glow` billboards plus one `glow` ribbon (`glow04`), and `guid_m00` (slot). Textures `cm_fire_901`, `cm_light_000`, `cm_smoke_900`, `cm_flow_008`, `cm_flow_009`. Six colour variants come from G2021's slot 1.
- **`wp11_054`** 1 entry: `FIL_Radial`, a radial blur filter behavior; it reads `decal_epv_color_slot` and draws no particles. 2 records.
- **`wp11_060`** 5 entries: action `Action` → `Trg_ball_shovel0` plus spark ribbons (`cm_spark_900`, `cm_light_000`).

### Arrow trail, impact and fire

- **`wp11_014`** 2 ribbon entries `light10` and `light1`, both forever on joint 1, textures `cm_light_000#23` and `cm_flow_008`; white/alpha. 14 records (arrow flight and shell Body).
- **`wp11_010`** 5 entries: action `smoke` → `P_trail`; line/trail ribbons, mesh `MOD_iga` (model `gm018_032`), smoke. **`wp11_011`** 7 entries: action `Action` → `h_smoke`, action `Bounce` → `cm_slinghit_000`; `MOD_iga0` forever, stone mesh `md_cm_stone000`.
- **`wp11_015`** 10 entries: `P_trail_wave` ribbons, `MH_LIGHT` point light (slot), `line` smoke, `tubu` sparks, `hibana` loop sparks, `glow1`; orange fire palette. **`wp11_016`** 10 entries: `hibana`, `tubu`, `hinoko`, `light` billboards; orange sparks. **`wp11_017`** 15 entries: four forever (`Extern1`, `heat_ext`, `hibana_loop*`), externs, heat smoke (slot); bigger version of the spark/fire burst. **`wp11_018`** 6 entries: inward sparks, `hinoko00`, `fl`, two lines; reused on ObjectHit and as G2009.
- **`wp11_022`** 2 ribbons: `spark10`, `line_spark0` (`cm_spark_900`, `cm_light_000`).
- **`wp11_050`** 3 billboards: `dis0`, `fl0`, `smoke_af` (white haze/flash/smoke). **`wp11_051`** 4 entries (adds ribbon `Dis`), **`wp11_052`/`_053`** 5 entries (adds mesh `model_aura0`, `md_cm_etc000`); impact smoke/shockwave.
- **`wp11_055`** 6 entries: `Emitter` (slot), `Dis`, `smoke`, mesh `model_aura0`, `back_smoke`, `flash`.
- **`wp11_100`** 3 entries: `COM_bh_LIGHT` (slot), `line` ribbon, `tubu` sparks; **`wp11_102`** 6 entries: light, smoke, 3 spark billboards, `tubu` ribbon; **`wp11_103`** 6 entries: same set; **`wp11_120`** 47 entries, 9 action sets: `A_HGround`, `A_Water`, `A_MudWater`, `A_Mud`, `A_Wet`, `A_LGround`, `A_LAVA`, `A_SNOW`, `A_ICE`. Textures `cm_liquid_000/900`, `cm_smoke_900`, `cm_hahen_900`, `md_cm_dirt000`; ground decals use the decal slot.
- **`wp11_019`** 2 entries: `BASE_PT` + `ACT_BASE` → `MOD`, mesh `gm018_030`.

### Coating / special arrows and claw

- **`wp11_021`** 47 entries, 15 records. Action sets: `Action` → `gm000_111_10`, `Action1` → `P_trail_smoke`, `AC_ishi`, `AC_aka`, `AC_bakuha`, `AC_koke`, `AC_kurumi`, `AC_kessyou`, `AC_taimatsu`, `AC_kantsu`, `AC_dageki`, `AC_metsuryu`, `AC_suiryu`, `OBJ`. Contains shell meshes `gm000_000_shell` … `gm000_131_shell`, `GM_mod2001`, sparks, trails and smoke. Slots: `epv_color_slot2` on 10 entries (shell/explosion), `epvcolor_0` on 4 trail ribbons, `decal_epv_color_slot` on `MSO_fil`, `correctColorNo` on smoke/spark. This is the shared ammo/coating payload file.
- **`wp11_020`** 13 entries: 3 forever (`PLE_WPSUB2`, `PLE_WP`, `0_light100`), 7 action-only (`blue_anaml`, `WP_anml1`, `WP_niji0`, `WP_twink`, `WP_ring_niji`, `MO_twi_center`, `MO_glow`), red emissive and `ot036_900` texture (same family as Sword and Shield `wp01_002`). Used by G1033 R0/R2.
- **`wp11_skill_000`** 21 entries, selectable by level: bit 1 → 5 entries, bit 2 → 9, bit 4 → 11. Joints 1 and 302; purple/blue (83,82,224; 62,96,243; 106,164,250), two meshes `md_wp11_000`, spark/flame ribbons, smoke, two impact billboards. Same layout as the Sword and Shield skill file.

## Special tables and weapons

No alternate class table exists (section 8 is empty). `[measured]`

### Local table `bow018`

G100 R0 → `bow018_000` with slot 1 = 180,0,0; G900 R0 → `bow018_900`. No clip calls these groups in the main table; trigger unknown. `[measured]`

### Local table `bow024`: nine colours

Records R0-R8 in each listed group play one file and differ only in slot 1: 244,50,46 · 56,83,255 · 138,167,177 · 14,163,146 · 181,92,242 · 85,66,250 · 254,181,75 · 13,141,194 · 242,97,51. Groups: G2001 → `bow024_010`, G2011 → `bow024_011`, G2901 → `bow024_050`. `[measured]`

### Local table `bow030`: two nine-colour palettes

| Palette | Colours (R0-R8) | Groups and files |
|---|---|---|
| A | 254,44,40 · 56,83,255 · 179,248,255 · 8,223,199 · 181,92,242 · 85,66,250 · 254,181,75 · 13,141,194 · 242,97,51 | G2000 → `_000`, G2010 → `_001`, G2200 → `_060`, G2900 → `_040` |
| B | 244,50,46 · 56,83,255 · 138,167,177 · 14,163,146 · 181,92,242 · 85,66,250 · 254,181,75 · 13,141,194 · 242,97,51 | G2001 → `_010`, G2011 → `_011`, G2901 → `_050` |

All R0-R8 in each group point at the same file for that group; only slot 1 changes. `[measured]` No clip calls these local groups; what starts them is unknown.

## Traps and modding notes

- **One class table for all bows.** Editing `hm_wp11.epv3` or a `wp11_*` file affects every bow except `bow018`, `bow024`, `bow030`. `[measured]`
- **Most effects are ID 0.** 59 records have call ID 0; clip-only edits cannot reach them. Find them by group/record in code or shell slots. `[measured]`
- **One file, many groups.** `wp11_021` is used by G2008 R0-R11 and three exSlinger shells; changes to it hit every coating and boosted arrow. `[measured]`
- **Arc shot has no effects.** `bow_03_kyokusya_1..4` has no effect slots and the child shells map to none; adding a hit effect to arc shot requires new shell slots. `[measured]`
- **Six-colour impact via slot.** G2021 R1-R5 set slot 1 on `wp11_012`; the base G2021 R0 leaves it empty. Editing only the file changes all six; editing slots changes one colour at a time. `[measured]`
- **Forever entries.** `wp11_000` (3), `wp11_001/002` (3 each), `wp11_004/005/006` (2-3), `wp11_011` (`MOD_iga0`), `wp11_012` (`mod`), `wp11_014` (both), `wp11_017` (4), `wp11_065` (all 10), and `wp11_020` (3) never end. They rely on the game stopping them. `[inferred]`
- **Radial blur is a filter.** `wp11_054` has only `FIL_Radial`; it does not draw by itself. `[measured]`
- **Colour slots with empty records.** `wp11_021` reads `epv_color_slot2` on 10 entries, but G2008's slots are slot 1 only; likely falls back to entry colour. `[inferred]` `[untested]`
- **Local `bow024`/`bow030` are palette swap tables.** Each record plays the same file with a different slot 1, so recolouring in the table changes the aura colour without touching the efx. `[measured]`

## Unknown / to test in game

1. Which charge levels or states select `wp11_000` / `_001` / `_002` and `wp11_004` / `_005` / `_006` (all ID 0)?
2. Do clips 110-114 correspond to the four charge steps?
3. Which move is clip 306 (the one calling 3010/3011)?
4. Does arc shot really show only the model and no impact effect?
5. What are the differences among G2002/G2003/G2004 (same four files, three groups)?
6. Which coating or slinger shot fires each `AC_*` action set inside `wp11_021`?
7. What starts `wp11_065` (all-forever gradient glow) and `wp11_019` (arrow model mesh)?
8. Do the `bow018`, `bow024` and `bow030` local groups respond to weapon-specific moves or only to a unique weapon?
9. Do entries with empty slot 1 fall back to their own colours on `wp11_021`?
