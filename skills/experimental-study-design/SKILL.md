---
name: experimental-study-design
 description: Help plan empirical experiments and studies before data collection, including assignment, sampling, controls, replication, blocking, confounding, and a design-matched analysis plan.
---

# Experimental Study Design

Use for planning experiments or comparative studies before data collection. The design determines which conclusions the data can support. This guide is planning support—not ethics approval, a replacement for a statistician, or a guarantee of causal validity.

## Workflow

1. **State the question and estimand.** Specify the intervention/exposure, comparator, outcome, population, setting, and time horizon. Identify the primary outcome and distinguish confirmatory from exploratory goals.
2. **Identify the experimental unit.** State what is independently assigned to conditions (person, animal, classroom, site, batch, etc.) and what is merely measured repeatedly or technically. Prevent pseudoreplication.
3. **Choose the design.** Consider parallel-group, blocked, factorial, cluster-randomized, crossover, repeated-measures, split-plot, or quasi-experimental designs. Match the choice to the question, constraints, carryover risk, and intervention delivery level.
4. **Plan assignment and controls.** Define randomization method, allocation ratio, concealment where appropriate, comparator/control, blocking or stratification factors, blinding, treatment fidelity, and run order. Record who generates and implements allocation.
5. **Specify measures and procedures.** Define operational variables, instruments, calibration, timing, inclusion/exclusion, data-quality checks, adverse events where relevant, and protocol deviations. Verify instrument validity and permissions for the target context.
6. **Justify replication and sample size.** Use a defensible smallest effect of interest, precision target, or simulation matched to the planned model. Consider clustering, attrition, multiple outcomes, unequal allocation, and feasibility. Refer to `statistical-power`.
7. **Control nuisance variation.** Identify batch, day, site, operator, equipment, plate position, and other factors. Randomize across or block on them where practical; do not align condition with batch or time.
8. **Pre-specify analysis and stopping.** Define estimand, model, contrasts, multiplicity, missing-data approach, sensitivity analyses, and interim/stopping rules. Separate confirmatory analysis from post hoc exploration.
9. **Check ethics and safety.** Confirm institutional approval, consent, registrations, safety and data-governance requirements with the responsible authority. Never infer approval or exemption.
10. **Archive the design.** Preserve protocol version, random seed, allocation schedule, analysis plan, and deviations in an access-controlled, auditable location.

## Design audit

- Is assignment performed at the same level used for inference?
- Are independent replicates distinguished from subsamples/repeated measurements?
- Could treatment be confounded with time, operator, batch, site, or position?
- Is the comparator appropriate, and are blinding/measurement biases addressed?
- Is the planned analysis compatible with the design and sample-size rationale?

## Boundaries

- Randomization supports causal inference only when design, implementation, and assumptions justify it; it does not automatically remove every bias.
- Do not generate real allocation schedules for ongoing clinical or regulated trials without the authorized protocol and responsible research team.
- Do not invent sample sizes, effect sizes, approvals, or procedures.
- Consult qualified design/statistical experts for cluster, adaptive, factorial, crossover, or regulated studies.

Adapted from Kalaris Labs’ experimental-design guidance; see `THIRD_PARTY_NOTICES.md`.
