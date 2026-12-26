# D10 — Research integrity and reproducibility

**Demonstration:** D10 · **Status:** evidence-qualified preliminary research

## Engineering objective and motivation

Make every claim traceable to source revision, config, raw evidence and a scoped verification.

## Electrical operating principle and formulation

Claim status distinguishes source checks, table recalculation, raw-wave verification and reproduction. SHA-256 establishes file identity only.

## Actual implementation and design artifacts

Evidence manifest, claim registry, discrepancy register, M02 audit scripts and archived campaign files.

Implementation source paths:
- `scripts/diagnosis/verify_archive.py`
- `scripts/wp07/test_validation.py`
- `research_publication_v1/scripts/m02_panel_waveform_audit.py`

Native schematic/layout paths:
- `` — NOT_APPLICABLE

Electrical networks:
- `design/wp03c/model_interface.json`
- `design/wp04/interface.json`

## Configurations and acceptance criteria

Use the archived configurations and frozen acceptance criteria below. Available command lines are replay instructions; this publication preparation did not rerun the historical campaign. A command is not evidence of fresh-environment reproducibility.

- `Makefile` — python3 research_publication_v1/scripts/m02_panel_waveform_audit.py; make diagnosis_verify DIAG_RUN=results/runs/diagnosis_20261215T123502_565321Z
- `documentation/release_checklist.md`
- `research_publication_v1/technical_review_log.md`
- `research_publication_v1/discrepancy_register.csv`
- `research_publication_v1/publication_status.yaml`

## Verified results

M02 qualified closure includes 24 audited claims; private evidence pack preserves failed/incomplete cases.

Claim registry entries:

## Figures and evidence

### `documentation/presentation_materials/infrastructure/convergence.pdf`

Recheck caption, units and eligibility before final export

## Historical code excerpts

- `evidence_assets/D10/code_excerpts/verify_archive_9_39.txt` (commit `57aada7`; exact lines recorded in file).
- `evidence_assets/D10/code_excerpts/test_validation_1_35.txt` (commit `6f7e968`; exact lines recorded in file).

## Failure analysis and limitations

Exact pitch and requested DOCX are unavailable. Rights review, clean environment and release approval remain open.

Original failed runs and excluded records remain at their historical paths. See the `m02_closure_report.md`, technical review log and discrepancy register in the audit directory.

## Reproduction

Start from repository root and use the command above only for archived report replay where indicated. Full fresh reproduction requires the documented PDK and native tools. No fresh-environment success is claimed. Historical raw data and simulator logs are not copied into this case study.

## Research finding and proposed ATLab relevance

This case demonstrates a bounded computational capability and identifies a research question for doctoral work. Future extensions are proposals; no specific ATLab equipment, project or collaboration is asserted without an authoritative source.
