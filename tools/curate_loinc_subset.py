#!/usr/bin/env python3
"""Extract an explicitly reviewed set of LOINC codes from an official release.

This tool does not select codes or infer local correspondences. The input code
list must be prepared from reviewed catalogue evidence. It reads the official
Loinc.csv supplied by the user and writes only the requested records.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


REQUIRED_SOURCE_COLUMNS = (
    "LOINC_NUM",
    "LONG_COMMON_NAME",
    "STATUS",
    "COMPONENT",
    "PROPERTY",
    "TIME_ASPCT",
    "SYSTEM",
    "SCALE_TYP",
    "METHOD_TYP",
    "EXTERNAL_COPYRIGHT_NOTICE",
)
OUTPUT_COLUMNS = ("LOINC_RELEASE", *REQUIRED_SOURCE_COLUMNS)


def read_codes(path: Path) -> list[str]:
    codes: list[str] = []
    seen: set[str] = set()
    for line_number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        code = line.strip()
        if not code or code.startswith("#"):
            continue
        if code in seen:
            raise ValueError(f"duplicate LOINC code {code!r} in {path}:{line_number}")
        seen.add(code)
        codes.append(code)
    if not codes:
        raise ValueError(f"no LOINC codes found in {path}")
    return codes


def extract(loinc_csv: Path, codes: list[str], output: Path, release: str) -> None:
    requested = set(codes)
    found: dict[str, dict[str, str]] = {}

    with loinc_csv.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        columns = set(reader.fieldnames or ())
        missing_columns = [name for name in REQUIRED_SOURCE_COLUMNS if name not in columns]
        if missing_columns:
            raise ValueError(
                "input does not look like an official Loinc.csv; missing columns: "
                + ", ".join(missing_columns)
            )
        for row in reader:
            code = (row.get("LOINC_NUM") or "").strip()
            if code in requested:
                if code in found:
                    raise ValueError(f"duplicate LOINC_NUM {code!r} in source file")
                found[code] = row

    missing_codes = [code for code in codes if code not in found]
    if missing_codes:
        raise ValueError("codes absent from the supplied release: " + ", ".join(missing_codes))

    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=OUTPUT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for code in codes:
            row = {name: found[code].get(name, "") or "" for name in REQUIRED_SOURCE_COLUMNS}
            writer.writerow({"LOINC_RELEASE": release, **row})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--loinc-csv", required=True, type=Path, help="official Loinc.csv")
    parser.add_argument("--codes", required=True, type=Path, help="one reviewed LOINC number per line")
    parser.add_argument("--output", required=True, type=Path, help="scoped subset CSV output path")
    parser.add_argument("--release", default="2.83", help="pinned release label (default: 2.83)")
    args = parser.parse_args()

    try:
        codes = read_codes(args.codes)
        extract(args.loinc_csv, codes, args.output, args.release)
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(f"Wrote {len(codes)} reviewed LOINC records from release {args.release} to {args.output}")
    print("Record the source package and output SHA-256; review every external copyright notice.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
