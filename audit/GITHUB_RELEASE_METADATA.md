# GitHub publication metadata — Initial Research Release v1.0.0

Prepared metadata only. No remote repository, tag or release has been created.

- **Recommended repository:** `physics-aware-virtual-semiconductor-testing`
- **Description:** Physics-aware SG13G2 virtual IC testing research portfolio with audited D01–D10 evidence and a qualified future research roadmap.
- **Topics:** `semiconductor-testing`, `virtual-ate`, `systemc-ams`, `sg13g2`, `parasitic-extraction`, `digital-twins`, `eda`, `research-portfolio`
- **Release title:** `Initial Research Release — v1.0.0`
- **Tag:** `v1.0.0`
- **License:** Apache-2.0 for project-owned materials; see `THIRD_PARTY_NOTICES.md` and the file-level licensing manifest.

## Publication commands (run only after separate explicit release approval)

Replace `<OWNER>` with the GitHub account or organization authorized to own the public repository.

```sh
cd research_publication_v1/github_candidate
git init -b main
git add .
git commit -m "Initial Research Release v1.0.0"
git tag -a v1.0.0 -m "Initial Research Release v1.0.0"
git remote add origin https://github.com/<OWNER>/physics-aware-virtual-semiconductor-testing.git
git push -u origin main
git push origin v1.0.0
gh release create v1.0.0 \
  --repo <OWNER>/physics-aware-virtual-semiconductor-testing \
  --title "Initial Research Release — v1.0.0" \
  --notes-file RELEASE_NOTES.md \
  ../physics_based_virtual_semiconductor_testing_research_portfolio_v1.0_candidate.zip
```

The commands above publish content and therefore remain unexecuted. The GitHub release attachment should use the verified archive produced with this candidate; update its filename in the command if the final archive is renamed.
