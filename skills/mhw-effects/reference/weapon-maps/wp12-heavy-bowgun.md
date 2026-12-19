# Heavy Bowgun (wp12, folder wp/hbg) vanilla effect map

**Shared with the Light Bowgun.** Both bowguns use the same call table, `wp/hbg/epv/hm_wbc.epv3`, the same `wp/wbc/` effect files and the same shells. Change one of them and you change both weapons. [measured]

- Main table: 19 groups, 82 records. 8 records are called by Heavy Bowgun clips, 32 are used by shells, and 42 have neither link here (game code, a Light Bowgun clip, or nothing). [measured]
- evwp table number (0x6C) is 0 on every Heavy Bowgun weapon and every `bs_hbg` part: there is no second class table. [measured]
- Shells live in `hm/wp/wp12/shell/data`. No shell outside wp12 names `hm_wbc`. [measured]
- One effect file can hold several looks. The record's `EFXSubIndex` mask picks one (see Effect files). [inferred: the mask bits match the file's subselect table types one for one]
- This page owns the ammo/shell table and the `wbc` file descriptions for both bowguns. [How to read this](README.md).

## What you most likely want to change

Links are [measured] where a shell or clip is named. "Code" means no clip or shell link was found, so what fires it is [inferred].

| Effect you see | Record (group/id) | efx | Trigger | Tag |
|---|---|---|---|---|
| Muzzle flash, normal shots | 2000/0, 2-10, 14 | wbc_050, mask 0x1 | code | [inferred] per-ammo use |
| Muzzle flash, spread | 2000/1 | wbc_050, mask 0x2000 | code | [inferred] wide spark cone, id matches |
| Muzzle smoke tint, recover / demon / armor | 2000/11, 12, 13 | wbc_050, masks 0x400/0x800/0x1000 | code | [inferred] from colour and ammo order |
| Bullet glow and smoke trail, most ammo | 2001/0, 1 | wbc_006 | shell Body | [measured] |
| Pellet trail, spread | 2001/5 | wbc_006, mask 0x2 | shell Body | [measured] |
| Bullet hitting ground / wall | 2100/0-3 / 2100/100-103 | wbc_100-103 / wbc_104-107 | shell GroundHit / WallHit | [measured] |
| Sticky explosion, cluster bomblet explosion | 2002/3 | wbc_005 | hit shells | [measured] |
| Cluster bomb main impact | 2002/2 | wbc_003 | mortar shells, all three hit slots | [measured] |
| Slicing burst | 2002/4 | wbc_010 | hbg_slice_hit | [measured] |
| Wyvern ammo charge, then blast | 2002/0, then 2002/1 | wbc_000, wbc_001 | code | [inferred] inward charge, then big blast with screen blur |
| Wyvernheart tracer | 2003/0 | wbc_009 | hbg_gatling, hbg_flame | [measured] |
| Wyvernheart muzzle fire | 1010/0 (call 3001) | wbc_052 | code | [inferred] looping muzzle flash |
| Wyvernsnipe flight trail | 2003/100 | wbc_054 | hbg_snipe Locus | [measured] |
| Wyvernsnipe lodged spark, then explosions 1-3 | 2003/101, then 110-112 | wbc_055, then wbc_013-015 | snipe_hit, then snipe_explode | [measured] |
| Ejected cartridge | 1000/0 (call 3000) | wbc_051 | clips | [measured] |
| Three-level gun aura | 0/0-2 (call 5950) | wbc_skill_000 | code | [inferred] entry names lv1, lv2, lv3 |

## Call map

### Called by Heavy Bowgun clips [measured; move column inferred]

| Call ID | Group/record | Bone | efx | Clips@frame | Move |
|---|---|---|---|---|---|
| 3000 | 1000 R0 | 47 | wbc_051 | @2 in 82 85 88 91 92 93 122 125 128 130 131 136 145 146 147 170 172 185 189 193; 244@12; 335@130; 336 x17 (2 to 101) | a shot: one cartridge per call [inferred from the mesh] |
| 3003 | 1010 R2 | 47 | wbc_053 | 235@0, 337@23 | wyvernheart fire, endless cartridge stream [inferred] |
| 3006 | 1010 R5 (id4) | 47 | wbc_062 | 220@62 | large round on the gun; perhaps special ammo loading [inferred] |
| 3004 | 1010 R3 | 12 | wbc_060 | 220@123 | same clip, small puff at bone 12 |
| 3007 | 1010 R6 | 12 | wbc_063 | 241@23 | large round or case thrown off [inferred from the mesh] |
| 3100 | 1100 R0 | 0 | wbc_110 | 136@10 | ground burst under the hunter; heavy recoil shot? [inferred] |
| 3150 | 1102 R0 | -1 | wbc_120 | 242@52 | dust; possibly going prone for wyvernsnipe [inferred, weak] |
| 2101 | 1101 R0 | 30 | cm/cm_hm/ground/cm_hm_thump_000 | 200@25 | unknown; shared ground thump |

### IDs that no Heavy Bowgun clip calls [measured; use inferred]

| Call ID | Group/record | Bone | efx | Likely use |
|---|---|---|---|---|
| 3001 | 1010 R0 | -1 | wbc_052 | wyvernheart muzzle loop |
| 3002 | 1010 R1 | -1 | wbc_061 | barrel smoke after firing |
| 3005 | 1010 R4 (id5) | -1 | wbc_050, mask 0x40000000 | big muzzle blast; Light Bowgun clip 185@2 calls it [measured] |
| 3008, 3009 | 1010 R7, R8 | 47, 12 | wbc_062, wbc_063 | same as 3006 and 3007; use unknown |
| 3050 | 1011 R0 (id5) | -1 | wbc_050, mask 0x1 | normal muzzle flash; use unknown |
| 3300 | 1020 R0 | -1 | wbc_057, mask 0x2, scale 2.0 | clutch-claw snipe muzzle |
| 3302 | 1020 R2 | -1 | wbc_057, mask 0x1 | clutch-claw smaller muzzle |
| 3301 | 1020 R1 | -1 | wbc_059, mask 0x1 | clutch-claw wyvernheart hit; also shell-called [measured] |
| 3303 | 1020 R3 and R4 | -1 | wbc_059, masks 0x2 / 0x4, scale 1.8 / 0.7 | clutch-claw finish hit; also shell-called [measured]. One ID, two records |
| 5950 | 0 R0, R1, R2 | 200 | wbc_skill_000, masks 1 / 2 / 4 | levels 1-3. One ID, three records |

### Records with ID 0 (started by group and record) [measured; use inferred]

| Group/record id | Bone, offset | efx | Note |
|---|---|---|---|
| 2000/0-14, 100 | 200 | wbc_050 | muzzle flash per ammo, table below |
| 2001/0, 1 | -1, z -8 | wbc_006 | bullet |
| 2001/2 | -1, z -37 | wbc_006 | same glow, further back; sticky and slicing |
| 2001/3, 4 | -1, z -8 | wbc_007, wbc_008 | cluster bomb, bomblet |
| 2001/5 | -1, z -8 | wbc_006, mask 0x2 | spread pellet |
| 2001/10 | -1 | wbc_002 | no shell uses it: lodged, burning fuse? |
| 2001/11, 12 | -1 | wbc_011, wbc_012 | no shell uses them: three casing pieces, attached and falling |
| 2001/50, 51 | -1, z -8 | wbc_004, mask 0x1 | no shell uses them: unknown glowing projectile |
| 2001/55, 2003/59 | -1, z -8 | wbc_004, masks 0x2, 0x4 | model glow only; unknown |
| 2002/0, 1 | 200 | wbc_000, wbc_001 | wyvern ammo charge and blast |
| 2002/2-5 | -1 | wbc_003, 005, 010, 056 | impacts, see Shells |
| 2003/0, 100, 101, 110-112 | -1 | wbc_009, 054, 055, 013-015 | gatling and snipe, see Shells |
| 2010/0, 1 | -1 | wbc_020, masks 1 / 2 | long steady light beams; unknown |
| 2020/0, 1 | -1 | wbc_050, masks 0x200000 / 0x4000 | two more muzzle looks; upgraded wyvernsnipe? |
| 2021/0 | -1, z -1 | wbc_070 | no shell uses it: blue-core projectile; unknown |
| 2021/1, 2022/0-1, 2023/0 | -1 | wbc_058, 017, 018, 016 | ex_snipe, see Shells |
| 2100/0-3, 100-103 | -1 | wbc_100-107 | ground and wall hits |
| 50/0, 1 | 200, 0 | cm/cm_hm/ground/cm_hm_drop_001, _000 | shared drop dust |

### Muzzle flash by record (group 2000, bone 200)

Masks and colours are [measured]. The ammo column is [inferred]: ids 7-13 follow the shell order poison, paralysis, sleep, exhaust, recover, demon, armor, and the colours fit. Only 2000/0 has a shell link: the Muzzle slot of `hbg_em_stick_muzzle`.

| id | Mask | Slot 1 in table | Does the tint show? | Ammo |
|---|---|---|---|---|
| 0, 2-6 | 0x1 | none | - | normal and other plain ammo |
| 1 | 0x2000 | none | - | spread |
| 7 | 0x1 | 111,105,124 | no: no chosen entry reads slot 1 | poison |
| 8 | 0x1 | 255,229,129 | no, same reason | paralysis |
| 9 | 0x1 | 187,234,254 | no, same reason | sleep |
| 10 | 0x1 | none | - | exhaust |
| 11 | 0x400 | 200,250,197 | yes: light_smoke0, af_smoke0 | recover |
| 12 | 0x800 | 255,138,138 | yes, same two | demon |
| 13 | 0x1000 | 255,171,77 | yes, same two | armor |
| 14 | 0x1 | none | - | tranq? |
| 100 | 0x100000 | none | 20_black reads slot 1, but none is set | wyvernsnipe (2003/100 is its trail) |

The "does it show" column is worked out from masks and entry slots: [inferred], needs a look in game.

## Moves and clips

The graph has no measured connector clips for this weapon. It gives jump reload (ジャンプ攻撃リロード, 82), slide draw-reload (スライディング抜刀リロード, 108), slide draw (スライディング抜刀, 109), jump attack (ジャンプ攻撃, 14) and mid-air shot (空中射撃, 104), without clip numbers. [measured]

| Clips | Length (frames) | What fires [measured] | Likely move [inferred] |
|---|---|---|---|
| 82, 85, 88, 91, 92, 93 | 11, 43, 29, 57, 33, 75 | one cartridge @2 | standard shots, different recoil |
| 122, 125, 128, 130, 131 | 43, 57, 127, 75, 133 | one cartridge @2 | shots in another stance or recoil step |
| 136 | 143 | cartridge @2, ground burst @10 | heavy recoil shot; not in the Light Bowgun's clips |
| 145, 146, 147 | 96, 141, 141 | one cartridge @2 | unknown shots |
| 170, 172 | 85, 111 | one cartridge @2 | unknown shots |
| 185, 189, 193 | 161 each | one cartridge @2 | unknown shots |
| 220 | 231 | large round @62, puff @123 | loading special ammo |
| 235 | 105 | cartridge stream @0 | wyvernheart fire loop |
| 241 | 126 | large case @23 | wyvernsnipe case ejection |
| 242 | 86 | dust @52 | unknown, perhaps going prone |
| 244 | 61 | cartridge @12 | unknown |
| 335 | 134 | cartridge @130 | clutch-claw attack |
| 336 | 105 | 17 cartridges, 2 to 101 | clutch-claw rapid fire |
| 337 | 172 | cartridge stream @23 | clutch-claw attack with wyvernheart |

- Clips 120-122, 123-125, 126-128, 233-235 and 239-241 are same-length triples, and only the last one carries calls. [measured] Probably aim-direction variants. [inferred]
- The 335-337 reading rests on the `hbg_em_stick_*` shells (stuck to a monster), which have plain, gatling and snipe forms. [inferred]

## Shells

Slot links, children and models are [measured]. English ammo names are read from the file names [inferred]. All table references are `hm_wbc` unless another table is named. Slot numbers are record **ids**, not row numbers.

### Ammo

| Shell | Ammo | Body | GroundHit | WallHit | Other |
|---|---|---|---|---|---|
| hbg_00-02_normal_1-3 | Normal | 2001/0 wbc_006 | 2100/0 wbc_100 | 2100/100 wbc_104 | |
| hbg_03-05_penetrate_1-3 | Pierce | 2001/1 wbc_006 | wbc_100 | wbc_104 | |
| hbg_06-08_shotgun_1-3 | Spread | 2001/5 wbc_006 | 2100/1 wbc_101 | 2100/101 wbc_105 | |
| hbg_09-11_mortar_1-3 | Cluster | 2001/3 wbc_007 | 2002/2 wbc_003 | 2002/2 wbc_003 | ObjectHit 2002/2 wbc_003; DelaySet slot not decoded |
| hbg_12_dragon, hbg_dragon_child | Wyvern | none | none | none | no effect slots: code must start 2002/0-1 [inferred] |
| hbg_13-15_grenade_1-3 | Sticky | 2001/2 wbc_006 | 2100/1 wbc_101 | 2100/101 wbc_105 | child hbg_grenade_hit_1-3 |
| hbg_16_slice | Slicing | 2001/2 wbc_006 | wbc_100 | wbc_104 | child hbg_slice_hit |
| hbg_17_fire, 18_water, 19_ice, 20_thunder, 21_dra | Elemental | 2001/0 wbc_006 | wbc_100 | wbc_104 | no element colour at all |
| hbg_22-27 poison, paralysis, sleep (1-2) | Status | 2001/0 wbc_006 | wbc_100 | wbc_104 | |
| hbg_28-29_stamina_1-2 | Exhaust | 2001/0 wbc_006 | wbc_100 | wbc_104 | ObjectHit 2002/5 wbc_056 |
| hbg_30-31_heal, 32_attack, 33_defense | Recover, demon, armor | 2001/0 wbc_006 | wbc_100 | wbc_104 | |
| hbg_36_capture | Tranq | 999/999 (nothing) | wbc_100 | wbc_104 | Locus 2001/0 wbc_006 |

### Follow-up and special shells

| Shell | Slot | efx |
|---|---|---|
| hbg_grenade_hit_1-3 (sticky explosion) | Body 2002/3 | wbc_005 |
| hbg_mortar_child_1-3 (cluster bomblet) | Body 2001/4; Ground 2100/1; Wall 2100/101; child mortar_child_hit | wbc_008; wbc_101; wbc_105 |
| hbg_mortar_child_hit_1-3 | Body 2002/3 | wbc_005 |
| hbg_slice_hit | Body 2002/4 | wbc_010 |
| hbg_gatling (wyvernheart) | Body 2003/0; Ground 2100/2; Wall 2100/102 | wbc_009; wbc_102; wbc_106 |
| hbg_flame | Body 2003/0 | wbc_009 (a tracer, not a flame) |
| hbg_snipe (wyvernsnipe) | Locus 2003/100; Ground 2100/3; Wall 2100/103 | wbc_054; wbc_103; wbc_107 |
| hbg_snipe_hit_1-3 | Body 2003/101; child snipe_explode_1-3 | wbc_055 |
| hbg_snipe_explode_1 / 2 / 3 | Body 2003/110 / 111 / 112 | wbc_013 / wbc_014 / wbc_015 |
| hbg_ex_snipe (upgraded snipe?) | Body 2021/1; Locus 2003/100; Ground 2100/3; Wall 2100/103 | wbc_058; wbc_054; wbc_103; wbc_107 |
| hbg_ex_snipe_hit_effect | Body 2023/0 | wbc_016 |
| hbg_ex_snipe_hit_crit, _hit_fail | Body 2022/0 | wbc_017 |
| hbg_ex_snipe_hit_super, _hit_weak_meat | Body 2022/1 | wbc_018 |

### Clutch-claw shells (`em_stick`)

| Shell | Slot | efx |
|---|---|---|
| hbg_em_stick_start | Body 2001/0; Ground and Wall 2100/0 | wbc_006; wbc_100 |
| hbg_em_stick_muzzle | Muzzle 2000/0 | wbc_050 |
| hbg_em_stick_loop_gatling | ObjectHit 1020/1 | wbc_059 |
| hbg_em_stick_finish_snipe / fisnish_gatling | ObjectHit 1020/3 / 1020/4 | wbc_059 |
| hbg_em_stick_loop, hbg_em_stick_fisnish | none | - |
| hbg_em_stick_setbomb / _blast | Body gm018_016 2002/0 / 2003/0 | gm/gm018/gm018_016/gm018_016_01 / cm/cm_all/quest/cm_bom_001 |

### Set bombs and Light Bowgun shells in the same folder

| Shell | Slot | efx |
|---|---|---|
| hbg_40_setbomb, hbg_84_setbomb_from_shot | Body gm018_016 2000/0; Ground and Wall hm_wbc 2100/0 | gm/gm018/gm018_016/gm018_016_00; wbc_100 |
| hbg_83_setbombshot | Body gm018_016 2004/0; Ground 2100/0; Wall 2100/100 | gm018_016_02; wbc_100; wbc_104 |
| hbg_set_bomb_hit_1-4, hbg_counter_bomb_hit_1-4 | Body gm018_016 2001/0, 1, 2, 2 | cm/cm_all/quest/cm_bom_000, _001, _002, _002 |
| lbg_gatling_s, m, l, last | `lbg024_shell` groups 2000-2003, records 0-3 | that table is missing from our unpacked files |

"Set bomb" is probably wyvernblast, the Light Bowgun special. [inferred] The `gm018_016` table sets its own colours on the `cm_bom` blasts: slot 1 is 255,112,51 (id 0), 244,98,49 (id 1) and 244,99,51 (id 2). [measured]

## Effect files

Contents, colours, lifetimes and masks are [measured]. "Looks like" wording and the mask and terrain selection are [inferred]. Life is appear/keep/vanish in frames. Texture names are `uvs` sheets under `cm/`. "Forever" entries stay until the shell or call ends.

### Muzzle and gun

- **wbc_050** (muzzle flash, 56 entries, 8 subselect tables). Sprites, spark ribbons, refraction and point lights from `cm_spark_900`, `cm_smoke_900`, `cm_fire_901`, `cm_light_000`. Colours sit in the entries, except where slot 1 is named. Looks:
  - 0x1 normal: orange star flash `n_muzzle` (fire 255,171,125), streak `line0`, sparks, heat haze, grey smoke, light 255,148,73.
  - 0x400 / 0x800 / 0x1000 tinted: like normal, plus `light_smoke0` and `af_smoke0` in slot 1; no light and no `b_smok000`.
  - 0x2000 spread: 60x2 thin spark lines `13_s_line`, two large flashes, haze, smoke.
  - 0x100000: fireball, flash, smoke and sparks in 255,91,51; `20_black` takes slot 1.
  - 0x200000: a second fireball set with some blue-violet fire (176,173,253) and blue smoke 95,138,255.
  - 0x4000: flash, 50x2 sparks and long smoke (10/0/80). 0x40000000: the largest flash, with a streak.
- **wbc_052** (endless muzzle fire): flash, streak and smoke repeat with no loop limit; light 212,168,143 forever. All orange entry colours.
- **wbc_061** (barrel smoke): smoke ribbon 10/30/60, rising puffs, a few sparks. One-shot.
- **wbc_057** (clutch-claw muzzle): 0x1 is a small flash and streak; 0x2 is a large flash, haze, long smoke (2/20/100) and light 255,175,119. `line0` is tied to joint 47.
- **wbc_051** (one cartridge): mesh `md_cm_cartridge00` with ground collision. Actions: `cm/cm_all/ground/cm_act_900` on the ground, and the `smk0` smoke trail.
- **wbc_053** (cartridge stream): two cartridge emitters, one every 12 frames each, offset by 6, no loop limit. Brass tint 255,177,68.
- **wbc_062 / wbc_063** (large round): single mesh `wp/wbc/md_wbc_001`. 062 stays on joint 47. 063 is thrown and its ground action plays wbc_901.
- **wbc_901** (large case landing): only called by wbc_063. Casing mesh `md_wbc_001` (labelled `yakkyou`, 薬莢 = cartridge case) plus ground debris; 16 terrain tables.
- **wbc_060** (small puff): two smoke sprites, haze, a few embers, 10-32 frame fade.
- **wbc_skill_000** (gun aura): masks 1, 2 and 4 pick level 1, 2 and 3. Flame ribbons and spark lines (`cm_fire_901#5`, `cm_spark_900#0`), weapon glow (PARENTEMISSIVE), refraction rings; levels 2 and 3 add mesh `wp/wp11/md_wp11_000`. Blue-violet entry colours. Most entries read slot 1, but the table sets none. Burst only, nothing forever.

### Bullets and trails

- **wbc_006** (standard bullet): grey smoke ribbon `P_trail` (156,150,148, life 0/10/70) always plays. Mask 0x1 adds two orange glows forever; mask 0x2 adds two short glows (0/2/20, 0/6/20).
- **wbc_007** (cluster bomb): two warm glows, smoke puffs, embers at brightness 120.
- **wbc_008** (bomblet): one grey smoke sprite, 27 puffs.
- **wbc_009** (wyvernheart tracer): bright ribbon `R_line` 254,159,117, brightness 255, forever; white smoke ribbon 4/2/50.
- **wbc_054** (wyvernsnipe trail): two white ribbons (fade 70-80), orange fire ribbon 255,102,51, repeating glow and sparks.
- **wbc_058** (ex_snipe body): light 253,158,127 forever; endless sparks (255,180,162), lines and smoke; small launch puff.
- **wbc_070** (unused by shells): blue ribbon 87,107,253 at brightness 255 forever, warm smoke ribbon, spark lines, refraction.
- **wbc_004** (unused by shells): glowing shot with brightness-255 core, ribbon with blend 6, embers, two refraction sprites. Masks 0x2 and 0x4 keep only `PaE`, which makes the model glow 255,199,169.
- **wbc_011 / wbc_012**: three casing meshes `wp/wbc/md_wbc_000`. 011 holds them in place; 012 throws them with ground collision, then plays `cm_act_900`.
- **wbc_020** (unknown beams): sixty wide ribbons (length 575) in six emitters, plus longer lines (800-900), a light and a decal, all forever. Mask 0x2 drops the six wide emitters. White entries that read **slot 9**, which this table never sets.

### Explosions and hits

- **wbc_000** (charge): flames, sparks and lens flashes at the muzzle in orange and blue-violet; light 121,107,254 and several emitters run forever. Five EXTERN tables drive some entries. Three entries read slot 1, not set by the table.
- **wbc_001** (wyvern blast): fireballs, 10x4 spark lines, smoke up to 60/0/80, big refraction, light 254,166,103 and a **radial blur screen filter** `fil` (MASTERONLY). Orange from the entries. `plane` is tied to joint 47.
- **wbc_002** (lodged fuse?): impact puff, then endless sparks, smoke and lines in orange. Runs forever.
- **wbc_003** (cluster impact, 32 entries, 6 terrain tables): dust, dirt, snow, ice and water splashes, scorch decals (up to 0/300/200), casing mesh `md_wbc_000`. Almost no fire: one orange flash, `b_a000`.
- **wbc_005** (sticky and bomblet explosion): fireball sprites `cm_fire_900`, black core, smoke (up to 40/50/100), embers, refraction, light, scorch decal 0/150/200. Orange from the entries; no slots.
- **wbc_010** (slicing): only a timer plays; the action `ACT_PT` starts everything else. Shard mesh `md_cm_ice000`, white and blue sparks, red spark lines, flash, refraction. Slots 1 and 2 are read but not set. Record scale 1.5.
- **wbc_013 / 014 / 015** (snipe explosions 1-3): only a timer plays; the action `ACT_HIGH` starts flash, fire 255,91,51, sparks, smoke and refraction. 014 adds a plume and fireballs. 015 has larger fireballs and a plume of 20/50/150. Scales 0.6, 1.25, 1.1. Only `0_black` in 014 and 015 reads slot 1.
- **wbc_055** (lodged snipe round): impact puff, light 254,178,153 forever, endless orange sparks and lines.
- **wbc_016** (ex_snipe hit): large flash, glow, ring mesh `md_cm_etc000`, three refraction layers, smoke that reads slot 1.
- **wbc_017** (crit and fail): started by action `ACT_HIGH`: 50x3 spark lines, flash, smoke, refraction, light.
- **wbc_018** (super and weak point): started by two actions: 100x2 spark lines, brighter flash (150), more smoke, smoke trails, plus rock mesh `md_cm_swap000`. Scale 1.5.
- **wbc_056** (exhaust hit): started by action `ACT_HIGH`. Blue-grey puff; slot 1 = 95,127,159 and slot 2 = 121,172,212 come from the table and are really read.
- **wbc_059** (clutch-claw hit): 0x1 is only an emitter that starts five small sparks and flashes by action; 0x2 is the large hit with radial blur; 0x4 is the same without the blur.

### Ground and wall

- **wbc_100-107** (bullet hits): 100 normal, 101 heavy round, 102 gatling, 103 snipe for ground; 104-107 the same order for walls. Each has 44-66 entries in **16 terrain tables**, so one hit shows only a few: dust, stone, wood, leaf, snow, ice, water, mud or lava splash, sparks, and decals of 0/300/200. 103 is nearly a copy of 100. Lava, mud and water entries read slots 6, 7 and 8, which the table does not set.
- **wbc_110** (ground burst under the hunter, 42 entries, 17 terrain tables): dust, dirt, stones, water rings; a decal by action. Scale 1.1.
- **wbc_120** (small dust): three dust sprites in one terrain table.

## Special tables and weapons

None of these records has a clip or shell link here, so when they play is unknown. Tables, files and colours are [measured]; the descriptions are [inferred].

| Table | Records | What it adds |
|---|---|---|
| bs_hbg006 | 100/0: wp/bgn_ex/bgn_ex_000, slot 1 = 180,0,0 (red) | glow lines, sparks and a glowing mesh `md_bgn_ex_000` on a gun part; forever; every entry takes slot 1 |
| bs_hbg007 | 100/0: same efx, slot 1 = 9,219,67 (green) | same, green |
| hbg019 | 100/0: hbg019_000; 900/0 and 901/0: hbg019_900 | red lightning, black aura and ash on joint 301; endless emitters. 900 is darker and has no light |
| hbg020 | 100/0: hbg020_000; 900/0: hbg020_900 | blue-white glow and lightning on joint 201; forever. 900 differs only in one action sprite |
| hbg021 | 100/0: hbg021_000; 900/0: hbg021_900 | the same idea in red on joint 201 |
| hbg025 | 2000/0-8: hbg025_000; 2010/0-8: hbg025_001; 2900/0-8: hbg025_040 | flares, aura and haze on joint 200, nine slot 1 colours |

- hbg025 colours for records 0-8 in all three groups: 254,44,40 / 56,83,255 / 179,248,255 / 8,223,199 / 181,92,242 / 85,66,250 / 254,181,75 / 13,141,194 / 242,97,51. Probably one per element or status. [inferred]
- hbg019, 020 and 021 set slot 1 to 180,0,0 on record 100/0, but no entry in those files reads a slot: edit the entries. [measured]
- `bs_lbg006` and `bs_lbg007` use the same `bgn_ex_000` with the same red and green, so editing that file changes both bowguns. [measured]
- `bs_` is probably a shared gun part used by many weapons. [inferred]

## Traps and modding notes

1. **Every edit here also hits the Light Bowgun**: table, `wbc` files and shells. [measured]
2. **wbc_006 is nearly every bullet.** Recolouring it changes normal, pierce, spread, sticky, slicing, elemental and status rounds together. To split one ammo type, point its shell at another record. [measured links; the split is untested]
3. **wbc_050 holds all muzzle looks.** Find the mask first, then edit only the entries of that look. A new entry left out of the subselect tables would play in every look. [inferred]
4. **Dead colour slots.** Poison, paralysis and sleep muzzle colours, slot 1 on snipe explosion 1, and slot 2 on explosions 2 and 3 are set but no playing entry reads them. Recolour the entries instead. [inferred from masks and slots]
5. **Sticky and cluster bomblets share 2002/3 (wbc_005).** One edit changes both explosions. [measured]
6. **Record id is not the row number.** In group 2001, id 3 is row 4 and id 4 is row 3; in group 2100, id 100 is row 4. Shells use the id. [measured]
7. **One ID can start several records.** 3303 has two and 5950 has three. Adding a clip call to them may start all of them. [measured; result untested]
8. **Action-only files.** wbc_010, 013, 014, 015, 017 and 056 play just a timer; everything visible starts by action. Do not delete the timer entry. [measured]
9. **Forever entries** are in wbc_000, 002, 004, 006, 009, 011, 020, 052, 055, 058 and 070. Moving one to a clip call may leave it running. [measured; result untested]
10. **Terrain files** (wbc_003, 100-107, 110, 901): change every terrain set, or the edit shows on some ground only. [inferred]

## Unknown / to test in game

1. Is 2002/0 the wyvern ammo charge and 2002/1 the blast?
2. Which ammo uses which group 2000 record? Give ids 0-14 clearly different looks and fire each type.
3. Do the poison, paralysis and sleep muzzle colours really not show?
4. What are wbc_020 (long beams, slot 9), wbc_004 and wbc_070? No shell or clip uses them.
5. What starts the three-level aura (call 5950), and which colour does it take with slot 1 unset?
6. Which moves are clips 136, 220, 241, 242 and 244?
7. Are clips 335-337 the clutch-claw attacks?
8. Are 2001/10-12 the burning fuse and the splitting cluster casing?
9. When do local records 100, 900, 901 (hbg019-021) and 2000, 2010, 2900 (hbg025) play?
10. What does the cluster shell's undecoded DelaySet slot call?
