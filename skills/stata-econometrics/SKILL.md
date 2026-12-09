---
name: stata-econometrics
description: Plan and implement reproducible Stata econometric analyses, including regression, panel models, DiD, IV, RDD, diagnostics, inference, and code-generated tables, with explicit identification assumptions.
license: CC0 1.0 (adapted; see THIRD_PARTY_NOTICES.md)
---

# Stata Econometrics

Use for Stata statistical/econometric analysis. Clarify estimand, design, data unit, identifying variation, sample, and inference plan before writing code. Examples are conceptual; verify package availability, versions, syntax, and methods literature before execution.

## Pre-analysis checklist

1. What is the target estimand: descriptive association, ATT, ITT, LATE, or a discontinuity effect?
2. What is the unit of observation and valid key? Assert it with `isid`.
3. What variation identifies the parameter, and what assumptions are required?
4. What are treatment timing, comparison group, and analysis window?
5. At what level was treatment assigned and where may errors be correlated? Justify clustering using design and sampling.
6. Which sample restrictions, missing-data decisions, and outcomes were prespecified?
7. How will uncertainty, multiple testing, robustness, and output reproducibility be handled?

Record confirmed facts separately from assumptions requiring researcher approval.

## Estimator routing

- **Descriptive OLS/GLM:** interpret as conditional association unless a defensible identification strategy supports causal claims. Assess model form, sample, and diagnostics.
- **Panel/fixed effects:** explain which unit/time effects are absorbed and what variation remains. Fixed effects do not automatically remove time-varying confounding.
- **Difference-in-differences:** distinguish common from staggered adoption. For staggered timing, do not automatically treat a conventional two-way fixed-effects coefficient as one treatment effect. Consider modern group-time or interaction-weighted estimators, examine pre-trends/anticipation, and state assumptions. No estimator makes parallel trends true.
- **Instrumental variables:** defend relevance and exclusion substantively; report first stage, appropriate weak-instrument-robust diagnostics/inference, and estimand. A strong first stage does not prove exclusion.
- **Regression discontinuity:** document assignment rule, cutoff, bandwidth, functional form, density/manipulation checks where appropriate, and sensitivity. Limit conclusions to supported local scope.
- **Few clusters or complex sampling:** account for design and limited-cluster uncertainty; seek expert review where needed.

## Reproducible workflow

```stata
version 17.0
clear all
set more off
set seed 20260101
capture log close _all
log using "${logs}/analysis.log", text replace

use "${processed}/analysis.dta", clear
isid unit_id year
count

* Define and justify model, sample, and inference before estimation.
* Produce tables/figures from code; inspect exported output.

log close
```

For user-written estimators, document package/version and check `help command` plus maintained documentation. Keep analysis code separate from cleaning code. Ensure exported coefficients, sample sizes, standard errors, and notes match the final run.

## Reporting

Report outcome, sample, estimand, model, fixed effects, controls, clustering level and number of clusters where relevant, estimate and uncertainty, p-value if used, and key diagnostics. Discuss effect magnitude and identifying assumptions—not just statistical significance. Include planned null results and label exploratory analyses.

## Integrity rules

- Do not select specifications, filters, controls, or clustering to obtain a preferred p-value.
- Do not silently change estimand, sample, or estimator.
- Regression syntax alone does not establish causality.
- Trace all reported numbers to current, reproducible output.
- Check current package and methods guidance; do not present dated package recommendations as universally current.

Adapted from Jonas Weinert’s public-domain `stata-regression` guidance in [EconAgentSkills](https://github.com/JonasWeinert/EconAgentSkills), CC0 1.0; see `THIRD_PARTY_NOTICES.md`.