# D10 — Research integrity and reproducibility

**Demonstration:** D10 · evidence-qualified preliminary research

## Engineering objective and motivation

Make every claim traceable to source revision, config, raw evidence and a scoped verification.

## Electrical principle and formulation

$$
h=\operatorname{SHA256}(\text{file bytes})
$$

A matching digest supports file-integrity checking only; it does not establish scientific validity, provenance by itself, or successful reproduction.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [evidence_manifest.json](../../audit/evidence_manifest.json)
- [evidence_pack.sha256](../../audit/evidence_pack.sha256)
- [claim_registry.csv](../../audit/claim_registry.csv)
- [discrepancy_register.csv](../../audit/discrepancy_register.csv)
- [missing_evidence_register.csv](../../audit/missing_evidence_register.csv)
- [m02_closure_report.md](../../audit/m02_closure_report.md)
- [technical_review_log.md](../../audit/technical_review_log.md)
- [M04_reproduction_status.md](../../audit/M04_reproduction_status.md)
- [FINAL_RELEASE_AUTHORIZATION_REPORT.md](../../audit/FINAL_RELEASE_AUTHORIZATION_REPORT.md)
- [m02_panel_waveform_audit.py](../../research_publication_v1/scripts/m02_panel_waveform_audit.py)
- [RESEARCH_ROADMAP.md](../../docs/RESEARCH_ROADMAP.md)

## Verified result

M02 closure records 24 audited claims and preserves failed, excluded and incomplete evidence with claim-level qualification and integrity manifests.

[M02 closure](../../audit/m02_closure_report.md) · [claim registry](../../audit/claim_registry.csv) · [discrepancy register](../../audit/discrepancy_register.csv) · [evidence manifest](../../audit/evidence_manifest.json) · [technical review log](../../audit/technical_review_log.md).

## Figures and visual evidence

![Raster rendering of the archived convergence figure](../../results/figures/D10_convergence.png)

*Figure: Raster rendering of the archived convergence figure. The original vector document is available as [PDF](../../results/figures/D10_convergence.pdf); see D10 audit records for the scope and limits of the convergence evidence.*

![Research lifecycle diagram separates the verified SG13G2 baseline from proposed research extensions; proposed blocks are not completed results](../../docs/lifecycle_architecture.svg)

*Figure: Research lifecycle diagram separates the verified SG13G2 baseline from proposed research extensions; proposed blocks are not completed results.*

## Scientific limitations

Archived evidence audit is distinct from fresh full-campaign reproduction. The complete C++/SystemC-AMS source tree is not included; exact speech/DOCX reconciliation is outside this repository release.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
