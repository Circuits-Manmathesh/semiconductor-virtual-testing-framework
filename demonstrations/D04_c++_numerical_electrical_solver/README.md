# D04 — C++ numerical electrical solver

**Demonstration:** D04 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Solve transient electrical behavior with nonlinear terminal devices and extracted linear networks.

## Electrical operating principle and formulation

Backward Euler RL companion: iₙ=[vᵢ,ₙ−vⱼ,ₙ+(L/Δt)iₙ₋₁]/(R+L/Δt). Eliminate interior linear nodes by Schur complement, solve retained KCL with Newton, reconstruct interior state.

## Actual implementation and design artifacts

`src/wp04/network.hpp`; archived topology and config are linked in the manifest.

Implementation source paths:
- `src/wp04/network.hpp`
- `src/wp04/grid_test.cpp`
- `src/wp04/main.cpp`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- `results/runs/wp04_20261215T064240Z/case019/network`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — make wp04_test WP04_RUN=results/runs/wp04_20261215T064240Z
- `results/runs/wp04_20261215T064240Z/case019/M3/log`
- `results/runs/wp04_20261215T064240Z/reports/convergence.csv`
- `research_publication_v1/tests/synthetic_solver/interior_lead_failure.log`
- `documentation/wp04.md`
- `documentation/wp07.md`

## Verified results

Synthetic retained-endpoint RC/RLC check matches independent nodal equations within 2.22×10⁻¹⁶. All 303 archived inductor branches have retained endpoints.

Claim registry entries:
- **C015 — REPRODUCED:** Supported retained-endpoint synthetic RC and RLC solver states match independent backward-Euler nodal equations Qualification: Synthetic numerical test separate from SG13G2 campaigns Remaining: Interior-node inductor endpoint abort preserved; nonlinear Newton not tested
- **C023 — SOURCE_VERIFIED:** No archived WP04-WP07 or WP05 demo network uses an unsupported interior-node inductor endpoint Qualification: Synthetic interior-node lead still aborts and must be disclosed Remaining: Arbitrary user-supplied topology remains unsupported

## Figures and evidence

### `documentation/presentation_materials/digital_twins/cycles.svg`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D04/code_excerpts/network_72_92.txt` (commit `6f7e968`; exact lines recorded in file).
- `evidence_assets/D04/code_excerpts/network_121_173.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

Synthetic interior-endpoint inductor abort preserved. Backward-Euler damping and protected-current peak discrepancies remain; no broad conditioning or nonlinear synthetic proof.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
