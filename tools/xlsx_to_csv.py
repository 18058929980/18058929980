#!/usr/bin/env python3
"""Export one XLSX/XLSM worksheet to CSV using bounded-memory row streaming."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

try:
    from openpyxl import load_workbook
except ImportError as exc:
    print("Install Excel support with: python -m pip install openpyxl", file=sys.stderr)
    raise SystemExit(2) from exc


def export_sheet(source: Path, sheet_name: str, output: Path) -> int:
    workbook = load_workbook(
        filename=str(source),
        read_only=True,
        data_only=True,
        keep_links=False,
    )
    try:
        if sheet_name not in workbook.sheetnames:
            raise ValueError(
                f"Worksheet {sheet_name!r} not found; available sheets: "
                + ", ".join(workbook.sheetnames)
            )
        worksheet = workbook[sheet_name]
        rows_written = 0
        created_output = False
        try:
            with output.open("x", encoding="utf-8-sig", newline="") as handle:
                created_output = True
                writer = csv.writer(handle)
                for row in worksheet.iter_rows(values_only=True):
                    writer.writerow([safe_csv_value(value) for value in row])
                    rows_written += 1
        except Exception:
            if created_output:
                output.unlink(missing_ok=True)
            raise
        return rows_written
    finally:
        workbook.close()


def safe_csv_value(value: object) -> object:
    if isinstance(value, str) and value.lstrip(" \t\r\n").startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Path to an .xlsx or .xlsm workbook")
    parser.add_argument("--sheet", required=True, help="Exact worksheet name to export")
    parser.add_argument("--output", required=True, help="New CSV path; existing files are never overwritten")
    args = parser.parse_args()

    source = Path(args.input).expanduser()
    output = Path(args.output).expanduser()
    if not source.is_file() or source.suffix.lower() not in {".xlsx", ".xlsm"}:
        print(f"Input is not an existing .xlsx or .xlsm file: {source}", file=sys.stderr)
        return 2
    if source.resolve() == output.resolve():
        print("Input and output paths must be different.", file=sys.stderr)
        return 2
    if not output.parent.is_dir():
        print(f"Output directory does not exist: {output.parent}", file=sys.stderr)
        return 2
    if output.exists():
        print(f"Refusing to overwrite existing output file: {output}", file=sys.stderr)
        return 2

    try:
        rows_written = export_sheet(source, args.sheet, output)
    except Exception as exc:
        print(f"Export failed: {exc}", file=sys.stderr)
        return 1

    print(f"Exported {rows_written} row(s) from worksheet {args.sheet!r} to {output}")
    print(
        "Formula cells use cached results, which may be missing or stale; "
        "formula-like text is escaped; CSV does not preserve workbook formatting or features.",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
