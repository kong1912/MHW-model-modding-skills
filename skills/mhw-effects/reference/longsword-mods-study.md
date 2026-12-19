# Long Sword Effect Mods: How Good Authors Build Them (study, 2026-12)

Five well-regarded Long Sword (`wp03`, folder `wp/swo`) effect mods were read file by file: every `.efx`, `.epv3`, `.evwp`,
all 225 textures (contact sheets) and 36 effect meshes (renders). Numbers below are read from their files. `[measured]` unless noted;
none of their techniques were re-tested in game for this note.

| # | Mod | What it changes | How effects reach the moves |
|---|---|---|---|
| M1 | 星烬 part.I (Star Ember) | blade trail `wp03_000`; one big move `wp03_030` (128 entries, 100 `MESH`); own effect meshes `vfx/mod/rift` | edits the **shared** `hm_wp03.epv3` (every long sword) |
| M2 | Apostasy + Ashen + Realm | full set: trail, spirit moves, Helm Breaker, Iai, skill, always-on wings, sheathe effect | own table `hm_wp03_15.epv3` (`.evwp 0x6C = 15` on sword **and** scabbard) + local `swo001.epv3` |
| M3 | 太玄之刃 - 黑 | always-on glow meshes wrapped around the blade | local `swo023.epv3` group `110` -> one `.efx` of 12 `MESH` |
| M4 | 冬日之星 (Winter Star) | trail, spirit moves, **shared** hit marks `cm_slash_001` + `cm_critical_000` | edits shared files (all weapons) |
| M5 | 次元斩·绝 (Dimcirui) | Iai Spirit Slash delayed cuts, ground strike, stab hit, trail from `PLANE`s | replaces `hm/wp/wp03/shell/data/iaikijin_delay_hit_{red,white,yellow}.shlp` + own `.epv3` / `.efx` next to them |

## 1. Call Map Facts for `wp03` (from how the authors split and named files)

- `G2005` (`wp03_050`, 4 records) = Spirit Helm Breaker. M1 splits the records into separate files `wp03_050_miss` (R0),
  `_land` (R1), `_start` (R2), `_pierce` (R3) so each phase gets its own effect.
- `G1012` R5 / R6 / R7 (`wp03_004`) = Iai Spirit Slash at spirit level white / yellow / red (M1: `wp03_004_w/_y/_r`).
  `G1012` R0-R4 on bones 47 / 30 = Iai Slash and the sheathe flash.
- `G2500` (bone 200, `wp03_000`) = blade trail. `G2001` R0-2 = spirit gauge white / yellow / red. `G2002`-`G2004`, `G2006`, `G2012` = spirit moves.
- Local weapon table (`wp/swo/<id>/epv/<id>.epv3`): group `110` = always on while drawn (M2 wings, M3 blade glow); group `900` = sheathe.
- Iai Spirit Slash's delayed follow-up cuts are **shells** (`hm/wp/wp03/shell/data/iaikijin_delay_hit_*.shlp`, also `iaigiri`,
  `mikiri`, `finish_delay_hit_*`). Vanilla leaves every effect slot in these shells empty; M5 replaced the files (1904 B vs vanilla 1872 B) and ships
  its own `.epv3`/`.efx` next to them, so the extra bytes fit a table path in a slot. `.shlp` is encrypted, not plain; layout in
  [anim-fx-vis.md](../../mhw-file-formats/reference/anim-fx-vis.md). `[measured]` (vanilla slots), `[untested]` (M5's slot)
- The pink/red straight lines on every hit are shared hit marks: `common/epv/cm_hitmark.epv3` `G2000` -> `vfx/efx/cm/cm_all/hit/cm_slash_000/001`
  (slot colour 252,155,155). No per-weapon route; M4 restyles them for every weapon.

## 2. Trails

- **A trail is a stack of thin additive layers, not one wide strip.** M1: 5 `RIBBONBLADE` layers (edge / core / tint / dark / stars),
  each width 25, length 5, `interpolationCount` 4, `maxLengthLimit` 1000, `contractionSpeed` 250-1500 (fast snap-back),
  `blendStateType 2`, `emissiveStrength` 100 / 250 for the bright layers, 10 for the tint, **-6 for a dark layer** (negative emissive
  draws a darker rim that gives contrast against bright scenes). Plus tiny star billboards (scale 0.04-0.3 of 100, brightness 30-100).
- M4: one wide refraction layer (width 160, `uvRepetition` 6, contraction 2000) + one additive core (width 50, `RGBFIRE` tint, `colorRate` 5) + one `MESH`.
- M2: 5 layers width 150 with `RGBFIRE` fire colours (dark red base layers at emissive 1-5, one gold layer at emissive 150).
- M5: no ribbon at all; 5 stacked `PLANE`s on joint 0 (one with refraction, one "dark" layer) using a crescent flipbook.

## 3. Big Moves

- Built from **`MESH` entries with their own effect meshes**; billboards are only accents.
  - M1 big cut: 10 crescent "rift" pieces (6 m x 3.5 m flat bands ~1.2 m tall, 850-3060 verts), the SAME mesh repeated as 10 material
    layers: dark base (`emissiveColorRate` 1), void 15, glow 7, liang 20, liangadd 24, rim 45, airflow 55, stars 150, void-light 180,
    and a **negative emissive layer (-25)** for depth. All spawn at delay 26 placed 3 m in front, 1.36 m up; lives 39-50 frames so the
    pieces vanish one after another. `UVCONTROL` scrolls the textures (`uv1_offsetAdd` 0.1-3.0 per second, `uv1_scale` 4-12 tiling).
    Timeline: charge star 0-36 -> flash at the hands 3-23 -> rifts 26-76 + glass shard planes 28-45 -> star burst 49.
  - M3 always-on: 12 flowing ribbon/curl meshes (0.3-4 m) around the blade with `emissiveColorRate` 200-10000 (bloom) and
    alpha-gradient masks (`u*ba` textures) that fade the mesh ends; base/alpha/emissive texture per mesh.
  - M5: reuses **vanilla effect meshes** (`md_wp01_01_000` barrier, `md_cm_part000` floating stones x300, a disc `plate`), own
    `debris_glass` shards x100 delayed 85 frames (shatter after the cut), even a hunter-shaped afterimage mesh (21k verts).
- **Cut lines**: M5 draws them as 18 thin `RIBBON`s (width 5, emissive 100, staggered delays 0-17) plus a refraction `PLANE`
  20 x 1000 cm ("space cut"). M2's Spirit Roundslash = 800 tiny 5x5 cm sparks at brightness 500.
- **Screen and light effects** via `PTBEHAVIOR` entries: screen blur, black-and-white filter, blue light, slash-scar decals (M5);
  dynamic light flashes at the hands and on the star (M1). Use sparingly; they affect the whole screen.

## 4. Textures (what they paint)

- Mostly **white / greyscale shapes**, coloured per entry: crescents and crescent-dissolve flipbooks (2x2, 4x4), radial crack and
  glass-shard flipbooks (4x4), rings, 4-point stars, anamorphic flare strips, noise fields, soft bands.
- **Wide strips for ribbons and meshes**: 4096x256, 2048x256, 256x8192 (tall). Gradient masks for fading mesh ends.
- **Colour ramps** (512x512 gradients; M2 `1-4.tex`, M5 `explosion_linear/ring`) and a distortion normal map (`Dist_NM`) for refraction.
- Coloured pictures only where the colour is the content (M1 nebula/space, M2 fire flipbooks 8192x8192 = 64 frames).
- Formats: BC7 sRGB (31) for colour, BC7 linear (30) for masks/data.

## 5. Colour

- Colours are chosen per layer by hand (dark base + mid + bright core + a negative-emissive dark layer), never one hue on everything.
  A blanket "turn every red into blue" recolour of vanilla files looks flat. `[measured; confirmed in game on our own build]`
- Table colour slots are often DARK (M2: 64-170, 0, 0): slot colours multiply, so dark slot values give deep colours, not neon.

## 6. How to Apply

1. One weapon only: own table (`.evwp 0x6C` on sword and scabbard) or the local `<id>.epv3`; never the shared `hm_wp03.epv3` / hit marks
   unless the owner wants every weapon changed.
2. Trail: thin additive layer stack (bright core with high emissive, tint, a negative-emissive dark rim, tiny sparks).
3. Big moves: `MESH` slash pieces with layered materials and staggered life; split multi-phase moves (Helm Breaker) per record.
4. Paint white shapes + masks + ramps; colour in the entries.
5. Cut lines: many thin `RIBBON`s (width ~5, emissive ~100) + a refraction plane; sparks: hundreds of 5-20 cm particles.
