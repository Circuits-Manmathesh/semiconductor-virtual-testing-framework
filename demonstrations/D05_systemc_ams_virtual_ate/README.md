# D05 — SystemC-AMS virtual ATE

**Demonstration:** D05 · evidence-qualified preliminary research

## Engineering objective and motivation

Implement a stimulus, electrical network and digitizer pipeline on the archived TDF schedule.

## Electrical principle and formulation

$$
\alpha=1-e^{-2\pi BW\Delta t},\qquad y_n=y_{n-1}+\alpha(v_n-y_{n-1})
$$

The archived digitizer applies a one-pole recurrence before the recorded noise, clipping and quantization steps.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [wp06.json](../../design/wp05/wp06.json)
- [wave](../../results/runs/wp05_20261215T065841Z/inv_loaded/ams/wave)
- [wave](../../results/runs/wp05_20261215T065841Z/pad_loaded/ams/wave)
- [inv_loaded.svg](../../documentation/presentation_materials/virtual_ate/inv_loaded.svg)
- [correlation.csv](../../documentation/presentation_materials/virtual_ate/correlation.csv)
- [m02_digitizer_schedule.csv](../../audit/m02_digitizer_schedule.csv)
- [wp05_test.log](../../audit/execution_logs/wp05_test.log)

## Verified result

All 21 archived WP07 digitizer schedules and filter/quantizer records independently match the implementation recurrence within 7.55×10⁻¹⁵ V filter-state difference; no clips occur in that panel.

[Digitizer audit table](../../audit/m02_digitizer_schedule.csv) · [WP05 execution log](../../audit/execution_logs/wp05_test.log) · [configuration](../../design/wp05/wp06.json) · [claim C017](../../audit/claim_registry.csv).

## Figures and visual evidence

![Archived simulated inverter receiver voltage, supply current and local rail-loss traces at TT, 27 °C, 1](../../documentation/presentation_materials/virtual_ate/inv_loaded.svg)

*Figure: Archived simulated inverter receiver voltage, supply current and local rail-loss traces at TT, 27 °C, 1.2 V, 10 fF receiver and 20 ps program. This is simulation evidence, not hardware measurement.*

![Explanatory framework flow; it does not establish external electrical causality or a physical measurement loop](../../docs/assets/framework_architecture.svg)

*Figure: Explanatory framework flow; it does not establish external electrical causality or a physical measurement loop.*

## Scientific limitations

Scalar TDF links; no external ELN port, calibrated hardware or commercial tester equivalence. Fixed nominal 1.2 V scope. Historical SystemC-AMS source is not included in this public tree.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
