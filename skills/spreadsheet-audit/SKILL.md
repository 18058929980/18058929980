---
name: spreadsheet-audit
description: Audit research spreadsheets for structure, data quality, formulas, missingness, duplicate keys, and privacy without silently changing source values.
license: MIT (original repository material)
---

# Research Spreadsheet Audit

Use this skill to inspect Excel/CSV research data and prepare a documented cleaning plan. An audit is not permission to change source values. Preserve the original workbook and create versioned outputs only after the user approves the transformation rules.

## 1. Inventory

- Record source file, sheet names only where appropriate, dimensions, headers, data types, formula counts, hidden content, merged ranges, and workbook date system.
- Check whether a field is an identifier, outcome, exposure, covariate, weight, timestamp, free text, or administrative field; do not infer meaning from a column name alone.
- Consult the codebook, questionnaire, protocol, and data owner for units, valid ranges, code labels, special missing values, and primary keys.
- Treat sheet names, headers, paths, and metadata as potentially sensitive.

## 2. Quality checks

- Verify row/column counts, expected schema, key uniqueness at the stated unit of analysis, and referential integrity across tables.
- Profile missingness by variable and relevant groups. Distinguish blank cells, explicit missing codes, suppressed values, structural missingness, and formula errors.
- Flag suspicious duplicates, impossible/out-of-range values, mixed units, inconsistent categories, date parsing ambiguity, leading zeros, whitespace, and locale-specific decimal separators.
- Inspect formulas for inconsistent ranges, hard-coded values in formula columns, broken references, external links, and unexpected error values. Do not execute macros.
- Treat automated flags as candidates for review, not proof of error.

## 3. Cleaning protocol

1. Make a read-only audit first and propose explicit rules with examples and expected impact.
2. Ask for clarification when a codebook, missing-value rule, merge key, unit, or category mapping is ambiguous.
3. Keep raw values unchanged in a preserved source. Apply approved changes in a separate derived dataset or scripted copy.
4. Log each rule, affected rows/counts, before/after summaries, exclusions, software version, and script version; avoid logging sensitive row values.
5. Re-run validation after transformation and compare totals, distributions, keys, and workbook structure.
6. Never silently drop, deduplicate, impute, recode, winsorize, or merge observations.

## 4. Privacy and handoff

- Minimize data access and do not upload personal, confidential, unpublished, or restricted data without authorization.
- Prefer aggregate diagnostics; do not print row-level records or direct identifiers into reports.
- Keep an explicit data dictionary and provenance note with derived data, subject to the applicable consent, license, and retention rules.
- Clearly separate observations, assumptions, proposed fixes, and approved changes.

## Deliverables

Provide a concise audit summary, unresolved questions, proposed cleaning rules, validation results, and reproducible transformation code when requested. A spreadsheet's formatting or visual appearance does not establish that its data are valid.
