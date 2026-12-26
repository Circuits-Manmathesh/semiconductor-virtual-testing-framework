# D05 — SystemC-AMS virtual ATE

**Demonstration:** D05 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Implement a stimulus, electrical network and digitizer pipeline on the archived TDF schedule.

## Electrical operating principle and formulation

Digitizer one-pole recurrence α=1−exp(−2πBWΔt), stateₙ=stateₙ₋₁+α(vₙ−stateₙ₋₁), then noise, clipping and quantization.

## Actual implementation and design artifacts

Sequencer, Socket and Digitizer in `src/wp05/ate.cpp`; Socket calls the C++ network internally once per TDF activation.

Implementation source paths:
- `src/wp05/ate.cpp`
- `scripts/wp05/run.py`
- `scripts/wp05/fixture.py`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- `design/wp05/wp06.json`
- `results/runs/wp05_20261215T065841Z/inv_loaded/ams/wave`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp05_test WP05_RUN=results/runs/wp05_20261215T065841Z; make wp05_report WP05_RUN=results/runs/wp05_20261215T065841Z
- `results/runs/wp05_20261215T065841Z/report/correlation.csv`
- `documentation/wp05.md`
- `requirements/wp05_traceability.csv`

## Verified results

All 21 archived WP07 digitizer schedules and sample/filter values independently match to ≤7.55×10⁻¹⁵ V filter-state difference; no clips in that panel.

Claim registry entries:
- **C017 — RAW_VERIFIED:** All 21 WP07 AMS digitizer schedules and filter/quantizer records agree with implemented recurrence Qualification: No clips observed in these 21 records; seeded simulated noise Remaining: No calibrated hardware or external ELN coupling

## Figures and evidence

### `documentation/presentation_materials/virtual_ate/inv_loaded.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D05/code_excerpts/ate_7_36.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D05/code_excerpts/ate_78_85.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

Scalar TDF links; no external ELN port, calibrated hardware or commercial tester equivalence. Fixed nominal 1.2 V scope.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
