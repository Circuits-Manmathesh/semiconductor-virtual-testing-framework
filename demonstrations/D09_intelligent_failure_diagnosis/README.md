# D09 — Intelligent failure diagnosis

**Demonstration:** D09 · evidence-qualified preliminary research

## Engineering objective and motivation

Use controlled two-factor fixture interventions to determine whether measured violations change under specific settings.

## Electrical principle and formulation

$$
\Delta_{AB}=y_{11}-y_{10}-y_{01}+y_{00}
$$

This is the two-factor interaction for the coded intervention settings; the effect is conditional on the tested baseline and operating point.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [diagnosis.md](../../results/runs/diagnosis_20261215T123502_565321Z/diagnosis.md)
- [diagnosis.json](../../results/runs/diagnosis_20261215T123502_565321Z/diagnosis.json)
- [diagnostic_factorial.svg](../../results/runs/diagnosis_20261215T123502_565321Z/diagnostic_factorial.svg)
- [diagnostic_waveforms.svg](../../results/runs/diagnosis_20261215T123502_565321Z/diagnostic_waveforms.svg)
- [sha256.txt](../../results/runs/diagnosis_20261215T123502_565321Z/sha256.txt)
- [m02_diagnosis_refinement.json](../../audit/m02_diagnosis_refinement.json)
- [m02_diagnosis_refinement_audit.py](../../research_publication_v1/scripts/m02_diagnosis_refinement_audit.py)
- [m02_diagnosis_audit.py](../../research_publication_v1/scripts/m02_diagnosis_audit.py)

## Verified result

Reducing probe loading from 51 to 44 fF improved worst inverter delay by 11.129118 ps. Reducing supply dip from 17 to 12 mV reduced protected external-current peak by 0.705342 mA. Both selected corrected cases pass the frozen configured screens; midpoint and half-step checks were verified.

| Intervention | Change | Recomputed outcome | Disposition |
|---|---|---:|---|
| Probe loading | 51 → 44 fF | worst delay improved by 11.129118 ps | corrected case passes frozen screen |
| Supply dip | 17 → 12 mV | protected external-current peak reduced by 0.705342 mA | corrected case passes frozen screen |

[Diagnosis report](../../results/runs/diagnosis_20261215T123502_565321Z/diagnosis.md) · [refinement audit](../../audit/m02_diagnosis_refinement.json) · [refinement script](../../research_publication_v1/scripts/m02_diagnosis_refinement_audit.py) · [claims C004–C006, C011, C019](../../audit/claim_registry.csv).

## Figures and visual evidence

![Four-cell fixture intervention outcomes at TT, 1](../../results/runs/diagnosis_20261215T123502_565321Z/diagnostic_factorial.svg)

*Figure: Four-cell fixture intervention outcomes at TT, 1.2 V and 27 °C. Values are simulation measurements under the documented thresholds; they do not uniquely identify a device root cause.*

![Archived baseline/corrected waveform evidence for the selected timing and protected-current interventions](../../results/runs/diagnosis_20261215T123502_565321Z/diagnostic_waveforms.svg)

*Figure: Archived baseline/corrected waveform evidence for the selected timing and protected-current interventions.*

## Scientific limitations

These are conditional fixture-intervention effects at one operating point. Brackets do not establish global monotonicity or a unique physical root cause; current is external fixture current, not device-junction current.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
