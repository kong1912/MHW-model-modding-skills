# Review Checklist & Report Template

Evidence tags follow [../SKILL.md](../SKILL.md) (`[confirmed in game]`, `[measured]`, `[untested]`).

## 1. Pre-Delivery Verification Checklist

Run every applicable check on the **packaged zip** (not only the intermediate build directory) `[measured]`:

| Check | Requirement | Tag |
|---|---|---|
| Structural & binary check | Run [mod_verify.py](../../../scripts/mod_verify.py) on the final zip: valid magic/lengths for MOD3/MRL3/CTC/CCL/TEX/EVHL, zero cross-piece CTC bone ID collisions, zero missing MRL3 textures, zero stale slot paths, neutralized `.evhl` (`0x0C` scale `1.0`, `0x26` flag `1`). | `[measured]` |
| Final check (HelmFace characters) | Run [`final_check.sh`](../../../scripts/hjt_port_kit/README.md) on the final zip and look at every picture on the sheet. Compare the md5 on the sheet with the installed file: pictures from a build folder once hid a blink fault that was in the zip. | `[measured]` |
| Diff discipline | Diff every entry against the previous working zip; only planned files differ. Re-read every entry from the written zip and verify CRC32/MD5 matches build outputs. | `[measured]` |
| Mesh safety (if `.mod3` changed) | 1) Confirm byte/vertex deltas stay inside planned scope; 2) Verify no cross-piece bone ID collision; 3) Same-skeleton pose test shows `0.0 cm` drift outside edited vertices; 4) Full-body + close-up renders with nothing hidden. | `[confirmed in game]` |
| Full-body renders | Idle + posed/run views, front / side / back, `>= 1600 px` tall, bright neutral light, game-recipe textures. | `[measured]` |
| Close-up renders | Every edited region shown alongside untouched neighboring geometry/textures (side-by-side `Before | After` when fixing a defect). | `[measured]` |
| Backface culling | Enabled for single-sided game materials; two-sided preview hides flipped windings and lets linings bleed over exterior colors. | `[measured]` |
| Custom normals | Render with real stored split normals under raking side light; check `corner_normals` vs. `vertex_normals` for `> 90°` inward flips (`cece8258/mhwi-modding (MIT)`). | `[measured]` |
| Alpha materials | Draw alpha-cut and overlay materials with alpha enabled so lace, lashes, and hair cards do not render as solid black blocks. | `[measured]` |
| Face expressions | Check rest, full blink, half-blink, sleep, smile, angry, and Guild Card poses (see [mhw-faces](../../mhw-faces/SKILL.md)). | `[confirmed in game]` |
| Cloth & hair physics | Run [mhw-physics-preview](https://github.com/kong1912/mhw-physics-preview) (`pp_orphans.py` + `pp_sim.py --simple --fast` or dumped `--motions`, or the Blender add-on's **Bake Preview** on the real mesh); judge cloth on settled frames, not frame 0; cross-check chain parameters against proven ranges in [mhw-physics](../../mhw-physics/SKILL.md). | `[measured]` |
| Paint & texture seams | Inspect 3D seam blends and mip chains; confirm zero flat-fill patches, tone jumps, or black alpha halos (see [mhw-textures-paint](../../mhw-textures-paint/SKILL.md)). | `[confirmed in game]` |

### Offline Preview Caveats

- Offline physics and VFX simulators are **relative comparison tools**, not Capcom's in-game engine. See [mhw-toolchain/reference/preview-limits.md](../../mhw-toolchain/reference/preview-limits.md) for known blind spots (rest-frame drift, half-radius collisions, unmodeled transparency sorting).
- If an offline preview cannot reproduce a symptom seen in gameplay footage, state that explicitly instead of claiming a fix from simulation metrics alone `[measured]`.

## 2. Independent Final Inspection

Before shipping a build:
1. Open the final rendered contact sheets directly (do not rely solely on numeric pass/fail logs — a single scalar metric can pass while visual renders show obvious defects `[measured]`).
2. Compare against the source reference or the last approved build.
3. Explicitly note anything that remains imperfect or unverified in game.

## 3. Structured Report Template

Keep reports clear, self-contained, and concise. Match technical detail to the audience (plain language for end-users; include MD5 hashes and changed file lists for build tracking):

```text
<Mod / Armor Slot> — <Task Summary>: <One-line result>

Changed:
- <Concise summary of visual/physics/file changes>
- Archive: "<mod_name>.zip" (<old_md5> -> <new_md5>)
- Backup: "<backup_filename>.zip"
- Verification: mod_verify.py PASS (<N> files, 0 errors)

How to test:
1. Disable any conflicting mod using slot <plNNN_MMMM>.
2. Toggle "<mod_name>.zip" OFF and ON in the mod manager (clean any listed leftovers from <MHW_DIR>/nativePC/).
3. Restart Monster Hunter World completely.
4. Equip <Armor Set / Layered Set> (and enable HelmFace + PartPhysics + Face Preset 7 if applicable).

Open / Unverified:
- <Items not yet confirmed in game, or known limitations>

Previews:
- <Paths or links to before/after comparison images>
```

### Reporting Rules

- Never label an issue **"fixed"** until it has been verified in game (`[confirmed in game]`); prior to that, report it as ready for in-game testing (`[measured]`).
- When presenting design choices (e.g., two silhouette or shading variants), show labeled side-by-side renders (`A | B`) so the differences are immediately obvious.
- If a file copy or deletion into `<MHW_DIR>` was blocked by OS permissions, state the exact path and manual step required.
