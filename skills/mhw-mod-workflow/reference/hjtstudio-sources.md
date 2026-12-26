# Porting Models Downloaded from HJT Studio (`hjtstudio.com`)

Evidence tags as in [SKILL.md](../SKILL.md). Checked against 12 downloaded characters from 10 games (Section 4), `hjt_fbx_plus` 1.7.1, `hjt_shaders` 1.0.0 and two finished ports (a ZZZ `.fbx` and a WuWa `.uemodel` character). Everything that is not marked `[confirmed in game]` comes from the files or from Blender renders and needs an in-game look before you rely on it.

**Order of work:** read the pack (1) → import (2) → delete hidden layers (3) → textures (4) → rig, split, face, physics, export with the other skills ([mhw-mod-workflow](../SKILL.md)). The `gacha-setup-mhw` add-on (8) does steps 2 to 4 for all ten games, and the [port kit](../../../scripts/hjt_port_kit/README.md) (9) does the whole order in one command. One character made this way (Honkai: Star Rail) has been tested in game.

## 1. Archive Layout `[measured]`

A `<Character> - Default.zip` is a raw game-engine character rip in three parts:
- **Model:** `.fbx` (Unity games: Genshin Impact, Honkai: Star Rail, Honkai Impact 3rd, Zenless Zone Zero, Punishing: Gray Raven, Arknights: Endfield, Honkai: Nexus Anima) or FModel `.uemodel` (`UEFORMAT`, Unreal games: Wuthering Waves, Neverness to Everness, Silver Palace). Silver Palace packs come as several `.uemodel` files on one skeleton.
- **`Materials/*.json`:** the game's material instances with exact texture-slot bindings (`_MainTex`, `PM_Diffuse`, `_N`, ...). Read these to know which PNG belongs to which material instead of guessing from file names. In Unreal packs the `PM_*` slots are the exporter's own guess and often name a mask or a matcap (`PM_Diffuse` = `T_MC_premake_D`, `PM_SpecularMasks` = the normal map): use the game's own slot name first.
- **`Textures/*.png`:** uncompressed source images: albedo, normals, shader masks, ramps, matcaps, face lightmaps, sometimes blush or damage variants.
- **No physics:** the pack has the game's deform skeleton (cloth, hair and ribbon bones) and shape keys, but no MMD rigid bodies and no `.ctc` / `.ccl`. Build chains from the deform bones with [mhw-physics](../../mhw-physics/SKILL.md).

## 2. Importing into Blender `[measured]`

- **`HJT FBX+` (`hjt_fbx_plus` 1.7.1+, Blender 4.2+)** imports `.fbx`, `.uemodel`, `.obj` and archives directly, detects the source game, reads `Materials/*.json` and aligns bone chains.
  - `.uemodel` (UEFORMAT v8+) stores Unreal left-handed coordinates; the reader flips Y into Blender metres. Multi-part packs ship one skeleton per part and are merged by bone name.
- **Idle pose:** some `.fbx` packs (Genshin Impact, Honkai Impact 3rd, Honkai: Nexus Anima) are saved in the middle of an idle animation. Remove the action and clear the pose before anything else; the bind pose under it is clean.
- **Single-mesh characters:** Wuthering Waves and Neverness to Everness ship the whole body as one mesh. Cut it into face, hair and body by material first, because the outlines, the face bones and the armor pieces need them apart.
- **Do not use `HJT Shaders` for MHW work.** It builds Blender viewport toon shaders only; MHW uses `.mrl3` + `.tex`. Take geometry, UVs, weights, shape keys and the raw PNGs.

## 3. Delete Hidden Stencil, Outline and Variant Meshes Before Export

`HJT FBX+` **hides** game stencil / outline / effect meshes instead of deleting them `[measured]` (its post-process calls `hide_set` / `hide_viewport`). A hidden mesh left in the export collection still goes into the `.mod3` and draws as solid grey or black geometry in game.
- **Zenless Zone Zero:** delete `HairShadow` (`MAT_HairShadow_UI`) stencil meshes and the source `Outline` meshes (rebuild MHW inverted-hull outlines instead, see [mhw-textures-paint](../../mhw-textures-paint/SKILL.md) §3) `[measured]`. Delete the separate curved **upper-eyelid shadow strip** that sits about 1 mm in front of the iris: MHW's opaque material draws it as a grey bar across the upper iris `[confirmed in game]`.
- **Wuthering Waves:** delete every `*_OL` outline mesh, `*Damage` battle-damage duplicate and `_HET` / `_HETA` / `_FS` (hair-eye transparency / face shadow) overlay `[confirmed in game]`.
- **Genshin Impact:** delete `EffectMesh`, eye stars and parts whose material is only a placeholder `[measured]`.
- **Honkai: Star Rail:** delete `EyeShadow`, `FaceMask` and the weapon `[measured]`.
- **Honkai Impact 3rd:** delete `Stigmata*`, effect meshes and the weapon `[measured]`.
- **Punishing: Gray Raven:** delete the `*Shade` face shadow `[measured]`.
- **Arknights: Endfield:** delete `hairshadow`, `eyewhiteshadow` and the `*_toppotential_*` effect parts `[measured]`.
- **Honkai: Nexus Anima:** delete `Face_Mask` and `Eye_Mask` `[measured]`.
- **Silver Palace:** delete `LashShadow`, `IrisRing` and `Cornea` `[measured]`.

The same game can name its parts differently for another character. The rule behind the list: a material that only adds light or multiplies a shadow (Unity blend `One/One`, `DstColor/Zero`; Unreal `ADDITIVE`, `MODULATE`), or a see-through one without a colour picture, has no MHW counterpart and must go.

## 4. Texture and Normal-Map Traps by Engine

Never put anime-shader data maps (`_M`, `_A`, `_ID`, `_HM`, `_HET`, `_FTM`, `_LightMap`, `_SDF`, `_Ramp`, `MatCap`) into MHW's RMT or normal slots: they are cel-shader masks and lookup tables, not PBR maps `[measured]`.

| Source game | Albedo | Normal map | Green | Masks to skip | Tag |
|---|---|---|---|---|---|
| Zenless Zone Zero | `_MainTex` (`_D`) | `_LightTex` (`_N`) on body / cloth; on face and eyes `_LightTex` is a face lightmap, not a normal | keep | `_OtherDataTex` (`_M`), `_OtherDataTex2` (`_A`), `Face_Lightmap`, `Eff_MatCap_*` | `[measured]` |
| Genshin Impact | `_MainTex` (`_Diffuse`) | `_BumpMap` (`_Normalmap`) | keep | `_LightMapTex`, `_PackedShadowRampTex`, `_MTMap`, `_NormalTex` (a reflection map despite its name) | `[measured]` |
| Honkai: Star Rail | `_MainTex` (`_Color`) | none in the pack | – | `_LightMap`, `_Diffuse*RampMultiTex`, `_FaceMap`, `_FaceExpression` | `[measured]` |
| Honkai Impact 3rd | `_MainTex` (`_Color`) | none in the pack | – | `_LightMapTex`, `_FaceMapTex`, `_FacExpTex` | `[measured]` |
| Punishing: Gray Raven | `_MainTex` | `_BumpMap` (`NM`) is DXT5nm: X in alpha, Y in green; unpack to tangent RG before building a BC5 `_NM` | keep | `_MaskTex` (`AO`, `HEAO`), `_PBRMask`, `_SkinRamp`, `MC` (matcap) | `[measured]` |
| Arknights: Endfield | `_BaseMap` (`_D`) | `_BumpMap` (`_N`) | keep | `_MetallicGlossMap` (`_P`), `_DiffRampMap`, `_SpecRampMap`, `_ShadowLutTex`, `_StrokeMap`, `_MatcapTex` | `[measured]` |
| Honkai: Nexus Anima | `_MainTex` (`_Color`) | `_NormalTex` (`_Normal`) | keep | `_AdvancedToggleMask`, `_DSRampTex`, `_LightMap`, `_MTMap`, `_StockingTex` | `[measured]` |
| Wuthering Waves | `MainTex` (`_D` / `_LD`) | `Normal_Roughness_Metallic` (`_N`) = packed normal + roughness + metallic, **two-channel RG normal** (rebuild Z). **Drop `_HN` hair maps**, see [mhw-textures-paint](../../mhw-textures-paint/SKILL.md) §7 | **flip** | `_ID`, `_HM`, `_FTM`, `_HR`, `_HET`, `_SDF`, `T_HairNoise*` | `_N` `[measured]`; `_HN` `[confirmed in game]` |
| Neverness to Everness | `BaseColor` (`_d`) | `NomralMap` (`_n`; the game's own spelling) | **flip** | `_r` face light mask, matcaps, noise | `[measured]` |
| Silver Palace | `BaseMap` (`_D`) | `NormalMap` (`_N`) | **flip** | `MRA Map`, `*Mask*`, `_SDF` | `[measured]` |

- **Green channel:** vanilla MHW `_NM` is green-up (`41 of 42` vanilla armor maps). Unity games are green-up too, so keep them; Unreal games are green-down, so flip green. The wrong way round presses folds and buttons in instead of out `[measured]` `[untested]` in game.
- **Alpha is not always "see-through".** Silver Palace hair alpha only fades the bangs so the eyes shine through: treat that hair as solid. Read the material's blend mode, not the picture `[measured]`.
- **Second UV map:** some games colour the inside of cloth from a second UV map that the packs leave out. The inside then has to reuse the cloth's own colour `[measured]`.
- **RMT:** no source map can go into MHW's RMT slot as it is. A flat matte one is the safe start for an anime look: red `255` (hair `230`), green `0`, blue `0` (blue is translucency in MHW). Real roughness / metal maps (Endfield `_P`, Silver Palace `MRA`, the packed Wuthering Waves `_N`) could be repacked, but that was not tried `[untested]`.

## 5. HJT Rip or MMD `.pmx`?

When both an HJT raw rip and an official `.pmx` exist for the same character:
- **Prefer the HJT rip** for mesh, UVs, textures and outfit topology: original game geometry and cleaner weights, no MMD conversion artefacts `[confirmed in game]` (one ZZZ and one WuWa port).
- Costs of the rip: stencil / outline / damage cleanup (Section 3) and building physics from scratch. A `.pmx` sometimes carries Japanese facial morphs (`まばたき`, `口角上げ`, vowels) that are useful references for HelmFace face work ([mhw-faces](../../mhw-faces/SKILL.md)) `[measured]`.

## 6. More Rip Traps

### A. Zenless Zone Zero (Miyabi rip, 2026-12-24)

Measured on one Zenless Zone Zero rip (Hoshimi Miyabi, HJT Studio and Gacha Dispenser packs are the same mesh: `27,725` verts / `33,048` tris, same `.mod3` export size, `23/23` shared PNGs pixel-identical). Blender-side checks only; nothing in Section 6 has been looked at in game yet.
- **Near-black tights:** the body `_D` stores the tights at `RGB ≈ 0–4` because ZZZ colours them with a matcap (`Eff_Matcap_Socks`). In MHW they come out pitch black. Lift that area's brightness in the albedo, or use the official MMD texture (Section 7) `[measured]` `[untested]` in game.
- **Soft alpha on opaque hair:** bang tips carry soft alpha (`~2 %` of pixels between `32..249`) even on materials that ZZZ draws opaque. Flatten opaque hair / body alpha to `255` before `.tex` conversion, or it dithers with DLSS off ([mhw-textures-paint](../../mhw-textures-paint/SKILL.md) §5) `[measured]`.
- **Open cloth with `_Cull = 0` (coat and skirt):** ZZZ draws these materials from both sides (`MAT_Unagi_Body_2`). MHW culls back faces, so the inside disappears (or shows the outline shell). Add an inner lining: duplicate the faces that can be seen from behind, flip them, push them about `0.5 mm` inward along seam-welded normals (otherwise the lining cracks at UV seams, up to `1 mm` measured), use a plain colour taken from the cloth (not the outer texture, which would show emblems mirrored) and keep the same weights. Skip parts that already have an inner layer `[measured]` `[untested]` in game. See also [mhw-removable-outfits](../../mhw-removable-outfits/SKILL.md) on inner geometry.
- **Normal map green channel: do not flip** (Section 4). A surface check gave `3 of 3` ZZZ maps the same way round as vanilla MHW, and the exported Miyabi body has the same tangent directions as `12` vanilla `.mod3` files `[measured]` `[untested]` in game. ZZZ blue holds a cavity/AO value; BC5 keeps only red and green, so blue never reaches the game.
- **RMT blue is translucency in MHW**, not AO: keep it `0` (vanilla body maps: median `0`) `[measured]`.
- **Faces:** the game FBX's own face shape keys (`41` on Miyabi) are enough to build a HelmFace face with the shared anime-face bones ([mhw-faces](../../mhw-faces/SKILL.md)) `[measured]`. A `.uemodel` face (Unreal rip) has not been tried with that method `[untested]`.

### B. Lessons from a Full Genshin Impact Build (2026-12-24)

One Genshin character was taken all the way to a zip that passes `mod_verify.py --strict-evhl`, with motion previews on real hunter animations. The build was stopped before a game test, so every line is `[measured]` in files or renders and `[untested]` in game.
- **Layers that lie exactly on each other flicker.** Inner linings and outlines that share the cloth's surface: move linings about `0.3 mm` further in. See-through layers drawn on top of solid cloth: lift them about `0.8 mm`.
- **High heels stand below the hunter's floor.** After the skeleton is fitted the soles were `5 cm` too low. Shorten the legs until the soles sit on the floor; do not raise the pelvis.
- **Long trains sink into the ground.** The hunter's idle pose tips the hips about `8°` back, so cloth that rests `1.8 m` behind the body needs its rest shape raised about `0.15 m` per metre of length. Changing gravity barely moves it.
- **Face normals of the raw rip are blotchy** without the game's face-shadow shader. Blending them about `90 %` toward the normals of a smooth ellipsoid around the head removed the blotches; keep the mouth inside, the eyes and the face edge unchanged.
- **Eyes:** weight the eye whites 100% to the head bone. Put only iris, pupil and highlights on the eye bones `315` / `328`, at a share of about `0.3` to `0.5` (`0.3` on the two port-kit characters): the game turns the eye around a point above and in front of an anime iris, and at `0.6` the iris already slid over the lower lid.
- **Bone budget:** most rips have more than `255` bones, MHW's limit for one armor piece. Split cloth and hair over body, arm, waist and leg.
- **Preview trap:** outline shells darken the skin in Cycles renders. Set `visible_diffuse = False` on them before judging the face.

## 7. Optional: Mixing the Rip with an Official MMD `.pmx`

Only when an official `.pmx` exists and the rip has a texture problem. On Miyabi the official MMD model shares the rip's mesh (`0.000 mm` median face / neck / skirt difference) and its `2048×2048` UV layouts (`93.8–99.2 %` identical pixels), so MMD's shaded albedo (e.g. tights) can be dropped onto the rip's UVs with no baking `[measured]`. Check the overlap on your own character before relying on it. The MMD face can serve as a **mesh source** only: a normal `.mod3` export drops the shape keys, so the face still has to be built on the game's face bones, or exported with its shape keys for the ShapeKeySystem-World plugin (see [Modding Toolkit guide](../../mhw-toolchain/reference/addons/mhw-modding-toolkit.md) §7). MMD's `484` bones are over the `255` per-piece cap; the rip's `209` fit `[measured]`.

## 8. Optional Helper: `gacha-setup-mhw`

[`kong1912/gacha-setup-mhw`](https://github.com/kong1912/gacha-setup-mhw) (branch `main`, fork of `PaoloESAN/gacha-setup` v3.9.5) adds **MHW: Iceborne Mode**, which does Sections 2 to 4 for a downloaded pack with one command. Install steps, options and limits are in its [MHW guide](https://github.com/kong1912/gacha-setup-mhw/blob/main/MHW_FORK_README.md).

> **State.** Checked in Blender `5.3.1` by looking at renders of 12 characters from the ten games in Section 4 `[measured]`. One character prepared with it, Sparxie (Honkai: Star Rail), was finished with the port kit (Section 9) and plays in game `[confirmed in game]`. The other games are `[untested]` in game.

```python
bpy.ops.mhw_gacha.run_zzz_mhw_prep(          # works for every game, the name is historic
    filepath=r"<PACK>.zip",                  # .zip, .7z, folder, .fbx or .uemodel
    output_textures_dir=r"<WORKSPACE>/tex",
    clear_scene_first=True,                  # empties the open scene
    report_output_path=r"<WORKSPACE>/prep_report.json")
```

Give it the pack itself, not a model that is already imported: it reads the material files next to the model. It recognises the game, imports and clears the idle pose, deletes the layers from Section 3 and weapons, cuts single-mesh characters into face / hair / body, lines cloth that is open to the inside, builds outlines and writes `_BML` / `_NM` / `_RMT` as PNG with a list of `TexConv` flags. The report says `FAIL` (wrong), `WARN` (look at it) or `TODO` (a later step does it).

**Buttons for the later steps** (face shapes, eyes, bone templates, cloth and hair physics, head ball, Check My Mod) and the full clicked route: [button-route.md](button-route.md).

**After it, in this order:** hunter skeleton and T-pose → armor pieces → HelmFace face ([mhw-faces](../../mhw-faces/SKILL.md)) → physics ([mhw-physics](../../mhw-physics/SKILL.md)) → export and `.tex` ([mhw-toolchain](../../mhw-toolchain/SKILL.md)) → `mod_verify.py` → game test. The add-on's buttons help with some of these; the port kit in Section 9 does them all without clicks.

Limits `[measured]`:
- **After any weight change** (skeleton, face bones, cloth chains) run `bpy.ops.mhw_gacha.sync_face_outline_weights()`, or outlines and linings slide through the cloth `[inferred]`.
- Large props that belong to an outfit stay in (a `1.8 m` clock on the Punishing: Gray Raven test character): delete them by hand. Glass parts are removed.
- Miliastra Wonderland, the eleventh game of the original add-on, was not tried `[untested]`.
- Never use the original add-on's Rigify / ExpyKit rigging on an MHW file: keep MHW mode on (`disable_rigging = True`).

## 9. The Whole Port in One Command: `hjt_port_kit`

[`scripts/hjt_port_kit/`](../../../scripts/hjt_port_kit/README.md) goes from the unpacked model folder to a finished zip and then checks that zip. This is the current method for new HJT ports.

- **One shared script set, one settings file per character** (`chars/<name>.py`: materials, bone names, cloth chains, physics per material, face shapes, eye settings). Do not copy the scripts for a new character: three copies had already drifted apart, and one still checked another character's zip.
- **Final check on the finished zip**, never on the build folder: mod rules, root bone, closed eyes, and pictures of the face, blink, gaze and motion with the zip's md5 on the sheet.
- **Face:** the model's own shapes through the ShapeKeySystem-World plugin ([shape-key faces](../../mhw-faces/reference/shape-key-faces.md)).

Per-game facts from the two finished characters `[measured]`:

| | Honkai: Star Rail (Sparxie) | Wuthering Waves (Chisa) |
|---|---|---|
| Body bones | `Root_M`, `Spine1_M`, `Chest_M`; `Scapula` = shoulder, `Shoulder` = upper arm, `Toes`, `PinkyFinger` | `Bip001...`; elbow, knee and upper-leg helper bones share their weight between two joints |
| Eyes | Part of the face mesh: the iris is every face weighted to `eyeEnd_*`; no forward shift | Own material, whites and iris in one mesh: split by colour. Never move the iris forward, it is then drawn over the eyelids `[confirmed in game]`; move the whites back 1.5 to 2 mm instead |
| Blink shape | `Eye_Close02`, needs `x1.25` | `E_Close` |
| Skin and cloth | Share one picture: pick skin faces by colour and give them their own glow | Same |
| Watch out | Body picture is 4096x2048: make it square first | Physics ids run out: drop every second joint in long chains, let neighbouring back-hair strands share joints |
