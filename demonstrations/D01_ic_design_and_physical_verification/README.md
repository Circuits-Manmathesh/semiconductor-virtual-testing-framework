# D01 — IC design and physical verification

**Demonstration:** D01 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Establish whether compact CMOS logic cells can be designed, laid out and structurally checked before virtual test modeling.

## Electrical operating principle and formulation

MOS terminals are drain, gate, source and body; layout parasitics add distributed R and two-node C branches.

## Actual implementation and design artifacts

Native Xschem inverter and four-stage output driver; selected GDS and extracted cores. Inverter widths are 2.1/1.0 µm at 0.13 µm; driver has eight logical devices and 12 PEX fingers.

Implementation source paths:
- `scripts/wp02/inverter.py`
- `scripts/wp02c/driver.py`
- `scripts/wp03/layout.py`
- `scripts/wp03/assembly.py`

Native schematic/layout paths:
- `design/inverter/xschem/inverter.sch` — AVAILABLE_AUDIT_PENDING
- `design/output_driver/xschem/output_driver.sch` — AVAILABLE_AUDIT_PENDING
- `design/wp03/cores/inverter/inverter.gds` — AVAILABLE_AUDIT_PENDING
- `design/wp03/cores/output_driver/output_driver.gds` — AVAILABLE_AUDIT_PENDING
- `design/wp03/integration/research_testchip.gds` — AVAILABLE_AUDIT_PENDING

Electrical networks:
- `design/wp03/cores/inverter/inverter_rc.spice`
- `design/wp03/cores/output_driver/output_driver_rc.spice`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp03_test; make wp03_report RUN=wp03_20261214T140751_928322729Z
- `results/runs/wp03_20261214T140751_928322729Z/selected_die/research_testchip/drc.log`
- `results/runs/wp03_20261214T140751_928322729Z/selected_die/research_testchip/lvs.log`
- `results/runs/wp03_20261214T140751_928322729Z/core_selected/inverter/drc.log`
- `documentation/wp03.md`

## Verified results

Selected filled-die DRC reports zero violations within logged switches and selected LVS matches. Isolated cores fail density/fill DRC. Independent graph match: inverter 2/2, driver 8/8; maximum printed width difference 0.01 µm.

Claim registry entries:
- **C001 — SOURCE_VERIFIED:** Filled research die DRC completed with zero recorded violations Qualification: Optional density sanity markers disabled; standard density rule stage present Remaining: No foundry signoff or fabrication readiness
- **C009 — SOURCE_VERIFIED:** Standalone selected inverter core full DRC failed Qualification: Nine listed density or fill related rules; filled die evaluated separately Remaining: Intrinsic core is not standalone die-density compliant
- **C021 — SOURCE_VERIFIED:** Selected native schematic device graphs match archived LVS-extracted cores and PEX finger inventories Qualification: Driver printed width difference at most 0.01 um; selected filled-die LVS and DRC scope separate Remaining: No foundry signoff or physical transistor orientation measurement

## Figures and evidence

### `documentation/presentation_materials/physical_design/research_testchip_layout.png`

Recheck caption, units and eligibility before final export

### `documentation/presentation_materials/physical_design/pvt_correlation.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D01/code_excerpts/inverter_1_5.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D01/code_excerpts/layout_1_30.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

Do not claim foundry signoff, fabrication readiness or reliability clearance.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
