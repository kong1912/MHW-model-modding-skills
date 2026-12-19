# Insect Glaive (wp10, folder wp/rod) vanilla effect map

- Glaive main table: `wp/rod/epv/hm_wp10.epv3`. Kinsect tables: `wp/mus/epv/hm_wp10mus*.epv3` (own section below). `[measured]`
- Glaive evwp table numbers in use (evwp offset 0x6C): 0 = main table (every glaive except rod008), 1 = `hm_wp10_01` (rod008 only). `[measured]`
- 63 records in the main table: 25 called by clips, 12 called by shells, 26 called by neither. Of those 26, 15 have call ID 0 (started by group + record, so game code) and 11 have an ID that no clip of this weapon fires. `[measured]`
- The glaive has no normal swing-trail call in this table: plain attack clips only fire ground dust. The only glaive ribbon trails here are G2500 (`wp10_007`) and the claw attack (`wp10_012`). `[measured]`
- Evidence tags and file basics: [how to read this](README.md).

## What you most likely want to change

The records, files and colours are `[measured]`. The tag column is for the "effect you see" reading.

| Effect you see | Record(s) | efx | Started by | Tag |
|---|---|---|---|---|
| Red weapon glow + blade trail while powered up | G2500 R0, R1 | wp/wp10/wp10_007 | game code | `[inferred]` blade ribbons that never end, on joint 200, red slots |
| Red body/weapon flash at the start of strengthened (red extract) attacks | 4000 / G2004 R0 | wp/wp10/wp10_008 | clips 114, 118-123, 145 at frames 0 and 3 | `[inferred]` file only flashes red; 7 full clips match the 7 "S" ground/jump slashes |
| Extract splash when the kinsect hits (red, orange, white, green) | G2015 R1-R4 | wp/wp10/wp10_004 | game code | `[inferred]` four extract colours + liquid textures |
| Kinsect hit without extract (spark) | G2015 R0 | cm/cm_all/hit/cm_kan_000 | game code | `[inferred]` record 0 before the four colours |
| Glow + line on the kinsect while it carries extract | G2003 R0 (record id 10) | wp/wp10/wp10_011 | game code | `[inferred]` entries named MUS_AURA / MUS_LINE |
| Flash when a buff starts (red, blue-white) | G2000 R0/R1, G2001 R0/R1 | wp/wp10/wp10_005 | game code | `[untested]` moment unknown; one pair on joint 201, one on joint 0 |
| Powder cloud hanging in the air | G2013 R0-R3 | wp/wp10/wp10_020 | shells rod_insect_dust_* | `[measured]` |
| Powder cloud going off | G2014 R0-R3 | wp/wp10/wp10_010 | shells rod_insect_dust_*_ignite | `[measured]` |
| Mark shot: flying bullet | G2002 R0 | wp/wp10/wp10_001 | shell rod_marking | `[measured]` |
| Mark shot: hits ground / wall | G2100 R0 (id 0) / R1 (id 10) | wp/wp10/wp10_100 / _101 | shell rod_marking | `[measured]` |
| Mark smoke on the target | G2010 R0 | wp/wp10/wp10_000 | shells rod_marking_hit, rod_marking_hit_efc | `[measured]` |
| Air puff when vaulting | 3001 / G1000 R1 | wp/wp10/wp10_050 | clips 22, 26, 28, 31, 34 | `[inferred]` same clips also fire the pole-on-ground thump 2130 |
| Air puff in mid-air moves | 3000, 3002 / G1000 R0, R2 | wp/wp10/wp10_050 | see Call map | `[inferred]` same puff, no ground thump |
| Clutch claw weapon attack glow | 3300, 3302 / G1010 R0, R2 | wp/wp10/wp10_012 | clip 335 | `[inferred]` shares the clip with cm_claw_wp_000 |
| Kinsect wing glow | kinsect table G2001 R0 | wp/wp10mus*/..._002 | kinsect powered | see Kinsects |

### Extract colours: which record is which

RGB values are `[measured]`. Extract names are `[inferred]` from the colour and from the same 1-2-3-4 order in two groups.

| Extract | Hit splash, main table (`wp10_004`, slot 1) | Carried glow, table 1 only (`wp10_002`, slot 1 / slot 2) |
|---|---|---|
| Red | G2015 R1 (id 1): 255,135,135 (slot 2 the same) | G2003 R0 (id 1): 255,129,129 / 51,8,8 |
| Orange | G2015 R2 (id 2): 254,202,102 | G2003 R1 (id 2): 253,168,88 / 32,7,2 |
| White | G2015 R3 (id 3): 217,218,255 | G2003 R2 (id 3): 217,218,255 / 32,65,96 |
| Green | G2015 R4 (id 4): 215,255,202 | G2003 R3 (id 4): 181,254,158 / 9,17,9 |

- In the **main** table the carried glow is ONE record (G2003 R0, id 10, `wp10_011`). All its entries take slot 9, and no record in the table sets slot 9. `[measured]` So the game itself must supply the extract colour through slot 9. `[inferred]`
- What each buff uses on the hunter or weapon:
  - Red: G2500 (trail + glow), 4000 (attack flash), G2000 R0 and G2001 R0 (flash, 255,122,122 and 255,90,121). `[inferred]` from colour.
  - White: the blue-white G2000 R1 (122,154,203) and G2001 R1 (164,200,255) are the only candidates. `[inferred]`
  - Orange: no orange record in G2000, G2001 or G2500. `[measured]` If orange shows an effect on the hunter, its source is unknown.
  - Green: only the splash and carried glow are green outside the heal powder and mark smoke. `[measured]`
- Triple-up: G2500 has two records with identical file and colours. `[measured]` What separates R0 from R1 is unknown.

## Call map

All columns `[measured]` except "Move". Bone -1 = no fixed joint. Colours are listed as slot = RGB.

### Called by clips

| Call ID | Record | Bone | efx | Clips@frame | Move |
|---|---|---|---|---|---|
| 4000 | G2004 R0 | 0 | wp/wp10/wp10_008 | 114, 118, 119, 120, 121, 122, 123, 145: each @0 and @3 | strengthened attacks `[inferred]`; 145 = connector to uppercut `[measured]` |
| 3000 | G1000 R0 | 30 | wp/wp10/wp10_050 | 15@2 16@2 17@2 18@2 159@3 194@3 380@26 | 15-18: a set of four equal-length clips, probably one move in four directions `[inferred]`; 380: dive before landing clip 381 `[inferred]` |
| 3001 | G1000 R1 | 30 | wp/wp10/wp10_050 | 22@2 26@1 28@2 31@2 34@2 | vault launch `[inferred]` |
| 3002 | G1000 R2 | 30 | wp/wp10/wp10_050 | 104@2 108@2 109@2 | unknown air move |
| 3300 | G1010 R0 | -1 | wp/wp10/wp10_012 (s1=250,157,216 s2=255,51,71) | 335@86 | clutch claw weapon attack `[inferred]` |
| 3301 | G1010 R1 | -1 | cm/cm_hm/etc/cm_claw_wp_000 (s1=255,76,94) | 335@127 | same |
| 3302 | G1010 R2 | -1 | wp/wp10/wp10_012 (s1=255,76,94 s2=255,51,71) | 335@110 | same |

### Called by shells (call ID 0)

| Record | efx | Slots | Shell |
|---|---|---|---|
| G2002 R0 | wp/wp10/wp10_001 | s1=234,213,169 | rod_marking, Body |
| G2100 R0 (id 0) | wp/wp10/wp10_100 | s1=239,234,179 | rod_marking, GroundHit |
| G2100 R1 (id 10) | wp/wp10/wp10_101 | s1=239,234,179 | rod_marking, WallHit |
| G2010 R0 | wp/wp10/wp10_000 | s1=247,254,155 s2=221,250,111 | rod_marking_hit and rod_marking_hit_efc, Body |
| G2013 R0-R3, G2014 R0-R3 | wp/wp10/wp10_020, wp10_010 | see Shells | rod_insect_dust_* |

### Called by game code or by nothing (call ID 0 unless noted)

| Record | Bone | efx | Slots | Likely use |
|---|---|---|---|---|
| G2000 R0 / R1 | 201 | wp/wp10/wp10_005 | R0 s1=255,122,122 s2=250,179,179; R1 s1=s2=122,154,203 | buff flash on the weapon `[inferred]` |
| G2001 R0 / R1 | 0 | wp/wp10/wp10_005 | R0 s1=255,90,121; R1 s1=164,200,255 | buff flash on the body `[inferred]` |
| G2003 R0 (id 10) | -1 | wp/wp10/wp10_011 | none (file wants slot 9) | carried extract glow `[inferred]` |
| G2005 R0 | -1 | wp/wp10/wp10_009 | s1=196,239,255 (file wants 2 and 9) | one-shot burst on joint 2, probably the kinsect `[inferred]` from its parent glow and slot 9; trigger unknown |
| G2015 R0-R4 | -1 | cm/cm_all/hit/cm_kan_000 (R0), wp/wp10/wp10_004 (R1-R4) | see extract table | kinsect hit `[inferred]` |
| G2500 R0 / R1 | 200 | wp/wp10/wp10_007 | both s1=51,25,25 s2=254,78,78 | red buff trail + glow `[inferred]` |
| G50 R0 / R1 | 200 / 0 | cm/cm_hm/ground/cm_hm_drop_000 | none | unknown |
| 5950: G0 R0-R2 | 200 | wp/wp10/wp10_skill_000 | none | weapon skill flare; entry names lv1 / lv2 / lv3 match the three records `[inferred]` |

### Shared ground dust (summary)

| Call IDs | Records | efx | Clips |
|---|---|---|---|
| 2100, 2101 | G1100 R0, R1 | cm/cm_hm/ground/cm_hm_thump_000 (bone -1, in front of the hunter) | 2100: 102@51 152@52 154@52 188@43 189@52 196@43; 2101: 117@41 |
| 2110-2112 | G1100 R3, R4, R6 | cm_hm_touch_001 | 111, 113, 114, 119, 121, 190 |
| 2120 | G1100 R9 | cm_hm_touch_000 | 121@10 141@13 160@24 |
| 2123, 2125, 2126, 2127 | G1100 R12, R14-R16 | cm_hm_touch_003 | most ground attack clips from 101 to 147; also 183, 184, 190, 381 |
| 2129 | G1100 R18 | cm_hm_touch_004 | 103@35 |
| 2200 | G1100 R19 | cm_hm_thump_000 (bone 30) | 21@24 25@24 27@17 30@17 35@20 36@20 |
| 2130 | G1100 R20 | cm_hm_thump_002 (bone 30) | 22@1 26@1 28@1 31@1 |
| 2131 | G1101 R0 | cm_hm_thump_002 (bone 30) | 381@1 |
| 2201 | G1100 R21 | cm_hm_drop_000 | 19 calls from 22@10 to 190@62 |
| 5996, 5997, 5999 | G1100 R22, R23; G1500 R0 | touch_000, drop_000, cm/cm_hm/etc/cm_hm_sharpen_001 | sharpening group 70, 427, 429-431, 438 `[inferred]` from the sharpen file |
| 2105, 2113-2115, 2121, 2122, 2124, 2128 | G1100 R2, R5, R7, R8, R10, R11, R13, R17 | thump_000 / touch_001 / touch_003 | no clip calls them |

Calls that clips fire but this table lacks (they do nothing through this table): 4, 1000-1002, 1010-1012, 1050, 1100, 1101, 1230, 7231, 7234, 7237, 9990. `[measured]`

## Moves and clips

### Connector clips: clip to move is `[measured]`

| Clip | Between | Calls that hit the table |
|---|---|---|
| 129 | ledge climb, weapon sheathed (段登り（納刀) -> leaping slash (飛び込み叩きつけ) | none |
| 140 | strong attack (強攻撃, also S) -> uppercut (アッパー) | 4:2125 |
| 143 | strong attack (also S) -> strong finisher (強フィニッシュ) | 24:2123 |
| 144 | normal finisher (通常フィニッシュ) -> strong finisher | none |
| 145 | draw attack (抜刀攻撃) / leaping slash -> uppercut or uppercut S | 0:4000, 3:4000 |
| 146 | normal finisher S -> strong finisher S | 4:2126 |
| 147 | strong attack (also S) -> strong finisher S | 0:2125, 3:2125 |
| 148 | uppercut (also S) -> diagonal slash S (けさＳ) | none |
| 149 | strong attack (also S) -> uppercut S | none |

### Strengthened ("S") attacks

- The action list has plain and S versions: STAB, VSLASH, WSLASH, SSLASH, USLASH, FINISH (67-72) and their `_S` forms 73-78, plus JUMP_SLASH_S 79. `[measured]` names.
- The red flash 4000 sits in exactly seven full clips (114, 118-123), as many as actions 73-79. So these are probably the seven S attacks (red extract). `[inferred]` Which clip is which attack is unknown.

| Clip (length) | Calls |
|---|---|
| 114 (109) | 0, 3:4000; 18:2110; 18:2201; 36:2110 |
| 118 (159) | 0, 3:4000; 24:2125; 48:2127; 50:2201 |
| 119 (137) | 0, 3:4000; 30:2123; 59:2110; 60:2123 |
| 120 (91) | 0, 3:4000; 3:2123; 30:2123 |
| 121 (107) | 0, 3:4000; 10:2120; 25:2110; 26:2125; 51:2111; 54:2123 |
| 122 (113) | 0, 3:4000; 6:2123; 34:2125; 34:2201 |
| 123 (141) | 0, 3:4000; 24:2123; 50:2127 |

### Vaults `[inferred]`, calls `[measured]`

- Pairs: 21 -> 22, 25 -> 26, 27 -> 28, 30 -> 31. The first clip (41 frames) fires thump 2200 on bone 30 (pole planted). The second fires thump 2130 at frame 1 and the air puff 3001 at frame 1-2 (launch).
- Four pairs fit the four actions SELF_JUMP_F / L / R / B (85-88). The order is unknown. Clips 35 and 36 also plant (2200@20), and 34 puffs without a thump; what they are is unknown.
- To change the vault look: 3001 for the puff (but see Traps, the file is shared), 2130 for the ground hit.

### Descending thrust and dives

- Graph names: straight-down air attack (空中真下攻撃) = 115 AIR_DIVE_ATTACK; air move attack (空中移動攻撃) = 116; air dive claw landing = 130; kinsect dive landing = 132. `[measured]`
- Best candidate for the descending thrust: clip 380 (70 frames, puff 3000@26) then clip 381 (162 frames, ground hit 2131@1, scrape 2123@78). `[inferred]` 2131 is a group of its own, used only here, and the alternative table gives it a big landing burst.
- No extra glow is called by these two clips in the main table. `[measured]`

### Clutch claw weapon attack `[inferred]`

- Clip 335 (227 frames): 86:3300, 110:3302, 127:3301. `[measured]`

## Shells

`[measured]`. Files are in `hm/wp/wp10/shell/data`. All slots point to hm_wp10 unless noted.

| Shell | Slot | Record | efx | Slot colours |
|---|---|---|---|---|
| rod_insect_dust_heal | Body | G2013 id 0 | wp10_020 | 158,254,107 / 111,252,70 / 49,94,18 (green) |
| rod_insect_dust_explode | Body | G2013 id 1 | wp10_020 | 254,130,66 / 170,61,5 / 134,34,4 (orange) |
| rod_insect_dust_paralysis | Body | G2013 id 2 | wp10_020 | 253,222,140 / 255,238,88 / 60,51,32 (yellow) |
| rod_insect_dust_poison | Body | G2013 id 3 | wp10_020 | 158,133,181 / 112,29,244 / 67,29,254 (purple) |
| rod_insect_dust_heal_ignite | Body | G2014 id 0 | wp10_010 | 182,226,153 / 140,201,90 / 67,245,29 |
| rod_insect_dust_explode_ignite | Body | G2014 id 1 | wp10_010 | **none set** |
| rod_insect_dust_paralysis_ignite | Body | G2014 id 2 | wp10_010 | 255,245,180 / 255,247,184 / 175,152,105 |
| rod_insect_dust_poison_ignite | Body | G2014 id 3 | wp10_010 | 158,133,181 / 123,113,184 / 97,65,254 |
| rod_marking | Body / GroundHit / WallHit | G2002 id 0 / G2100 id 0 / G2100 id 10 | wp10_001 / wp10_100 / wp10_101 | 234,213,169 / 239,234,179 / 239,234,179 |
| rod_marking_epv1 | same three | same ids in hm_wp10_01 | wp_TU/wp10_01/wp10_01_001 / _100 / _101 | same |
| rod_marking_hit, rod_marking_hit_efc | Body | G2010 id 0 | wp10_000 | 247,254,155 / 221,250,111 |
| rod_marking_hit_chr | Body | G2002 id 1 | none: that record does not exist | - |

## Effect files

`[measured]` unless tagged. Life is appear/keep/vanish in frames. "Endless" = keeps living or keeps spawning until the game stops it.

- **wp/wp10/wp10_000** (mark smoke): 6 entries. Additive and alpha smoke (cm_smoke_900, cm_etc_000) in slot 1, refraction haze, two lights. Endless.
- **wp/wp10/wp10_001** (mark bullet): mesh `md_wp10_000` with fixed yellow emissive 244,194,68; smoke line and puffs in slot 1. The mesh is endless.
- **wp/wp10/wp10_002** (carried extract, table 1): parent glow in slot 2, aura sprite and line in slot 1. Endless.
- **wp/wp10/wp10_004** (extract splash): 9 entries of liquid sprites (cm_liquid_900/000), 40-sprite sparkle burst, smoke, all in slot 1. Life up to 60. One liquid ribbon asks for slot 7, which no record sets.
- **wp/wp10/wp10_005** (buff flash): parent glow (slot 2, 0/15/30), ribbon lines, two glows in slot 1 (cm_light_000), light, refraction ring. One shot, about 35 frames.
- **wp/wp10/wp10_007** (red trail + glow): parent glow in slot 2; one coloured RIBBONBLADE (`SWORD_COL`, width 8, cm_smoke_900, no slot); two refraction blades (width 120 and 200); additive fire ribbon `r_trail` (base 255,91,91, slot 1). Endless.
- **wp/wp10/wp10_008** (red attack flash): four player emissive flashes with fixed reds (242,34,34 for the weapon, 98-111,26,26 for the rest), refraction, red ribbons on joints 1 and 2 (cm_fire_901). About 30 frames. Uses no slot.
- **wp/wp10/wp10_009** (burst on joint 2): parent glow in slot 9 (0/80/60), sparks, flash in slot 2, refraction. One shot.
- **wp/wp10/wp10_010** (powder going off): 58 entries, 40 play directly. Flash, smoke, fire, lightning, insect meshes `md_wp10_001`, refraction, lights. Mixed colours: many entries use slots 1-3, the fire and flash entries are fixed orange or violet. Some smoke (`fog_loop`, `aura`) and sparkle (`tubu3_loop`, `kira`) spawn without end. Action-only entries: `Action` (fire + plume), `para_ACT` (wings + electricity), `poison_ACT` (wings + liquid), `heal_ACT` and `heal_ACT0` (wings + sparks).
- **wp/wp10/wp10_011** (carried extract, main table): same build as wp10_002, but every entry takes slot 9. Endless.
- **wp/wp10/wp10_012** (claw attack): weapon and arm emissive fixed at 255,76,76, refraction blade on joint 30, electricity sprites and arm smoke in slot 1 (joints 7, 11), ribbon in slot 2. `PLE_WP` is endless. Seven rainbow/twinkle entries (including one texture from `otomo_TU/ot036`) only start by `Action`.
- **wp/wp10/wp10_020** (powder cloud): 22 entries, 11 direct. Swarm of insect meshes `md_wp10_001` (slots 1 and 3), electric flickers, fire sprites (slot 1), light. Endless. Wings, sparks, poison smoke and electricity wait for actions (`com_ac`, `com_ac2`, `LV2_ACT`, `elec_ac`, `G2_para_mus`, `G3_poi_act`).
- **wp/wp10/wp10_050** (air puff): 15 entries of white-grey smoke (cm_smoke_900) plus two refraction sprites; two smoke ribbons. Uses no slot. Longest life 13/0/80.
- **wp/wp10/wp10_100** (mark hits ground): 58 entries: bullet mesh (fixed yellow), decals and one set of debris for each ground type (dirt, sand, snow, water, lava, wood, leaf). Slot 1 only tints `dry_in` dust and the three `liq` sprites. Action `GROUND_900` calls cm/cm_all/ground/cm_act_900.
- **wp/wp10/wp10_101** (mark hits wall): the same idea with 45 entries.
- **wp/wp10/wp10_skill_000** (skill flare): 22 entries, named by level (`lv1_`, `lv2_`, `lv3_`). Blue-violet fire ribbons, sparks, refraction, bow mesh `wp/wp11/md_wp11_000`. The entries ask for slot 1 but the table sets none.
- **wp_TU/wp10_01/wp10_01_001**: instead of the yellow bullet, blue wing meshes, a blue body and a lightning-like tail (cm_emo3); a burst of sparks at frame 30. Colours are in the entries.
- **wp_TU/wp10_01/wp10_01_050**: instead of grey smoke, a blue flash with blue sparks; glows use slot 1, which the table does not set.
- **wp_TU/wp10_01/wp10_01_100 / _101**: the ground and wall hits without the bullet mesh, plus a blue spiral mesh, blue flash, ice debris and blue sparks.
- **wp_TU/wp10_01/wp10_01_200** (vault launch extra): blue spiral meshes, blue and violet flames, an orange flash (253,150,92), decal, refraction. `pt` and the two `dragon_spiral` ribbons only start by `Action`.
- **wp_TU/wp10_01/wp10_01_201** (dive landing extra): blue flash, orange lightning and sparks, decals (one 5/200/200), refraction.

## Kinsects (folder wp/mus)

- A kinsect has its own evwp and picks its own table, separate from the glaive it sits on. `[measured]`
- **Kinsect table calls for the flying effect play only while the kinsect is powered.** `[confirmed in game]`
- Every class table has the same three groups with one record each, call ID 0, bone -1: G2000 (marker), G2001 (the visible effect), G2002 (small sparkle). `[measured]`

### Which kinsect uses which table `[measured]`

| Table (evwp 0x6C) | Kinsect ids | G2000 R0 | G2001 R0 | G2002 R0 |
|---|---|---|---|---|
| hm_wp10mus (0) | mus001-008, 011-016, 025, 029 | wp/wp10mus/wp10mus_000 | wp/wp10mus/wp10mus_002 | wp/wp10mus/wp10mus_001 |
| hm_wp10mus_01 (1) | mus023 | empty | wp/wp10mus_01/wp10mus_01_002 | empty |
| hm_wp10mus_02 (2) | mus009, 027, 028 | wp10mus_000 | wp/wp10mus_02/wp10mus_02_002 | wp10mus_001 |
| hm_wp10mus_03 (3) | mus010, 020, 021, 022, 024 | wp10mus_000 | wp/wp10mus_03/wp10mus_03_002 | wp10mus_001 |
| hm_wp10mus_04 (4) | mus017, 018, 019 | wp10mus_000 | wp/wp10mus/wp10mus_002 | wp10mus_001 |
| hm_wp10mus_05 (5) | mus026 | wp10mus_000 | wp/wp10mus_05/wp10mus_05_002 | wp10mus_001 |

### Kinsect effect files `[measured]`

- **wp10mus_000**: one empty DUMMY entry. It draws nothing.
- **wp10mus_001**: an invisible emitter plays; the pale green trail (198,240,179), yellow light (247,231,155) and rainbow sprite only start by `Action0`. Endless. Fixed colours.
- **wp10mus_002** (wing glow): wing meshes `wp/wp10/md_wp10_002` on joint 8 (R) and joint 6 (L). Two endless loop meshes (slot 9, emissive rate 5000), two one-shot trigger meshes (0/10/50, base 125,196,254, emissive slot 9), dots from each wing (slot 9, endless).
- **wp10mus_02_002**: same file layout, wing mesh depth scale 2.1 instead of 1.9.
- **wp10mus_03_002**: as 02, plus a second, smaller loop mesh on each wing (8 entries).
- **wp10mus_05_002**: as 03, plus another loop + trigger pair at scale 1.9 (12 entries).
- **wp10mus_04_002**: wider and flatter wings (scale 4.0 / 1.3). No table uses it: table 04 points to the common wp10mus_002.
- **wp10mus_01_002** (mus023): no wings. Electric sprites on joint 5 (slot 9 over blue fire/smoke colours), a 100-ribbon blue burst, blue glow and aura, refraction, light. Mostly endless.

### mus023 local table (`wp/mus/mus023/epv/mus023.epv3`) `[measured]`

| Record | Bone | efx | What it is |
|---|---|---|---|
| G2000 R0 | -1 | wp_TU/mus/mus023/mus023_001 | blue flames and aura around joints 0, 2, 3; endless |
| G2001 R0, R2 | -1 | wp_TU/mus/mus023/mus023_000 | big blue burst: lightning, emissive meshes, hundreds of sparks; about 40-60 frames |
| G2001 R1 | 0 | wp_TU/mus/mus023/mus023_002 | parent glow 77,134,254 + sparks and flames placed by external points; endless |
| G2002 R0 | 0 | wp_TU/mus/mus023/mus023_003 | blue spark and ribbon burst with a rainbow ring; one shot |
| G2003 R0 | 0 | wp_TU/mus/mus023/mus023_004 | electricity and flame in slot 9; endless |
| G900 R0 | -1 | wp_TU/mus/mus023/mus023_200 | tail mesh `wp_TU/mus023/md_mus023_000` with blue glow and flames; endless |
| G901 R0 | -1 | vfx/efx2d/wp_TU/mus/mus023/2d_mus023_000 | a 2D effect, probably for menus `[inferred]` |

### Kinsect motion number

evwp 0x64 values: 1 for mus009, 010, 011, 020, 021, 022, 025, 026; 10 for mus023; 0 for the rest. `[measured]` They match the motion folders `wp/mus/mot/wg10mus_00`, `_01`, `_10`. `[inferred]`

## Special tables and weapons

### hm_wp10_01: used by rod008 only `[measured]`

| Record | Main table | Table 1 |
|---|---|---|
| G1000 R0-R2 (3000, 3001, 3002) | wp10_050 | wp_TU/wp10_01/wp10_01_050 |
| G1100 R20 (2130, vault launch) | cm_hm_thump_002 | cm_hm_thump_000 + wp_TU/wp10_01/wp10_01_200 |
| G1101 R0 (2131, clip 381) | cm_hm_thump_002 | cm_hm_thump_000 + wp_TU/wp10_01/wp10_01_201 |
| G2002 R0, G2100 R0, R1 | wp10_001, _100, _101 | wp_TU/wp10_01/wp10_01_001, _100, _101 (same slots) |
| G2003 | 1 record: wp10_011, slot 9 | 4 records: wp10_002, one for each extract colour |
| G2014 R2 | s3=175,152,105 | s3=255,241,136 |
| G2014 R3 | 158,133,181 / 123,113,184 / 97,65,254 | 192,168,250 / 121,109,188 / 221,217,253 |

The powder shells name hm_wp10 directly, so the changed G2014 colours in table 1 are not reached through the shells listed here. `[measured]`

### Local weapon tables `[measured]`

- **rod017**: G100 R0 -> wp/rod/rod017/rod017_000 (s1=180,0,0); G900 R0 and G901 R0 -> rod017_900. Black smoke, red electricity, red sparks, refraction; mostly endless. The reds are fixed in the entries and no particle entry reads slot 1. `_900` is a darker, shorter variant.
- **rod030**: three groups with nine colour records each: G2000 -> rod030_000 (idle flares + haze, endless), G2010 -> rod030_001 (burst + trail, then the idle set), G2900 -> rod030_040 (idle set that appears at once). All on weapon joint 200, coloured by slot 1 except the haze and the near-white `nuno_yoin` sprites.
- rod030 colours R0-R8: 254,44,40 / 56,83,255 / 179,248,255 / 8,223,199 / 181,92,242 / 85,66,250 / 254,181,75 / 13,141,194 / 242,97,51. Probably one for each element or ailment; the order is unknown. `[inferred]`

## Traps and modding notes

- **Slot 9 is not in any table.** wp10_011, wp10_009 and every common wing file read it. `[measured]` Changing table colours cannot recolour them; give the entries their own colour and set their slot number to 0. `[untested]`
- **4000 ignores its table colours.** The record sets two dark reds, but no entry of wp10_008 reads a slot. `[measured]` Recolour the entries.
- **G2005 is the same:** the table sets slot 1 only, the entries read slots 2 and 9. `[measured]`
- **G2001 sets slot 1 only**, but the parent glow in wp10_005 reads slot 2. `[measured]` What an unset slot looks like is untested.
- **Blast powder (G2014 R1) has no slots.** Its orange comes from entries with fixed colours, and the other three powders share that file, so editing those entries changes all four. `[measured]`
- **wp10_050 is one file for 3000, 3001 and 3002.** To change only the vault, point G1000 R1 to a copy. `[measured]` sharing
- **wp10_005 is shared by G2000 and G2001; wp10_004 by all four extracts; wp10_020 by all four clouds.** Recolour in the table, not in the file. `[measured]`
- **The red trail is half refraction.** In wp10_007 two of the three blade ribbons only bend the picture. `SWORD_COL` has no colour slot either. The slots reach the parent glow (2) and the fire ribbon (1). `[measured]`
- **The mark bullet's yellow is fixed** in the mesh entry (wp10_001, also the copies in _100 and _101). Slot 1 only tints smoke. `[measured]`
- **Record number is not record id.** G2100 R1 has id 10, and G2003 R0 has id 10 in the main table but id 1 in table 1. Shells look up by id. `[measured]`
- **Table 1 does not change the red effects** (G2500, 4000) or the extract splash. `[measured]`
- **wp10mus_002 serves two tables and 19 kinsects.** For one kinsect, give it its own table number and file. `[measured]` sharing
- **An idle (unpowered) kinsect shows nothing from its table**, so a missing flying effect there is not a broken file. `[confirmed in game]`

## Unknown / to test in game

1. When do G2000, G2001 and G2500 play: with red only, or only with the triple buff? What separates G2500 R0 from R1?
2. Is G2003 (wp10_011) really the kinsect's carried-extract glow, and does slot 9 change with the extract?
3. Which clip is which strengthened attack (114, 118-123)?
4. Are clips 380 -> 381 the descending thrust?
5. What starts G2005 (wp10_009)?
6. Which moves are clips 15-18, 104, 108, 109, 159 and 194 (air puffs)? What are 34, 35, 36?
7. How does the blast powder look where its slots are unset?
8. Which game event starts the actions inside wp10_010 and wp10_020 (wings, electricity, poison)?
9. When does the local mus023 table play next to the class table 01?
10. What picks the nine rod030 colours?
