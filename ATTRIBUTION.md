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

- **Strackeror** — *Stracker's Loader* (runtime mod & nativePC plugin loader for MHW:I)
- **Dimcirui** — *HelmFace* and *PartPhysics* plugins enabling custom animated character heads and cross-piece armor cloth/hair physics
- **AsteriskAmpersand** & **NSE** — *MHW Mod3 Importer* / *MHW Model Editor* (Blender `.mod3`, `.mrl3`, `.ctc`, `.ccl` format research and add-ons)
- **MHW EFX Editor** authors & contributors — Blender `.efx` / `.epv` editor and pure-Python format codecs
- **MHW_FreeKinetics** authors & contributors — Blender `.lmt` motion import/export add-on
- **Microsoft DirectXTex** — `TexConv` texture compression and sRGB mipmap generator
- **MHVuze** & **WorldChunkTool** contributors — `WorldChunkTool` game archive unpacker
- **mmd_tools** (powroupi / UuuNyaa & contributors) — PMX/VMD support for Blender
- **Blender Foundation** — Blender 3D creation suite
