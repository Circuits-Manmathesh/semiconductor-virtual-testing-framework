# D04 — C++ numerical electrical solver

**Demonstration:** D04 · evidence-qualified preliminary research

## Engineering objective and motivation

Solve transient electrical behavior with nonlinear terminal devices and extracted linear networks.

## Electrical principle and formulation

$$
i_n=\frac{v_{i,n}-v_{j,n}+(L/\Delta t)i_{n-1}}{R+L/\Delta t}
$$

The implementation description uses backward-Euler companion stamping, Schur elimination of interior linear nodes, Newton iteration on retained-node KCL, and reconstruction. The C++ implementation source itself is not present in this public tree.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [network](../../results/runs/wp04_20261215T064240Z/case019/network)
- [cases.json](../../results/runs/wp04_20261215T064240Z/cases.json)
- [accuracy.csv](../../results/runs/wp04_20261215T064240Z/reports/accuracy.csv)
- [m02_inductor_endpoint_scope.json](../../audit/m02_inductor_endpoint_scope.json)
- [M04_reproduction_status.md](../../audit/M04_reproduction_status.md)
- [solver_flow.svg](../../docs/assets/solver_flow.svg)
- [m02_wp04_waveform_audit.py](../../research_publication_v1/scripts/m02_wp04_waveform_audit.py)

## Verified result

Synthetic retained-endpoint RC/RLC states match an independent backward-Euler solution within 2.22×10⁻¹⁶. All 303 archived inductor branches in the reviewed networks use retained endpoints.

[Inductor endpoint scope](../../audit/m02_inductor_endpoint_scope.json) · [M04 reproduction record](../../audit/M04_reproduction_status.md) · [WP04 audit](../../research_publication_v1/scripts/m02_wp04_waveform_audit.py) · [claims C015 and C023](../../audit/claim_registry.csv).

## Figures and visual evidence

![Explanatory solver-flow diagram, not a measured result](../../docs/assets/solver_flow.svg)

*Figure: Explanatory solver-flow diagram, not a measured result. It records the reported unsupported interior-node inductor endpoint limitation.*

![Archived numerical/convergence figure from the digital-twin evidence; see the linked data and audit context before interpreting](../../results/figures/D04_cycles.svg)

*Figure: Archived numerical/convergence figure from the digital-twin evidence; see the linked data and audit context before interpreting.*

## Scientific limitations

The preserved synthetic interior-node inductor test aborts. Backward Euler is numerically dissipative; broad nonlinear convergence and arbitrary topologies are not verified. This repository does not contain the historical C++ source, so no source link is claimed.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
