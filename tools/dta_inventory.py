#!/usr/bin/env python3
"""Create a metadata-only inventory of Stata .dta files.

Requires pandas and pyreadstat. Does not export row-level values or modify source files.
The output directory must not already exist. Metadata and labels may themselves be
sensitive; review reports before sharing.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

try:
    import pyreadstat
except ImportError as exc:
    print("Install dependencies with: python -m pip install pyreadstat", file=sys.stderr)
    raise SystemExit(2) from exc


def inventory(path: Path) -> list[dict[str, object]]:
    df, meta = pyreadstat.read_dta(str(path), apply_value_formats=False)
    variable_labels = getattr(meta, "column_names_to_labels", {}) or {}
    value_labels = getattr(meta, "variable_to_label", {}) or {}
    rows: list[dict[str, object]] = []
    for name in df.columns:
        series = df[name]
        rows.append({
            "file": path.name,
            "variable": name,
            "storage_type": str(series.dtype),
            "variable_label": variable_labels.get(name, "") or "",
            "value_label_set": value_labels.get(name, "") or "",
            "observations": len(df),
            "missing_count": int(series.isna().sum()),
            "distinct_nonmissing": int(series.nunique(dropna=True)),
        })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="One or more .dta files or directories (non-recursive)")
    parser.add_argument("--output", required=True, help="New output directory; must not already exist")
    args = parser.parse_args()

    files: list[Path] = []
    for raw in args.inputs:
        source = Path(raw).expanduser()
        if source.is_dir():
            files.extend(sorted(p for p in source.iterdir() if p.is_file() and p.suffix.lower() == ".dta"))
        elif source.is_file() and source.suffix.lower() == ".dta":
            files.append(source)
        else:
            print(f"Skipping missing or non-.dta input: {source}", file=sys.stderr)

    files = list(dict.fromkeys(p.resolve() for p in files))
    if not files:
        print("No .dta inputs found.", file=sys.stderr)
        return 2

    out_dir = Path(args.output).expanduser()
    if out_dir.exists():
        print(f"Refusing to overwrite existing output directory: {out_dir}", file=sys.stderr)
        return 2

    try:
        all_rows: list[dict[str, object]] = []
        dataset_rows: list[dict[str, object]] = []
        for path in files:
            rows = inventory(path)
            all_rows.extend(rows)
            dataset_rows.append({
                "file": path.name,
                "path": str(path),
                "observations": rows[0]["observations"] if rows else 0,
                "variables": len(rows),
            })

        out_dir.mkdir(parents=True, exist_ok=False)
        with (out_dir / "variable_inventory.csv").open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(all_rows[0].keys()))
            writer.writeheader()
            writer.writerows(all_rows)
        with (out_dir / "dataset_inventory.csv").open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(dataset_rows[0].keys()))
            writer.writeheader()
            writer.writerows(dataset_rows)
    except Exception as exc:
        print(f"Inventory failed: {exc}", file=sys.stderr)
        return 1

    print(f"Inventoried {len(files)} .dta file(s) in {out_dir}")
    print("No row-level observations were exported. Review metadata before sharing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
