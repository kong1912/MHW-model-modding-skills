#!/usr/bin/env python3
"""Validate any Monster Hunter: World character/armor mod (.zip or nativePC dir).

Zero-dependency standalone CLI validator.

Checks performed:
  - Archive integrity (ZIP CRC check when given a .zip)
  - Slot completeness (all 5 armor pieces helm/body/arm/wst/leg and physics coverage)
  - MOD3 magic ("MOD\\0"), bone count (<= 255), per-mesh vertex limits (<= 65535),
    and material-to-MRL3 JAMCRC hash matching
  - MRL3 magic ("MRL\\0"), table bounds, bundled .tex resolution, and old-slot leak detection
  - CTC magic ("CTC\\0"), exact length (80 + ch*80 + nd*112 == len), chain-node sum,
    and cross-piece PartPhysics bone-ID collision detection (u16 at node +72)
  - CCL magic ("CCL\\0"), version (0x00080618), exact length (16 + cnt*64 == len),
    and sphere bone/position symmetry
  - TEX magic ("TEX\\0"), header bounds, non-zero dimensions & mip count
  - EVHL magic ("EVHL" at +4), face scale at 0x0C == (1, 1, 1), flag at 0x26 == 1
  - EVBD / EVAM magic checks when present
"""

from __future__ import annotations

import argparse
import math
import pathlib
import re
import struct
import sys
import zipfile
import zlib
from collections import defaultdict

PIECES = ("helm", "body", "arm", "wst", "leg")
SLOT_FILE_RE = re.compile(
    r"^nativePC/pl/([fm])_equip/(pl\d{3}_\d{4})/(helm|body|arm|wst|leg)/mod/"
    r"([fm])_(helm|body|arm|wst|leg)(\d{3}_\d{4})\.([a-z0-9]+)$",
    re.IGNORECASE,
)
ANY_SLOT_RE = re.compile(r"pl(\d{3}_\d{4})", re.IGNORECASE)


def jamcrc(name: str) -> int:
    return (~zlib.crc32(name.encode("ascii"))) & 0xFFFFFFFF


def load_mod_files(target: pathlib.Path) -> tuple[dict[str, bytes], str]:
    files: dict[str, bytes] = {}
    if target.is_file() and target.suffix.lower() == ".zip":
        with zipfile.ZipFile(target, "r") as zf:
            bad = zf.testzip()
            if bad is not None:
                raise ValueError(f"ZIP CRC error in member: {bad}")
            for info in zf.infolist():
                if info.is_dir():
                    continue
                norm = info.filename.replace("\\", "/").lstrip("/")
                files[norm] = zf.read(info.filename)
        return files, "zip"

    if target.is_dir():
        root = target.parent if target.name.lower() == "nativepc" else target
        native = root / "nativePC"
        if not native.is_dir():
            raise ValueError(f"Directory does not contain nativePC/: {target}")
        for p in sorted(native.rglob("*")):
            if p.is_file():
                files[p.relative_to(root).as_posix()] = p.read_bytes()
        return files, "dir"

    raise FileNotFoundError(f"Input must be a .zip file or nativePC directory: {target}")


def check_mod3(data: bytes, label: str, errors: list[str], warnings: list[str]) -> tuple[list[str], int, int]:
    if len(data) < 0x50 or data[:4] != b"MOD\x00":
        errors.append(f"{label}: invalid MOD3 magic or truncated header ({len(data)}B)")
        return [], 0, 0
    n_bones, n_meshes, n_mats = struct.unpack_from("<HHH", data, 6)
    _bone_off, _grp_off, mat_off, mesh_off = struct.unpack_from("<4Q", data, 0x30)

    if n_bones > 255:
        errors.append(f"{label}: MOD3 bone count {n_bones} exceeds hunter piece limit 255")

    mats: list[str] = []
    if mat_off + n_mats * 128 > len(data):
        errors.append(f"{label}: MOD3 material table out of bounds")
    else:
        for i in range(n_mats):
            raw = data[mat_off + 128 * i : mat_off + 128 * (i + 1)]
            mats.append(raw.split(b"\x00")[0].decode("latin1"))

    if mesh_off + n_meshes * 0x50 > len(data):
        errors.append(f"{label}: MOD3 mesh table out of bounds")
    else:
        for i in range(n_meshes):
            _sf, vcount, _gid, mid = struct.unpack_from("<HHHH", data, mesh_off + i * 0x50)
            mname = mats[mid] if mid < len(mats) else f"mat#{mid}"
            if vcount > 65535:
                errors.append(f"{label}: mesh {i} ({mname}) vertex count {vcount} > 65535")
            elif vcount > 65000:
                warnings.append(f"{label}: mesh {i} ({mname}) vertex count {vcount} near 65535 cap")

    return mats, n_bones, n_meshes


def check_mrl3(data: bytes, label: str, errors: list[str]) -> tuple[set[int], list[str]]:
    if len(data) < 0x28 or data[:4] != b"MRL\x00":
        errors.append(f"{label}: invalid MRL3 magic or truncated header ({len(data)}B)")
        return set(), []
    n_mat, n_tex = struct.unpack_from("<II", data, 0x10)
    t_off, m_off = struct.unpack_from("<QQ", data, 0x18)

    tex_paths: list[str] = []
    if t_off + n_tex * 0x110 > len(data):
        errors.append(f"{label}: MRL3 texture table out of bounds")
    else:
        for i in range(n_tex):
            a = t_off + i * 0x110 + 16
            tex_paths.append(data[a : a + 0xF0].split(b"\x00")[0].decode("latin1"))

    mat_hashes: set[int] = set()
    if m_off + n_mat * 0x38 > len(data):
        errors.append(f"{label}: MRL3 material table out of bounds")
    else:
        for i in range(n_mat):
            mat_hashes.add(struct.unpack_from("<I", data, m_off + i * 0x38 + 4)[0])

    return mat_hashes, tex_paths


def check_ctc(data: bytes, label: str, errors: list[str]) -> tuple[int, int, list[int]]:
    if len(data) < 80 or data[:4] != b"CTC\x00":
        errors.append(f"{label}: invalid CTC magic or truncated header ({len(data)}B)")
        return 0, 0, []
    n_ch, n_nd = struct.unpack_from("<II", data, 0x10)
    expected = 80 + n_ch * 80 + n_nd * 112
    if len(data) != expected:
        errors.append(
            f"{label}: CTC length mismatch ({len(data)}B != 80 + {n_ch}*80 + {n_nd}*112 = {expected}B)"
        )
        return n_ch, n_nd, []

    node_off = 80 + n_ch * 80
    chain_sum = sum(data[80 + ci * 80] for ci in range(n_ch))
    if chain_sum != n_nd:
        errors.append(f"{label}: CTC chain node count sum ({chain_sum}) != header node count ({n_nd})")

    ids = [struct.unpack_from("<H", data, node_off + i * 112 + 72)[0] for i in range(n_nd)]
    return n_ch, n_nd, ids


def check_ccl(data: bytes, label: str, errors: list[str], warnings: list[str]) -> int:
    if len(data) < 16 or data[:4] != b"CCL\x00":
        errors.append(f"{label}: invalid CCL magic or truncated header ({len(data)}B)")
        return 0
    ver, cnt = struct.unpack_from("<II", data, 4)
    if ver != 0x00080618:
        warnings.append(f"{label}: unexpected CCL version {ver:#010x} (expected 0x00080618)")
    expected = 16 + cnt * 64
    if len(data) != expected:
        errors.append(f"{label}: CCL length mismatch ({len(data)}B != 16 + {cnt}*64 = {expected}B)")
        return cnt
    for i in range(cnt):
        e = data[16 + i * 64 : 16 + (i + 1) * 64]
        b_a, b_b, shape_type = struct.unpack_from("<HHB", e, 4)
        p_a = struct.unpack_from("<fff", e, 16)
        p_b = struct.unpack_from("<fff", e, 32)
        if shape_type == 0 and (b_a != b_b or p_a != p_b):
            errors.append(f"{label}: CCL sphere #{i} mismatch (bA={b_a}, bB={b_b}, pA={p_a}, pB={p_b})")
    return cnt


def check_tex(data: bytes, label: str, errors: list[str]) -> tuple[int, int, int]:
    if len(data) < 0xB8 or data[:4] != b"TEX\x00":
        errors.append(f"{label}: invalid TEX magic or truncated header ({len(data)}B)")
        return 0, 0, 0
    mips, width, height = struct.unpack_from("<III", data, 0x14)
    if mips == 0 or width == 0 or height == 0:
        errors.append(f"{label}: invalid TEX dimensions ({width}x{height}, mips={mips})")
    min_sz = 0xB8 + mips * 8
    if len(data) < min_sz:
        errors.append(f"{label}: TEX truncated ({len(data)}B < header+miptable {min_sz}B)")
    return width, height, mips


def check_evhl(
    data: bytes,
    label: str,
    errors: list[str],
    warnings: list[str],
    strict_evhl: bool,
) -> tuple[tuple[float, float, float], int, bool]:
    if len(data) < 0x27 or data[4:8] != b"EVHL":
        errors.append(f"{label}: invalid EVHL magic or truncated ({len(data)}B)")
        return (0.0, 0.0, 0.0), -1, False
    scale = struct.unpack_from("<3f", data, 0x0C)
    flag = data[0x26]
    neutral = (
        all(math.isclose(s, 1.0, rel_tol=0.0, abs_tol=1e-6) for s in scale)
        and flag == 1
    )
    if not neutral:
        msg = (
            f"{label}: non-neutral EVHL (scale=({scale[0]:.4g},{scale[1]:.4g},{scale[2]:.4g}), "
            f"flag={flag}; HelmFace mods normally expect (1,1,1) and flag=1)"
        )
        if strict_evhl:
            errors.append(msg)
        else:
            warnings.append(msg)
    return scale, flag, neutral


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="mod_verify.py",
        description="Validate an MHW character/armor mod (.zip or unpacked nativePC/ directory).",
    )
    p.add_argument(
        "target",
        type=pathlib.Path,
        help="Path to mod .zip archive or unpacked directory containing nativePC/.",
    )
    p.add_argument(
        "--strict-evhl",
        action="store_true",
        help="Treat non-neutral .evhl face scale/flag as an error instead of a warning.",
    )
    p.add_argument(
        "--strict-warnings",
        action="store_true",
        help="Exit non-zero if any warnings are reported.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        files, src_kind = load_mod_files(args.target)
    except (ValueError, FileNotFoundError, zipfile.BadZipFile) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    print(f"=== MHW MOD VERIFY ({src_kind}): {args.target.name} ({len(files)} files) ===")

    errors: list[str] = []
    warnings: list[str] = []

    tex_paths_lower = {k.lower() for k in files if k.lower().endswith(".tex")}
    # Validate every bundled .tex file
    tex_count = 0
    for rel, data in sorted(files.items()):
        if rel.lower().endswith(".tex"):
            check_tex(data, rel, errors)
            tex_count += 1

    # Organize equipment files by (gender, slot_folder) -> piece -> ext -> (rel, bytes)
    slots: dict[tuple[str, str], dict[str, dict[str, tuple[str, bytes]]]] = defaultdict(
        lambda: defaultdict(dict)
    )
    for rel, data in sorted(files.items()):
        m = SLOT_FILE_RE.match(rel)
        if m:
            g1, slot_folder, piece1, g2, piece2, file_id, ext = m.groups()
            if g1.lower() != g2.lower() or piece1.lower() != piece2.lower():
                errors.append(f"{rel}: filename gender/piece does not match directory")
            if slot_folder.lower() != f"pl{file_id}".lower():
                errors.append(f"{rel}: filename slot ID pl{file_id} does not match folder {slot_folder}")
            slots[(g1.lower(), slot_folder.lower())][piece1.lower()][ext.lower()] = (rel, data)
        else:
            ext = pathlib.Path(rel).suffix.lower().lstrip(".")
            if ext == "mod3":
                check_mod3(data, rel, errors, warnings)
            elif ext == "mrl3":
                check_mrl3(data, rel, errors)
            elif ext == "ctc":
                check_ctc(data, rel, errors)
            elif ext == "ccl":
                check_ccl(data, rel, errors, warnings)
            elif ext == "evhl":
                check_evhl(data, rel, errors, warnings, args.strict_evhl)

    if not slots:
        warnings.append("No standard nativePC/pl/<f|m>_equip/plNNN_NNNN/ equipment slots detected.")

    for (gender, slot_folder), piece_map in sorted(slots.items()):
        print(f"\nSlot: {gender}_equip/{slot_folder} ({len(piece_map)}/5 pieces present)")
        used_phys_ids: dict[int, str] = {}

        for piece in PIECES:
            exts = piece_map.get(piece, {})
            if not exts:
                print(f"  [{piece:4s}] (not bundled)")
                continue

            mod_summary = "-"
            mod_mats: list[str] = []
            if "mod3" in exts:
                rel, data = exts["mod3"]
                mod_mats, nb, nm = check_mod3(data, rel, errors, warnings)
                mod_summary = f"{len(data):7d}B ({nb:3d}b/{nm:2d}m)"

            mrl_summary = "-"
            if "mrl3" in exts:
                rel, data = exts["mrl3"]
                mhashes, mtexs = check_mrl3(data, rel, errors)
                mrl_summary = f"{len(mhashes)}mat/{len(mtexs)}tex"

                if mod_mats:
                    missing_mats = [m for m in mod_mats if jamcrc(m) not in mhashes]
                    if missing_mats:
                        errors.append(f"{rel}: MOD3 materials missing from MRL3: {missing_mats}")

                for tp in mtexs:
                    tp_norm = tp.replace("\\", "/")
                    # Detect old-slot texture path leaks (references a different plNNN_NNNN folder)
                    m_other = ANY_SLOT_RE.search(tp_norm)
                    if m_other:
                        ref_slot = f"pl{m_other.group(1).lower()}"
                        if ref_slot != slot_folder and ref_slot != "pl000_0000":
                            rel_tex = ("nativePC/" + tp_norm + ".tex").lower()
                            if rel_tex not in tex_paths_lower:
                                errors.append(
                                    f"{rel}: texture path references other slot {ref_slot} "
                                    f"(possible old-slot leak, not bundled): {tp}"
                                )
                            else:
                                warnings.append(
                                    f"{rel}: texture path references other slot {ref_slot}: {tp}"
                                )

                    rel_tex = ("nativePC/" + tp_norm + ".tex").lower()
                    if rel_tex.startswith("nativepc/pl/"):
                        # Allow vanilla shared pl000_0000 / common base textures if not bundled
                        if "pl000_" not in rel_tex and rel_tex not in tex_paths_lower:
                            errors.append(f"{rel}: missing bundled texture: {rel_tex}")

            ctc_summary = "MISSING"
            if "ctc" in exts:
                rel, data = exts["ctc"]
                n_ch, n_nd, ids = check_ctc(data, rel, errors)
                id_rng = f"{min(ids)}..{max(ids)}" if ids else "-..-"
                ctc_summary = f"{n_ch:2d}ch/{n_nd:2d}nd ({id_rng})"
                for bid in ids:
                    if piece != "helm" and bid > 511:
                        warnings.append(f"{rel}: CTC bone ID {bid} > 511 (outside PartPhysics range)")
                    if bid in used_phys_ids and used_phys_ids[bid] != piece:
                        errors.append(
                            f"{slot_folder}: cross-piece CTC bone ID collision on ID {bid} "
                            f"between {used_phys_ids[bid]} and {piece}"
                        )
                    else:
                        used_phys_ids[bid] = piece
            elif "mod3" in exts:
                warnings.append(
                    f"{slot_folder}/{piece}: no .ctc bundled (vanilla target-slot physics may bleed through)"
                )

            ccl_summary = "MISSING"
            if "ccl" in exts:
                rel, data = exts["ccl"]
                n_sh = check_ccl(data, rel, errors, warnings)
                ccl_summary = f"{n_sh:2d}sh"
            elif "mod3" in exts:
                warnings.append(
                    f"{slot_folder}/{piece}: no .ccl bundled (vanilla target-slot collision may bleed through)"
                )

            meta_tags: list[str] = []
            if "evhl" in exts:
                rel, data = exts["evhl"]
                sc, fl, neutral = check_evhl(data, rel, errors, warnings, args.strict_evhl)
                meta_tags.append(
                    f"evhl={'OK' if neutral else f'scale={sc},fl={fl}'}"
                )
            if "evbd" in exts:
                rel, data = exts["evbd"]
                if len(data) < 8 or data[4:8] != b"EVBD":
                    errors.append(f"{rel}: invalid EVBD magic")
                else:
                    meta_tags.append("evbd=OK")
            if "evam" in exts:
                rel, data = exts["evam"]
                if len(data) < 8 or data[4:8] != b"EVAM":
                    errors.append(f"{rel}: invalid EVAM magic")
                else:
                    meta_tags.append("evam=OK")

            meta_str = f" | {' '.join(meta_tags)}" if meta_tags else ""
            print(
                f"  [{piece:4s}] mod3={mod_summary} | mrl3={mrl_summary:<10s} | "
                f"ctc={ctc_summary:<18s} | ccl={ccl_summary}{meta_str}"
            )

        print(f"  Unique CTC bone IDs across slot: {len(used_phys_ids)}")

    print(f"\nChecked {tex_count} bundled .tex file(s).")
    if warnings:
        print(f"\nWARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print(f"\nERRORS ({len(errors)}):")
        for e in errors:
            print(f"  [FAIL] {e}")
        print(f"\nRESULT: FAIL ({len(errors)} errors, {len(warnings)} warnings)")
        return 1

    if args.strict_warnings and warnings:
        print(f"\nRESULT: FAIL (--strict-warnings: {len(warnings)} warnings)")
        return 1

    print(f"\nRESULT: PASS (0 errors, {len(warnings)} warnings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
