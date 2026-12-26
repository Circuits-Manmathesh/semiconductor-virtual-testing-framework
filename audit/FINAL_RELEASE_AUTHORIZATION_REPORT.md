# Final release authorization report

## Disposition

**Release preparation: COMPLETE. Public publication: NOT AUTHORIZED / NOT PERFORMED.** The author has authorized Apache-2.0 for project-owned materials and confirmed ownership and confidentiality. This report does not treat that as approval to push or create a public GitHub release.

## Rights and file handling

- Project-owned source, documentation, figures and research artifacts are covered by the root Apache-2.0 license and the author's confirmation.
- The historical IHP SG13G2 PDK revision is `e8fba183eb8f40bbbb7319eecab7d68d040da51d`. Its root `LICENSE` is Apache-2.0. PDK-based project artifacts are individually listed in `audit/licensing_manifest.csv` and attributed in `NOTICE` and `THIRD_PARTY_NOTICES.md`.
- PDK source, models, rule decks, technology files and third-party EDA/package source are not bundled.
- Other dependencies are named/pinned only; acquisition and use remain subject to the license provided by each upstream source for the version obtained.
- No unresolved redistribution issue was identified among the files retained in this candidate. This is a file/provenance review, not a legal opinion or a claim about dependencies acquired separately by a downstream user.

## Scope and preserved qualifications

The D01–D10 evidence, audit records, failures, limitations, 1.2 V SG13G2 boundary and research roadmap are preserved. MP-01 M04 EM pilot arrays remain rejected/ineligible as broadband reference data; MP-02–MP-04 remain incomplete specifications. Full historical reproduction and physical hardware validation are not claimed. No simulation was run for this release-preparation change.

## Integrity

The final candidate manifest lists all packaged files except itself. The rebuilt ZIP is checked as a ZIP archive, extracted into an isolated directory and verified file by file against that manifest. Final expected count: 901 candidate files, with 900 SHA-256 entries (manifest self-hashing is intentionally excluded).

## Remaining authorization boundary

Only the separate explicit public-release decision remains. See `audit/GITHUB_RELEASE_METADATA.md` for the recommended repository metadata and commands. Do not execute the publication commands before approval.
