---
name: statistical-power
description: Justify an empirical study's sample size or detectable effect using the planned design, analysis, uncertainty, and defensible effect-size assumptions; never report post-hoc observed power as evidence.
---

# Statistical Power and Sample-Size Planning

Power calculations are only as credible as the design, effect-size rationale, and analysis assumptions. Use this skill before data collection or to describe sensitivity of an already-fixed sample size. It does not choose the research question or replace a statistician for complex designs.

## Workflow

1. **Specify the planned design and analysis.** State outcome, comparison/model, independent unit, allocation ratio, sidedness, primary endpoint, multiplicity, and whether observations are clustered/repeated. Match the calculation to the model that will actually be used.
2. **Choose a defensible target effect.** Prefer a smallest effect of scientific/practical interest, justified from prior evidence or decision needs. If using a pilot or published estimate, consider uncertainty and upward bias. Treat conventional effect-size labels as rough conventions, not universal facts.
3. **Set error and power targets.** State alpha, desired power, and any family-wise/multiple-testing plan. Do not select one-sided testing simply to reduce sample size unless the directional hypothesis and consequences are justified in advance.
4. **Calculate and verify.** Use a validated statistical package or simulation. Check function parameterization, whether sample size is per group or total, allocation, and model assumptions. Independently verify important calculations or obtain statistical review.
5. **Run sensitivity scenarios.** Show how sample size or power changes over a plausible range of effect sizes, attrition, and design assumptions; do not present one unsupported number as definitive.
6. **Adjust for design features.** Account for clustering/intraclass correlation, repeated measures, unequal allocation, expected attrition or unusable observations, and multiplicity. For mixed models, GLMs, cluster trials, survival, adaptive or other complex designs, simulation using the planned analysis may be needed.
7. **Report reproducibly.** Record software/version, inputs, formula or simulation process, effect-size rationale, assumptions, and uncertainty. Archive code/configuration where appropriate.

## Fixed sample size

If sample size cannot change, report a sensitivity analysis or minimum detectable effect under explicit assumptions. Do not calculate “observed/post-hoc power” from the observed effect and p-value; it is circular and adds no evidence. Report estimates and confidence intervals instead.

## Reporting template

> An a priori sample-size analysis targeted [effect/precision] based on [justification]. With [test/model], alpha [value], [one-/two-sided] testing, and power [value], the required analyzable sample was [n, per group/total]. We allowed for [design effect/attrition/multiplicity]. Sensitivity analysis across [range] yielded [range]. The calculation used [software/version] and assumed [key assumptions].

Replace every bracketed item with verified information; otherwise leave a placeholder.

## Guardrails

- Never invent an effect size, ICC, dropout rate, baseline rate, or sample-size result.
- Do not confuse detectable effect, statistical significance, practical importance, and precision.
- Do not use post-hoc observed power as a substitute for effect estimates and uncertainty.
- Match the power method to the planned design; a simple two-sample formula is not a valid proxy for every regression, clustered, repeated-measures, or longitudinal study.
- Ask for expert review when assumptions materially affect ethical, clinical, financial, or scientific decisions.

Adapted from Kalaris Labs’ statistical-power guidance; see `THIRD_PARTY_NOTICES.md`.
