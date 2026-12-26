# Third-party notices and dependency redistribution scope

This file records third-party materials present in, or required to reproduce, the portfolio. It does not grant rights beyond the terms stated by each upstream owner.

## IHP SG13G2 Open Source PDK

- **Upstream:** [IHP-GmbH/IHP-Open-PDK](https://github.com/IHP-GmbH/IHP-Open-PDK)
- **Historical revision used by the baseline:** `e8fba183eb8f40bbbb7319eecab7d68d040da51d`
- **License evidence:** the root `LICENSE` file at that exact revision is Apache License 2.0. The upstream repository identifies the copyright as © 2025 IHP PDK Authors.
- **Included here:** project-authored design and simulation artifacts produced with SG13G2, enumerated file by file in `audit/licensing_manifest.csv`.
- **Not included here:** PDK source checkout, device model libraries, technology files, rule decks, standard-cell libraries or PDK-owned source collateral. Obtain the PDK from IHP and comply with its current terms and early-access conditions.

## Other EDA and software dependencies

No source or binary distribution of SystemC, SystemC-AMS, Eigen, ngspice, Xschem, KLayout, Magic, Netgen or the Python packages pinned in `requirements/python.lock` is included. The lock file contains package names and versions only. Obtain each dependency from its upstream distributor and follow the license supplied for the exact version acquired. The candidate does not relicense those external dependencies. SystemC-AMS source that was inspected in the development environment, including its LICENSE/COPYING/NOTICE files, is not bundled.

## Attribution and scope

The root `LICENSE` applies to Manmathesh Mishra's project-owned materials. IHP PDK attribution and license provenance above apply to the listed PDK-based artifacts. No other third-party source code, model library, rule deck or documentation excerpt is intentionally bundled. If an artifact's provenance differs from the file-level manifest, do not redistribute that artifact until its applicable terms are established.
