---
name: stata-dta-ingestion
description: Read and validate Stata .dta files with chunked ingestion, metadata checks, labels, encodings, and explicit handling of special missing values.
license: MIT (original repository material)
---

# Reliable Stata `.dta` Ingestion

Use this skill when opening `.dta` files in Python, checking that a full file can be parsed, or preparing data for cleaning. No reader can guarantee that a file is intact or that its codes have the intended meaning; combine a complete parse with metadata and domain checks.

## Safe ingestion workflow

1. Keep the source file unchanged. Record its path, byte size, SHA-256, software versions, and any supplied data dictionary.
2. Check the file format and metadata before interpreting values. Inspect variable names, storage types, variable/value labels, file encoding, date formats, and Stata release where available.
3. Use `pyreadstat.read_dta` for Stata files. For large files, iterate over every chunk with `pyreadstat.read_file_in_chunks(pyreadstat.read_dta, path, chunksize=...)`; do not collect the chunks into a list.
4. Preserve numeric codes while inspecting: use `apply_value_formats=False`. Use `user_missing=True` when Stata user-defined missing values must remain distinguishable. Confirm the result and missing-value behavior against the installed pyreadstat version and the source codebook.
5. Compare the number of rows read with metadata when available. Check that column names and order remain consistent across chunks; for critical work, independently open the file in Stata and compare `describe`, observation counts, labels, and key summaries.
6. Only after ingestion checks, follow `stata-data-cleaning` to define keys, missing-value rules, recodes, joins, and validation. Keep transformations in a reproducible script and write to a new output file.

## Reader examples

Install the reader:

```bash
python -m pip install pandas pyreadstat
```

Read a moderate file while retaining original numeric codes and metadata:

```python
import pyreadstat

df, metadata = pyreadstat.read_dta(
    "source.dta",
    apply_value_formats=False,
    user_missing=True,
)
print(len(df), len(df.columns), metadata.file_label)
```

Stream a large file without keeping all rows in memory:

```python
import pyreadstat

rows_read = 0
columns = None
_, header_metadata = pyreadstat.read_dta("source.dta", metadataonly=True)
for chunk, _metadata in pyreadstat.read_file_in_chunks(
    pyreadstat.read_dta,
    "source.dta",
    chunksize=100_000,
    apply_value_formats=False,
    user_missing=True,
):
    if columns is None:
        columns = list(chunk.columns)
    elif list(chunk.columns) != columns:
        raise ValueError("Column schema changed between chunks")
    rows_read += len(chunk)

if header_metadata.number_rows is not None and rows_read != header_metadata.number_rows:
    raise ValueError("Rows read do not match the file metadata")
```

For a read-only aggregate validation report, run:

```bash
python tools/dta_validate.py source.dta --chunk-size 100000
```

The validator reads every chunk, compares row counts where metadata provides them, and checks whether the source file changed during the scan. It does not expose observation values or prove that labels, units, dates, or study-specific codes are correct.

## Fidelity and limits

- Stata value labels are metadata; applying them changes the in-memory representation. Keep the raw codes until their meanings are confirmed.
- Stata extended missing values and user-defined missing values need deliberate treatment. Do not equate every missing marker with the same condition.
- Dates, times, encodings, long strings, and floating-point values may need review when changing formats or converting to another system.
- A successful parse detects many malformed/truncated files but is not a proof of semantic correctness. Check a trusted checksum when available and cross-check critical files with Stata or another independent reader.
- Do not save an imported DataFrame back over the source `.dta`; round-tripping can alter labels, formats, precision, or storage types.
- Keep row-level data, identifying metadata, and derived datasets out of public repositories unless explicitly authorized.

## References

- [pyreadstat documentation and chunked reader](https://github.com/Roche/pyreadstat)
- [Stata data cleaning workflow](../stata-data-cleaning/SKILL.md)
- [Stata data and project workflow](../stata-data-workflow/SKILL.md)
