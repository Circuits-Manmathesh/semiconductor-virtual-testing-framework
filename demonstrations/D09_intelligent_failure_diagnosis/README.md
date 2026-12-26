# D09 — Intelligent failure diagnosis

**Demonstration:** D09 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Use controlled two-factor fixture interventions to determine whether measured violations change under specific settings.

## Electrical operating principle and formulation

Interaction=y₁₁−y₁₀−y₀₁+y₀₀. A local bracket requires adjacent observed opposite pass/fail labels on a fixed slice.

## Actual implementation and design artifacts

Archived diagnosis factorial decks, raw waves, measurement JSON, midpoint and half-step evidence.

Implementation source paths:
- `scripts/diagnosis/engine.py`
- `scripts/diagnosis/verify_archive.py`
- `scripts/diagnosis/plot.py`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- `results/runs/diagnosis_20261215T123502_565321Z/inverter_timing_00/spice/bench.cir`
- `results/runs/diagnosis_20261215T123502_565321Z/protected_supply_current_00/spice/bench.cir`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make diagnosis_verify DIAG_RUN=results/runs/diagnosis_20261215T123502_565321Z; make diagnosis_test
- `results/runs/diagnosis_20261215T123502_565321Z/diagnosis.md`
- `results/runs/diagnosis_20261215T123502_565321Z/sha256.txt`
- `documentation/diagnosis_engine.md`

## Verified results

Probe 51→44 fF improves delay 11.129118 ps; dip 17→12 mV reduces external current 0.705342 mA. Both selected corrections pass configured screens; midpoint and half-step checks verified.

Claim registry entries:
- **C004 — RAW_VERIFIED:** Live diagnosis contains 14 completed SPICE calls Qualification: File and run identity verified; no independent SPICE rerun Remaining: Assumed fixture and TT only
- **C005 — RAW_VERIFIED:** Reducing probe loading from 51 to 44 fF improved worst inverter delay Qualification: Conditional two-factor fixture intervention; waveform value independently recomputed Remaining: No broad physical root-cause claim
- **C006 — RAW_VERIFIED:** Reducing supply dip from 17 to 12 mV reduced protected external current peak Qualification: Conditional fixture intervention; waveform value independently recomputed Remaining: Current includes fixture effects and is not device-junction current
- **C011 — RAW_VERIFIED:** Both selected fixture corrections pass all frozen configured electrical screens Qualification: Four baseline/correction records and 14 configured metric checks Remaining: No global monotonicity device root cause or hardware qualification
- **C019 — RAW_VERIFIED:** Archived diagnosis midpoint and half-step checks agree with raw waveform remeasurement Qualification: Local observed opposite-label brackets only Remaining: No monotonicity or unique physical root cause

## Figures and evidence

### `results/runs/diagnosis_20261215T123502_565321Z/diagnostic_factorial.svg`

Recheck caption, units and eligibility before final export

### `results/runs/diagnosis_20261215T123502_565321Z/diagnostic_waveforms.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D09/code_excerpts/engine_43_76.txt` (commit `57aada7`; exact lines recorded in file).
- `evidence_assets/D09/code_excerpts/engine_78_95.txt` (commit `57aada7`; exact lines recorded in file).

## Failure analysis and limitations

Conditional fixture effects only. Brackets do not establish global monotonicity or unique device-level root cause.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
