# MHW Model Modding Skills

A portable, agent-ready collection of **9 structured AI skills** and **4 zero-dependency Python helper scripts** for **Monster Hunter: World / Iceborne** character, armor, physics, texture, face, and VFX modding.

Built from verified reverse-engineering notes, binary format specifications, and in-game-tested character/armor workflows, this repository gives AI coding agents (Claude Code, Antigravity, Cursor, OpenAI Codex, and any Agent Skills-compatible client) reliable, evidence-tagged domain knowledge instead of guesswork.

> **Text & scripts only:** This repository contains zero copyrighted game assets, zero third-party character models, and zero mod binaries. See [ATTRIBUTION.md](ATTRIBUTION.md) for full licensing and community tool credits.

---

## Skills Included (9)

| Skill | Scope | Entry Point |
|---|---|---|
| **mhw-mod-workflow** | End-to-end modding loop: intake, diagnosis, single-change iteration, visual/physics verification, backup-before-install, and reporting | [skills/mhw-mod-workflow/SKILL.md](skills/mhw-mod-workflow/SKILL.md) |
| **mhw-toolchain** | Blender headless (`blender -b`) execution, add-on setup, export flags, TexConv sRGB/mip rules, zip integrity, and preview limits | [skills/mhw-toolchain/SKILL.md](skills/mhw-toolchain/SKILL.md) |
| **mhw-file-formats** | Verified binary layouts & byte offsets for `.mod3`, `.mrl3`, `.tex`, `.ctc`, `.ccl`, `.lmt`, `.efx`, `.evhl`, `armor.am_dat`, `.gmd`, and slot paths | [skills/mhw-file-formats/SKILL.md](skills/mhw-file-formats/SKILL.md) |
| **mhw-physics** | `.ctc` chain & `.ccl` collider tuning: hybrid skirt weighting, backward-offset thigh capsules, zero-droop chest jiggle, hair chains, and PartPhysics IDs | [skills/mhw-physics/SKILL.md](skills/mhw-physics/SKILL.md) |
| **mhw-faces** | HelmFace rigging, `pl_face.lmt` facial bone offsets, blink/jaw shape-key-to-bone mapping, shape-key faces through ShapeKeySystem-World, sclera/eye fixes, and stylized/MMD face porting | [skills/mhw-faces/SKILL.md](skills/mhw-faces/SKILL.md) |
| **mhw-textures-paint** | `.tex` / BC7 / BC1 formats, RMT roughness/metallic channels, `.mrl3` shading recipes, blocky-texture fixes, and 3D cel-shaded inverted-hull outlines | [skills/mhw-textures-paint/SKILL.md](skills/mhw-textures-paint/SKILL.md) |
| **mhw-removable-outfits** | 5-piece armor slot budgeting, removable coats/accessories, phase-locked cross-piece physics sync, and multi-variant packaging checks | [skills/mhw-removable-outfits/SKILL.md](skills/mhw-removable-outfits/SKILL.md) |
| **mhw-effects** | `.efx` and `.epv` weapon/aura VFX workflows through EFX Editor, TIML/ribbon rules, and safe non-destructive editing | [skills/mhw-effects/SKILL.md](skills/mhw-effects/SKILL.md) |
| **mhw-troubleshooting** | Symptom-to-root-cause diagnostic table covering crashes, stiff/exploding cloth, outline desync, shrunken faces, vanilla bleed-through, and Blender traps | [skills/mhw-troubleshooting/SKILL.md](skills/mhw-troubleshooting/SKILL.md) |

---

## Quick-Start Installation

Clone the repository once:

```bash
git clone https://github.com/kong1912/MHW-model-modding-skills.git
```

Then point your AI coding tool to the `skills/` directory:

### Claude Code
Copy (or symlink) the skill folders into either your project's `.claude/skills/` or your user-wide `~/.claude/skills/`:

```bash
# Project-local install (recommended inside your MHW modding workspace)
mkdir -p .claude/skills
cp -r MHW-model-modding-skills/skills/* .claude/skills/

# Or global install for all projects
mkdir -p ~/.claude/skills
cp -r MHW-model-modding-skills/skills/* ~/.claude/skills/
```

### Antigravity
Copy the skill folders into your workspace `.agents/skills/` (or global `~/.gemini/antigravity/skills/`):

```bash
# Workspace-local install
mkdir -p .agents/skills
cp -r MHW-model-modding-skills/skills/* .agents/skills/

# Or global install
mkdir -p ~/.gemini/antigravity/skills
cp -r MHW-model-modding-skills/skills/* ~/.gemini/antigravity/skills/
```

### Cursor
Copy the skill folders into `.cursor/skills/` in your modding workspace (or `~/.cursor/skills/` globally):

```bash
mkdir -p .cursor/skills
cp -r MHW-model-modding-skills/skills/* .cursor/skills/
```

### OpenAI Codex
Copy the skill folders into `.agents/skills/` inside your workspace or `~/.agents/skills/` globally:

```bash
mkdir -p ~/.agents/skills
cp -r MHW-model-modding-skills/skills/* ~/.agents/skills/
```

---

## Portable Helper Scripts

The 4 single-file scripts in [scripts/](scripts/README.md) require only Python 3 (zero third-party dependencies). The two folders have their own requirements:

| Script | Purpose |
|---|---|
| [scripts/armor_id_lookup.py](scripts/armor_id_lookup.py) | Search armor names <-> `plNNN_NNNN` folder IDs directly from unpacked `armor.am_dat` + `armor_eng.gmd` |
| [scripts/slot_relocate.py](scripts/slot_relocate.py) | Relocate any HelmFace character mod `.zip` or `nativePC/` dir from `pl<SRC>` to `pl<DST>` with neutralized `.evhl` and full 5-piece `.ctc`/`.ccl` coverage |
| [scripts/mod_verify.py](scripts/mod_verify.py) | Validate any MHW mod `.zip` or `nativePC/` dir (MOD3/MRL3/CTC/CCL/TEX/EVHL headers, exact lengths, texture paths, and cross-piece PartPhysics bone-ID collisions) |
| [scripts/evhl_neutralize.py](scripts/evhl_neutralize.py) | Inspect or neutralize `.evhl` face scale (`0x0C` -> `(1, 1, 1)`) and visibility flag (`0x26` -> `1`) |
| [scripts/hjt_port_kit/](scripts/hjt_port_kit/README.md) | Port a downloaded game model to a finished HelmFace zip with one settings file per character, and check any finished HelmFace zip (rules, closed eyes, pictures). Needs `bpy` on Linux / WSL |
| [scripts/weapon_effect_map/](scripts/weapon_effect_map/) | Read out which effects every weapon move, projectile and table plays (source of the [weapon effect maps](skills/mhw-effects/reference/weapon-maps/README.md)) |

See [scripts/README.md](scripts/README.md) for full command-line examples.

---

## Required External Tools

These skills assume you have the standard MHW modding toolchain installed locally:

| Tool | Role | Source |
|---|---|---|
| **Blender** (4.5 LTS / 5.x) | 3D mesh, rigging, headless scripting, and preview rendering | [blender.org](https://www.blender.org/) |
| **MHW Model Editor** (诸葛不太亮 / chikichikibangbang & NSACloud) | Import/export `.mod3`, `.mrl3`, `.ctc`, `.ccl`, and `.tex` in Blender (replaces legacy Blender 2.79 `Mod3-MHW-Importer`) — [Skill Guide](skills/mhw-toolchain/reference/addons/mhw-model-editor.md) | [GitHub — MHW_Model_Editor](https://github.com/chikichikibangbang/MHW_Model_Editor) \| [Nexus #8390](https://www.nexusmods.com/monsterhunterworld/mods/8390) |
| **Modding Toolkit** (Dimcirui) | Blender 4.x+ Capcom / MHWI bone-mapping, rigging, and modding utilities — [Skill Guide](skills/mhw-toolchain/reference/addons/mhw-modding-toolkit.md) | [GitHub — Dimcirui/Modding-Toolkit](https://github.com/Dimcirui/Modding-Toolkit) |
| **MHW EFX Editor** (Dimcirui) | Import/export `.efx`, `.epv3`, `.uvs`, and `.timl` VFX files in Blender — [Skill Guide](skills/mhw-toolchain/reference/addons/mhw-efx-editor.md) | [Nexus #8796](https://www.nexusmods.com/monsterhunterworld/mods/8796) (newest, 0.7.8+) \| [GitHub — Dimcirui/MHW-EFX-Editor](https://github.com/Dimcirui/MHW-EFX-Editor) (older 0.7.1) |
| **MHW Anim Tools** (wowo / `wowo-dot`) | Modern Blender 4.5 LTS `.lmt` / `.timl` animation import/export add-on (MIT) — [Skill Guide](skills/mhw-toolchain/reference/addons/mhw-anim-tools.md) | [GitHub — wowo-dot/mhw-anim-tools](https://github.com/wowo-dot/mhw-anim-tools) |
| **MHW-FreeKinetics** (Dimcirui; orig. AsteriskAmpersand) | Blender 4.x port of `MHW-Free-HyperKinetics` for `.lmt` animation import/export — [Skill Guide](skills/mhw-toolchain/reference/addons/mhw-freekinetics.md) | [GitHub — Dimcirui/MHW-FreeKinetics](https://github.com/Dimcirui/MHW-FreeKinetics) |
| **mmd_tools** (MMD-Blender) | PMX/VMD model and motion import/export in Blender | [GitHub — MMD-Blender/blender_mmd_tools](https://github.com/MMD-Blender/blender_mmd_tools) |
| **TexConv** (Microsoft DirectXTex) | Convert PNGs to BC7/BC1 DDS payloads for `.tex` packing (`-srgb` for albedo) | [GitHub — microsoft/DirectXTex](https://github.com/microsoft/DirectXTex) |
| **WorldChunkTool** (MHVuze) | Unpack vanilla `chunkG0.bin`..`chunkG63.bin` game archives into `<UNPACKED_CHUNKS>` | [GitHub — MHVuze/WorldChunkTool](https://github.com/MHVuze/WorldChunkTool) |
| **Stracker's Loader** (Strackeror) | Required runtime loader for custom MHW mods & `nativePC` plugins | [Nexus #1982](https://www.nexusmods.com/monsterhunterworld/mods/1982) |
| **SharpPluginLoader** (Fexty12573) | C#/.NET runtime plugin framework for MHW:I | [GitHub — Fexty12573/SharpPluginLoader](https://github.com/Fexty12573/SharpPluginLoader) |
| **Standalone Face Driver (HelmFace)** (Dimcirui) | Enables custom anime/character heads with facial animation in the helm slot | [Nexus #9006](https://www.nexusmods.com/monsterhunterworld/mods/9006) |
| **Physic Bones Limit Unlocker (PartPhysics)** (Dimcirui) | Enables independent `.ctc`/`.ccl` physics chains across armor pieces (IDs `0..511`) | [Nexus #9005](https://www.nexusmods.com/monsterhunterworld/mods/9005) |

### Companion Tools

- **[Ezekial711/MonsterHunterWorldModding](https://github.com/Ezekial711/MonsterHunterWorldModding)** *(external reference, ID lookup tables only)* — Community wiki with Armor / Weapon / Monster ID pages, usable as a fallback when `<UNPACKED_CHUNKS>` is unavailable for `scripts/armor_id_lookup.py`. **Do not follow its legacy Blender 2.79 tooling or workflow guides.**

- **[mhw-physics-preview](https://github.com/kong1912/mhw-physics-preview)** — Offline `.ctc`/`.ccl` cloth & hair physics previewer and orphan physics-bone checker (`pp_sim.py`, `pp_orphans.py`, `pp_lmt_dump.py`), plus a Blender add-on (`blender_addon/`, v1.2+) that bakes the same solver on the real mesh in the viewport with real hunter motions and the follow fix. Auto-detects any `plNNN_NNNN` armor slot in a mod `.zip`, runs with built-in procedural motion (`--simple`) or dumped `.lmt` clips (`--motions`), and renders front/side `.mp4` previews alongside per-chain metrics (see [preview-limits.md](skills/mhw-toolchain/reference/preview-limits.md)).

---

## Evidence-Tag Legend

Every technical rule, offset, and tuning recipe across the skills carries an explicit provenance tag so you and your agent know how strongly a claim is verified:

- **`[confirmed in game]`** — Observed working or failing directly inside Monster Hunter: World / Iceborne.
- **`[measured]`** — Verified quantitatively by binary inspection, byte-diffing, Python parsing, or offline Blender/simulator renders.
- **`[untested]`** — Derived from community documentation, another mod's files, or theory; verify in game before relying on it for a release.

---

## License & Attribution

- Licensed under the **MIT License** — see [LICENSE](LICENSE). Exception: three files in `scripts/hjt_port_kit/check/` are GPL-3.0, see [ATTRIBUTION.md](ATTRIBUTION.md).
- Incorporates and builds upon selected reverse-engineering notes and techniques from [cece8258/mhwi-modding](https://github.com/cece8258/mhwi-modding) (MIT License) alongside community MHW modding tools. See [ATTRIBUTION.md](ATTRIBUTION.md) for full details and notices.
