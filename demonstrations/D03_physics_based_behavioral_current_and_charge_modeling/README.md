# D03 — Physics-based behavioral current and charge modeling

**Demonstration:** D03 · evidence-qualified preliminary research

## Engineering objective and motivation

Construct compact terminal current and charge surfaces from installed PDK device simulations.

## Electrical principle and formulation

$$
\frac{\partial Q_i}{\partial V_j}\approx\frac{\operatorname{Im}(I_i)}{2\pi f}
$$

The archived method integrates the sampled derivative grids from a zero origin in gate-first and drain-first orders and stores their mean. Source charge is algebraically constrained by terminal-charge sum; that identity is not an independent physical-accuracy check.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [interface.json](../../design/wp04/interface.json)
- [model_interface.json](../../design/wp03c/model_interface.json)
- [m02_charge_reconstruction.json](../../audit/m02_charge_reconstruction.json)
- [m02_charge_audit.py](../../research_publication_v1/scripts/m02_charge_audit.py)
- [D03_nmos.pdf](../../results/figures/D03_nmos.pdf)
- [D03_pmos.pdf](../../results/figures/D03_pmos.pdf)
- [gm_id.svg](../../documentation/presentation_materials/device_characterization/gm_id.svg)
- [accuracy.csv](../../results/runs/wp04_20261215T064240Z/reports/accuracy.csv)

## Verified result

Independent reconstruction matches stored DC values exactly and charge values within 1.3×10⁻²⁹ C. The maximum difference between the two integration paths is 1.210402 fC.

| Check | Result | Interpretation |
|---|---:|---|
| Recomputed stored DC values | exact table match | arithmetic reconstruction |
| Recomputed stored charge values | maximum difference 1.3×10⁻²⁹ C | numerical table match |
| Gate-first vs drain-first integration | maximum difference 1.210402 fC | path dependence; not physical charge accuracy |

[Charge reconstruction audit](../../audit/m02_charge_reconstruction.json) · [audit script](../../research_publication_v1/scripts/m02_charge_audit.py) · [WP04 accuracy table](../../results/runs/wp04_20261215T064240Z/reports/accuracy.csv) · [claims C014 and related qualifications](../../audit/claim_registry.csv).

## Figures and visual evidence

![Archived NMOS characterization: 1 µm/130 nm at 27 °C; DC current and conductance plus capacitance surfaces](../../results/figures/D03_nmos.png)

*Figure: Archived NMOS characterization: 1 µm/130 nm at 27 °C; DC current and conductance plus capacitance surfaces. Original vector source: [PDF](../../results/figures/D03_nmos.pdf).*

![Archived PMOS characterization at the documented geometry and bias axes](../../results/figures/D03_pmos.png)

*Figure: Archived PMOS characterization at the documented geometry and bias axes. Original vector source: [PDF](../../results/figures/D03_pmos.pdf).*

## Scientific limitations

One 1 MHz AC frequency, zero source-body bias and a finite rectangular grid; no frequency/grid convergence or measured charge reference. Numerical agreement with stored tables is not physical charge validation.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
