#!/usr/bin/env python3
"""Create a metadata-only inventory of PDF, DOCX, XLSX, and XLSM files.

The tool is read-only: it does not export document text, cell values, or formulas,
and does not modify inputs. Requires pypdf, python-docx, and openpyxl.
Paths and filenames in the output may still be sensitive; review before sharing.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Any

SUPPORTED = {".pdf", ".docx", ".xlsx", ".xlsm"}


def inspect_file(path: Path) -> dict[str, Any]:
    row: dict[str, Any] = {
        "file": path.name,
        "path": str(path),
        "format": path.suffix.lower().lstrip("."),
        "size_bytes": path.stat().st_size,
        "pages": "",
        "paragraphs": "",
        "tables": "",
        "sheets": "",
        "nonempty_cells": "",
        "formula_cells": "",
        "encrypted": "",
        "status": "ok",
    }

    suffix = path.suffix.lower()
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("PDF support requires: python -m pip install pypdf") from exc
        reader = PdfReader(str(path), strict=False)
        row["encrypted"] = bool(reader.is_encrypted)
        if not reader.is_encrypted:
            row["pages"] = len(reader.pages)
        else:
            row["status"] = "encrypted; page count unavailable without password"

    elif suffix == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise RuntimeError("DOCX support requires: python -m pip install python-docx") from exc
        document = Document(str(path))
        row["paragraphs"] = len(document.paragraphs)
        row["tables"] = len(document.tables)

    elif suffix in {".xlsx", ".xlsm"}:
        try:
            from openpyxl import load_workbook
        except ImportError as exc:
            raise RuntimeError("Excel support requires: python -m pip install openpyxl") from exc
        workbook = load_workbook(
            filename=str(path),
            read_only=True,
            data_only=False,
            keep_links=False,
        )
        try:
            row["sheets"] = len(workbook.worksheets)
            nonempty = 0
            formulas = 0
            for worksheet in workbook.worksheets:
                for values in worksheet.iter_rows(values_only=True):
                    for value in values:
                        if value is not None:
                            nonempty += 1
                            if isinstance(value, str) and value.startswith("="):
                                formulas += 1
            row["nonempty_cells"] = nonempty
            row["formula_cells"] = formulas
        finally:
            workbook.close()

    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="Files or directories (directories are scanned non-recursively)")
    parser.add_argument("--output", required=True, help="New CSV path; existing files are never overwritten")
    args = parser.parse_args()

    files: list[Path] = []
    for raw in args.inputs:
        source = Path(raw).expanduser()
        if source.is_dir():
            files.extend(sorted(p for p in source.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED))
        elif source.is_file() and source.suffix.lower() in SUPPORTED:
            files.append(source)
        else:
            print(f"Skipping missing or unsupported input: {source}", file=sys.stderr)

    files = list(dict.fromkeys(p.resolve() for p in files))
    if not files:
        print("No supported PDF/DOCX/XLSX/XLSM inputs found.", file=sys.stderr)
        return 2

    output = Path(args.output).expanduser()
    if output.exists():
        print(f"Refusing to overwrite existing output file: {output}", file=sys.stderr)
        return 2
    if not output.parent.exists():
        print(f"Output directory does not exist: {output.parent}", file=sys.stderr)
        return 2

    columns = [
        "file", "path", "format", "size_bytes", "pages", "paragraphs", "tables",
        "sheets", "nonempty_cells", "formula_cells", "encrypted", "status",
    ]
    try:
        rows = [inspect_file(path) for path in files]
        with output.open("x", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns)
            writer.writeheader()
            writer.writerows(rows)
    except Exception as exc:
        print(f"Inventory failed: {exc}", file=sys.stderr)
        return 1

    print(f"Inventoried {len(files)} file(s) in {output}")
    print("No document text or cell/formula contents were exported; review paths before sharing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
