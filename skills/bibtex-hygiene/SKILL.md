---
name: bibtex-hygiene
description: Inspect and clean BibTeX or BibLaTeX bibliographies for duplicate keys/works, malformed fields, missing metadata, and compilation issues without inventing reference data.
license: MIT (adapted; see THIRD_PARTY_NOTICES.md)
---

# BibTeX Hygiene

A clean bibliography prevents unresolved citations, duplicate works, lost capitalization, and links to the wrong publication. Treat metadata accuracy as part of research integrity, not just formatting.

## Workflow

1. **Back up and inspect.** Identify all bibliography files and the bibliography engine (BibTeX or Biber). Preserve the original and make changes in a copy or branch. Never overwrite without review.
2. **Parse before editing.** Check syntax, duplicate citation keys, duplicate works (DOI or normalized title), missing required fields, malformed DOI/URL fields, and inconsistent entry types. Report parse failures separately from bibliographic problems.
3. **Verify records.** Obtain missing or conflicting fields from the publisher, DOI registry, Crossref/DataCite, arXiv, or another authoritative source. Do not complete fields from memory or an LLM suggestion. Use `citation-verification` to check existence and source support.
4. **Fix deterministic problems carefully.** Resolve duplicate keys only after checking in-text citations. Merge duplicate records only after confirming they refer to the same work/version. Correct capitalization with braces for acronyms, proper nouns, gene names, and other case-sensitive terms only after author review.
5. **Preserve publication version.** Check whether a preprint has a published version. Do not silently substitute one; confirm the intended version and venue requirements with the author.
6. **Compile and inspect.** Run the project’s existing LaTeX/BibTeX or Biber build command. Review warnings for undefined citations, missing fields, and duplicate entries. Inspect rendered references, not only the source file.
7. **Summarize changes.** Provide a change list, unresolved entries, and build status. Keep uncertain entries flagged for author confirmation.

## Review checklist

- Are citation keys unique and referenced in the manuscript?
- Are duplicate records truly duplicate works, rather than distinct versions or errata?
- Do title, author order, year, venue, pages, and identifiers match a verified record?
- Are corporate authors, names with particles, Unicode, and title capitalization preserved?
- Does the bibliography compile with the project’s current engine and style?
- Does the rendered list match the target venue requirements?

## Rules

- Never generate a bibliography entry from memory.
- Never infer a missing DOI from a similar title.
- Separate formatting warnings from metadata uncertainty.
- Keep an untouched source copy and review diffs before accepting automated edits.
- Do not interpret a clean build as proof that references are real or support cited claims.

Adapted from Kalaris Labs’ Research Agent Skills, MIT licensed; see `THIRD_PARTY_NOTICES.md`.