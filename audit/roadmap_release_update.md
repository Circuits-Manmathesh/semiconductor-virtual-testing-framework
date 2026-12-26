# Research roadmap release update

Date: 2026-12-26

## Change

Added `docs/RESEARCH_ROADMAP.md`, `docs/lifecycle_architecture.svg`, and a concise README link/summary. Updated `CHANGELOG.md` and `RELEASE_NOTES.md`. This is a future-research documentation change only; it does not add a capability, alter a scientific claim, change a threshold, or modify historical simulation evidence.

## Scientific scope and provenance

- The roadmap labels the D01–D10 findings as baseline only within their audited conditions and reproduces known limitations (charge-path discrepancy, solver inductor topology failure, assumed fixture, finite-pool GP limits and conditional diagnosis effects).
- MP-01 is labeled incomplete at M04. Its three M04 pilot arrays remain rejected as EM references after passive-power and decay screens; the frozen convergence/full campaign was not completed. Provenance: local source workspace `mini_projects/01_Probe_Card_Modeling/documentation/m04_em_reference_blocker.md` and `results/processed/m04_pilot_screen.json`.
- MP-02–MP-04 are labeled incomplete specifications, not completed implementations. Their local `STATUS.json` records `implementation_started: false` and verification incomplete.
- The MP documents are not represented as V1.0.0 deliverables. Their source paths are named in the roadmap for provenance; they are planning records in the source workspace.
- The roadmap explicitly limits the current demonstrator to nominal 1.2 V SG13G2 and proposes high-voltage research as future work.

## Integrity checks

- Regenerated `candidate_manifest.sha256` after all documentation changes; it lists every candidate file except the manifest itself.
- Rebuilt `physics_based_virtual_semiconductor_testing_research_portfolio_v1.0_candidate.zip` from the candidate directory.
- ZIP container integrity and extracted-file SHA-256 verification were checked after rebuild. The detailed result is recorded in the parent task execution record; this note does not claim any new simulation or campaign reproduction.
- The package remains private. Licensing, redistribution, confidentiality confirmation and explicit author release approval remain open gates.

## Later M05 author decision

The author subsequently confirmed rights for project-owned code, documentation and figures, confirmed no unauthorized employer or collaborator IP/confidential content, authorized Apache-2.0 for project-owned material, and restricted PDK/third-party inclusion to established terms. The file-level disposition was then completed in `licensing_manifest.csv`; the PDK-derived items were checked against the pinned IHP root license. This later decision clears the earlier ownership and license-selection state above. Separate public push/release approval remains outstanding.
