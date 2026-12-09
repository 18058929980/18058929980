---
name: stata-data-cleaning
description: Inspect, clean, validate, harmonize, and document Stata .dta survey or administrative datasets using reproducible do-files, codebooks, explicit identifiers, missing-value semantics, and privacy safeguards.
license: CC0 1.0 (adapted; see THIRD_PARTY_NOTICES.md)
---

# Stata Data Cleaning

Use for Stata `.dta` preparation and cleaning. First inspect the dataset and confirm the observation unit, key, source, waves, privacy status, and desired output. Do not silently decide how to resolve duplicates, exclusions, or ambiguous survey codes.

## Workflow

1. **Preserve raw inputs.** Treat source `.dta` files as immutable. Record source, receipt date, Stata version, and supplied documentation. Write transformations to new intermediate or processed files.
2. **Inspect before changing.** Use `describe`, `codebook`, `notes`, `label list`, `misstable summarize`, `duplicates report`, and targeted `tabulate`/`summarize, detail`. Record variable names, storage types, labels, formats, missingness, and candidate keys. Avoid printing sensitive values into logs.
3. **Establish observation unit and keys.** Ask what one row represents. Check key completeness and uniqueness with `isid` or `duplicates report`. Composite keys must be verified as combinations.
4. **Create a reviewed codebook.** Map original names to approved names, descriptions, units, value labels, source, transformations, and expected ranges. Confirm questionnaire codes before recoding. Use a codebook-driven process such as DIME `iecodebook` if installed and appropriate, or a transparent do-file alternative.
5. **Handle missing values explicitly.** Distinguish ordinary missingness from “don't know,” “refused,” “not applicable,” and skip patterns. Confirm each raw code's meaning before mapping to extended missing values (`.a`–`.z`) or another representation. Never infer meaning from the numeric code alone.
6. **Clean and harmonize reproducibly.** Use versioned `.do` files. Label variables/categories, parse dates deliberately, convert units only with documented rules, and harmonize waves through an explicit crosswalk. Keep derived variables in separate documented steps.
7. **Validate each transformation.** Use `assert`, `isid`, counts, frequencies, missingness checks, and merge diagnostics. For merges, define cardinality, keys, and nonmatch handling first; do not use `merge m:m` as a shortcut.
8. **Separate release data from restricted data.** Identify direct and indirect identifiers. Store restricted/PII data only in approved protected locations. Produce a distinct release dataset and have disclosure risk reviewed; deleting names alone does not guarantee de-identification.
9. **Save and document.** Include a codebook, cleaning log, commands, Stata/package versions, paths, and validations. Re-run from a clean Stata session and check expected counts and invariants.

## Minimal safe inspection example

```stata
use "data/raw/source.dta", clear
describe
codebook
misstable summarize
duplicates report id year

* Only after confirming the intended observation unit and keys:
assert !missing(id, year)
isid id year
```

For a merge, assert key uniqueness in each input, perform the declared cardinality, inspect `_merge`, count matched/unmatched records, and retain an audit in the log before any filtering.

## Cleaning log fields

`source_file | source/version | observation_unit | key | operation | rule/rationale | N_before | N_after | missing/duplicate changes | output_file | validation | analyst/date`

## Guardrails

- Never overwrite raw `.dta` files or silently drop, deduplicate, winsorize, impute, or recode observations.
- Ask how duplicates and ambiguous nonresponse codes should be resolved.
- Do not infer units, labels, or valid ranges from variable names alone.
- Never commit data with personal, confidential, licensed, or restricted information.
- Check current Stata/package syntax against installed help and official documentation; package behavior may vary.
- Cleaning choices can change the estimand. Obtain researcher approval and report consequential changes.

Adapted from Jonas Weinert’s public-domain `stata-data-cleaning` guidance in [EconAgentSkills](https://github.com/JonasWeinert/EconAgentSkills), CC0 1.0; see `THIRD_PARTY_NOTICES.md`.