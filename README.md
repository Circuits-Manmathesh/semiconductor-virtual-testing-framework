# Physics-Based Digital Twins and Intelligent Virtual Semiconductor Testing

**Manmathesh Mishra · Research Portfolio V1.0 · preliminary independent research**

This portfolio documents an SG13G2 computational demonstrator for design-aware semiconductor virtual testing. It links native CMOS design and extracted electrical networks to PDK-derived behavioral surfaces, a C++ transient solver, a SystemC-AMS virtual instrument, SPICE correlation, finite-pool adaptive search and controlled fixture diagnosis.

The work demonstrates a computational foundation for PhD research. It is not a completed PhD, physical silicon validation, a calibrated commercial ATE model, a foundry signoff package or a qualified industrial product. No fabrication, package, ESD or reliability qualification is claimed.

## Research motivation and scope

Conventional virtual tests can miss interconnect, protection-junction, fixture, supply-return and instrument effects that change timing and current at the measurement boundary. This demonstrator asks how much of that chain can be modeled and audited from native SG13G2 design through a virtual measurement, and how bounded search and controlled interventions can support test selection and diagnosis.

The publication baseline is WP01–WP07 at commit `6f7e96816560101770474929c940a5bfcdc075f8`, plus the later diagnosis at `57aada7911d0dc6d948b3f84f5596905b841856e`. Later Phase A and MP-01 work is not represented as completed. The public tree includes curated native design/network artifacts, evidence, and independent audit scripts. The complete historical C++ and SystemC-AMS source tree is not included; see the [source availability boundary](docs/source_availability.md).

## Implemented framework

![Explanatory architecture of the archived design-to-diagnosis flow: SG13G2 schematic/layout, extracted RC and protection junctions, current–charge LUT and C++ solver, SystemC-AMS virtual ATE, archived SPICE references, correlation gates, finite-pool search and fixture interventions](docs/assets/framework_architecture.svg)

*Figure 1. Explanatory view of the implemented WP03–WP07 flow. Arrows describe software/evidence flow; they do not indicate a measured hardware loop. Open the [D01 design](demonstrations/D01_ic_design_and_physical_verification/README.md), [D03 models](demonstrations/D03_physics_based_behavioral_current_and_charge_modeling/README.md), [D05 virtual ATE](demonstrations/D05_systemc_ams_virtual_ate/README.md), [D07 correlation](demonstrations/D07_multi_fidelity_model_verification/README.md), [D08 search](demonstrations/D08_ai_assisted_adaptive_testing/README.md), and [D09 diagnosis](demonstrations/D09_intelligent_failure_diagnosis/README.md) case studies.*

The electrical feedback is internal to the TDF Socket implementation. Fixture parameters are assumed. This architecture is explanatory and is not a physical measurement.

## Evidence-first visual overview

The figures below are archived project visuals. Captions state their conditions and limits. Click a figure or case-study link for the data and audit record.

### Physical design and network reconciliation

<table>
<tr>
<td align="center"><a href="demonstrations/D01_ic_design_and_physical_verification/README.md"><img src="documentation/presentation_materials/physical_design/inverter_layout.png" alt="Original SG13G2 inverter layout view with scale bar" width="420"></a><br><strong>D01 · Inverter layout</strong><br>Original layout view from the archived design. The scale bar is shown; this is not a fabrication image.</td>
<td align="center"><a href="demonstrations/D01_ic_design_and_physical_verification/README.md"><img src="documentation/presentation_materials/physical_design/output_driver_layout.png" alt="Original SG13G2 four-stage output-driver layout view with scale bar" width="520"></a><br><strong>D01 · Four-stage output-driver layout</strong><br>Original layout view from the archived design. Selected DRC/LVS scope is qualified in D01.</td>
</tr>
<tr>
<td align="center"><a href="demonstrations/D02_pex_and_protection_device_reconciliation/README.md"><img src="documentation/presentation_materials/physical_design/wp03c_terminal_resistance.svg" alt="Effective resistance from the 24 recovered protection terminals to die port" width="460"></a><br><strong>D02 · Protection terminal paths</strong><br>24 extracted-graph path resistances; structural/resistive reconciliation, not ESD or field-solver validation.</td>
<td align="center"><a href="demonstrations/D02_pex_and_protection_device_reconciliation/README.md"><img src="documentation/presentation_materials/physical_design/wp03c_fill_capacitance.svg" alt="Extracted inverter pad capacitance comparison between access and die layouts" width="460"></a><br><strong>D02 · Fill-dependent pad load</strong><br>Archived 1 MHz extracted-capacitance comparison; ownership and interpretation are qualified in D02.</td>
</tr>
</table>

### Device, solver and virtual measurement

<table>
<tr>
<td align="center"><a href="demonstrations/D03_physics_based_behavioral_current_and_charge_modeling/README.md"><img src="results/figures/D03_nmos.png" alt="Archived SG13G2 NMOS current, transconductance, output conductance and capacitance characteristics" width="460"></a><br><strong>D03 · Device characterization</strong><br>NMOS, 1 µm/130 nm, 27 °C; DC curves and capacitance at 1.2 V. This is source characterization evidence, not proof of physical charge accuracy.</td>
<td align="center"><a href="demonstrations/D04_c++_numerical_electrical_solver/README.md"><img src="docs/assets/solver_flow.svg" alt="Explanatory C++ solver timestep flow: companion stamps, Schur elimination, Newton KCL, state reconstruction and history update" width="460"></a><br><strong>D04 · C++ numerical solve</strong><br>Explanatory diagram of the archived backward-Euler/Schur/Newton flow. Interior-node inductor endpoints remain unsupported.</td>
</tr>
<tr>
<td align="center"><a href="demonstrations/D05_systemc_ams_virtual_ate/README.md"><img src="docs/assets/fixture_boundaries.svg" alt="Explanatory SystemC-AMS fixture and measurement boundaries, including sequencer, source, DUT, probe, receiver and ADC" width="460"></a><br><strong>D05/D06 · Virtual ATE boundaries</strong><br>Explanatory module/boundary view. Fixture values are assumed; no calibrated hardware is represented.</td>
<td align="center"><a href="demonstrations/D05_systemc_ams_virtual_ate/README.md"><img src="documentation/presentation_materials/virtual_ate/inv_loaded.svg" alt="Archived SystemC-AMS and SPICE receiver waveform, supply current and local rail loss for inverter load" width="460"></a><br><strong>D05 · Actual virtual-test waveform</strong><br>TT, 27 °C, 1.2 V, 10 fF receiver, 20 ps program; SPICE and AMS traces are simulation outputs.</td>
</tr>
</table>

### Model correlation, adaptive testing and diagnosis

<table>
<tr>
<td align="center"><a href="demonstrations/D07_multi_fidelity_model_verification/README.md"><img src="documentation/presentation_materials/digital_twins/test_errors.svg" alt="Held-out fast-corner M0 through M3 median absolute errors across six electrical metrics" width="460"></a><br><strong>D07 · Held-out M0–M3 error</strong><br>Fast-corner groups; blank M0 bars mean unsupported metrics. The 50/18/18 calibration, validation and held-out partitions remain separate.</td>
<td align="center"><a href="demonstrations/D08_ai_assisted_adaptive_testing/README.md"><img src="documentation/presentation_materials/validation/benchmark.svg" alt="Archived five-seed finite-panel search recall, precision and simulation-time accounting" width="460"></a><br><strong>D08 · Finite-panel search benchmark</strong><br>Recall, precision and serial simulation time include the archived benchmark accounting; this does not establish general speed advantage.</td>
</tr>
<tr>
<td align="center"><a href="demonstrations/D09_intelligent_failure_diagnosis/README.md"><img src="results/runs/diagnosis_20261215T123502_565321Z/diagnostic_factorial.svg" alt="Two-factor fixture intervention outcomes for inverter timing and protected supply current" width="460"></a><br><strong>D09 · Factorial fixture interventions</strong><br>TT, 1.2 V, 27 °C; effects are conditional on these settings and do not identify a unique physical root cause.</td>
<td align="center"><a href="demonstrations/D10_research_integrity_and_reproducibility/README.md"><img src="docs/lifecycle_architecture.svg" alt="Research lifecycle diagram separating verified SG13G2 baseline from proposed future research extensions" width="460"></a><br><strong>D10 · Research lifecycle and roadmap</strong><br>Solid blocks are the qualified baseline; dashed blocks are proposed and not part of this release's completed scope.</td>
</tr>
</table>

**Source availability.** This publication contains native design/network artifacts and nine independent M02 Python audit scripts under [`research_publication_v1/scripts/`](research_publication_v1/scripts/). It does not contain the full historical C++ or SystemC-AMS work-package source tree. Historical source paths recorded in the asset metadata are provenance only and are not live source links. See [`docs/source_availability.md`](docs/source_availability.md) for the exact boundary and accessible files.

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
| D04 | [C++ numerical solver](demonstrations/D04_c++_numerical_electrical_solver/README.md) | How are RLC history, Schur reduction and nonlinear KCL solved? |
| D05 | [SystemC-AMS virtual ATE](demonstrations/D05_systemc_ams_virtual_ate/README.md) | What do the TDF modules and measurement chain actually implement? |
| D06 | [Fixture and instruments](demonstrations/D06_fixture_and_instrument_modeling/README.md) | Where do assumed source, return and receiver parasitics enter? |
| D07 | [Model fidelity](demonstrations/D07_multi_fidelity_model_verification/README.md) | How do M0–M3 compare across separate calibration, validation and held-out conditions? |
| D08 | [Adaptive testing](demonstrations/D08_ai_assisted_adaptive_testing/README.md) | What does a fixed-kernel finite-pool search achieve after full query accounting? |
| D09 | [Failure diagnosis](demonstrations/D09_intelligent_failure_diagnosis/README.md) | Which controlled fixture changes move selected failures across local limits? |
| D10 | [Integrity and reproducibility](demonstrations/D10_research_integrity_and_reproducibility/README.md) | How are provenance, failed cases and claim strength recorded? |

## Repository map

- `demonstrations/` — ten evidence-linked technical case studies.
- `design/` — included native schematics, SPICE decks, GDS, extracted and reconciled networks, and configurations.
- `research_publication_v1/scripts/` — nine included independent M02 audit scripts. The complete historical C++ and SystemC-AMS source tree is not part of this public release; see [source availability](docs/source_availability.md).
- `results/figures/`, `results/tables/`, `results/reference_evidence/` — curated figures, recalculated summaries and checksum-protected pointers/selected evidence.
- `audit/` — M02 closure, claims, discrepancy and missing-evidence records, manifests and audit outputs.
- `environment/` — tested toolchain records, environment checks and reproduction boundaries.
- `publications/` — citation and release notes.

## Installation and reproduction

Run packaged archived-evidence checks from the repository root as documented in [M04 reproduction status](audit/M04_reproduction_status.md). Physical/SPICE reproduction requires a separately acquired compatible IHP SG13G2 PDK and the documented tools. The complete historical C++ and SystemC-AMS implementation source is not included, so those executables cannot be rebuilt from this public tree. Tool and environment boundaries are listed in [environment/toolchain.md](environment/toolchain.md).

Verify curated evidence from the candidate root:

```sh
sha256sum -c audit/evidence_manifest.sha256
python3 research_publication_v1/scripts/m02_wp04_waveform_audit.py
python3 research_publication_v1/scripts/m02_physical_connectivity.py
```

These commands verify or recompute archived evidence; they do not launch historical simulations. Expected WP04 output: 86 conditions, 258 M1–M3 comparisons, maximum stored-metric delta below 7×10⁻¹⁴ percentage points. The physical graph command reports 2 inverter and 8 driver logical devices. The execution logs and exact output are linked from the audit records.

Representative fresh campaign commands, which require the original toolchain and can take substantial runtime, are recorded in each case page. They are instructions, not a claim of clean-environment reproduction. No fresh environment has been certified.

## Scientific limitations

The current-charge grids use one 1 MHz AC frequency, zero source-body bias and a finite rectangular bias grid. Gate-first and drain-first integration paths differ by up to 1.210402 fC; no frequency/grid convergence or physical charge measurement is present. Backward Euler introduces damping; protected-current peak correlation has two failures. The solver does not safely support arbitrary inductor endpoints. The selected TT finite search panel is small and shared across seeds; GP uncertainty is not externally calibrated. Fixture values are assumed. Diagnosis effects are conditional. Five WP07 correlation exclusions, eleven incomplete M1 cases and all original failed experiments remain documented.

## Proposed research

The verified SG13G2 demonstrator is a foundation for an integrated design-to-test research lifecycle. The next research directions, status boundaries, testable hypotheses and integration plan are documented in the [Research Roadmap](docs/RESEARCH_ROADMAP.md), titled **“From Physics-Aware Virtual IC Testing to Electromagnetically and Thermally Coupled Semiconductor Test Digital Twins.”** The roadmap separates the existing baseline and limited preliminary evidence from incomplete development and proposed work. Its inclusion does not extend the scientific scope of Research Portfolio V1.0.

## Integrity and release state

See the [M02 closure](audit/m02_closure_report.md), [claim registry](audit/claim_registry.csv), [discrepancy register](audit/discrepancy_register.csv), [missing-evidence register](audit/missing_evidence_register.csv), [evidence manifest](audit/evidence_pack.sha256) and [audit index](audit/README.md). SHA-256 checks file identity, not scientific truth. Project-owned materials are licensed under Apache-2.0. The file-level rights and provenance record is [licensing_manifest.csv](audit/licensing_manifest.csv); PDK and external dependency notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The v1.0.0 scientific release remains unchanged; visual documentation improvements are made on `main` as a separate documentation-only commit.

See [LICENSE](LICENSE), [NOTICE](NOTICE), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), and [audit/licensing_manifest.csv](audit/licensing_manifest.csv) for rights, attribution and file-level redistribution scope. See [CITATION.cff](CITATION.cff) for citation metadata and [CHANGELOG.md](CHANGELOG.md) / [RELEASE_NOTES.md](RELEASE_NOTES.md) for release history and scope.
