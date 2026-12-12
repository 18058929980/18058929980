#!/usr/bin/env python3
"""Stream-parse a Stata .dta file and report aggregate integrity checks only."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

try:
    import pyreadstat
except ImportError as exc:
    print("Install the reader with: python -m pip install pyreadstat", file=sys.stderr)
    raise SystemExit(2) from exc


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def validate(path: Path, chunk_size: int) -> dict[str, object]:
    before_hash = sha256_file(path)
    rows_read = 0
    _, header_metadata = pyreadstat.read_dta(str(path), metadataonly=True)
    columns = list(header_metadata.column_names)
    metadata_rows = getattr(header_metadata, "number_rows", None)
    expected_rows = int(metadata_rows) if metadata_rows is not None else None
    chunks_read = 0

    reader = pyreadstat.read_file_in_chunks(
        pyreadstat.read_dta,
        str(path),
        chunksize=chunk_size,
        apply_value_formats=False,
        user_missing=True,
    )
    for chunk, _metadata in reader:
        chunk_columns = list(chunk.columns)
        if chunk_columns != columns:
            raise ValueError("Column names or order changed between chunks")
        rows_read += len(chunk)
        chunks_read += 1

    if chunks_read == 0 and expected_rows != 0:
        raise ValueError("The reader returned no chunks; the file could not be validated")
    if expected_rows is not None and rows_read != expected_rows:
        raise ValueError(
            f"Rows read ({rows_read}) do not match metadata ({expected_rows})"
        )

    after_hash = sha256_file(path)
    if before_hash != after_hash:
        raise ValueError("The source file changed while it was being read")

    return {
        "file": path.name,
        "size_bytes": path.stat().st_size,
        "sha256": after_hash,
        "rows_read": rows_read,
        "metadata_rows": expected_rows,
        "columns": len(columns),
        "status": "ok",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Path to one Stata .dta file")
    parser.add_argument("--chunk-size", type=int, default=100_000, help="Rows per chunk")
    args = parser.parse_args()

    path = Path(args.input).expanduser()
    if not path.is_file() or path.suffix.lower() != ".dta":
        print(f"Input is not an existing .dta file: {path}", file=sys.stderr)
        return 2
    if args.chunk_size < 1:
        print("--chunk-size must be greater than zero", file=sys.stderr)
        return 2

    try:
        result = validate(path, args.chunk_size)
    except Exception as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("A successful parse does not validate variable meanings or data semantics.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
