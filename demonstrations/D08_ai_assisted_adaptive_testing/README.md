# D08 — AI-assisted adaptive testing

**Demonstration:** D08 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Allocate a finite SPICE query budget to a fixed candidate pool and score the unqueried panel after fitting.

## Electrical operating principle and formulation

Fixed Matérn 5/2 GP; UCB=μ+βσ and Straddle=βσ−|μ|. Query reduction=1−calls/pool size.

## Actual implementation and design artifacts

WP06 pool/oracle, WP07 query, prediction and score CSV files; fixed seeds, kernel and budget.

Implementation source paths:
- `scripts/wp06/search.py`
- `scripts/wp06/campaign.py`
- `scripts/wp07/evaluate.py`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- ``

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp06_test WP06_RUN=results/runs/wp06_20261215T0712Z; make wp07_test WP07_RUN=results/runs/wp07_20261215T0724Z
- `results/runs/wp06_20261215T0712Z/report/scores.csv`
- `results/runs/wp07_20261215T0724Z/report/scores.csv`
- `documentation/wp06.md`
- `documentation/wp07.md`

## Verified results

750 predictions and 85 confusion groups match archived arithmetic. Per seed, observed positives found are 6/6 timing and 2/2 current; false positives remain. With shared audit calls, reductions are 38.89% and 21.43%.

Claim registry entries:
- **C003 — TABLE_RECOMPUTED:** Adaptive protected-current pre-audit query reduction is 37.5 percent Qualification: Independent full audit adds 6 calls and reduces fraction to 21.43 percent; timing costs differ Remaining: No general runtime advantage or population-level speed claim
- **C007 — TABLE_RECOMPUTED:** Adaptive classified all observed positives in the independent WP07 panel Qualification: Finite shared panel only; six timing and two current positives per seed; 95 percent binomial lower bounds 0.541 and 0.158; false positives remain Remaining: Small panel and dependent seeds do not establish population recall
- **C020 — TABLE_RECOMPUTED:** One archived adaptive access GP posterior and third UCB choice match independent Cholesky computation Qualification: One path and one seed only; panel labels not used in fit Remaining: Does not establish uncertainty calibration or population-level predictive validity
- **C024 — TABLE_RECOMPUTED:** Observed adaptive search call-count reductions with calibration and shared audit denominators Qualification: Optimizer and calibration AMS time included in serial_s; build and model construction excluded Remaining: No general runtime advantage established

## Figures and evidence

### `documentation/presentation_materials/validation/benchmark.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D08/code_excerpts/search_9_11.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D08/code_excerpts/search_58_89.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D08/code_excerpts/evaluate_51_101.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

Small shared finite TT panel, 95% lower recall bounds ≈0.541/0.158; uncertainty not calibrated. No policy-level runtime advantage demonstrated.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
