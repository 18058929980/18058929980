---
name: research-data-cleaning
description: Plan transparent, reproducible cleaning and validation of research data in CSV, Excel, and statistical formats without silently changing observations or assumptions.
license: MIT (original repository material)
---

# Research Data Cleaning

Cleaning choices can change a study's estimand and conclusions. Begin with a read-only inventory and a written plan; do not edit the only copy of raw data.

## Workflow

1. **Establish context:** identify unit of analysis, study design, codebook, data dictionary, questionnaire, protocol, access limits, and intended analysis. Confirm file encoding, delimiters, locale, date system, and software versions.
2. **Inventory:** report dimensions, schema, types, key candidates, missingness counts, distinct values, and provenance. Avoid exposing row-level values or personal data.
3. **Specify rules:** propose handling for missing/special codes, duplicates, invalid values, category harmonization, date parsing, unit conversions, joins, exclusions, and outliers. Ask when documentation is insufficient.
4. **Preserve raw data:** apply approved rules to a separate derived output. Use scripts or recorded transformation steps; never silently overwrite source files.
5. **Validate:** check keys, row counts, joins, ranges, distributions, missingness, type conversions, totals, and expected invariants before and after each major transformation.
6. **Document:** create a data dictionary and change log recording decisions, rationale, counts affected, software, and code version. Keep sensitive details out of public logs.
7. **Reconcile:** compare cleaned data and analysis results with source records or independent checks where permitted; report unresolved anomalies rather than fabricating fixes.

## Special cases

- **Missingness:** distinguish unknown, refused, not applicable, structurally absent, suppressed, and system missing. Do not convert codes until the codebook is confirmed.
- **Duplicates:** determine whether rows represent repeated measures, legitimate events, accidental duplicates, or multiple sources. Never drop records based only on identical-looking columns.
- **Merges:** verify key uniqueness, match rates, unmatched records, join cardinality, and row-count changes. Check for accidental many-to-many joins.
- **Outliers:** flag and investigate against source/protocol. Do not trim or winsorize solely to improve significance or model fit.
- **Text/categories:** preserve original labels and use documented crosswalks. Do not conflate spelling normalization with substantive category changes.
- **Dates/numbers:** check locale, timezone, units, leading zeros, decimal separators, and Excel serial date behavior.

## Privacy and reproducibility

Use the least data necessary, apply access controls, and check consent, licenses, institutional rules, retention schedules, and funder requirements. Do not send sensitive or restricted data to external tools without authorization. Keep raw data read-only and separate from scripts, derived outputs, logs, and reports. Make the workflow rerunnable without embedding credentials or private row-level data.

## Handoff

Report the cleaned-data definition, transformations, counts changed/excluded, validation checks, remaining limitations, and the exact code or steps needed to reproduce the output. Clearly distinguish approved changes from suggestions and unresolved decisions.
