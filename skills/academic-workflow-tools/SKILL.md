---
name: academic-workflow-tools
description: Select and use practical tools for literature discovery, reference management, manuscript writing, collaboration, and reproducible paper workflows.
license: MIT (adapted; see THIRD_PARTY_NOTICES.md)
---

# Academic Writing Tool Workflow

Recommend tools based on the user's discipline, institution, privacy needs, collaboration style, and target venue. Tools support the work; they do not establish that a source is relevant, a citation supports a claim, or a manuscript is correct. Verify current capabilities and policies using official documentation.

## Tool selection

| Need | Common options | Good practice |
|---|---|---|
| Find scholarly literature | University library discovery systems and subject databases; Crossref, OpenAlex, PubMed, arXiv, or discipline-specific repositories | Select indexes for the field; save queries, filters, dates, and stable identifiers. Index coverage is incomplete. |
| Manage references | Zotero, EndNote, Mendeley, JabRef | Keep one canonical library, use collections/tags, deduplicate carefully, and export a backup. Check imported metadata against publisher or registry records. |
| Check language and style | LanguageTool for supported prose languages; textidote for LaTeX | Prefer local or institution-approved processing for unpublished work. Review each suggestion; these tools do not check originality, factual accuracy, citations, or AI authorship. |
| Write collaborative manuscripts | Word/Google Docs where permitted; Overleaf/LaTeX for suitable venues; Markdown + Git for text-centric projects | Pick the format that fits coauthors and venue. Use tracked changes or meaningful version history. Avoid overwriting the only copy. |
| Check references | DOI resolver and Crossref/DataCite records; publisher pages; arXiv or institutional repositories | Resolve identifiers and compare title, author, year/version. Check claim support in the paper itself. |
| Follow reporting guidelines | Current official PRISMA, CONSORT, STROBE, CARE, ARRIVE, or other design-specific resources | Select by actual study type. A checklist helps reporting; it does not certify validity. |
| Convert/compile documents | LaTeX toolchain, Pandoc, journal templates | Compile early, inspect warnings and output, verify figures/references, and use the current official venue template. |
| Track analyses and artifacts | Git for text/code; repository releases/archives such as institutional repositories or Zenodo where appropriate | Keep sensitive data out of public repositories. Record software versions and licenses; check access and retention rules. |

## Recommended workflow

1. Choose one reference manager and one authoritative manuscript copy.
2. Store literature search logs and source identifiers alongside the project, without exposing restricted documents.
3. Import references from trusted records, then manually check key fields and publication versions.
4. Use citation keys consistently; test bibliography compilation before late-stage submission.
5. Keep research data and analysis artifacts under appropriate access controls. Use Git for text and code, not for unreviewed sensitive data or large binary corpora.
6. Before external AI, cloud, or collaboration tools receive a manuscript, reviewer comments, or data, check authorization, journal policy, institutional rules, consent, and contractual restrictions.
7. Archive final manuscript source, bibliography, figures, and relevant version/provenance notes according to author and venue requirements.

## Avoid

- Treating Google Scholar ranking, citation counts, or a model-generated bibliography as verification.
- Assuming imported Zotero/BibTeX metadata is correct or that all DOI resolvers cover books and grey literature.
- Uploading confidential or unpublished work to a service without explicit authorization.
- Relying on memory for current journal limits, reporting requirements, software syntax, or citation rules.
- Publishing data or code without checking privacy, consent, license, and funder/institution obligations.

Ask before recommending paid subscriptions or workflows that share private content externally. Adapt the toolchain to the user's existing access and preferences rather than requiring a specific vendor.

Adapted from Kalaris Labs’ Research Agent Skills, MIT licensed; see `THIRD_PARTY_NOTICES.md`.