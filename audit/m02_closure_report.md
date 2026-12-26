# M02 independent scientific audit — qualified closure

**Disposition:** `QUALIFIED_COMPLETE` for the frozen WP01–WP07 demonstrator at `6f7e968` and archived diagnosis at `57aada7`. This closes the audit needed to draft M03 **only with the qualifications below**. It is not physical validation, complete document reconciliation, licensing clearance or public release authorization. No historical simulation was rerun for this closure.

## Verified claims

- **D01–D02 structural electrical mapping:** the selected inverter and driver schematic graphs match the archived LVS-extracted device graphs with drain/source interchange and ≤0.01 µm printed-width rounding; their PEX has two and 12 MOS finger records. Eight protection instances and 24 distinct mapped terminals match the hybrid netlist. All 24 final terminal resistive paths independently solve to 28.145909–45.995306 Ω. Three reverse-bias component-level capacitance comparisons differ by ≤0.072376%. Evidence: `m02_physical_connectivity.json`, `m02_pex_reconciliation.json`, archived selected DRC/LVS and failed preliminary probe logs.
- **D03 current–charge construction:** seven 26×26 zero-origin current–charge grids reproduce archived current exactly and charge to ≤1.3×10⁻²⁹ C numerical difference; maximum two-path discrepancy is 1.210402 fC. This verifies table construction, not physical charge accuracy. Evidence: `m02_charge_reconstruction.json`, `m02_charge_validity.md`.
- **D04 supported linear solver and archived topology:** synthetic RC/RLC retained-endpoint states match independent backward-Euler nodal equations to ≤2.22×10⁻¹⁶. All 303 inductor branches in 242 archived WP04–WP07 and two WP05 demonstration network files have retained endpoints. Evidence: `m02_synthetic_solver_results.json`, `m02_inductor_endpoint_scope.json`.
- **D05–D07 instrument/correlation:** 21 archived WP07 fixture records and digitizer schedules match their generated SPICE/AMS and filter equations. All 84 selected WP07 correlation percentages match independently recalculated raw-waveform metrics to ≤3.33×10⁻¹⁴ percentage points. WP04 independent six-metric calculation from 86 reference and 258 M1–M3 raw waves matches archived values to ≤6.67×10⁻¹⁴ percentage points. WP04 M3 passes 50/50 calibration, 18/18 validation and 18/18 held-out conditions; M2 passes 17/50, 5/18 and 1/18; M1 passes 0 in each partition and retains 11 incomplete records. Evidence: `m02_wp04_waveform_metrics.csv`, `m02_wp04_waveform_summary.json`, `m02_wp07_correlation_recount.csv`, `m02_fixture_parity.csv`, `m02_digitizer_schedule.csv`.
- **D08–D09:** all 750 WP07 prediction rows and 85 confusion groups match archived arithmetic; one access/seed GP prior, UCB acquisition and six posterior values match independent Cholesky arithmetic. Both diagnosis factorials, selected full screens, midpoints and half-step checks match archived raw waves. Evidence: `m02_search_confusion_recount.json`, `m02_gp_spot_check.json`, `m02_diagnosis_refinement.json` and earlier diagnosis audit tables.

## Qualified claims and negative evidence

- The selected **filled die** DRC log has zero recorded violations within its installed deck switches and strict LVS passes. Isolated cores fail full density/fill DRC. The optional density sanity marker switch was disabled; no foundry, pad, ESD or reliability signoff follows.
- Current–charge surfaces derive from one 1 MHz AC extraction at zero source–body bias, with observed path dependence. Algebraic terminal conservation does not prove physical charge accuracy. No frequency or grid convergence is established.
- Backward-Euler peak damping and the WP07 protected-current discrepancies remain. Two protected-current cases miss the correlation peak gate; two cases are incomplete and one near-zero signed-work case misses its energy gate. Exclusions remain excluded.
- The GP standard deviation is a fixed-kernel model estimate. Five seeds share a small, selected TT panel. Observed recall 6/6 and 2/2 per seed has wide two-sided 95% binomial lower bounds (approximately 0.541 and 0.158). False positives remain. Call-count reductions are 58.33% timing and 37.5% current before shared audit; 38.89% and 21.43% with audits. No policy-level runtime advantage is demonstrated. See `m02_search_qualified_wording.md`.
- Diagnosis shows conditional fixture-setting effects and local opposite-label brackets only, not a unique device failure cause or global safe area.

## Failed checks and unsupported claims

- The first independent RLC synthetic topology placed an inductor on an eliminated interior node and aborted with an Eigen bounds assertion. Input and log remain in `tests/synthetic_solver/interior_lead.*`; no original archived network uses this topology. General arbitrary-topology support is **unsupported**.
- The original WP03C 16/24 terminal probe, isolated core full DRC density checks, WP04 M1 settling failures and WP07 correlation exclusions remain archived. No failed result was overwritten or reclassified.
- Silicon measurement, commercial ATE equivalence, package/foundry qualification, physical charge accuracy, general Bayesian uncertainty calibration, population recall, general speedup and unique root cause are **unsupported** and excluded from M03 publication prose.

## Remaining limitations and publication blockers

The exact requested `Manmathesh_Skill_Technical_Demonstration(3).docx` and `Pasted text(3).txt` are unavailable at closure; exact document/speech reconciliation must be completed when supplied. Figures still need caption/legibility review. Clean-environment reproduction, rights/licensing and confidentiality review, cross-document consistency and final author approval remain release gates. These do not justify postponing evidence-qualified M03 drafts, but block public release.

**M03 handoff:** use the 301-entry asset matrix, this report and the claim registry. Pin excerpts to historical commits, include negative evidence, mark conceptual diagrams, and do not state a stronger conclusion than the individual evidence status allows.
