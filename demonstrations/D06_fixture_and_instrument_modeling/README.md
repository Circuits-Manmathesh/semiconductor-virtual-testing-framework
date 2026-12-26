# D06 — Fixture and instrument modeling

**Demonstration:** D06 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Represent source, contact, supply, return, probe and receiver loading at explicit measurement boundaries.

## Electrical operating principle and formulation

Series input resistance in AMS is Rsource+Rcontact; receiver filtering and quantization follow the D05 equations. Supply work integrates source voltage times delivered current over the configured window.

## Actual implementation and design artifacts

WP05 fixture generator, SPICE decks and generated AMS network/config files are referenced from original paths.

Implementation source paths:
- `scripts/wp05/fixture.py`
- `src/wp05/ate.cpp`
- `scripts/wp05/report.py`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- `results/runs/wp05_20261215T065841Z/pad_loaded/spice/bench.cir`
- `results/runs/wp05_20261215T065841Z/pad_loaded/ams/wave`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp05_test WP05_RUN=results/runs/wp05_20261215T065841Z
- `results/runs/wp05_20261215T065841Z/report/measurements.csv`
- `results/runs/wp05_20261215T065841Z/report/correlation.csv`
- `documentation/wp05.md`

## Verified results

All external fixture branches match in 21 archived WP07 cases, including separated SPICE source/contact R versus summed AMS lead R.

Claim registry entries:
- **C018 — SOURCE_VERIFIED:** SPICE and AMS external fixture values match in all 21 WP07 panel cases Qualification: AMS combines source plus contact resistance as a series lead Remaining: Does not independently verify intrinsic transistor/PEX equivalence or measured fixture values

## Figures and evidence

### `documentation/presentation_materials/virtual_ate/pad_loaded.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D06/code_excerpts/fixture_60_90.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D06/code_excerpts/ate_40_55.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

All fixture values are assumed, not measured. Signed source work includes storage/return in decoupling and need not equal dissipated energy.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
