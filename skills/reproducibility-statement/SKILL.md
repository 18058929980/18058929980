---
name: reproducibility-statement
description: Prepare or audit a manuscript’s reproducibility and open-science statements using verified facts about data, code, materials, protocols, registration, and access restrictions.
license: MIT (adapted; see THIRD_PARTY_NOTICES.md)
---

# Reproducibility and Availability Statements

Draft transparent statements from records—not assumptions or boilerplate. The author is responsible for confirming that links resolve, access permissions are valid, and statements meet current venue and funder policies.

## Workflow

1. **Identify applicable requirements.** Check current journal, funder, institution, ethics, consent, and legal requirements. Record the date and source of any policy checked.
2. **Inventory artifacts.** Ask which data, code, protocols, materials, preregistrations, instruments, and analysis outputs exist; their versions; locations/identifiers; and licenses or access conditions.
3. **Verify availability.** Check that each URL or repository record resolves and points to the intended artifact. Confirm whether access is public, controlled, embargoed, available on reasonable request, or unavailable, and why.
4. **Separate artifact types.** Report data, code, materials, protocol, registration, and supplementary files separately. Do not imply that code alone reproduces results if data, dependencies, or workflow details are missing.
5. **Check privacy and rights.** Do not disclose personal, confidential, licensed, or restricted data. State the actual approval or access process without claiming that de-identification or ethics approval exists unless confirmed.
6. **Draft concise statements.** Use venue-required wording where applicable, adapting only with verified facts. Mark missing identifiers or approvals as unresolved for author confirmation.
7. **Cross-check manuscript consistency.** Ensure statements agree with methods, ethics, acknowledgements, repository records, licenses, and supplement contents.

## Questions to resolve

- What data and code support the reported results, and where are they archived?
- Are versions, dependencies, random seeds, and analysis steps recorded where needed?
- Are any materials restricted, embargoed, or subject to consent or licensing limits?
- Is a registration/protocol identifier available, and does it refer to this study?
- Who can access controlled materials, through what process, and under what approval?

## Guardrails

Never invent a repository, DOI, registration, approval, license, access route, or claim that materials are “available on request.” Do not equate public availability with reproducibility or an ethics statement with approval. Report unavailable items honestly and let the author approve the final statement.

Adapted from Kalaris Labs’ Research Agent Skills, MIT licensed; see `THIRD_PARTY_NOTICES.md`.