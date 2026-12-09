---
name: statistical-analysis
 description: Help plan, conduct, check, and report statistical analyses for research using the study design, data provenance, assumptions, effect sizes, uncertainty, and reproducible code.
license: MIT (adapted; see THIRD_PARTY_NOTICES.md)
---

# Statistical Analysis for Research

Use statistical tools to answer a defined research question—not to search for a desired result. The researcher remains responsible for design decisions, interpretation, and reporting. Consult a statistician for complex or high-stakes analyses.

## Workflow

1. **Clarify the design before analysis.** Record the research question, estimand/hypothesis, outcome and predictors, unit of observation/replication, sampling/design, inclusion rules, planned contrasts, and whether the analysis is confirmatory or exploratory. Ask about ambiguous factors that materially affect the method.
2. **Preserve provenance.** Keep raw data read-only. Work from a copy, record input file/version, software and package versions, transformations, exclusions, missing-data handling, and random seeds. Do not expose identifiable or restricted data to external tools.
3. **Inspect the data.** Validate schema, ranges, units, categories, duplicates, missingness, and sample counts by group. Summarize and visualize the observations before fitting inferential models. Check that the independent unit is not confused with repeated measurements or technical replicates.
4. **Choose a method for the design and question.** Consider outcome type, distribution, dependence, clustering, sample size, censoring, repeated measures, confounding, and the target estimand. Do not choose a test solely from a normality-test p-value or a generic decision table.
5. **Check assumptions and diagnostics.** Examine model residuals, influential observations, functional form, variance structure, independence, and convergence as appropriate. Explain material deviations and choose a defensible robust/model-based alternative where warranted.
6. **Handle multiplicity and missingness.** Define the family of comparisons and any correction or hierarchical strategy. Describe missingness and the method used; do not silently drop observations or select exclusions to improve significance.
7. **Report magnitude and uncertainty.** Report descriptive statistics, analysis population, estimate/effect size, uncertainty interval, test/model details, and exact p-values when relevant. Interpret practical/scientific importance in context. A non-significant result is not proof of no effect; statistical significance is not a measure of importance.
8. **Reproduce the analysis.** Provide a runnable script/notebook, configuration, and enough environment information to reproduce the reported numbers. Verify outputs against tables/figures and preserve a record of changes.
9. **Write results faithfully.** Separate prespecified from exploratory analyses and label post hoc decisions. Include null and unfavorable outcomes relevant to the study. Avoid causal language unless design and assumptions justify it.

## Reporting record

For each analysis, capture: question/estimand; data version; unit of analysis; inclusion/exclusion and missing-data rules; method/model and assumptions; software/version; diagnostics; estimates and intervals; multiplicity handling; deviations from plan; and output locations.

## Guardrails

- Do not p-hack, selectively report outcomes, or change the analysis plan without documenting the change.
- Do not remove outliers solely because they weaken a result; use prespecified, defensible rules and report sensitivity analyses where appropriate.
- Do not recommend transformations, subgroup analyses, or tests without considering the estimand and design.
- Do not claim that a script or model proves causal validity, absence of bias, or compliance.
- When the design is complex, underpowered, clustered, longitudinal, or high stakes, recommend qualified statistical review.

Adapted from Kalaris Labs’ Research Agent Skills, MIT licensed; see `THIRD_PARTY_NOTICES.md`.