# D02 — PEX and protection-device reconciliation

**Demonstration:** D02 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Preserve the interconnect network while adding installed protection-device models at physically identified terminals.

## Electrical operating principle and formulation

For the resistor-only network, solve L v = b with a 1 A terminal injection; effective path resistance is Vterminal/1 A. At 1 MHz, incremental capacitance uses −Im(I)/(2πf).

## Actual implementation and design artifacts

Original Magic RC, WP03C hybrid SPICE networks, eight protection instances, 24 terminal records and mapping JSON.

Implementation source paths:
- `scripts/wp03c/discover.py`
- `scripts/wp03c/magic_adapter.py`
- `scripts/wp03c/reconcile.py`
- `scripts/wp03c/terminal_resistance.py`
- `scripts/wp03c/capacitance.py`

Native schematic/layout paths:
- `design/wp03/access/inverter_access.gds` — AVAILABLE_AUDIT_PENDING
- `design/wp03/access/output_driver_access.gds` — AVAILABLE_AUDIT_PENDING
- `design/wp03/integration/research_testchip.gds` — AVAILABLE_AUDIT_PENDING

Electrical networks:
- `results/runs/wp03c_20261214T153000Z/reconciled/research_testchip_hybrid.spice`
- `results/runs/wp03c_20261214T153000Z/inverter_access/reconciled/inverter_access_hybrid.spice`
- `results/runs/wp03c_20261214T153000Z/reconciled/mapping.json`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp03c_test; make wp03c_handoff
- `results/runs/wp03c_20261214T153000Z/reconciled/mapping.json`
- `results/runs/wp03c_20261214T153000Z/reconciled/terminal_resistance.json`
- `documentation/wp03c.md`

## Verified results

Independent solve matches all 24 paths: 28.145909–45.995306 Ω. Three reverse-bias model-pair checks differ by at most 0.072376%.

Claim registry entries:
- **C010 — SOURCE_VERIFIED:** Selected intrinsic inverter extracted network contains 43 resistors 14 capacitors and two MOS fingers Qualification: Capacitor elements sum to 3.16345 fF as inventory only Remaining: Coupling terms cannot be treated as one grounded receiver load
- **C012 — RAW_VERIFIED:** All 24 recovered protection terminals have finite external resistor paths Qualification: Topology and resistor arithmetic only; original 16 of 24 failed probe retained Remaining: Floating-fill and ESD accuracy not established
- **C013 — RAW_VERIFIED:** Three reverse-bias incremental protection capacitance checks agree with isolated model pair Qualification: Component-level nonduplication check only Remaining: No field-solver fill calibration or ESD transient qualification
- **C022 — SOURCE_VERIFIED:** Eight protection devices and 24 terminals match archived mapping and hybrid netlist Qualification: Original failed 16/24 probe attempt retained; final 24-path resistance checked separately Remaining: No ESD transient qualification or field-solver calibration

## Figures and evidence

### `documentation/presentation_materials/physical_design/wp03c_terminal_resistance.svg`

Recheck caption, units and eligibility before final export

### `documentation/presentation_materials/physical_design/wp03c_fill_capacitance.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D02/code_excerpts/reconcile_77_106.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D02/code_excerpts/terminal_resistance_1_45.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

The original 16/24 probe failure remains. This does not establish field-solver fill accuracy, dynamic ESD response or foundry qualification.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
