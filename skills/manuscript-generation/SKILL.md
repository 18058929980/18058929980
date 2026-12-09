---
name: manuscript-generation
description: Turn author-supplied research question, verified sources, methods, results, figures, and venue requirements into a structured manuscript draft with traceable evidence and explicit placeholders for missing information.
---

# Manuscript Generation Workflow

Use to build a manuscript from supplied, author-approved research materials. This skill structures writing; it does not generate evidence, conduct unapproved research, or certify a manuscript ready for submission. For a reusable empty project, run `python3 tools/scaffold_paper.py --output ./paper-draft --title "Your Title"` from the repository root.

## Inputs required before drafting

- Research question, objective, and study/article type.
- Author-approved methods and results, including sample, analysis population, denominators, and uncertainty.
- Verified sources and a record of what each source supports.
- Tables, figures, captions, and source data or file locators.
- Target venue or requested structure, language, word limit, and citation style.
- Confirmed authorship and declarations, or explicit placeholders awaiting author decisions.

If an input is missing, mark it as unresolved. Do not fabricate plausible content to fill a section.

## Drafting sequence

1. **Create a content map.** Map each planned section and paragraph to claims and evidence. Keep study results separate from prior literature and interpretation.
2. **Draft Methods from the actual record.** Describe design, participants/materials, procedures, measures, analysis, software versions, ethics and deviations exactly as documented. A protocol is not proof that a procedure occurred.
3. **Draft Results from verified outputs.** Preserve analysis populations, units, denominators, estimates, intervals, and null/unfavorable findings. Cross-check prose against tables and figures.
4. **Build the introduction and literature context.** Use verified, relevant sources; synthesize themes and disagreements; keep gap and novelty claims bounded by documented search scope.
5. **Draft Discussion.** Interpret findings in relation to the question and literature, distinguish association from causation, explain alternative interpretations, limitations, implications, and conclusions.
6. **Write title and abstract last.** Derive them from the completed draft and match venue limits. Include no results or claims that are absent from the main text.
7. **Complete references and declarations.** Verify citations, reference-list matching, author contributions, ethics, funding, conflicts, availability, and AI-use statements from actual records and venue rules.
8. **Run final checks.** Check claim-to-source support, internal consistency, word limits, figure/table references, section requirements, anonymization, and formatting. Record unresolved items for author approval.

## Output contract

Provide a draft with conspicuous placeholders such as `[AUTHOR TO CONFIRM: ethics approval]` wherever source information is missing. Include a short evidence-gap and verification checklist. Label the document “Draft—not submission-ready” until the responsible authors have reviewed and approved it.

## Integrity rules

- No invented data, citations, methods, analysis, approvals, authorship, or declarations.
- Do not claim experiments, interviews, searches, or statistical analyses were run unless the record supports that.
- Do not convert a generated outline, protocol, or simulation into actual study results.
- Cite and quote only sources that have been retrieved and checked.
- Follow current venue and institutional AI, confidentiality, and research-integrity requirements.
