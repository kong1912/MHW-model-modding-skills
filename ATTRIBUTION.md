# Attribution & Third-Party Notices

This repository contains **only plain-text documentation (skills) and neutral Python utility scripts**. It does **not** include any game assets (`.mod3`, `.mrl3`, `.ctc`, `.ccl`, `.tex`, `.dds`, `.evhl`, `.lmt`, `.efx`), any third-party character/outfit models, or any derived mod binaries.

Before publishing any finished mod built with these workflows, users are solely responsible for verifying:
1. Game Terms of Service and modding guidelines;
2. Permissions and credit requirements from any base-shell / template mod author whose binary structures are reused;
3. Licensing and porting permissions from the original 3D model / texture authors (many VRChat, MMD, and commercial assets prohibit porting to other games).

---

## Upstream Knowledge Attribution

### `cece8258/mhwi-modding` (MIT License)

Selected reverse-engineering measurements, Blender modding pitfalls, `.mrl3`/`.tex` parameter recipes, outline material insights, and troubleshooting entries in this repository are adapted from and credited to **[cece8258/mhwi-modding](https://github.com/cece8258/mhwi-modding)**, which is distributed under the MIT License. Specific upstream-derived entries are marked with `cece8258/mhwi-modding (MIT)` inside the skill documents.

In accordance with its `NOTICE.md`, no game files, third-party assets, shell binaries, or private intermediate data from `cece8258/mhwi-modding` are redistributed here; only generalized technical findings and workflows are referenced.

The original MIT license text from `cece8258/mhwi-modding` (`LICENSE`) is reproduced below:

```text
MIT License

Copyright (c) 2026 <你的名字>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## MHW Modding Community Tool Authors

These skills and scripts rely on the file-format research and tooling built by the Monster Hunter: World modding community:

- **诸葛不太亮 (`chikichikibangbang`) & NSACloud** — *MHW Model Editor* ([GitHub](https://github.com/chikichikibangbang/MHW_Model_Editor) | [Nexus #8390](https://www.nexusmods.com/monsterhunterworld/mods/8390)), modern Blender `.mod3`, `.mrl3`, `.ctc`, `.ccl`, and `.tex` editor
- **Dimcirui** — *MHW EFX Editor* ([GitHub](https://github.com/Dimcirui/MHW-EFX-Editor) | [Nexus #8796](https://www.nexusmods.com/monsterhunterworld/mods/8796)), *MHW-FreeKinetics* ([GitHub](https://github.com/Dimcirui/MHW-FreeKinetics)), *Modding Toolkit* ([GitHub](https://github.com/Dimcirui/Modding-Toolkit)), *Standalone Face Driver (HelmFace)* ([Nexus #9006](https://www.nexusmods.com/monsterhunterworld/mods/9006)), and *Physic Bones Limit Unlocker (PartPhysics)* ([Nexus #9005](https://www.nexusmods.com/monsterhunterworld/mods/9005))
- **moon135246** — *MHW Model Editor - ShapeKeys* ([GitHub](https://github.com/moon135246/MHW-Model-Editor-ShapeKeys)) and *ShapeKeySystem-World* ([GitHub](https://github.com/moon135246/ShapeKeySystem-World)), shape-key faces and bodies for MHW:I (GPL-3.0). `scripts/hjt_port_kit/check/blink_signal.py` and `blink_preview.py` follow the plugin's blink maths and are therefore GPL-3.0-only; `lmtpy.py` beside them follows MHW-FreeKinetics' `.lmt` decoding and is GPL-3.0-only too (each file carries the notice; [licence text](https://www.gnu.org/licenses/gpl-3.0.html)), not MIT
- **wowo (`wowo-dot`)** — *MHW Anim Tools* (`mhw-anim-tools`, [GitHub](https://github.com/wowo-dot/mhw-anim-tools)), modern Blender 4.5 LTS `.lmt` / `.timl` add-on (MIT)
- **AsteriskAmpersand & CrazyT** — Legacy Blender 2.79 *Mod3-MHW-Importer* and *MHW-Free-HyperKinetics* plus foundational `.mod3` / `.mrl3` / `.ctc` / `.lmt` file-format research
- **Strackeror** — *Stracker's Loader* ([Nexus #1982](https://www.nexusmods.com/monsterhunterworld/mods/1982)), runtime mod & `nativePC` loader for MHW:I
- **Fexty12573** — *SharpPluginLoader* ([GitHub](https://github.com/Fexty12573/SharpPluginLoader)), C#/.NET runtime plugin framework for MHW:I
- **Microsoft DirectXTex** — `TexConv` ([GitHub](https://github.com/microsoft/DirectXTex)), texture compression and sRGB mipmap generator
- **MHVuze & WorldChunkTool contributors** — *WorldChunkTool* ([GitHub](https://github.com/MHVuze/WorldChunkTool)), game archive unpacker
- **MMD-Blender** (orig. powroupi, UuuNyaa & contributors) — *mmd_tools* ([GitHub](https://github.com/MMD-Blender/blender_mmd_tools)), PMX/VMD support for Blender
- **Blender Foundation** — Blender 3D creation suite
