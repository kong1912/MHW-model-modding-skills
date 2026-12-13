#!/usr/bin/env python3
"""Search Monster Hunter: World armor names and plNNN_NNNN model folder IDs.

Reads unpacked game data directly with zero external dependencies:
  - <UNPACKED_CHUNKS>/common/equip/armor.am_dat
  - <UNPACKED_CHUNKS>/common/text/steam/armor_<lang>.gmd (default: armor_eng.gmd)

Verified binary layout:
  - armor.am_dat: 10-byte header (record count as uint32 LE at offset 6),
    followed by 60-byte armor records:
      +10 (uint8)  : slot (0=helm, 1=body, 2=arm, 3=wst, 4=leg, 5=charm)
      +13 (uint16) : ModelId1 (NNN)
      +15 (uint16) : ModelId2 (NNNN)
      +55 (uint16) : GMD string index into armor_<lang>.gmd
  - armor_<lang>.gmd: magic "GMD\\0" at 0x00, string block size as uint32 LE
    at 0x20, NUL-delimited UTF-8 strings at gmd[len(gmd) - str_sz:].
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import struct
import sys
from collections import defaultdict
from dataclasses import dataclass

SLOT_NAMES: dict[int, str] = {
    0: "helm",
    1: "body",
    2: "arm",
    3: "wst",
    4: "leg",
    5: "charm",
}

AM_HEADER_SIZE = 10
AM_RECORD_SIZE = 60


@dataclass(frozen=True)
class ArmorRecord:
    index: int
    slot_id: int
    slot: str
    model_id1: int
    model_id2: int
    folder_id: str
    gmd_index: int
    name: str


def load_gmd_strings(gmd_path: pathlib.Path) -> list[str]:
    data = gmd_path.read_bytes()
    if len(data) < 0x28 or data[:4] != b"GMD\x00":
        raise ValueError(f"Invalid GMD file (bad magic or truncated): {gmd_path}")
    str_sz = struct.unpack_from("<I", data, 0x20)[0]
    if str_sz == 0 or str_sz > len(data):
        raise ValueError(f"Invalid GMD string block size ({str_sz}) in {gmd_path}")
    raw_strings = data[len(data) - str_sz :].split(b"\x00")
    return [s.decode("utf-8", errors="replace") for s in raw_strings]


def load_armor_records(
    am_dat_path: pathlib.Path,
    gmd_path: pathlib.Path,
) -> list[ArmorRecord]:
    strings = load_gmd_strings(gmd_path)
    data = am_dat_path.read_bytes()
    if len(data) < AM_HEADER_SIZE:
        raise ValueError(f"Truncated armor.am_dat header: {am_dat_path}")

    rec_count = struct.unpack_from("<I", data, 6)[0]
    expected_len = AM_HEADER_SIZE + rec_count * AM_RECORD_SIZE
    if len(data) != expected_len:
        raise ValueError(
            f"armor.am_dat size mismatch: got {len(data)}B, expected {expected_len}B "
            f"({rec_count} records * {AM_RECORD_SIZE}B + {AM_HEADER_SIZE}B)"
        )

    records: list[ArmorRecord] = []
    for i in range(rec_count):
        off = AM_HEADER_SIZE + i * AM_RECORD_SIZE
        rec = data[off : off + AM_RECORD_SIZE]
        slot_id = rec[10]
        slot = SLOT_NAMES.get(slot_id, f"slot{slot_id}")
        m1, m2 = struct.unpack_from("<HH", rec, 13)
        gmd_idx = struct.unpack_from("<H", rec, 55)[0]
        name = strings[gmd_idx] if gmd_idx < len(strings) else ""
        if slot_id == 5 or m1 == 0xFFFF or m2 == 0xFFFF:
            folder_id = "-"
        else:
            folder_id = f"pl{m1:03d}_{m2:04d}"
        records.append(
            ArmorRecord(
                index=i,
                slot_id=slot_id,
                slot=slot,
                model_id1=m1,
                model_id2=m2,
                folder_id=folder_id,
                gmd_index=gmd_idx,
                name=name,
            )
        )
    return records


def normalize_folder_id(raw: str) -> str:
    s = raw.strip().lower()
    if s.startswith("pl"):
        s = s[2:]
    m = re.fullmatch(r"(\d{1,3})_(\d{1,4})", s)
    if not m:
        raise ValueError(
            f"Invalid folder ID {raw!r}; expected format like pl030_0000 or 030_0000"
        )
    return f"pl{int(m.group(1)):03d}_{int(m.group(2)):04d}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="armor_id_lookup.py",
        description=(
            "Search Monster Hunter: World armor names and plNNN_NNNN folder IDs "
            "from unpacked armor.am_dat and armor_<lang>.gmd."
        ),
    )
    p.add_argument(
        "query",
        nargs="?",
        default=None,
        help="Case-insensitive armor name substring (or regex with --regex).",
    )
    p.add_argument(
        "--chunks",
        type=pathlib.Path,
        default=None,
        help=(
            "Path to unpacked game chunks directory containing "
            "common/equip/armor.am_dat (or set MHW_UNPACKED_CHUNKS env var)."
        ),
    )
    p.add_argument(
        "--am-dat",
        type=pathlib.Path,
        default=None,
        help="Explicit path to armor.am_dat (overrides --chunks).",
    )
    p.add_argument(
        "--gmd",
        type=pathlib.Path,
        default=None,
        help="Explicit path to armor_<lang>.gmd (overrides --chunks / --lang).",
    )
    p.add_argument(
        "--lang",
        default="eng",
        help="GMD language suffix (default: eng -> armor_eng.gmd).",
    )
    p.add_argument(
        "--id",
        dest="folder_id",
        default=None,
        help="Reverse lookup by model folder ID (e.g. pl030_0000 or 030_0000).",
    )
    p.add_argument(
        "--slot",
        choices=["all", "helm", "body", "arm", "wst", "leg", "charm"],
        default="all",
        help="Filter by armor slot (default: all non-charm pieces).",
    )
    p.add_argument(
        "--include-charms",
        action="store_true",
        help="Include charms (slot 5) when --slot=all.",
    )
    p.add_argument(
        "--regex",
        action="store_true",
        help="Treat query as a regular expression instead of a literal substring.",
    )
    p.add_argument(
        "--group",
        action="store_true",
        help="Group results by unique plNNN_NNNN folder ID.",
    )
    p.add_argument(
        "--list-all",
        action="store_true",
        help="List all matching armor records without requiring a query or --id.",
    )
    p.add_argument(
        "--json",
        dest="as_json",
        action="store_true",
        help="Output results as JSON.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.query is None and args.folder_id is None and not args.list_all:
        parser.error("Provide a search query, --id <plNNN_NNNN>, or --list-all.")

    chunks_dir = args.chunks
    if chunks_dir is None and os.environ.get("MHW_UNPACKED_CHUNKS"):
        chunks_dir = pathlib.Path(os.environ["MHW_UNPACKED_CHUNKS"])

    am_dat_path = args.am_dat or (
        chunks_dir / "common" / "equip" / "armor.am_dat" if chunks_dir else None
    )
    gmd_path = args.gmd or (
        chunks_dir / "common" / "text" / "steam" / f"armor_{args.lang}.gmd"
        if chunks_dir
        else None
    )

    if am_dat_path is None or gmd_path is None:
        parser.error(
            "Provide --chunks <UNPACKED_CHUNKS> (or MHW_UNPACKED_CHUNKS), "
            "or both --am-dat and --gmd."
        )
    if not am_dat_path.is_file():
        print(f"ERROR: armor.am_dat not found: {am_dat_path}", file=sys.stderr)
        return 1
    if not gmd_path.is_file():
        print(f"ERROR: armor GMD not found: {gmd_path}", file=sys.stderr)
        return 1

    try:
        records = load_armor_records(am_dat_path, gmd_path)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    target_folder = None
    if args.folder_id is not None:
        try:
            target_folder = normalize_folder_id(args.folder_id)
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1

    pattern = None
    if args.query is not None and args.regex:
        try:
            pattern = re.compile(args.query, re.IGNORECASE)
        except re.error as exc:
            print(f"ERROR: invalid regex {args.query!r}: {exc}", file=sys.stderr)
            return 1

    q_lower = args.query.lower() if args.query is not None else None
    matched: list[ArmorRecord] = []
    for rec in records:
        if args.slot == "all":
            if rec.slot_id == 5 and not args.include_charms:
                continue
        elif rec.slot != args.slot:
            continue

        if target_folder is not None and rec.folder_id != target_folder:
            continue

        if q_lower is not None:
            if pattern is not None:
                if not pattern.search(rec.name):
                    continue
            elif q_lower not in rec.name.lower():
                continue

        matched.append(rec)

    if args.as_json:
        if args.group:
            grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
            for r in matched:
                grouped[r.folder_id].append(
                    {
                        "index": r.index,
                        "slot": r.slot,
                        "name": r.name,
                        "gmd_index": r.gmd_index,
                    }
                )
            print(json.dumps(dict(sorted(grouped.items())), indent=2, ensure_ascii=False))
        else:
            payload = [
                {
                    "index": r.index,
                    "folder_id": r.folder_id,
                    "slot": r.slot,
                    "model_id1": r.model_id1,
                    "model_id2": r.model_id2,
                    "gmd_index": r.gmd_index,
                    "name": r.name,
                }
                for r in matched
            ]
            print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    if not matched:
        print("No matching armor records found.")
        return 0

    if args.group:
        by_folder: dict[str, list[ArmorRecord]] = defaultdict(list)
        for r in matched:
            by_folder[r.folder_id].append(r)

        print(f"{'FOLDER':<12} {'DISK':<6} {'PIECES':<22} SAMPLE NAMES")
        print("-" * 88)
        for fid in sorted(by_folder):
            items = by_folder[fid]
            slots_present = ",".join(
                sorted({r.slot for r in items}, key=lambda s: list(SLOT_NAMES.values()).index(s) if s in SLOT_NAMES.values() else 99)
            )
            disk_tag = "-"
            if chunks_dir is not None and fid != "-":
                has_f = (chunks_dir / "pl" / "f_equip" / fid).is_dir()
                has_m = (chunks_dir / "pl" / "m_equip" / fid).is_dir()
                disk_tag = ("f" if has_f else "-") + ("m" if has_m else "-")
            uniq_names: list[str] = []
            seen: set[str] = set()
            for r in items:
                if r.name and r.name not in seen:
                    seen.add(r.name)
                    uniq_names.append(r.name)
            sample = "; ".join(uniq_names[:3])
            if len(uniq_names) > 3:
                sample += f" (+{len(uniq_names) - 3} more)"
            print(f"{fid:<12} {disk_tag:<6} {slots_present:<22} {sample}")
        print(f"\nMatched {len(matched)} records across {len(by_folder)} unique folder IDs.")
    else:
        print(f"{'REC':>4}  {'FOLDER':<11} {'SLOT':<5} {'M1':>3} {'M2':>4}  {'GMD':>4}  NAME")
        print("-" * 76)
        for r in matched:
            print(
                f"{r.index:4d}  {r.folder_id:<11} {r.slot:<5} "
                f"{r.model_id1:3d} {r.model_id2:4d}  {r.gmd_index:4d}  {r.name}"
            )
        print(f"\nMatched {len(matched)} armor records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
