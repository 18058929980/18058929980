---
name: stata-data-workflow
description: Organize reproducible Stata projects and manage .dta files, IDs, panels, merges, appends, reshapes, labels, codebooks, logs, versions, and safe outputs.
license: CC0 1.0 (adapted; see THIRD_PARTY_NOTICES.md)
---

# Stata Data and Project Workflow

Use when organizing `.dta` files, joining waves or sources, constructing analysis datasets, managing project paths, or making Stata work reproducible.

## Suggested project layout

Adapt to the team's existing conventions. A practical layout is:

```text
project/
  README.md
  code/master.do
  code/cleaning/
  code/analysis/
  data/raw/             # source files; immutable
  data/intermediate/    # reproducible transformations
  data/processed/       # documented analysis-ready data, if shareable
  data/restricted/      # protected data; never commit
  documentation/       # data dictionary, decisions and cleaning logs
  output/tables/
  output/figures/
  logs/
```

Keep raw and restricted data out of version control unless an explicit license and governance review permits distribution. `.gitignore` is not encryption.

## Run contract

Before coding, specify Stata release and required ado packages; input/output paths; source immutability; row unit and key; panel structure; merge cardinalities and allowed unmatched records; filters/transformations; privacy restrictions; and expected outputs. Use a master do-file to define project paths and call smaller scripts. Avoid machine-specific hard-coded paths and interactive-state dependencies. Set random seeds for stochastic procedures, capture logs, and stop on unexpected errors.

## Data-contract checks

```stata
use "${raw}/input.dta", clear
describe
codebook
misstable summarize

* Confirm intended observation unit and key.
assert !missing(id, year)
isid id year

* Merge only after confirming cardinality and nonmatch policy.
use "${processed}/panel.dta", clear
isid id year
merge m:1 id using "${processed}/master.dta"
tabulate _merge
```

Never use `merge m:m` as a shortcut. If both datasets contain repeated keys, establish the correct unit, aggregate one side, or construct a documented crosswalk. Record matched, master-only, and using-only counts before filtering.

## Common operations

- **Append waves:** confirm schema, units, category meanings, and time identifiers; preserve a source-wave field.
- **Merge covariates:** confirm the lookup table is unique on its key and define expected matches.
- **Reshape:** confirm identifiers and stubs; compare counts and assert the resulting key.
- **Build panels:** preserve stable IDs and distinguish an unbalanced panel from data loss. Use `xtset` only after verifying panel-time uniqueness.
- **Save outputs:** use clear versioned names and a data dictionary. Never overwrite source files.
- **Track exclusions:** document reason and observation/unit counts before and after each filter.

## Reproducibility check

Restart Stata and run the master do-file. Confirm there is no dependency on interactive memory, manually edited output, personal paths, or undocumented downloads. Check key invariants, sample counts, category frequencies, missingness, and merge results. Record Stata/package versions, date, and manual steps.

## Guardrails

- Do not assume one folder structure or third-party package is mandatory; check project conventions and package availability.
- Protect PII and restricted files. Never commit them to source control.
- Keep logs free of sensitive row-level values and credentials.
- Ask before altering the observation unit, sample, or unmatched-record policy.

Adapted from Jonas Weinert’s public-domain `working-with-data` conventions in [EconAgentSkills](https://github.com/JonasWeinert/EconAgentSkills), CC0 1.0; see `THIRD_PARTY_NOTICES.md`.