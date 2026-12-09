---
name: scientific-visualization
description: Design, create, or audit scientific figures that accurately represent data, uncertainty, missingness, and transformations and remain readable and accessible in their intended publication context.
license: MIT (adapted; see THIRD_PARTY_NOTICES.md)
---

# Scientific Visualization

Preserve scientific meaning before optimizing appearance. Figures should be traceable to source data and analysis, legible at intended size, and honest about uncertainty and exclusions.

## Workflow

1. **Define purpose and context.** Record the claim the figure supports, audience, destination (paper, supplement, poster, web), target venue, final size, variables/units, sample structure, and uncertainty measure. Check current official venue guidance when a target is known.
2. **Trace the data.** Keep raw data, transformation code, exclusions, aggregation, normalization, smoothing/binning choices, and random seeds. Note source identifiers and analysis versions. Do not alter or selectively omit data to improve a visual story.
3. **Choose an appropriate encoding.** Prefer position on a common scale for comparisons. Use bar/area baselines responsibly; avoid decorative 3D and unjustified dual axes. Label log scales, units, transformations, denominators, and how zero/negative/missing/censored values are represented.
4. **Show uncertainty and data structure.** Name intervals (SD, SE, CI, credible interval, etc.), show sample sizes and the unit of replication, and avoid treating technical replicates as independent observations. Display raw observations where useful without hiding their distribution.
5. **Design for accessibility and reproduction.** Do not rely on color alone; combine color with markers, line styles, labels, or panels. Use legible type, adequate contrast, informative captions and alt text. Provide data tables or accessible alternatives where appropriate.
6. **Export and inspect.** Use vector output for line art when appropriate and raster formats for image data. Verify dimensions, embedded fonts, resolution of raster elements, clipping, color, legends, labels, and readability at final size. A DPI value alone does not guarantee quality.
7. **Cross-check against the manuscript.** Reconcile plotted values, labels, sample sizes, and uncertainty with the analysis and text. Make sure caption explains the analysis and any abbreviations.
8. **Report provenance.** Deliver source data reference, script/notebook, transformations, software versions, and output formats. Identify provisional venue requirements that still need confirmation.

## Figure audit checklist

- Does the visual encoding match the data type and scientific question?
- Are scales, baselines, units, sample sizes, and uncertainty definitions explicit?
- Are exclusions and missing/censored values handled transparently?
- Are color and contrast accessible at the actual display/print size?
- Do captions, labels, and manuscript claims agree with the plotted source data?
- Are image adjustments, normalization, smoothing, or binning documented?

## Guardrails

- Never invent, alter, hide, or selectively enhance data to strengthen a conclusion.
- Do not imply that a color palette or automated checker certifies accessibility or journal compliance.
- Verify exact publisher requirements for the relevant journal, article type, figure type, and submission phase.
- Keep interactive and static outputs distinct; interactivity does not replace a static accessible figure when one is required.

Adapted from Kalaris Labs’ Research Agent Skills, MIT licensed; see `THIRD_PARTY_NOTICES.md`.