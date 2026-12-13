#!/usr/bin/env python3
"""Inspect or neutralize Monster Hunter: World .evhl helmet visibility files.

Zero-dependency standalone CLI.

Verified .evhl layout:
  - Offset 0x04..0x08 : ASCII magic "EVHL"
  - Offset 0x0C..0x18 : 3x float32 LE face scale (X, Y, Z) -> neutral is (1.0, 1.0, 1.0)
  - Offset 0x26       : uint8 visibility flag              -> neutral is 1

Vanilla closed-face helmets often shrink the hunter's head (scale < 1.0) or set
the flag byte to 0. When relocating a HelmFace character mod to a new armor slot,
copying that target slot's vanilla .evhl and neutralizing 0x0C and 0x26 prevents
shrunken or missing faces in game.
"""

from __future__ import annotations

import argparse
import math
import pathlib
import struct
import sys

EVHL_MAGIC = b"EVHL"
EVHL_MIN_SIZE = 0x27
NEUTRAL_SCALE = (1.0, 1.0, 1.0)
NEUTRAL_FLAG = 1


def inspect_evhl_bytes(data: bytes) -> tuple[tuple[float, float, float], int, bool]:
    if len(data) < EVHL_MIN_SIZE or data[4:8] != EVHL_MAGIC:
        raise ValueError(
            f"Not a valid EVHL payload (len={len(data)}, magic={data[4:8]!r})"
        )
    scale = struct.unpack_from("<3f", data, 0x0C)
    flag = data[0x26]
    is_neutral = (
        all(math.isclose(a, b, rel_tol=0.0, abs_tol=1e-6) for a, b in zip(scale, NEUTRAL_SCALE))
        and flag == NEUTRAL_FLAG
    )
    return scale, flag, is_neutral


def neutralize_evhl_bytes(data: bytes) -> tuple[bytes, tuple[float, float, float], int, bool]:
    scale, flag, is_neutral = inspect_evhl_bytes(data)
    if is_neutral:
        return data, scale, flag, False
    out = bytearray(data)
    struct.pack_into("<3f", out, 0x0C, *NEUTRAL_SCALE)
    out[0x26] = NEUTRAL_FLAG
    return bytes(out), scale, flag, True


def collect_evhl_paths(targets: list[pathlib.Path]) -> list[pathlib.Path]:
    found: list[pathlib.Path] = []
    for t in targets:
        if t.is_file():
            found.append(t)
        elif t.is_dir():
            found.extend(sorted(t.rglob("*.evhl")))
        else:
            raise FileNotFoundError(f"Path not found: {t}")
    return found


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="evhl_neutralize.py",
        description="Inspect or neutralize MHW .evhl face scale (0x0C) and flag (0x26).",
    )
    p.add_argument(
        "inputs",
        nargs="+",
        type=pathlib.Path,
        help="One or more .evhl files or directories (scanned recursively for *.evhl).",
    )
    mode = p.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="Read-only inspection mode: report face scale and flag without writing.",
    )
    mode.add_argument(
        "-o",
        "--output",
        type=pathlib.Path,
        default=None,
        help="Output .evhl path (valid when given a single input file).",
    )
    mode.add_argument(
        "--in-place",
        action="store_true",
        help="Overwrite input .evhl file(s) in place with neutralized bytes.",
    )
    p.add_argument(
        "--fail-non-neutral",
        action="store_true",
        help="With --check, exit with code 1 if any .evhl file is non-neutral.",
    )
    p.add_argument(
        "--only-non-neutral",
        action="store_true",
        help="With --check, print only files that are NOT neutral.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.check and args.output is None and not args.in_place:
        parser.error("Specify one of --check, -o/--output <path>, or --in-place.")

    try:
        paths = collect_evhl_paths(args.inputs)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if not paths:
        print("ERROR: No .evhl files found in the given input path(s).", file=sys.stderr)
        return 1

    if args.output is not None and len(paths) != 1:
        parser.error("-o/--output requires a single input .evhl file.")

    total = 0
    non_neutral = 0
    modified = 0
    errors = 0

    for p in paths:
        total += 1
        data = p.read_bytes()
        try:
            scale, flag, is_neutral = inspect_evhl_bytes(data)
        except ValueError as exc:
            print(f"[ERROR] {p}: {exc}", file=sys.stderr)
            errors += 1
            continue

        sc_str = f"({scale[0]:.4g}, {scale[1]:.4g}, {scale[2]:.4g})"

        if args.check:
            if not is_neutral:
                non_neutral += 1
            if not args.only_non_neutral or not is_neutral:
                status = "NEUTRAL" if is_neutral else "NON-NEUTRAL"
                print(f"[{status:11s}] {p} | len={len(data):6d}B | scale={sc_str} | flag={flag}")
            continue

        new_bytes, _, _, changed = neutralize_evhl_bytes(data)
        dst = args.output if args.output is not None else p
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(new_bytes)
        if changed:
            modified += 1
            print(
                f"[NEUTRALIZED] {p} -> {dst} | len={len(new_bytes)}B | "
                f"scale={sc_str} flag={flag} -> (1, 1, 1) flag=1"
            )
        else:
            print(
                f"[UNCHANGED  ] {p} -> {dst} | len={len(new_bytes)}B | "
                f"already neutral (1, 1, 1) flag=1"
            )

    if args.check:
        print(
            f"\nChecked {total} .evhl file(s): "
            f"{total - non_neutral - errors} neutral, {non_neutral} non-neutral, {errors} errors."
        )
        if errors > 0:
            return 1
        if args.fail_non_neutral and non_neutral > 0:
            return 1
        return 0

    print(f"\nProcessed {total} .evhl file(s): {modified} modified, {errors} errors.")
    return 1 if errors > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
