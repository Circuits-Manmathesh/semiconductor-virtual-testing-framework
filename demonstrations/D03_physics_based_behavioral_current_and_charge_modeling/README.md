# D03 — Physics-based behavioral current and charge modeling

**Demonstration:** D03 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Construct compact terminal current and charge surfaces from installed PDK device simulations.

## Electrical operating principle and formulation

At a single frequency f, estimate ∂Qi/∂Vj≈Im(Ii)/(2πf). Integrate the derivative grids from (0,0) in gate-first and drain-first orders; store their mean. Enforce source terminal algebraically as negative sum of drain, gate and body.

## Actual implementation and design artifacts

Seven 26×26 grids over −0.4…1.6 V at 0.08 V spacing, 14 MOS geometries, plus protection junction tables; `src/wp04/network.hpp` interpolates bilinearly.

Implementation source paths:
- `scripts/wp04/grid.py`
- `scripts/wp04/charge.py`
- `src/wp04/network.hpp`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- `design/wp03/cores/inverter/inverter_rc.spice`
- `results/runs/wp03c_20261214T153000Z/inverter_access/reconciled/inverter_access_hybrid.spice`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp04_test WP04_RUN=results/runs/wp04_20261215T064240Z
- `results/runs/wp04_20261215T064240Z/tt_27/audit.json`
- `results/runs/wp04_20261215T064240Z/reports/accuracy.csv`
- `documentation/wp04.md`

## Verified results

Independent reconstruction matches DC currents exactly and stored charge within 1.3×10⁻²⁹ C; worst path difference 1.210402 fC.

Claim registry entries:
- **C014 — RAW_VERIFIED:** Zero-origin AC charge table reconstruction has maximum two-path difference 1.2104 fC Qualification: Worst FF minus 40 C; TT path difference is 0.909081 fC Remaining: Physical charge accuracy and frequency convergence unqualified

## Figures and evidence

### `documentation/presentation_materials/device_characterization/nmos.pdf`

Recheck caption, units and eligibility before final export

### `documentation/presentation_materials/device_characterization/pmos.pdf`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D03/code_excerpts/grid_64_82.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D03/code_excerpts/charge_8_23.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D03/code_excerpts/network_22_33.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

One 1 MHz frequency, zero source-body bias, no grid/frequency convergence or physical charge measurement. Algebraic conservation is not charge accuracy.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
