#!/usr/bin/env python3
"""Relocate a Monster Hunter: World HelmFace character mod from pl<SRC> to pl<DST>.

Zero-dependency standalone CLI.

What it does:
  1. Renames all piece files under nativePC/pl/<g>_equip/pl<SRC>/ byte-identically
     to nativePC/pl/<g>_equip/pl<DST>/ (dropping the source slot's .evhl).
  2. Installs the target slot's vanilla .evhl from <UNPACKED_CHUNKS>, neutralizing
     face scale at 0x0C to (1.0, 1.0, 1.0) and visibility flag at 0x26 to 1.
  3. Injects verified blank 80-byte .ctc and 16-byte .ccl on any of the 5 armor
     pieces (helm/body/arm/wst/leg) that lack them so zero vanilla target-slot
     physics chains or collision capsules bleed through in game.
  4. Validates MOD3/MRL3/CTC/CCL magic and exact lengths, MRL3 texture path
     resolution (zero missing bundled .tex files and zero old-slot leaks), and
     cross-piece PartPhysics CTC bone-ID uniqueness before writing the output zip.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import pathlib
import re
import struct
import sys
import zipfile

PIECES = ("helm", "body", "arm", "wst", "leg")

# Verified blank MHW CTC (80B: 0 chains, 0 nodes) and CCL (16B: 0 shapes)
BLANK_CTC = bytes.fromhex(
    "435443001c00000000000000e8030000"
    "0000000000000000400000002387883c"
    "0000803f000000000000803f0000803f"
    "9a99193f9a99993e0000803fcdcc4c3e"
    "3333333fcdcccc3d0101010101010000"
)
BLANK_CCL = bytes.fromhex("43434c00180608000000000000010000")

SLOT_PATH_RE = re.compile(r"^nativePC/pl/([fm])_equip/pl(\d{3}_\d{4})/", re.IGNORECASE)


def normalize_slot_id(raw: str) -> str:
    s = raw.strip().lower()
    if s.startswith("pl"):
        s = s[2:]
    m = re.fullmatch(r"(\d{1,3})_(\d{1,4})", s)
    if not m:
        raise ValueError(f"Invalid slot ID {raw!r}; expected e.g. pl030_0000 or 030_0000")
    return f"{int(m.group(1)):03d}_{int(m.group(2)):04d}"


def parse_ctc(data: bytes) -> tuple[int, int, list[int]]:
    if len(data) < 80 or data[:4] != b"CTC\x00":
        raise ValueError(f"Bad CTC magic/size (len={len(data)}, magic={data[:4]!r})")
    n_ch, n_nd = struct.unpack_from("<II", data, 0x10)
    expected = 80 + n_ch * 80 + n_nd * 112
    if len(data) != expected:
        raise ValueError(f"CTC size mismatch: {len(data)}B != expected {expected}B ({n_ch}ch/{n_nd}nd)")
    node_off = 80 + n_ch * 80
    ids: list[int] = []
    for i in range(n_nd):
        bid = struct.unpack_from("<H", data, node_off + i * 112 + 72)[0]
        ids.append(bid)
    return n_ch, n_nd, ids


def parse_ccl(data: bytes) -> int:
    if len(data) < 16 or data[:4] != b"CCL\x00":
        raise ValueError(f"Bad CCL magic/size (len={len(data)}, magic={data[:4]!r})")
    n_sh = struct.unpack_from("<I", data, 0x08)[0]
    expected = 16 + n_sh * 64
    if len(data) != expected:
        raise ValueError(f"CCL size mismatch: {len(data)}B != expected {expected}B ({n_sh} shapes)")
    return n_sh


def parse_mrl3_tex_paths(data: bytes) -> list[str]:
    if len(data) < 0x28 or data[:4] != b"MRL\x00":
        raise ValueError(f"Bad MRL3 magic/size (len={len(data)}, magic={data[:4]!r})")
    _n_mat, n_tex = struct.unpack_from("<II", data, 0x10)
    t_off = struct.unpack_from("<Q", data, 0x18)[0]
    if t_off + n_tex * 0x110 > len(data):
        raise ValueError(f"MRL3 texture table out of bounds (off={t_off}, n_tex={n_tex}, len={len(data)})")
    paths: list[str] = []
    for i in range(n_tex):
        a = t_off + i * 0x110 + 16
        p = data[a : a + 0xF0].split(b"\x00")[0].decode("latin1")
        paths.append(p)
    return paths


def read_input_tree(src_path: pathlib.Path) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    if src_path.is_file() and src_path.suffix.lower() == ".zip":
        with zipfile.ZipFile(src_path, "r") as zin:
            for info in zin.infolist():
                if info.is_dir():
                    continue
                norm = info.filename.replace("\\", "/").lstrip("/")
                files[norm] = zin.read(info.filename)
        return files

    if src_path.is_dir():
        root = src_path.parent if src_path.name.lower() == "nativepc" else src_path
        native = root / "nativePC"
        if not native.is_dir():
            raise ValueError(f"Directory does not contain nativePC/: {src_path}")
        for p in sorted(native.rglob("*")):
            if p.is_file():
                rel = p.relative_to(root).as_posix()
                files[rel] = p.read_bytes()
        return files

    raise FileNotFoundError(f"Source must be a .zip file or directory: {src_path}")


def detect_slot(files: dict[str, bytes]) -> tuple[str, str]:
    found: set[tuple[str, str]] = set()
    for path in files:
        m = SLOT_PATH_RE.match(path)
        if m:
            found.add((m.group(1).lower(), m.group(2)))
    if len(found) == 1:
        return next(iter(found))
    if not found:
        raise ValueError("Could not find any nativePC/pl/<f|m>_equip/plNNN_NNNN/ paths in source.")
    listed = ", ".join(f"{g}_equip/pl{s}" for g, s in sorted(found))
    raise ValueError(f"Multiple armor slots found ({listed}); specify --src and --gender explicitly.")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="slot_relocate.py",
        description="Relocate an MHW character mod (.zip or nativePC dir) from pl<SRC> to pl<DST>.",
    )
    p.add_argument(
        "source",
        type=pathlib.Path,
        help="Source mod .zip or directory containing nativePC/.",
    )
    p.add_argument(
        "--dst",
        required=True,
        help="Target armor slot ID (e.g. pl030_0000 or 030_0000).",
    )
    p.add_argument(
        "-o",
        "--output",
        required=True,
        type=pathlib.Path,
        help="Output .zip path (will not overwrite unless --overwrite is passed).",
    )
    p.add_argument(
        "--src",
        default=None,
        help="Source armor slot ID (auto-detected if the source contains a single slot).",
    )
    p.add_argument(
        "--gender",
        choices=["f", "m"],
        default=None,
        help="Equipment gender prefix (auto-detected from source if omitted).",
    )
    p.add_argument(
        "--chunks",
        type=pathlib.Path,
        default=None,
        help=(
            "Path to unpacked game chunks for loading target vanilla .evhl "
            "(or set MHW_UNPACKED_CHUNKS env var)."
        ),
    )
    p.add_argument(
        "--keep-src-evhl",
        action="store_true",
        help=(
            "Fallback: neutralize and rename source .evhl instead of loading target "
            "slot's vanilla .evhl from --chunks (not recommended if target slot differs)."
        ),
    )
    p.add_argument(
        "--overwrite",
        action="store_true",
        help="Allow overwriting an existing output .zip file.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.output.exists() and not args.overwrite:
        print(
            f"ERROR: Output already exists (use --overwrite to replace): {args.output}",
            file=sys.stderr,
        )
        return 1

    try:
        dst_id = normalize_slot_id(args.dst)
        src_files = read_input_tree(args.source)
    except (ValueError, FileNotFoundError, zipfile.BadZipFile) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.src is not None and args.gender is not None:
        try:
            src_id = normalize_slot_id(args.src)
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
        gender = args.gender
    else:
        try:
            det_gender, det_src = detect_slot(src_files)
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
        gender = args.gender or det_gender
        if args.src is not None:
            try:
                src_id = normalize_slot_id(args.src)
            except ValueError as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
        else:
            src_id = det_src

    if src_id == dst_id:
        print(f"ERROR: Source and destination slot IDs are identical (pl{src_id}).", file=sys.stderr)
        return 1

    chunks_dir = args.chunks
    if chunks_dir is None and os.environ.get("MHW_UNPACKED_CHUNKS"):
        chunks_dir = pathlib.Path(os.environ["MHW_UNPACKED_CHUNKS"])

    if not args.keep_src_evhl and chunks_dir is None:
        parser.error(
            "Provide --chunks <UNPACKED_CHUNKS> (or MHW_UNPACKED_CHUNKS) for the target "
            "slot's vanilla .evhl, or pass --keep-src-evhl explicitly."
        )

    src_prefix = f"nativePC/pl/{gender}_equip/pl{src_id}/"
    dst_prefix = f"nativePC/pl/{gender}_equip/pl{dst_id}/"
    print(f"=== RELOCATING {args.source.name}: {gender}_equip/pl{src_id} -> pl{dst_id} ===")

    out_files: dict[str, bytes] = {}
    src_evhl_bytes: bytes | None = None
    moved_count = 0

    for rel, data in src_files.items():
        if rel.lower().startswith(src_prefix.lower()):
            if rel.lower().endswith(".evhl"):
                src_evhl_bytes = data
                continue
            tail = rel[len(src_prefix) :]
            new_tail = tail.replace(f"pl{src_id}", f"pl{dst_id}").replace(f"{src_id}.", f"{dst_id}.")
            new_rel = dst_prefix + new_tail
            out_files[new_rel] = data
            moved_count += 1
        else:
            out_files[rel] = data

    if moved_count == 0:
        print(f"ERROR: No files found under {src_prefix}", file=sys.stderr)
        return 1

    # Install neutralized .evhl
    dst_evhl_rel = f"{dst_prefix}helm/mod/{gender}_helm{dst_id}.evhl"
    if not args.keep_src_evhl:
        assert chunks_dir is not None
        van_evhl_path = (
            chunks_dir / "pl" / f"{gender}_equip" / f"pl{dst_id}" / "helm" / "mod" / f"{gender}_helm{dst_id}.evhl"
        )
        if not van_evhl_path.is_file():
            print(f"ERROR: Missing target vanilla .evhl: {van_evhl_path}", file=sys.stderr)
            return 1
        ev = bytearray(van_evhl_path.read_bytes())
        ev_label = van_evhl_path.name
    else:
        if src_evhl_bytes is None:
            print("ERROR: --keep-src-evhl requested, but source contains no .evhl.", file=sys.stderr)
            return 1
        ev = bytearray(src_evhl_bytes)
        ev_label = f"source {gender}_helm{src_id}.evhl (fallback)"

    if len(ev) < 0x27 or ev[4:8] != b"EVHL":
        print(f"ERROR: Invalid EVHL magic/length in {ev_label}", file=sys.stderr)
        return 1

    orig_sc = struct.unpack_from("<3f", ev, 0x0C)
    orig_fl = ev[0x26]
    struct.pack_into("<3f", ev, 0x0C, 1.0, 1.0, 1.0)
    ev[0x26] = 1
    out_files[dst_evhl_rel] = bytes(ev)
    print(
        f"  EVHL: {ev_label} ({len(ev)}B, "
        f"scale=({orig_sc[0]:.3g},{orig_sc[1]:.3g},{orig_sc[2]:.3g}) flag={orig_fl} -> (1,1,1) flag=1)"
    )

    # Ensure every piece has .ctc and .ccl so zero vanilla physics/collision leaks through
    for part in PIECES:
        base = f"{dst_prefix}{part}/mod/{gender}_{part}{dst_id}"
        if f"{base}.mod3" not in out_files:
            print(f"ERROR: Missing required piece model: {base}.mod3", file=sys.stderr)
            return 1
        if f"{base}.mrl3" not in out_files:
            print(f"ERROR: Missing required piece material: {base}.mrl3", file=sys.stderr)
            return 1
        if f"{base}.ctc" not in out_files:
            out_files[f"{base}.ctc"] = BLANK_CTC
            print(f"  Injected blank CTC (80B): {gender}_{part}{dst_id}.ctc")
        if f"{base}.ccl" not in out_files:
            out_files[f"{base}.ccl"] = BLANK_CCL
            print(f"  Injected blank CCL (16B): {gender}_{part}{dst_id}.ccl")

    # Full post-relocation binary & path validation
    errors: list[str] = []
    all_ctc_ids: dict[int, str] = {}
    tex_set = {k.lower() for k in out_files if k.lower().endswith(".tex")}

    for part in PIECES:
        base = f"{dst_prefix}{part}/mod/{gender}_{part}{dst_id}"
        mod3 = out_files[f"{base}.mod3"]
        if len(mod3) < 0x50 or mod3[:4] != b"MOD\x00":
            errors.append(f"{part}: bad MOD3 magic/size")

        try:
            n_ch, n_nd, ids = parse_ctc(out_files[f"{base}.ctc"])
        except ValueError as exc:
            errors.append(f"{part}: {exc}")
            n_ch, n_nd, ids = 0, 0, []

        try:
            n_sh = parse_ccl(out_files[f"{base}.ccl"])
        except ValueError as exc:
            errors.append(f"{part}: {exc}")
            n_sh = 0

        for bid in ids:
            if part != "helm" and bid > 511:
                errors.append(f"{part}: CTC bone ID {bid} exceeds PartPhysics limit 511")
            if bid in all_ctc_ids and all_ctc_ids[bid] != part:
                errors.append(f"Duplicate CTC bone ID {bid} on {all_ctc_ids[bid]} and {part}")
            else:
                all_ctc_ids[bid] = part

        try:
            mrl_paths = parse_mrl3_tex_paths(out_files[f"{base}.mrl3"])
        except ValueError as exc:
            errors.append(f"{part}: {exc}")
            mrl_paths = []

        for tp in mrl_paths:
            tp_norm = tp.replace("\\", "/")
            if f"pl{src_id}" in tp_norm.lower():
                errors.append(f"{part} MRL3 leaks old slot pl{src_id}: {tp}")
            rel_tex = ("nativePC/" + tp_norm + ".tex").lower()
            if rel_tex.startswith("nativepc/pl/"):
                if rel_tex not in tex_set:
                    errors.append(f"{part} MRL3 references missing bundled texture: {rel_tex}")

        id_rng = f"{min(ids)}..{max(ids)}" if ids else "-..-"
        print(
            f"  [{part:4s}] mod3={len(mod3):7d}B | "
            f"ctc={n_ch:2d}ch/{n_nd:2d}nd ids={id_rng:9s} | "
            f"ccl={n_sh:2d}sh | mrl_tex={len(mrl_paths)}"
        )

    for k in out_files:
        kl = k.lower()
        if f"pl{src_id}" in kl or f"{src_id}." in kl:
            errors.append(f"Old slot filename leak in output: {k}")

    if errors:
        print("\nVALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    # Write output zip using fresh string archive names (never reused ZipInfo)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for rel in sorted(out_files):
            zout.writestr(rel, out_files[rel])

    # Re-open and verify archive integrity
    with zipfile.ZipFile(args.output, "r") as zchk:
        bad = zchk.testzip()
        if bad is not None:
            print(f"ERROR: Written zip failed CRC test on entry: {bad}", file=sys.stderr)
            return 1

    md5 = hashlib.md5(args.output.read_bytes()).hexdigest().upper()
    print(
        f"\nWROTE: {args.output} "
        f"({len(out_files)} files, {args.output.stat().st_size:,}B, MD5={md5})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
