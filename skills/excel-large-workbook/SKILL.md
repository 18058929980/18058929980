---
name: excel-large-workbook
description: Inspect, extract, and process large Excel workbooks with bounded-memory streaming, safe output handling, and clear format limitations.
license: MIT (original repository material)
---

# Large Excel Workbooks

Use for large `.xlsx`/`.xlsm` files where loading the complete workbook or a whole sheet into memory is slow or impractical. First clarify whether the task needs raw cell values, cached formula results, formulas, formatting, macros, or a faithful workbook edit; a streaming data export is not a workbook-preserving conversion.

## Choose the right representation

- Excel worksheets are limited to 1,048,576 rows and 16,384 columns. For analysis beyond practical workbook limits, use Parquet, a database, or partitioned CSV instead of trying to make Excel hold an unbounded dataset.
- For row-wise reads, use `openpyxl.load_workbook(..., read_only=True)` and iterate rows. This bounds workbook memory, but it does not make arbitrary random access or whole-sheet aggregation constant-memory.
- For generated workbooks, use `Workbook(write_only=True)` and append rows sequentially. Do not build a giant list/DataFrame before writing.
- Pandas is convenient for moderate tables, but `read_excel` generally materializes the selected data in memory. Do not use it as the default for very large sheets.
- If the task is only a CSV-style data extract, use the included streaming exporter:

```bash
python -m pip install openpyxl
python tools/xlsx_to_csv.py workbook.xlsx --sheet "Data" --output ./export/data.csv
```

The exporter reads one worksheet in read-only mode and writes rows as it goes. It uses cached formula results (`data_only=True`); these can be missing or stale because formulas are not recalculated. Text beginning with spreadsheet formula characters is prefixed with an apostrophe to reduce CSV formula-injection risk. It does not preserve cell formatting, formulas, macros, merged-cell layout, charts, or workbook features.

## Safe workflow

1. Preserve the source workbook and inspect sheet names, hidden sheets, dimensions, formulas, date system, external links, and macros before deciding what to extract.
2. Use `read_only=True` for reads and `write_only=True` for new large exports. Close workbooks promptly; process one row/chunk at a time and avoid accumulating rows in memory.
3. Confirm the selected sheet, header row, blank-row policy, expected column count, and output format. Excel display formatting (including leading zeroes, date formats, and decimal precision) may not be retained by CSV.
4. Validate the output independently: compare row counts, headers, key columns, and representative aggregates. If formulas matter, recalculate a copy in Excel or another trusted spreadsheet engine and validate cached results before export.
5. For workbook edits that must preserve formulas, formatting, tables, or macros, prefer a workbook-aware edit and verify the saved workbook in a compatible spreadsheet application. Do not treat CSV export as an editable-workbook replacement.
6. Write to a new path and refuse accidental overwrite. Never execute macros or follow external links as part of routine inspection.

## Memory and file-size precautions

- A `.xlsx` file is a ZIP package of XML files; compressed file size is not a useful estimate of in-memory size.
- In read-only mode, worksheet dimensions may be missing or incorrectly reported by the source application. Check the reported range; where appropriate, use openpyxl's `reset_dimensions()` and iterate until the actual data ends.
- A file that parses successfully may still contain stale formula caches, incorrect data, hidden rows/sheets, or misleading number formats.
- Keep personal, confidential, unpublished, and restricted workbook contents out of logs and public repositories. Summaries should avoid row-level data and sensitive headers.

## References

- [openpyxl optimized read/write modes](https://openpyxl.readthedocs.io/en/stable/optimized.html)
- [Spreadsheet audit workflow](../spreadsheet-audit/SKILL.md)
- [Research spreadsheet inventory](../../tools/office_inventory.py)
