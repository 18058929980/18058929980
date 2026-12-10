---
name: reproducible-analysis
description: Develop and report transparent statistical analyses for research, including analysis plans, assumptions, diagnostics, uncertainty, sensitivity checks, and reproducible code.
license: MIT (original repository material)
---

# Reproducible Research Data Analysis

This skill supports analysis planning and reporting; it does not replace domain expertise, a statistician, or a study protocol. Do not select methods solely because they produce a desired result.

## Before analysis

- Translate the research question into a target estimand, population, outcome, exposure/intervention, comparison, time frame, and unit of analysis.
- Read the protocol, sampling design, measurement definitions, codebook, and approved analysis plan. Distinguish confirmatory from exploratory analyses and disclose deviations.
- Check data provenance, inclusion/exclusion flow, missingness, repeated measures, clustering, weights, censoring, and relevant privacy constraints.
- Select methods from the design, measurement scale, identification assumptions, and data structure. State assumptions before interpreting estimates.

## Analysis workflow

1. Preserve raw input and create a versioned analysis dataset through reproducible code.
2. Validate schema, keys, missingness, coding, ranges, units, and sample counts; reconcile with the cleaning log.
3. Create a script/notebook with fixed dependencies and random seeds where applicable. Keep secrets and restricted data out of source control.
4. Fit the planned model and report diagnostics relevant to its assumptions; do not treat diagnostic tests as automatic pass/fail proof.
5. Report effect estimates with units, uncertainty intervals, sample sizes, and the actual analysis population. Explain transformations, reference categories, and variance estimation.
6. Run prespecified sensitivity/robustness checks and distinguish them from post hoc exploration. Avoid undisclosed specification searches or selective reporting.
7. Regenerate tables and figures from analysis outputs; cross-check values against model logs and manuscript text.
8. Record software/package versions, data version, code commit, and execution instructions, subject to data governance.

## Interpretation and reporting

- Statistical significance is not effect magnitude, practical importance, causal identification, or replication.
- Report uncertainty and limitations, including measurement error, missingness, selection, multiplicity, model misspecification, and generalizability as relevant.
- Do not infer causation from association without a defensible design and assumptions. Explain the identification strategy and threats to validity.
- Do not fabricate, alter, suppress, or selectively present results. Disclose deviations, null results, exploratory analyses, and exclusions.
- Use discipline- and design-appropriate reporting guidance (for example, CONSORT, STROBE, PRISMA) and verify current official versions.

## Tooling

- Python: pandas for tabular operations; SciPy/statsmodels for established statistical procedures; Jupyter for exploratory work and Quarto for reports.
- R: base R and suitable documented packages; use project-specific dependency management and session information.
- GUI tools such as jamovi or JASP can support analyses, but save and review analysis specifications/outputs and document software/module versions.
- Choose tools appropriate to design and data; package defaults are not a substitute for checking assumptions or validating outputs.

## Deliverables

Provide the analysis plan or deviations, code, environment/version notes, sample-flow summary, diagnostics, estimates with uncertainty, sensitivity results, and limitations. Do not include restricted row-level data in the handoff unless specifically authorized.
