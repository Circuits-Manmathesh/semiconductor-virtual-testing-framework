# D06 — Fixture and instrument modeling

**Demonstration:** D06 · evidence-qualified preliminary research

## Engineering objective and motivation

Represent source, contact, supply, return, probe and receiver loading at explicit measurement boundaries.

## Electrical principle and formulation

$$
R_{\mathrm{lead}}=R_{\mathrm{source}}+R_{\mathrm{contact}},\qquad E_s=\int_{t_0}^{t_1}V_s(t)I_s(t)\,dt
$$

The signed source-work integral can include energy stored in and returned from decoupling; it is not necessarily dissipated energy.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [wp06.json](../../design/wp05/wp06.json)
- [bench.cir](../../results/runs/wp05_20261215T065841Z/pad_loaded/spice/bench.cir)
- [wave](../../results/runs/wp05_20261215T065841Z/pad_loaded/ams/wave)
- [pad_loaded.svg](../../documentation/presentation_materials/virtual_ate/pad_loaded.svg)
- [measurements.csv](../../documentation/presentation_materials/virtual_ate/measurements.csv)
- [m02_fixture_parity.csv](../../audit/m02_fixture_parity.csv)
- [m02_digitizer_schedule.csv](../../audit/m02_digitizer_schedule.csv)

## Verified result

External fixture branches match across all 21 archived WP07 panel cases, including separated SPICE source/contact resistance and their summed AMS lead resistance.

[Fixture parity audit](../../audit/m02_fixture_parity.csv) · [digitizer audit](../../audit/m02_digitizer_schedule.csv) · [SPICE bench](../../results/runs/wp05_20261215T065841Z/pad_loaded/spice/bench.cir) · [claim C018](../../audit/claim_registry.csv).

## Figures and visual evidence

![Explanatory fixture and receiver boundary diagram](../../docs/assets/fixture_boundaries.svg)

*Figure: Explanatory fixture and receiver boundary diagram. Element values are model assumptions recorded in the diagram; no calibrated tester or measured fixture is represented.*

![Archived simulated pad-loaded virtual-test waveforms; SPICE/AMS comparison conditions are given by the associated configuration and evidence tables](../../documentation/presentation_materials/virtual_ate/pad_loaded.svg)

*Figure: Archived simulated pad-loaded virtual-test waveforms; SPICE/AMS comparison conditions are given by the associated configuration and evidence tables.*

## Scientific limitations

Fixture values are assumed, not measured. The matching external branches do not establish intrinsic device or PEX equivalence; energy convention is signed source work.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
