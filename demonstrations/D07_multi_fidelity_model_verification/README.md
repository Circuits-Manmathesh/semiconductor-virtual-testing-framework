# D07 — Multi-fidelity model verification

**Demonstration:** D07 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Compare logic-only, simplified and physics-aware twins against transistor-level reference waveforms.

## Electrical operating principle and formulation

Each error is 100|m_twin/m_SPICE−1|; output RMS is time-weighted after SPICE interpolation. Six thresholds are 5% for output RMS, delay, transition, settling, signed energy and peak current.

## Actual implementation and design artifacts

WP04 cases and M0–M3 waves; separate WP07 full-fixture SPICE/AMS comparison.

Implementation source paths:
- `scripts/wp04/run.py`
- `scripts/wp04/report.py`
- `scripts/wp07/report.py`
- `scripts/wp07/evaluate.py`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- `results/runs/wp04_20261215T064240Z/case019/network`
- `results/runs/wp07_20261215T0724Z/config.json`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp04_report WP04_RUN=results/runs/wp04_20261215T064240Z WP04_OUT=build/wp04_publication_review; make wp07_test WP07_RUN=results/runs/wp07_20261215T0724Z
- `results/runs/wp04_20261215T064240Z/reports/accuracy.csv`
- `results/runs/wp07_20261215T0724Z/report/panel.csv`
- `results/runs/wp07_20261215T0724Z/report/correlation/correlation.csv`
- `documentation/wp07.md`

## Verified results

WP04 M3 passes 50/50 calibration, 18/18 validation and 18/18 held-out. M2 passes 17/50, 5/18, 1/18. M1 passes 0 and has 11 incomplete records. All 258 M1–M3 wave comparisons were independently recalculated.

Claim registry entries:
- **C002 — RAW_VERIFIED:** M3 met all six recorded 5 percent comparison targets in 86 of 86 selected cases Qualification: 50 calibration, 18 validation, 18 held-out; M1 11 incomplete and zero all-six passes; M2 23 all-six passes Remaining: Circuit-level correlation only; physical terminal charge, body effect and other PVT remain unqualified
- **C008 — RAW_VERIFIED:** Independent WP07 SPICE panel contains 13 target passes and eight target failures Qualification: Target metrics and labels verified; full multi-metric screens not independently recalculated Remaining: No broader PVT or silicon inference
- **C016 — RAW_VERIFIED:** All 84 selected WP07 SPICE/AMS correlation values reproduce archived percentages Qualification: Five correlation exclusions retained; this checks four selected metrics per case Remaining: Full WP04 waveform-level six-metric audit remains open

## Figures and evidence

### `documentation/presentation_materials/digital_twins/test_errors.svg`

Recheck caption, units and eligibility before final export

### `documentation/presentation_materials/validation/electrical.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D07/code_excerpts/run_113_145.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D07/code_excerpts/evaluate_61_101.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

Five WP07 correlation exclusions remain. Circuit-level agreement is not physical charge validation or broad PVT evidence.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
