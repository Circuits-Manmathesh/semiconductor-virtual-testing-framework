# Physics-Based Digital Twins and Intelligent Virtual Semiconductor Testing

**Manmathesh Mishra · Research Portfolio V1.0 · preliminary independent research**

This portfolio documents an SG13G2 computational demonstrator for design-aware semiconductor virtual testing. It links native CMOS design and extracted electrical networks to PDK-derived behavioral surfaces, a C++ transient solver, a SystemC-AMS virtual instrument, SPICE correlation, finite-pool adaptive search and controlled fixture diagnosis.

The work demonstrates a computational foundation for PhD research. It is not a completed PhD, physical silicon validation, a calibrated commercial ATE model, a foundry signoff package or a qualified industrial product. No fabrication, package, ESD or reliability qualification is claimed.

## Research motivation and scope

Conventional virtual tests can miss interconnect, protection-junction, fixture, supply-return and instrument effects that change timing and current at the measurement boundary. This demonstrator asks how much of that chain can be modeled and audited from native SG13G2 design through a virtual measurement, and how bounded search and controlled interventions can support test selection and diagnosis.

The publication baseline is WP01–WP07 at commit `6f7e96816560101770474929c940a5bfcdc075f8`, plus the later diagnosis at `57aada7911d0dc6d948b3f84f5596905b841856e`. Later Phase A and MP-01 work is not represented as completed. Original source paths and evidence remain in the parent repository; case pages link them directly and avoid duplicating large raw campaigns.

## Implemented framework

```text
Xschem / SG13G2 design and GDS
             │
             ├── KLayout DRC/LVS evidence
             └── Magic distributed RC extraction
                         │
        PDK protection-device terminal reconciliation
                         │
     ngspice DC current and 1 MHz AC-derived charge grids
                         │
       C++ backward-Euler / Schur / Newton network solve
                         │
     SystemC-AMS TDF Sequencer → Socket → Digitizer
                         │
      archived SPICE references and independent metrology
                         │
        M0–M3 correlation → finite-pool GP search
                         │
        factorial fixture interventions and brackets
```

The electrical feedback is internal to the TDF Socket implementation. The fixture components are assumed. The diagram summarizes implemented source flow; it does not depict measured hardware.

## Verified results

- Independent WP04 waveform calculation reproduces all available M1–M3 six-metric comparisons across 86 reference conditions and 258 model waves. M3 passes **50/50 calibration, 18/18 validation and 18/18 held-out test** conditions. M2 passes 17/50, 5/18 and 1/18. M1 has 0 all-six passes and 11 incomplete settling records.
- Independent selected physical graph comparison matches 2/2 inverter and 8/8 driver logical devices; the driver has 12 extracted MOS finger records. Selected filled-die DRC reports zero violations within its logged rule switches and selected LVS passes. Isolated core full DRC retains density/fill failures.
- WP03C maps eight protection devices to 24 terminals. Independently solved terminal resistance spans 28.145909–45.995306 Ω. Three reverse-bias component capacitance comparisons agree within 0.072376%.
- The charge-table reconstruction matches stored DC values exactly and charge values within 1.3×10⁻²⁹ C numerical difference. Maximum two-path integration discrepancy is 1.210402 fC; this is not physical charge accuracy.
- Synthetic retained-endpoint RC/RLC solver checks match an independent backward-Euler solution within 2.22×10⁻¹⁶ state difference. A synthetic interior-node inductor endpoint aborts and remains preserved. All 303 leads in 242 archived WP04–WP07 and WP05 demo networks use retained endpoints.
- All 21 archived WP07 fixture and digitizer records match their implementation equations. All 84 selected SPICE/AMS correlation percentages match independent waveform calculations within 3.33×10⁻¹⁴ percentage points. Five correlation exclusions remain.
- Five search seeds found 6/6 timing positives and 2/2 protected-current positives in the same selected finite panel, with false positives. Including shared audit calls, query-count reductions are 38.89% and 21.43%. No policy-level runtime advantage is demonstrated.
- Two diagnosis fixture corrections pass configured screens. Effects are conditional and do not identify a unique physical root cause.

## Demonstrations

| ID | Case study | Main engineering question |
|---|---|---|
| D01 | [IC design and physical verification](demonstrations/D01_ic_design_and_physical_verification/README.md) | Do native cell graphs and selected layouts reconcile with LVS and extracted networks? |
| D02 | [PEX and protection reconciliation](demonstrations/D02_pex_and_protection_device_reconciliation/README.md) | Can protection terminals be restored to the distributed extraction with traceable ownership? |
| D03 | [Behavioral current and charge](demonstrations/D03_physics_based_behavioral_current_and_charge_modeling/README.md) | What is derived from DC current and AC charge surfaces, and where is it valid? |
| D04 | [C++ numerical solver](demonstrations/D04_c_numerical_electrical_solver/README.md) | How are RLC history, Schur reduction and nonlinear KCL solved? |
| D05 | [SystemC-AMS virtual ATE](demonstrations/D05_systemc_ams_virtual_ate/README.md) | What do the TDF modules and measurement chain actually implement? |
| D06 | [Fixture and instruments](demonstrations/D06_fixture_and_instrument_modeling/README.md) | Where do assumed source, return and receiver parasitics enter? |
| D07 | [Model fidelity](demonstrations/D07_multi_fidelity_model_verification/README.md) | How do M0–M3 compare across separate calibration, validation and held-out conditions? |
| D08 | [Adaptive testing](demonstrations/D08_ai_assisted_adaptive_testing/README.md) | What does a fixed-kernel finite-pool search achieve after full query accounting? |
| D09 | [Failure diagnosis](demonstrations/D09_intelligent_failure_diagnosis/README.md) | Which controlled fixture changes move selected failures across local limits? |
| D10 | [Integrity and reproducibility](demonstrations/D10_research_integrity_and_reproducibility/README.md) | How are provenance, failed cases and claim strength recorded? |

## Repository map

- `demonstrations/` — ten evidence-linked technical case studies.
- `design/` — native schematics, GDS, extracted and reconciled networks, referenced from the original source tree.
- `src/`, `scripts/`, `configurations/`, `tests/` — source and representative executable examples, with original relative paths preserved.
- `results/figures/`, `results/tables/`, `results/reference_evidence/` — curated figures, recalculated summaries and checksum-protected pointers/selected evidence.
- `audit/` — M02 closure, claims, discrepancy and missing-evidence records, manifests and audit outputs.
- `environment/` — tested toolchain records, environment checks and reproduction boundaries.
- `publications/` — citation and release notes.

## Installation and reproduction

Start from the original project root because historical scripts resolve project-relative paths. Python report replay uses the project venv and lock file. Fresh physical or SPICE reproduction additionally requires a compatible IHP SG13G2 PDK installation, KLayout/Magic/ngspice, C++17, Eigen, SystemC and SystemC-AMS. Versions and environment limitations are listed in `environment/toolchain.md`.

Verify curated evidence from the candidate root:

```sh
sha256sum -c audit/evidence_manifest.sha256
python3 research_publication_v1/scripts/m02_wp04_waveform_audit.py
python3 research_publication_v1/scripts/m02_physical_connectivity.py
```

These commands verify or recompute archived evidence; they do not launch historical simulations. Expected WP04 output: 86 conditions, 258 M1–M3 comparisons, maximum stored-metric delta below 7×10⁻¹⁴ percentage points. The physical graph command reports 2 inverter and 8 driver logical devices, and eight protection instances with 24 terminals.

Representative fresh campaign commands, which require the original toolchain and can take substantial runtime, are recorded in each case page. They are instructions, not a claim of clean-environment reproduction. No fresh environment has been certified.

## Scientific limitations

The current-charge grids use one 1 MHz AC frequency, zero source-body bias and a finite rectangular bias grid. Gate-first and drain-first integration paths differ by up to 1.210402 fC; no frequency/grid convergence or physical charge measurement is present. Backward Euler introduces damping; protected-current peak correlation has two failures. The solver does not safely support arbitrary inductor endpoints. The selected TT finite search panel is small and shared across seeds; GP uncertainty is not externally calibrated. Fixture values are assumed. Diagnosis effects are conditional. Five WP07 correlation exclusions, eleven incomplete M1 cases and all original failed experiments remain documented.

## Proposed research

The verified SG13G2 demonstrator is a foundation for an integrated design-to-test research lifecycle. The next research directions, status boundaries, testable hypotheses and integration plan are documented in the [Research Roadmap](docs/RESEARCH_ROADMAP.md), titled **“From Physics-Aware Virtual IC Testing to Electromagnetically and Thermally Coupled Semiconductor Test Digital Twins.”** The roadmap separates the existing baseline and limited preliminary evidence from incomplete development and proposed work. Its inclusion does not extend the scientific scope of Research Portfolio V1.0.

## Integrity and release state

See `audit/m02_closure_report.md`, `audit/claim_registry.csv`, `audit/discrepancy_register.csv`, `audit/missing_evidence_register.csv`, `audit/evidence_manifest.sha256` and `audit/README.md`. SHA-256 checks file identity, not scientific truth. Project-owned materials are licensed under Apache-2.0. The file-level rights and provenance record is `audit/licensing_manifest.csv`; PDK and external dependency notices are in `THIRD_PARTY_NOTICES.md`. The PDK source and third-party tool/package source are not bundled. This candidate is prepared for Initial Research Release v1.0.0, but **no public push or GitHub release is authorized** until separate explicit release approval.

See [`LICENSE`](LICENSE), [`NOTICE`](NOTICE), [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md), and [`audit/licensing_manifest.csv`](audit/licensing_manifest.csv) for rights, attribution and file-level redistribution scope. See [`CITATION.cff`](CITATION.cff) for citation metadata and `CHANGELOG.md` / `RELEASE_NOTES.md` for candidate history and release scope.
