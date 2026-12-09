---
name: citation-verification
description: Check manuscript references for existence, metadata accuracy, publication status, and whether cited sources support the claims they accompany.
license: MIT (adapted; see THIRD_PARTY_NOTICES.md)
---

# Citation Verification

Treat each reference as unverified until its bibliographic record and its relevance to the cited claim have been checked. A DOI that resolves is not enough: it may identify a different work.

## Procedure

1. **Inventory references.** Preserve each original entry and assign a stable key. Extract title, author(s), year, venue, volume/pages, DOI or other identifier, and URL where present. Do not silently normalize uncertain fields.
2. **Resolve identifiers.** Check DOI records through Crossref or DataCite, arXiv identifiers through arXiv, and other identifiers using their authoritative registry or publisher/library record. For records without identifiers, search the exact title and compare author/year against an authoritative source. Scholarly indexes can help discover records, but a conflicting or incomplete index result needs manual confirmation.
3. **Compare fields.** Confirm the resolved record matches the intended title, at least the first author, and publication year/version. Check venue and other fields when present. Distinguish a preprint from its published version, and use the version required by the venue or intended by the author.
4. **Check source support.** Open the source (not just the abstract where the claim requires full text) and verify that it supports the sentence, number, or quotation. Record a section/page/table/figure locator when possible.
5. **Check status.** Look for corrections, expressions of concern, withdrawals, and retractions in the publisher or trusted registry. A retracted work must not be presented as reliable support; flag it and let the author decide whether it is discussed as a retracted work.
6. **Classify each entry.** Use one of: `verified`, `metadata-mismatch`, `identifier-not-found`, `not-found`, `uncertain`, `retracted`, or `lookup-error`. A timeout, rate limit, or missing index record is not proof of fabrication. Non-English, older, book, thesis, and grey-literature records may need library or publisher checks.
7. **Report and correct cautiously.** Return a table with reference key, status, evidence/record consulted, mismatch or limitation, and suggested action. Make only unambiguous mechanical corrections with author approval. Do not invent missing metadata or replace a reference with a merely similar work.

## Rules

- Never write references from memory or accept a plausible-looking citation without verification.
- Keep lookup errors separate from negative findings, and disclose which sources were checked and when.
- If no reliable record is found, mark the reference unresolved and ask the author; do not silently delete it or assert fabrication without adequate evidence.
- Confirm claim support independently of bibliographic accuracy.
- Respect confidentiality. Do not upload unpublished papers, review materials, or restricted libraries to an external service without permission.

Adapted from Kalaris Labs’ Research Agent Skills, MIT licensed; see `THIRD_PARTY_NOTICES.md`.