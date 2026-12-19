# Light Bowgun (wp13, folder wp/lbg) vanilla effect map

**Shared with the Heavy Bowgun.** Every Light Bowgun clip calls the Heavy Bowgun's table, `wp/hbg/epv/hm_wbc.epv3`, and the same `wp/wbc/` files. Change one and both bowguns change. [measured]

- Main table: `wp/hbg/epv/hm_wbc.epv3` (19 groups, 82 records). No class table and no alternate class table exist for the Light Bowgun (section 8 is empty). [measured]
- Light Bowgun clips call only 3 of the 82 records: 3000 (23 clips), 3005 (clip 185) and 2101 (clip 200). 79 records have no Light Bowgun clip link; some are called by Heavy Bowgun clips, some by shells, and some by nothing known. [measured]
- Shells: the Light Bowgun has no shell folder of its own. Its shots use `hm/wp/wp12/shell/data` together with the Heavy Bowgun; only `lbg_gatling_*` there is Light Bowgun-only. [measured]
- 46 `wbc_*` files are referenced by the shared table; `wbc_901` is reached only through an action in `wbc_063`. [measured]
- Four local weapon tables exist: `bs_lbg006`, `bs_lbg007`, `lbg015` and `lbg026`. [measured]
- The full ammo/shell table and the detailed `wbc` file descriptions are on the Heavy Bowgun page too; this page lists them for the Light Bowgun. [How to read this](README.md)

## What you most likely want to change

Links are [measured] where a record, shell or clip is named. "Code" means no clip or shell link was found, so what fires it is [inferred]. Ammo names come from the shared shells in the wp12 folder.

| Effect you see | Record (group/record) | efx | Trigger | Tag |
|---|---|---|---|---|
| Muzzle flash, normal and most ammo | 2000/0, 2-6, 10, 14 | `wbc_050`, mask 0x1 | code | [inferred] per-ammo use |
| Muzzle flash, spread | 2000/1 | `wbc_050`, mask 0x2000 | code | [inferred] wide spark cone |
| Muzzle smoke tint, recover / demon / armor | 2000/11, 12, 13 | `wbc_050`, masks 0x400 / 0x800 / 0x1000 | code | [inferred] from colour and ammo order |
| Bullet glow and smoke trail, most ammo | 2001/0, 1 | `wbc_006` | shared shell Body | [measured] |
| Pellet trail, spread | 2001/5 | `wbc_006`, mask 0x2 | shared shell Body | [measured] |
| Bullet hitting ground / wall | 2100/0-3 / 2100/100-103 | `wbc_100`-`103` / `wbc_104`-`107` | shared shell GroundHit / WallHit | [measured] |
| Sticky and cluster bomblet explosion | 2002/3 | `wbc_005` | shared hit shells | [measured] |
| Cluster bomb main impact | 2002/2 | `wbc_003` | shared mortar shells, all three hit slots | [measured] |
| Slicing burst | 2002/4 | `wbc_010` | `hbg_slice_hit` | [measured] |
| Charge, then big blast | 2002/0, then 2002/1 | `wbc_000`, `wbc_001` | code | [inferred] inward charge, then blast with screen blur |
| Wyvernheart-style tracer / muzzle loop | 2003/0 / 1010/0 | `wbc_009` / `wbc_052` | shared `lbg_gatling_*`? / call 3001 | [inferred]; LBG-only gatling shells point to a missing table |
| Ejected cartridge | 1000/0 (call 3000) | `wbc_051` | Light Bowgun clips | [measured] |
| Three-level gun aura | 0/0-2 (call 5950) | `wbc_skill_000` | code | [inferred] entry names `lv1`, `lv2`, `lv3` |
| Wyvernblast set-bomb blasts | `gm018_016` records, `cm/cm_all/quest/cm_bom_*` | not `wbc` | shared set-bomb shells | [measured] links; LBG use [inferred] |

## Call map

### Called by Light Bowgun clips [measured; move column inferred]

| Call ID | Group/record | Bone | efx | Light Bowgun clips@frame | Move |
|---|---|---|---|---|---|
| 3000 | 1000 R0 (id0) | 47 | `wp/wbc/wbc_051` | 23 clips, all @2: 82 85 88 91 92 93 122 125 128 130 131 170 172 183 185 187 189 191 193 235 238 241 244 | a shot; one cartridge per call [inferred from the mesh] |
| 3005 | 1010 R4 (id5) | -1 | `wp/wbc/wbc_050`, mask 0x40000000 | 185@2 | bigger muzzle look on the same clip as 3000; special or charged shot [inferred] |
| 2101 | 1101 R0 (id0) | 30, pos (0, -100, 50) | `cm/cm_hm/ground/cm_hm_thump_000` | 200@25 | unknown; shared ground thump |

### IDs in the shared table that no Light Bowgun clip calls [measured; use inferred]

| Call ID | Group/record | Bone | efx | Likely use |
|---|---|---|---|---|
| 3001 | 1010 R0 | -1 | `wbc_052`, mask 0x1 | gatling muzzle loop |
| 3002 | 1010 R1 | -1 | `wbc_061` | barrel smoke after firing |
| 3003 | 1010 R2 | 47 | `wbc_053` | cartridge stream |
| 3004 | 1010 R3 | 12 | `wbc_060` | small puff |
| 3006 | 1010 R5 (id4) | 47 | `wbc_062` | large round on the gun |
| 3007 | 1010 R6 (id6) | 12 | `wbc_063` | large case thrown off; ground action plays `wbc_901` |
| 3008, 3009 | 1010 R7, R8 | 47, 12 | `wbc_062`, `wbc_063` | same as 3006 and 3007; one ID each |
| 3050 | 1011 R0 (id5) | -1 | `wbc_050`, mask 0x1 | normal muzzle flash; unknown trigger |
| 3300 | 1020 R0 | -1 | `wbc_057`, mask 0x2 | larger clutch-claw muzzle |
| 3301 | 1020 R1 | -1 | `wbc_059`, mask 0x1 | clutch-claw gatling hit |
| 3302 | 1020 R2 | -1 | `wbc_057`, mask 0x1 | smaller clutch-claw muzzle |
| 3303 | 1020 R3, R4 | -1 | `wbc_059`, masks 0x2 / 0x4 | clutch-claw finish hit. One ID, two records |
| 3100 | 1100 R0 | 0 | `wbc_110` | ground burst under the hunter |
| 3150 | 1102 R0 | -1 | `wbc_120` | small dust |
| 5950 | 0 R0, R1, R2 | 200 | `wbc_skill_000`, masks 1 / 2 / 4 | gun aura levels 1-3. One ID, three records |

### Records with ID 0 (started by group and record) [measured; use inferred]

| Group/record ids | Bone, offset | efx | Note |
|---|---|---|---|
| 2000/0-14, 100 | 200 | `wbc_050` | muzzle flash per ammo; id100 mask 0x100000 (wyvernsnipe look) |
| 2001/0, 1, 2 | -1, z -8 / -8 / -37 | `wbc_006` | bullet glow and trail |
| 2001/3 (id4) | -1, z -8 | `wbc_008` | bomblet trail |
| 2001/4 (id3) | -1, z -8 | `wbc_007` | cluster bomb trail |
| 2001/5 | -1, z -8 | `wbc_006`, mask 0x2 | spread pellet |
| 2001/6 (id10) | -1 | `wbc_002` | no shell uses it: lodged burning fuse? |
| 2001/7, 8 (id11, 12) | -1 | `wbc_011`, `wbc_012` | casings, held then falling |
| 2001/9-11 (id50, 51, 55) | -1, z -8 | `wbc_004`, masks 0x1 / 0x1 / 0x2 | unused glowing projectile |
| 2002/0, 1 | 200 | `wbc_000`, `wbc_001` | charge and big blast |
| 2002/2-5 | -1 | `wbc_003`, `005`, `010`, `056` | impacts; 2002/5 sets slot 1 = 95,127,159 and slot 2 = 121,172,212 |
| 2003/0 (id0) | -1, z 24 | `wbc_009` | wyvernheart-style tracer |
| 2003/1 (id59) | -1, z -8 | `wbc_004`, mask 0x4 | model glow only |
| 2003/2, 3 (id100, 101) | -1, z -1 / 0 | `wbc_054`, `wbc_055` | snipe trail, lodged hit |
| 2003/4-6 (id110-112) | -1 | `wbc_013`, `014`, `015` | explosions 1-3; slot 1 = 255,112,51 / 254,90,36 / 255,91,51, slot 2 on 111-112 = 253,37,0 / 255,91,51 |
| 2010/0, 1 | -1 | `wbc_020`, masks 0x1 / 0x2 | long steady light beams; unknown |
| 2020/0, 1 | -1 | `wbc_050`, masks 0x200000 / 0x4000 | two more muzzle looks |
| 2021/0, 1 | -1, z -1 / 0 | `wbc_070`, `wbc_058` | blue-core projectile; `ex_snipe` body |
| 2022/0, 1 | -1 | `wbc_017`, `wbc_018` | `ex_snipe` crit/fail; super/weak hit |
| 2023/0 | -1 | `wbc_016` | `ex_snipe` hit effect |
| 2100/0-3, 100-103 | -1 | `wbc_100`-`107` | ground and wall hits |
| 50/0, 1 | 200, z -50 / 0 | `cm/cm_hm/ground/cm_hm_drop_001`, `_000` | shared ground drop dust |

## Moves and clips

The move graph has no connector clips for this weapon. It gives the following move nodes and action names without clip numbers. [measured]

| Node | Japanese name | English | Action |
|---|---|---|---|
| 0 | 納刀ジャンプ | sheathed jump | 1006 (group unknown) |
| 1 | ジャンプ攻撃リロード | jump attack reload | 81 `JUMP_ATTACK_RELOAD` |
| 2 | 納刀スライディング | sheathed slide | 1009 (group unknown) |
| 3 | スライディング抜刀リロード | slide draw-reload | 114 `SLIDING_WP_ON` |
| 4 | 待機 | idle | 1000 (group unknown) |
| 5 | ジャンプ攻撃 | jump attack | 14 `JUMP_SP_ON` |
| 6 | スライディング抜刀 | slide draw | 115 `SLIDING_SP_ON` |
| 7 | 納刀ジャンプ | sheathed jump | 1008 (group unknown) |
| 8 | ジャンプ攻撃リロード | jump attack reload | 97 `JUMP_SHOOT` |
| 9 | 壁落下ジャンプ（攻撃前） | wall-drop jump (before attack) | 1010 (group unknown) |

Light Bowgun clips that call an effect:

| Clips | Length (frames) | What fires [measured] |
|---|---|---|
| 82, 235 | 11 | 3000 cartridge @2 |
| 88, 183, 187, 191, 241 | 29 | 3000 @2 |
| 92 | 33 | 3000 @2 |
| 85, 122, 238 | 43 | 3000 @2 |
| 91, 125, 244 | 57 | 3000 @2 |
| 93, 130 | 75 | 3000 @2 |
| 170 | 85 | 3000 @2 |
| 172 | 111 | 3000 @2 |
| 128 | 127 | 3000 @2 |
| 131 | 133 | 3000 @2 |
| 185, 189, 193 | 161 | 3000 @2; clip 185 also calls 3005 @2 |
| 200 | 89 | 2101 shared ground thump @25 |

Calls in Light Bowgun clips that have **no row in `hm_wbc.epv3`** (they start nothing from this table): 1000, 1002, 1010, 1012, 1022, 1023, 1050, 1060, 1100, 1230, 7231, 7234, 7235. [measured]

## Shells

The class has no shell folder of its own. Everything below is read from `hm/wp/wp12/shell/data`, shared with the Heavy Bowgun; the full ammo table is on the Heavy Bowgun page. Slot numbers are record **ids**, not row numbers. [measured]

| Shell | Slot | efx |
|---|---|---|
| `lbg_gatling_s`, `lbg_gatling_m`, `lbg_gatling_l`, `lbg_gatling_last` | `lbg024_shell` groups 2000-2003, records 0-3 | table `lbg024_shell` is missing from the unpacked files, so the target efx cannot be read |
| `hbg_40_setbomb`, `hbg_84_setbomb_from_shot` | Body `gm018_016` 2000/0; Ground and Wall `hm_wbc` 2100/0 | `gm/gm018/gm018_016/gm018_016_00`; `wbc_100` |
| `hbg_83_setbombshot` | Body `gm018_016` 2004/0; Ground 2100/0; Wall 2100/100 | `gm018_016_02`; `wbc_100`; `wbc_104` |
| `hbg_set_bomb_hit_1-4`, `hbg_counter_bomb_hit_1-4` | Body `gm018_016` 2001/0, 1, 2, 2 | `cm/cm_all/quest/cm_bom_000`, `_001`, `_002`, `_002` |
| All other `hbg_*` ammo and hit shells | `hm_wbc` slots | the same records as in the Call map (`2001/*`, `2100/*`, etc.) |

"Set bomb" is probably wyvernblast, the Light Bowgun special; the files sit in the wp12 folder but the naming is not proof. [inferred] The `gm018_016` table sets slot 1 to 255,112,51 (id 0), 244,98,49 (id 1) and 244,99,51 (id 2) on the `cm_bom` blasts. [measured]

## Effect files

Contents, entry counts, colours, joints and lifetimes are [measured]. "Looks like", the mask-to-look pairing and the terrain pick are [inferred]. Life is appear/keep/vanish in frames. Texture names are `uvs` sheets under `cm/`. "Forever" entries stay until the caller stops them.

### Muzzle, gun and casings

- **`wbc_050`** (muzzle flash, 56 entries, 8 subselect lists): sprites, spark ribbons, refraction and point lights from `cm_smoke_900`, `cm_spark_900`, `cm_fire_901` and `cm_light_000`; 37 billboards, 12 ribbons, 6 PT, 1 dummy. Looks:
  - 0x1 normal: orange star flash `n_muzzle`, streak `line0`, sparks, heat haze, grey smoke and light; 255,171,125 entry fire colour.
  - 0x2000 spread: thin spark lines `13_s_line`, flashes, haze, long smoke.
  - 0x400 / 0x800 / 0x1000 tinted: like normal plus `light_smoke0` and `af_smoke0` reading slot 1.
  - 0x100000 (id100): fireball, flash, smoke and sparks in 255,91,51, `20_black` reads slot 1 but none is set.
  - 0x200000 blue-violet fire (176,173,253) and blue smoke 95,138,255; 0x4000 flash, sparks and long smoke; 0x40000000 largest flash with streak.
- **`wbc_051`** (one cartridge): mesh `md_cm_cartridge00` with ground collision and a smoke sprite `cm_smoke_900#0`; actions `ground` → `cm/cm_all/ground/cm_act_900`, `smoke_act` → `smk0`; `Emitter` forever. [measured]
- **`wbc_052`** (endless muzzle fire): 5 entries (flash, streak, smoke, light), `light` forever, all orange entry colours; slot 1 named but nothing set. [measured]
- **`wbc_053`** (cartridge stream): 3 entries, two cartridge emitters using `md_cm_cartridge00` plus `cm_etc_000#0`, one billboard; same two actions as `wbc_051`; `Emitter` forever; brass tint 255,177,68. [measured]
- **`wbc_060`** (small puff): 4 smoke sprites (`smoke_af`, `tubu`, `smoke_in`, `dis`) on `cm_smoke_900`/`cm_fire_901#8`. [measured]
- **`wbc_061`** (barrel smoke): 6 entries, smoke ribbon and puffs, a few sparks; no forever. [measured]
- **`wbc_062`** (large round mesh): one mesh `md_wbc_001` on joint 47, `Emitter` forever. [measured]
- **`wbc_063`** (large case thrown off): one mesh `md_wbc_001`; action `ground` → `wp/wbc/wbc_901`; `Emitter` forever. [measured]
- **`wbc_059`** (clutch-claw hit, 3 records): 14 entries; mask 0x1 is only an emitter that starts five small sparks and flashes by action `Action`; 0x2 is the large hit with radial blur; 0x4 is the same without blur; slots name `Filter`. [measured]
- **`wbc_057`** (clutch-claw muzzle): 16 entries, 12 billboards, 2 PT, 2 ribbons; joints -1 and 47; 0x2 large flash, haze, long smoke, light 255,175,119; 0x1 small flash and streak. [measured]

### Bullets, trails and shells

- **`wbc_000`** (charge): 15 entries, mostly billboards and two ribbons; five EXTERN tables; orange and blue-violet entries (125,126,254 / 253,209,180); `Extern2` and `Extern1` forever; three entries read slot 1, unset by the table. [measured]
- **`wbc_001`** (big blast): 20 entries, 14 billboards, 3 ribbons, 2 PT, 1 dummy; joints -1 and 47; radial blur screen filter `fil` (MASTERONLY), smoke, sparks, light; orange entry colours; no forever. [measured]
- **`wbc_002`** (unused lodged fuse?): 9 entries, 6 billboards and 3 ribbons, `INV_heat` forever; orange smoke/spark set. [measured]
- **`wbc_003`** (cluster impact): 32 entries, 21 billboards, 4 plane, 3 mesh, 2 PT, 1 dummy, 1 ribbon; joints -1 and 0; dust, dirt, snow, ice and water splashes with scorch decals; 6 terrain lists; mesh `md_wbc_000`; `cm_hahen_900/901`, `md_cm_wave002`. [measured]
- **`wbc_004`** (unused glowing projectile): 9 entries; `PaE` (model glow, `PARENTEMISSIVE`, 255,199,169), `P_trail`, `L_bl001` forever; masks 0x2 and 0x4 keep only `PaE`; mesh `md_cm_etc000`; other colours 226,173,111 and 254,221,207. [measured]
- **`wbc_005`** (sticky and bomblet explosion): 11 entries (9 billboards, 2 PT); fireball, black core, smoke, embers, refraction, light and scorch decal; orange from entries; no slots set. [measured]
- **`wbc_006`** (standard bullet): 5 entries, 4 billboards and 1 ribbon `P_trail` (156,150,148, life 0/10/70), all played directly; `L_bl00` and `L_bl0` are forever; masks 0x1 / 0x2 select the two long-lived or the two short glows. [measured]
- **`wbc_007`** (cluster bomb trail): 5 billboards, warm glows and smoke (254,200,136 / 254,188,153). [measured]
- **`wbc_008`** (bomblet): 1 grey billboard `L_bl01` on `cm_smoke_900#3`. [measured]
- **`wbc_009`** (wyvernheart-style tracer): 2 ribbons; `R_line` (254,159,117) forever; white smoke ribbon. [measured]
- **`wbc_010`** (slicing): 12 entries; action `ACT_PT` starts everything except the timer; mesh `md_cm_ice000_000` shards, white/blue sparks, red spark ribbons, light, refraction; slots `light`, `GPUP_red`, `flash`/`spark` named; `MOD_hahen` forever. [measured]
- **`wbc_011`** (casings held) / **`wbc_012`** (casings thrown): 3 mesh entries each, `md_wbc_000`, all `case01-03` forever; `wbc_012` adds ground collision and action `Action` → `cm_act_900`. [measured]
- **`wbc_013`** / **`wbc_014`** / **`wbc_015`** (explosions 1-3): 10 / 13 / 13 entries, action `ACT_HIGH` starts the visible set from a timer `HIGH_PT`; fire in 255,91,51; 014 adds `g_plume02` and `impbom01`; 015 adds `g_plume020`, `impbom02`, `impbom010`; slot 1 named `0_light`, `0_black` in 014/015 reads slot 1. [measured]
- **`wbc_016`** (ex_snipe hit): 9 entries; glow, ring mesh `md_cm_etc000`, three refraction layers, smoke reading slot 1; `0_light` reads a slot; all play directly. [measured]
- **`wbc_017`** (crit / fail): 8 entries; action `ACT_HIGH` starts spark lines (253,160,137), flash, smoke, refraction, light; `HIGH_PT` timer runs on call. [measured]
- **`wbc_018`** (super / weak hit): 10 entries; two actions `MAIN_ACT` and `ACT_HIGH0`; 100x2 spark lines, brighter flash, smoke trails and rock mesh `md_cm_swap000` (`hahen`); timer `HIGH_PT`. [measured]
- **`wbc_020`** (unknown beams): 10 entries, 8 ribbons and 2 PT, every one forever; wide ribbons `P_grad01-06` (length 575), lines, light and decal; all read colour slot 9 which this table never sets. [measured]
- **`wbc_054`** (snipe flight trail): 6 entries, 3 billboards and 3 ribbons; `P_trail_wave`, `P_trail_core`, `P_fire` (255,102,51), glow and sparks; no forever. [measured]
- **`wbc_055`** (lodged snipe round): 8 entries; `LIGHT` forever, orange sparks and smoke, `IMP_flash`; slot 1 named `LIGHT` but unset. [measured]
- **`wbc_056`** (exhaust hit): 10 entries; action `ACT_HIGH`; joints -1 and 2; blue-grey puff with slot 1 = 95,127,159 and slot 2 = 121,172,212 from the table; `epvcolor_0` on `0_GPUP`. [measured]
- **`wbc_058`** (ex_snipe body): 7 entries; `LIGHT` (231,190,254) forever, sparks and smoke. [measured]
- **`wbc_070`** (unused blue-core projectile): 5 entries, 4 ribbons and 1 billboard; blue ribbon `R_line` 87,107,253 forever, warm smoke ribbon and sparks. [measured]

### Ground, wall and debris

- **`wbc_100`-`107`** (shared bullet hits): 100 normal ground, 101 heavy round, 102 gatling, 103 snipe for ground; 104-107 the same order for walls. 66 / 50 / 47 / 66 / 55 / 44 / 44 / 56 entries; dust, dirt, stone, wood, leaf, snow, ice, water and lava splashes, sparks, decals; textures `md_cm_dirt000`, `md_cm_stone000`, `md_cm_leaf000`, `md_cm_wood000`, `cm_liquid_900`, `cm_hahen_900/901`, `cm_smoke_900`, `cm_spark_900`; each file holds many terrain lists sharing slots 6-8 which the table does not set. [measured]
- **`wbc_110`** (ground burst): 42 entries; action `Action` → `m_decal`; 31 billboards, 6 mesh, 3 plane, 1 emitter, 1 PT; dirt, stones, leaves, water rings and smoke; `md_cm_dirt000`, `md_cm_wood000`, `md_cm_leaf000`, `md_cm_stone000`, `md_cm_scatter000_000`; slot 1 = `m_decal`. [measured]
- **`wbc_120`** (small dust): 3 billboards `sn_dirt`, `sn_smk`, `sn_smk0` on `cm_hahen_900#0` and `cm_smoke_900#3`. [measured]
- **`wbc_901`** (large case landing): only reached through the `ground` action of `wbc_063`; casing mesh `md_wbc_001` plus ground debris; no table record points at it directly. [measured]

### Aura

- **`wbc_skill_000`** (gun aura): 21 entries, 12 ribbons, 5 billboards, 2 meshes `md_wp11_000`, 2 model-glow dummies; joints -1 and 200. Masks 1 / 2 / 4 select level 1 / 2 / 3. Blue-violet entries (62,96,243 / 106,164,250), flame ribbons and glow mesh; mesh entries read `epv_color_slot1`/`epv_color_slot2`, other entries read `epvcolor_0`; the table sets no slot, so they stay the defaults. Burst only, nothing forever. [measured]

## Special tables and weapons

The Light Bowgun has no class table and no alternate class table. Four local tables exist in `wp/lbg/*/epv` and `wp/bgn_ex/epv`; no Light Bowgun clip or shell points into them, so when they play is unknown. `[measured]`

| Local table | Records | What it adds |
|---|---|---|
| `bs_lbg006` | G100 R0: `wp/bgn_ex/bgn_ex_000`, slot 1 = 180,0,0 (red) | shared gun-part glow file; same file as `bs_hbg006` |
| `bs_lbg007` | G100 R0: `wp/bgn_ex/bgn_ex_000`, slot 1 = 9,219,67 (green) | same file, green |
| `lbg015` | G100 R0: `wp/lbg/lbg015/lbg015_000`, slot 1 = 180,0,0; G900/G901 R0: `lbg015_900` | glow on one weapon; 900 is the shared secondary effect |
| `lbg026` | G2000 R0-8 → `lbg026_000`; G2010 R0-8 → `lbg026_001`; G2900 R0-8 → `lbg026_040` | nine-colour palette on slot 1 for each of three groups |

- `lbg026` palette for records 0-8 in every group: 254,44,40 / 56,83,255 / 179,248,255 / 8,223,199 / 181,92,242 / 85,66,250 / 254,181,75 / 13,141,194 / 242,97,51. The same nine colours are used by `gun031`, `caxe032` and `hbg025`. Probably one per element or status. [measured colours; use inferred]
- `bs_lbg006` and `bs_lbg007` point at the same `bgn_ex_000` file as the Heavy Bowgun parts, so editing that file changes both bowguns. [measured]
- The local-table effect files (`bgn_ex_000`, `lbg015_*`, `lbg026_*`) are not part of the shared `wbc` table listing. [measured]

## Traps and modding notes

1. **Every edit here also hits the Heavy Bowgun.** Table, `wbc` files and the wp12 shell folder are shared, so there is no way to change only one bowgun through the main table. [measured]
2. **`wbc_006` is nearly every bullet.** Recolouring it changes normal, pierce, spread, sticky, slicing, elemental and status rounds of both bowguns. To split one ammo type, point its shell at another record. [measured links; split untested]
3. **`wbc_050` holds all muzzle looks.** Find the mask first, then edit only that look's entries. A new entry left out of the subselect lists would play in every look. [inferred]
4. **Dead colour slots.** Poison, paralysis and sleep muzzle colours (`2000/7-9`), slot 1 on the explosion-1 record (110) and slot 2 on explosions 2 and 3 are set but no playing entry reads them. Recolour the entries instead. [inferred from masks and slots]
5. **Mask bits live in two shorts.** For records `2000/100`, `1010/4` and `2020/0` the mask is in the second short of the EFXSubIndex pair (`0x100000`, `0x40000000`, `0x200000`). A plain single-word reader shows them as bit 0 and would play the wrong look. [measured]
6. **Sticky and cluster bomblets share `2002/3` (`wbc_005`).** One edit changes both explosions. [measured]
7. **Record id is not the row number.** In group `2001`, id 4 is row 3 and id 3 is row 4; in `2003` id 59 is row 1; in `2100` id 100 is row 4. Shells and calls use the id. [measured]
8. **One ID can start several records.** 3303 has two and 5950 has three. Adding a clip call to them may start all of them. [measured; result untested]
9. **Action-only files.** `wbc_010`, `013`, `014`, `015`, `017`, `018`, `056`, `059`, `110` and the ground/smoke actions in `051`, `053`, `012` and `063` need their action or timer entry left in place, or the visible part stays off. [measured]
10. **Forever entries** are in `wbc_000`, `002`, `004`, `006`, `009`, `011`, `012`, `020`, `051`, `052`, `053`, `055`, `058`, `062`, `063` and `070`. Moving one to a clip call may leave it running. [measured; result untested]
11. **Terrain files** (`wbc_003`, `100`-`107`, `110`, `901`) hold many terrain lists per file; change every list or the edit shows on some ground only. [inferred]
12. **Unused-in-LBG IDs.** Light Bowgun clips call 13 IDs that have no row in `hm_wbc.epv3` (see Moves and clips); putting a row there would make those clips start the new record. [measured; effect untested]

## Unknown / to test in game

1. Is `2002/0` the charge and `2002/1` the big blast, and which ammo fires them on the Light Bowgun?
2. Which ammo uses each group `2000` record (0-14, 100)? Give ids 0-14 clearly different looks and fire each type.
3. Do the poison, paralysis and sleep muzzle colours really not show?
4. What are `wbc_020` (long beams with slot 9), `wbc_004` and `wbc_070`? No shell or clip uses them.
5. What starts the three-level aura (call 5950), and which colour does it take with its slots unset?
6. Which Light Bowgun ammo uses the `lbg_gatling_*` shells, and what table does `lbg024_shell` reference?
7. Are clips 335-337 or the `hbg_em_stick_*` clutch-claw shells used by the Light Bowgun?
8. What are the Light Bowgun's own clips 185 (the only one with 3005) and 200 (ground thump at frame 25)?
9. When do local records 100 and 900/901 (`lbg015`) and 2000/2010/2900 (`lbg026`) play?
10. Does the shared bullet-hit set (`wbc_100`-`107`) show every terrain splash on every surface?
11. What does the cluster shell's undecoded DelaySet slot call?
12. Is `2001/6` (id10, `wbc_002`) really a burning fuse, and what are the casings `wbc_011` / `012` used by?
