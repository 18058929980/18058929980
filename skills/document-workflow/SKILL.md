---
name: document-workflow
description: Choose safe, reliable workflows to inspect, extract, convert, and prepare research PDFs, Word documents, and office files while preserving provenance and privacy.
license: MIT (original repository material)
---

# Research Document Workflow: PDF, Word, and Office Files

Use this skill when handling research papers, manuscripts, supplementary files, reviewer documents, or office documents. Prefer the least destructive operation that satisfies the request. Do not treat successful conversion as proof that content or layout is complete.

## Intake and safety

1. Identify file type from its content/extension, intended task, and whether the file is sensitive or unpublished. Ask before sending it to a cloud service or external AI.
2. Preserve the original and work on a copy. Do not overwrite or silently normalize the source.
3. Check authorization, institutional policy, consent, copyright, and journal restrictions before sharing or extracting restricted content.
4. Treat files as untrusted. Do not enable macros, embedded scripts, external links, or active content. Use up-to-date software and avoid opening suspicious files in a privileged environment.
5. Record tool/version, input filename, conversion options, and any manual corrections. Avoid putting confidential document content in logs.

## PDF workflow

- Determine whether the PDF has a text layer or is image-only. OCR is a separate, fallible transformation; retain the scan and record OCR language/settings.
- For page operations, use a copy and verify page count/order, rotation, bookmarks, links, annotations, metadata, and fonts after saving.
- Text/table extraction is layout-dependent. Check extracted passages and table values against rendered pages; disclose uncertain or missing cells.
- Do not infer that a text extractor has recovered footnotes, equations, columns, or reading order correctly.
- Redaction must remove underlying content, not merely draw a black rectangle. Verify the resulting file with an independent inspection before sharing.

## Word workflow

- Prefer DOCX-aware tooling for structure. Plain-text conversion can lose comments, tracked changes, footnotes, fields, equations, captions, headers/footers, and layout.
- Before finalization, inspect tracked changes, comments, hidden text, document properties, links, embedded objects, and citation fields according to the user's needs.
- After format conversion, render/open the result and compare headings, tables, equations, references, page breaks, and figure placement.
- Never accept or reject tracked changes, remove comments, or alter authorship/metadata without explicit direction.

## Excel and spreadsheet workflow

- Treat formulas, displayed values, cached formula results, number formats, hidden rows/columns/sheets, merged cells, named ranges, external links, and macros as distinct content.
- Avoid saving a workbook with a library that does not preserve the features it contains. Keep an untouched source copy and compare output sheets and formulas.
- Do not execute macros or external data connections. Never claim that a library recalculated formulas unless a spreadsheet calculation engine actually ran.
- Verify row counts, column names, data types, units, date parsing, missing-value codes, duplicate keys, and formula ranges before using a sheet as analysis data.

## Tool choice

- PDF: pypdf for page-level operations; pdfplumber for text/layout inspection; OCR only for image-only documents.
- DOCX: python-docx for common paragraphs/tables; a full office application may be needed for rendering or advanced features.
- XLSX: openpyxl for workbook structure; pandas for tabular data transformations; use LibreOffice or Excel when formula recalculation/rendering is needed.
- Select local/offline tools when privacy requires it. Confirm the current license and the user's installation constraints before recommending redistribution.

## Final checks

- Report which transformations were performed and what was not inspected.
- Compare output to source; verify page/sheet counts, tables, formulas, references, and layout relevant to the task.
- Disclose OCR/extraction uncertainty and preserve source provenance.
- Avoid claiming compliance with journal requirements without checking the current official instructions for the target journal.
