# The Button Route: a Game Rip to a Finished Port, Clicked in Blender

One character from the unpacked `.uemodel` to the finished zip with add-on buttons, and by hand only where a person has to look. Use it when the owner wants to do or understand the port in Blender, or for a tutorial. For an unattended build use [`hjt_port_kit`](../../../scripts/hjt_port_kit/README.md) instead ([HJT guide](hjtstudio-sources.md) §9).

> **State.** Chisa (Wuthering Waves) on Death Stench (`pl026_0000`): built with these buttons, plays in game `[confirmed in game]`. The whole route was then clicked with mouse and keyboard in Blender `4.5.9`; that file gave the same positions, physics and collisions as the tested one `[measured]`. Honkai: Star Rail and Genshin Impact have bone templates, `[untested]` in game. **Make MHW Face Shapes** is for Wuthering Waves only.

**Needs:** Blender 4.5 LTS (in 5.3 `Create Full Body Collisions` and the angle limits fail), UEFormat, [gacha-setup-mhw](https://github.com/kong1912/gacha-setup-mhw) with its physics and check buttons, Modding Toolkit `2.15.4`, and the ShapeKeys fork of MHW Model Editor (never enabled together with the normal one). In game: HelmFace, PartPhysics, ShapeKeySystem-World.

## 1. Steps and the Count That Proves Each One

The counts are for the Chisa example. On another character write down your own; what matters is that a number is checked before the next step.

| # | Do | Check |
|---|---|---|
| 1 | Gacha Setup > **Run MHW Prep**, pick the `.uemodel` | 402 bones, face / hair / body parts, 3 outlines |
| 2 | **Make MHW Face Shapes** (before step 4, not possible after it) | 17 shapes + Basis, all at 0 |
| 3 | Select the skeleton, **Add Bone Templates to Modding Toolkit** | The message names the right game. If it warns about clothes below the feet, untick "Put the lowest mesh point on the ground" in step 4 |
| 4 | MOD Toolkit (MT Framework / MHWI) > **One-Click Convert World Model** | 462 bones, arms level, head as high as the hunter's |
| 5 | Pose Mode, Select Pattern on the tiny strap bones, **Merge into Parent** | 102 selected, 360 bones left |
| 6 | MHW Mesh > **Create Mod3 Collection** `f_helm`, copy the skeleton into it, delete all bones the face does not need, **One-Click Add Facial Bones** | 78, then 204 bones |
| 7 | Face, eyes and face outline: into the helm collection, parent to the helm skeleton (Object, Keep Transform) **and** set it in each Armature modifier | Three modifiers changed |
| 8 | **Make Eyes Look Around** | Both blink shapes at 1: no iris from the front, left or right. Back to 0 |
| 9 | Delete the old shape keys of the body parts, then coat follows skirt **by hand** (section 2) | At most 6 weights per point, sum 1 |
| 10 | **Rename Physics Bones** with the PartPhysics box ticked: hair to the arm piece, clothes to the body piece | Two skeletons, each under 255 bones (208 / 238) |
| 11 | Per skeleton: **Clear Mark** (section 3), then **One-Click Create Chain** with "Create Directly" and "Auto Create Collection" | 27 body + 29 arm chains, none on arms, neck or fingers |
| 12 | Active CTC Collection = **body**, **Create Full Body Collisions**, then **Set Cloth and Hair Physics** and **Add Head Ball** | 18 shapes + 1 ball |
| 13 | Skin gets its own material where its picture is darker than the face ([glow](../../mhw-textures-paint/reference/formats-glow.md) §5), then **Rename Meshes** | Part name after `__` = material name |
| 14 | Unhide everything (`Alt+H`), **MRL3 Generator** once per piece, Toon on; outline materials `Surface Coef` second number `225` -> `17`; see-through cloth `Surface Coef` `1 / 17` and `Alpha Coef` `128 / 112 / 5 / 0`; glow numbers | One material per part |
| 15 | **Straighten every skeleton** (section 4), then **Check My Mod** | No crosses |
| 16 | Export `.mod3` (Invisible Mantles Mod Fix off), `.mrl3`, `.ctc` + `.ccl` | The two `.ccl` files: 1,232 bytes and 16 bytes. Copy the big one over the empty one and keep the file name |
| 17 | Blank `.mod3` for waist and leg, a neutral `.evhl` for the helm, zip `nativePC` | [`final_check.sh`](../../../scripts/hjt_port_kit/README.md) on the zip |

## 2. By Hand on Purpose: Cloth That Follows Cloth

MHW cloth collides with the body, never with other cloth. So the lower coat copies the skirt's weights, and long front hair locks copy the coat's:

1. Copy the skirt pieces to a helper mesh. Count its points: a piece of coat taken by mistake ruins the result.
2. On each coat layer paint a gradient mask (example: from 20 cm down to 11 cm above the hips), then Data Transfer > Vertex Groups, Nearest Face Interpolated, masked. Limit Total 6, Normalize All with Lock Active off.
3. Front locks: the same from a copy of the finished clothes, from chin (52 cm) to chest (40 cm).
4. Outlines copy last: hair by Topology from a joined copy in the same point order, body by Nearest Vertex below the waist.

There is no button for it because the start height is a matter of looking `[confirmed in game]` (coat no longer sinks into the skirt).

## 3. Trap: Physics on Arms, Neck and Fingers

After One-Click Convert the hunter skeleton already carries chain marks. The chain window then **hides** "Create Directly", uses the old marks, and builds chains on real body bones (`003>004`, `006>043`, the fingers): 28 + 41 chains instead of 27 + 29 `[measured]`.

**Fix, for each skeleton:** Pose Mode, `A`, MOD Toolkit > Skeleton & Mesh Convert > Physics Workflow > **Clear Mark** (`modder.clear_chain_role`), `Alt+A`. Now the window shows a warning and the "Create Directly" box. In scripts, `mhwi.auto_create_chains` with `has_no_markers=True, auto_refresh=True` does the same.

## 4. Trap: a Bent Skeleton Is Baked into the Export

The `.mod3` exporter writes the mesh **as it is posed**, but the bones at rest. An elbow bent by 14° for a test, and only half undone, left the whole game animation with a broken forearm `[confirmed in game]` (the fault), `[measured]` (cause: 5,758 of 103,832 points moved, no bone moved; the same file exported with the pose cleared matched the good build).

- After every Pose Mode test and always before export: each skeleton, Pose Mode, `A`, `Alt+G`, `Alt+R`, `Alt+S`. Do not rely on `Ctrl+Z`.
- The mistake travels through every later file, and no rule check sees it: `mod_verify.py`, `final_check.sh` and Check My Mod all stay quiet. Compare left and right hand height in the standing picture.
- Script guard: every `pose.bones[*].matrix_basis` must be the identity.

## 5. More Traps from This Route

| Trap | What happens | Do |
|---|---|---|
| Parts hidden during the MRL3 Generator | They are not split by material and get the wrong picture | `Alt+H` first |
| MRL3 Generator pressed twice | Every material exists twice | Delete the first `.mrl3` collection |
| Part renamed, material not (or the other way round) | The export takes the material from the **part name** after `__` | Rename Meshes after every material change |
| Collisions made while the arm collection is active | Body cloth falls through | Set the body collection first |
| Head ball made by hand | MHW Model Editor writes the hidden end point 100 times too far | Add Head Ball sets it right |
| Menus used while an export still runs | The typed path goes into the 3D view as shortcuts | Wait for the file window to close; if it happened, reopen the saved file |
