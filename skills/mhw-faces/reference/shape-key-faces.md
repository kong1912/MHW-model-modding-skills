# Shape-Key Faces with the ShapeKeySystem-World Plugin

The character's own face shapes (blink, mouth, brows) are written into the helm `.mod3`, and a game plugin plays them from the hunter's face animation. No eyelid or lip bone weights to fit. Evidence tags as in [SKILL.md](../SKILL.md); numbers are for plugin `1.1.3` and Modding Toolkit `2.15.3`.

## 1. Which Face Method?

| | Shape keys + plugin (this page) | Face bones + `pl_face.lmt` pack ([SKILL.md](../SKILL.md) §3-5) |
|---|---|---|
| Good for | Models that bring their own face shapes: game rips, MMD, VRM | Players without the plugin; models without shapes |
| Folding lashes, author's own mouth | Kept, the author's shape is played as it is | Lost, lids only slide up and down |
| Needs in game | HelmFace + the plugin | HelmFace + one strong-lid expression pack |
| State | Sparxie (Honkai: Star Rail): blink closes fully `[confirmed in game]`. An earlier test on another character played expressions and showed no spikes in one end-of-battle cutscene `[confirmed in game]` | Used on most finished characters `[confirmed in game]` |

**Do not combine them:** turn the strong-lid expression packs off with this method. They move the lids much further than the plugin expects `[inferred]` from its source.

## 2. In-Game Setup

1. HelmFace, PartPhysics (for the outfit's physics), face Preset 7, and **one** version of the plugin.
2. **With Astera Loader's `mhw_dlss`:** the original plugin `1.1.3` keeps `mhw_dlss` from starting, because both hook the same game function. The English fork [ShapeKeySystem-World-EN](https://github.com/kong1912/ShapeKeySystem-World-EN) waits for DLSS first and works together with it `[confirmed in game]`. It also has an English panel.
3. **Blink strength:** `PgDn` opens the panel, expression tab, advanced settings, Blink strength; set **270 %** and save. It is stored for the whole name profile in `nativePC\plugins\WorldShapeKeys\profiles.txt` as `blink "mmd" 270`, so it covers every character that uses the MMD names `[confirmed in game]`.

## 3. Building the Face

- **Names:** the plugin knows its MMD names, not a game's own names. Rename or rebuild the shapes:

| Movement | Key names |
|---|---|
| Blink | `ウィンク２` (character's left), `ｳｨﾝｸ２右` (right) |
| Eyes wide / half closed / lower lid up | `びっくり` / `じと目` / `下瞼上げ` |
| Mouth open / oo / wide / narrow | `あ` / `う` / `口横広げ` / `口横狭く` |
| Mouth corners up, down | `口角上げ左`, `口角上げ右`, `口角下げ左`, `口角下げ右` |
| Brows up / down / sad / angry | `上` / `下` / `困る` / `怒り` |

- One-sided keys only. Split a both-eyes shape down the middle with a soft edge, and leave out `まばたき`, `口角上げ`, `口角下げ`, or the movement is added twice.
- All key values `0` at export. The outline shell gets the same shapes as the skin under it.
- **Eye whites, lashes, brows, teeth, outline: 100 % head bone (`MhBone_004`).** Whites on the eye bones turned with the gaze and covered the lids `[confirmed in game]`.
- **Only iris, pupil and highlights** go on the eye bones `315` / `328`, with a small share (`0.3` on both kit characters, the rest on the head). The game turns the eye around a point above and in front of an anime iris, so a full share pushes the iris out of place `[measured]`. `0.2` also works `[confirmed in game]`.
- **Never move the iris forward** to keep it out of the turning whites: it is then drawn on top of the eyelids as soon as she looks up or down `[confirmed in game]`. Leave the iris in place and move the **whites** back `1.5` to `2` mm. The **Make Eyes Look Around** button of [gacha-setup-mhw](https://github.com/kong1912/gacha-setup-mhw) does this and measures how far.
- Export details: [Modding Toolkit guide](../../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) §7. The whole route is scripted in [`hjt_port_kit`](../../../scripts/hjt_port_kit/README.md).

## 4. Eyes That Do Not Close

There are two separate causes. Find out which one it is before changing anything.

**A. The signal is too weak (slider).** The plugin measures the gap between the hunter's own lids. With HelmFace its log says `lids source=original`: it does not correct for the hunter's eye shape. In the game's tables a typical blink at 100 % closes 85-100 % on eye shapes 3, 4, 14 and 28, about half on 6, 7 and 13, and 29 % on 5 `[measured]`; that the game still applies them to a HelmFace head is `[inferred]`. Above 100 % the slider keeps small movements and boosts the rest: `min(1, 0.2 + (signal - 0.2) x strength)`. Fix: Blink strength 270 %.

**B. The closed shape itself does not hide the eye (model).** Then no slider value helps. Look at the face with both blink keys at full:

| What you see | Cause | Fix |
|---|---|---|
| A strip of iris stays between the lashes | The author's closed shape stops short; the original game hid it another way | Make both blink keys stronger, on the skin and the outline alike (`x1.25` on Sparxie, `x1.1` was not enough) |
| Iris pokes through the closed lid | The iris was moved forward, or bulges out | Add the iris to the blink keys: move it `0.4 cm` back into the head as the eye closes. The open eye stays the same |

Both together fixed Sparxie `[confirmed in game]`. Moving the iris back alone fixed Chisa in the check `[measured]`, `[untested]` in game.

In a kit build these are the settings `WINK` and `IRIS_BACK`. To repair a finished helm without a rebuild, `check/fix_closed_eyes.py` in the kit rewrites only the key block at the end of the `.mod3`:

```bash
# <codec> = <tools>/exporter/addons/MHW_Model_Editor/modules/mod3/shape_codec.py ; mesh 1 = the iris mesh, look it up first
python fix_closed_eyes.py f_helmNNN_NNNN.mod3 fixed.mod3 --codec <codec> --wink-scale 1.25 --iris-back 0.4 --iris-mesh 1
```

## 5. Checks Before Sending

1. Run `final_check.sh` from the kit on the **finished zip**. Its closed-eye check looks from the front and both sides, with the eyes ahead, 20° left and right, 10° up and 15° down. Testing only "eyes ahead, from the front" is not enough.
2. Look at the real blink at 100, 270 and 450 %. If the eye is still visible at 450 %, the cause is B. `blink_preview.py --eye <n>` shows other hunter eye shapes and can write a video.
3. The preview leaves out gaze, brows and mouth, and does not replace the game test: normal blink, look left and right, one cutscene.
