# D07 — Multi-fidelity model verification

**Demonstration:** D07 · evidence-qualified preliminary research

## Engineering objective and motivation

Compare logic-only, simplified and physics-aware twins against transistor-level reference waveforms.

## Electrical principle and formulation

$$
\epsilon_m=100\left|\frac{x_{\mathrm{twin},m}}{x_{\mathrm{SPICE},m}}-1\right|\%
$$

The six-metric acceptance threshold is 5% for each metric. RMS is time-weighted after SPICE interpolation; incomplete waveforms are retained and classified rather than silently filled.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [index.csv](../../results/reference_evidence/wp04_waveforms/index.csv)
- [m02_wp04_waveform_metrics.csv](../../audit/m02_wp04_waveform_metrics.csv)
- [m02_wp04_waveform_summary.json](../../audit/m02_wp04_waveform_summary.json)
- [accuracy.csv](../../results/runs/wp04_20261215T064240Z/reports/accuracy.csv)
- [correlation.csv](../../results/runs/wp07_20261215T0724Z/report/correlation/correlation.csv)
- [panel.csv](../../results/runs/wp07_20261215T0724Z/report/panel.csv)
- [m02_wp04_waveform_audit.py](../../research_publication_v1/scripts/m02_wp04_waveform_audit.py)
- [m02_wp07_correlation_recount.csv](../../audit/m02_wp07_correlation_recount.csv)

## Verified result

WP04 independent audit covers 86 conditions and 258 M1–M3 comparisons. M3 passes all six limits for 50/50 calibration, 18/18 validation and 18/18 held-out cases. M2 passes 17/50, 5/18 and 1/18. M1 has zero all-six passes and 11 incomplete settling records.

| Model | Calibration (50) | Validation (18) | Held-out (18) | Qualification |
|---|---:|---:|---:|---|
| M1 | 0 all-six passes | 0 all-six passes | 0 all-six passes | 11 incomplete settling records |
| M2 | 17 all-six passes | 5 all-six passes | 1 all-six pass | six-metric threshold is 5% per metric |
| M3 | 50 all-six passes | 18 all-six passes | 18 all-six passes | SPICE correlation only; no silicon validation |

[WP04 metric audit CSV](../../audit/m02_wp04_waveform_metrics.csv) · [summary](../../audit/m02_wp04_waveform_summary.json) · [wave index](../../results/reference_evidence/wp04_waveforms/index.csv) · [audit script](../../research_publication_v1/scripts/m02_wp04_waveform_audit.py) · [claim registry C002/C008/C016](../../audit/claim_registry.csv).

## Figures and visual evidence

![Archived SPICE/M0–M3 cycle comparisons at the stated TT, 27 °C, 1](../../documentation/presentation_materials/digital_twins/cycles.svg)

*Figure: Archived SPICE/M0–M3 cycle comparisons at the stated TT, 27 °C, 1.2 V and load conditions; waveform-level six-metric audit remains the quantitative acceptance source.*

![Held-out FF-group median absolute errors](../../documentation/presentation_materials/digital_twins/test_errors.svg)

*Figure: Held-out FF-group median absolute errors. Blank M0 metrics mean unsupported values, not zero error.*

![Archived WP07 electrical result visual; five correlation exclusions remain and this panel is distinct from the 86-condition WP04 partitions](../../documentation/presentation_materials/validation/electrical.svg)

*Figure: Archived WP07 electrical result visual; five correlation exclusions remain and this panel is distinct from the 86-condition WP04 partitions.*

## Scientific limitations

SPICE correlation is not physical silicon validation. Keep calibration, validation and held-out groups separate. Five WP07 exclusions and incomplete M1 records remain explicit.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
