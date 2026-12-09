#!/usr/bin/env python3
"""Create a conservative, empty manuscript project scaffold.

Creates a new directory only. It never writes study data, results, citations,
approvals, or author declarations and refuses to overwrite anything.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def build_files(title: str, study_type: str) -> dict[str, str]:
    return {
        "README.md": f"""# {title}

**Status:** Draft scaffold — not submission-ready.

Study/article type: {study_type}
Target venue: [AUTHOR TO CONFIRM]
Citation style: [AUTHOR TO CONFIRM]
Last updated: [DATE]

## Project contents

- `protocol.md` — planned question, design, and procedures.
- `analysis-plan.md` — analysis decisions and deviations.
- `manuscript.md` — manuscript draft with explicit placeholders.
- `source-ledger.csv` — references and claim support tracking.
- `data-dictionary.csv` — dataset fields and definitions; do not put participant identifiers here.

Do not replace placeholders with guesses. Keep restricted data outside this project unless the approved data-management plan permits it.
""",
        "protocol.md": f"""# Study Protocol: {title}

> Planning record only. This file is not proof that procedures occurred or approval was granted.

## Research question and objectives
[AUTHOR TO COMPLETE]

## Study design and rationale
[AUTHOR TO COMPLETE]

## Population, setting, and sampling unit
[AUTHOR TO COMPLETE]

## Eligibility, recruitment, and sample-size rationale
[AUTHOR TO COMPLETE; identify assumptions and calculation source]

## Measures, materials, and procedures
[AUTHOR TO COMPLETE]

## Outcomes and estimands
[AUTHOR TO COMPLETE]

## Bias/confounding controls and data-quality plan
[AUTHOR TO COMPLETE]

## Ethics, consent, privacy, and permissions
[AUTHOR TO CONFIRM with responsible institution; do not infer approval/exemption]

## Planned reporting guideline and registration
[AUTHOR TO CONFIRM]

## Deviations log
| Date | Planned procedure | Actual change | Reason | Impact |
|---|---|---|---|---|
""",
        "analysis-plan.md": """# Analysis Plan

> Record decisions before outcome analysis where feasible. Mark post hoc decisions and exploratory analyses clearly.

## Primary question / estimand
[AUTHOR TO COMPLETE]

## Analysis population and unit of analysis
[AUTHOR TO COMPLETE; account for clustering/repeated measurements]

## Primary outcome and planned model/test
[AUTHOR TO COMPLETE]

## Covariates, contrasts, and multiplicity
[AUTHOR TO COMPLETE]

## Missing data and exclusions
[AUTHOR TO COMPLETE; state rules and rationale]

## Assumptions and diagnostics
[AUTHOR TO COMPLETE]

## Effect estimates and uncertainty
[AUTHOR TO COMPLETE]

## Sensitivity / robustness analyses
[AUTHOR TO COMPLETE]

## Software, versions, and random seeds
[AUTHOR TO COMPLETE]

## Exploratory analyses and deviations
[AUTHOR TO COMPLETE]
""",
        "manuscript.md": f"""# {title}

> Draft scaffold — not submission-ready. Replace placeholders only with author-verified information.

## Abstract
[AUTHOR TO COMPLETE from final manuscript; follow venue structure and word limit]

## Keywords
[AUTHOR TO CONFIRM]

## Introduction
[AUTHOR TO COMPLETE; cite only verified sources]

## Methods
### Design and setting
[AUTHOR TO COMPLETE from records]

### Participants / materials / data
[AUTHOR TO COMPLETE; do not add identifying information]

### Measures and procedures
[AUTHOR TO COMPLETE]

### Analysis
[AUTHOR TO COMPLETE from `analysis-plan.md` and actual analysis record]

### Ethics and consent
[AUTHOR TO CONFIRM from official records]

## Results
[AUTHOR TO COMPLETE from verified outputs; do not invent values]

## Discussion
### Main findings
[AUTHOR TO COMPLETE]

### Relation to prior work
[AUTHOR TO COMPLETE from verified sources]

### Limitations
[AUTHOR TO COMPLETE]

### Implications and conclusion
[AUTHOR TO COMPLETE; bound claims to the evidence]

## Declarations
- Author contributions: [AUTHOR TO CONFIRM]
- Funding: [AUTHOR TO CONFIRM]
- Conflicts of interest: [AUTHOR TO CONFIRM]
- Data/code availability: [AUTHOR TO CONFIRM]
- AI-use disclosure: [CHECK CURRENT VENUE POLICY; AUTHOR TO APPROVE]

## References
[Use verified records; synchronize in-text citations with the reference list]
""",
        "source-ledger.csv": "source_id,citation_key,title,identifier_or_url,version_or_status,claim_supported,locator,verification_status,checked_by,checked_date\n",
        "data-dictionary.csv": "variable_name,description,type,unit_or_levels,source,missing_value_rule,derived_from,notes\n",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, help="New project directory; must not already exist")
    parser.add_argument("--title", required=True, help="Working title")
    parser.add_argument(
        "--study-type",
        default="[AUTHOR TO CONFIRM]",
        help="Study/article type (e.g. observational, experiment, qualitative, mixed-methods)",
    )
    args = parser.parse_args()

    target = Path(args.output).expanduser()
    if target.exists():
        print(f"Refusing to overwrite existing path: {target}", file=sys.stderr)
        return 2

    try:
        target.mkdir(parents=True, exist_ok=False)
        for relative, content in build_files(args.title.strip(), args.study_type.strip()).items():
            (target / relative).write_text(content, encoding="utf-8", newline="\n")
    except (OSError, ValueError) as exc:
        print(f"Could not create scaffold: {exc}", file=sys.stderr)
        return 1

    print(f"Created manuscript scaffold at {target}")
    print("No study data, results, references, or approvals were generated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
