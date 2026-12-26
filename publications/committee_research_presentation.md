---
slide-level: 1
---

# Preliminary research foundation

*Manmathesh Mishra · PhD candidature*

![D01/D10 · selected layout image · M02 qualified closure](../documentation/presentation_materials/physical_design/research_testchip_layout.png){height=3.7in}

- Design-aware virtual test chain from native SG13G2 cells to diagnostic evidence
- Simulation and independent audit; no silicon or commercial ATE validation

`01/12 · D01/D10 · selected layout image · M02 qualified closure`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Position this as preliminary independent research and a computational foundation for PhD study. The actual native design, archived campaigns and independent M02 audit are shown. Do not imply completed PhD research, silicon measurements or qualified industrial ATE.
:::

# The design-to-test research problem

*Electrical context must survive model and instrument abstraction*

![D01/D06 · archived simulated waveform](../documentation/presentation_materials/physical_design/worst_delay_waveforms.png){height=3.7in}

- Extracted interconnect changes simulated output waveforms
- Protection and fixture effects require separate electrical checks

`02/12 · D01/D06 · archived simulated waveform`

::: notes
PROVISIONAL — exact pitch synchronization pending.

The figure compares archived schematic and extracted-RC simulations at SS, 1.08 V and 125 °C. Explain why an ideal logic transition is insufficient for timing and current limits. Protection and fixture effects are evidenced separately on later slides. Distinguish simulation from measurements.
:::

# Archived framework architecture

*Implemented data flow, not a hardware tester*

![D01–D10 · source-derived explanatory diagram](../results/figures/explanatory/framework_architecture.png){height=3.7in}

- Native design → extraction → current-charge solver → TDF ATE → SPICE audit
- Adaptive search and diagnosis consume qualified archived labels

`03/12 · D01–D10 · source-derived explanatory diagram`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Walk from SG13G2 schematic/layout to Magic geometric RC and installed protection devices, then the LUT and C++ solver inside SystemC-AMS Socket. SPICE supplies reference labels. This is a source-derived explanatory diagram; no physical tester is depicted.
:::

# Physical IC design and verification

*Two native CMOS cores and a filled research die*

![D01 · selected layout screenshots; installed SG13G2 rule scope](../documentation/presentation_materials/physical_design/output_driver_layout.png){height=3.7in}

- Schematic-to-LVS graphs match: inverter 2/2, driver 8/8 devices
- Filled-die DRC zero recorded violations; isolated cores fail density/fill rules

`04/12 · D01 · selected layout screenshots; installed SG13G2 rule scope`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Discuss inverter widths 2.1 and 1.0 micrometres, and four-stage driver with 12 extracted fingers. Independent graph check matched logical schematic to selected LVS extraction, with 0.01 micrometre maximum printed width difference. The DRC statement applies to the filled die within logged switches; isolated cores failed density and fill checks.
:::

# PEX and protection reconciliation

*Distributed network, mapped terminals and component ownership*

![D02 · archived extracted-network figures · no ESD signoff](../documentation/presentation_materials/physical_design/wp03c_terminal_resistance.png){height=3.7in}

- 24 terminal paths: 28.145909–45.995306 Ω by independent resistor solve
- Three 1 MHz component checks: ≤0.072376% model-pair difference

`05/12 · D02 · archived extracted-network figures · no ESD signoff`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Explain Magic RC plus installed protection models and exact VDD/PAD/VSS mapping. The original 16-of-24 terminal probe failed and was preserved; final 24 paths were independently solved. The capacitance comparison checks a component-level nonduplication condition, not floating-fill field accuracy or ESD qualification.
:::

# Physics-aware behavioral modeling

*Signed DC current and AC-derived terminal charge tables*

![D03 · archived simulated characterization · one 1 MHz AC frequency](../results/figures/nmos.png){height=3.7in}

- Seven grids, 26×26 axes from −0.4 to 1.6 V; zero-origin two-path integration
- Worst path discrepancy 1.210402 fC; physical charge accuracy unqualified

`06/12 · D03 · archived simulated characterization · one 1 MHz AC frequency`

::: notes
PROVISIONAL — exact pitch synchronization pending.

State PMOS Vsg,Vsd coordinate transform and signed terminal currents. The charge table averages gate-first and drain-first trapezoid paths from zero bias. Independent arithmetic reconstruction matches stored tables, but path discrepancy remains. No frequency sweep, grid refinement, nonzero body-bias table or physical charge measurement exists.
:::

# C++ numerical electrical computation

*Backward Euler, Schur reduction and Newton terminal KCL*

![D04 · archived simulated cycles; solver flow in technical appendix](../documentation/presentation_materials/digital_twins/cycles.png){height=3.7in}

- Retained-endpoint synthetic RC/RLC check: ≤2.22×10⁻¹⁶ state difference
- Interior-node inductor abort preserved; 303 archived leads avoid that topology

`07/12 · D04 · archived simulated cycles; solver flow in technical appendix`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Derive the RL companion denominator R+L/dt and explain capacitor history. Schur elimination removes interior linear nodes; Newton solves terminal KCL and then reconstructs interiors. A synthetic inductor attached to an interior endpoint aborts; all archived leads were checked and use retained endpoints. Backward-Euler damping remains relevant to protected-current peaks.
:::

# SystemC-AMS virtual ATE and fixture

*Sequencer · Socket · Digitizer with assumed electrical loading*

![D05/D06 · archived simulated response + explanatory fixture diagram](../documentation/presentation_materials/virtual_ate/inv_loaded.png){height=3.7in}

- All 21 archived fixture records and digitizer schedules match source equations
- Electrical feedback is internal to Socket; no external ELN or tester calibration

`08/12 · D05/D06 · archived simulated response + explanatory fixture diagram`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Describe three TDF modules and one internal Network step per activation. The digitizer uses alpha=1-exp(-2 pi BW dt), seeded noise and stride sampling. Source and contact resistance are separate in SPICE and summed in the AMS lead. Fixture components are assumed; do not claim calibrated hardware or commercial tester equivalence.
:::

# Model fidelity and independent correlation

*Keep calibration, validation and held-out conditions distinct*

![D07 · archived simulation plots; 86 WP04 conditions are not all held out](../documentation/presentation_materials/digital_twins/test_errors.png){height=3.7in}

- WP04 M3 six-metric pass: 50/50 calibration · 18/18 validation · 18/18 held-out
- M1: 0/86 and 11 incomplete; M2: 23/86; WP07 retains five exclusions

`09/12 · D07 · archived simulation plots; 86 WP04 conditions are not all held out`

::: notes
PROVISIONAL — exact pitch synchronization pending.

This result was independently recalculated from 86 SPICE reference waves and 258 M1-M3 waves. Explain six 5-percent metrics and distinguish M0 logic-only. M3 passes each partition, but WP07 is a separate full-fixture TT panel with five excluded correlation cases. Do not conflate circuit-level fit with physical charge validation.
:::

# AI-assisted finite-pool testing

*Observed panel recall with complete query-cost accounting*

![D08 · archived search figures; no demonstrated runtime advantage](../documentation/presentation_materials/validation/benchmark.png){height=3.7in}

- Per seed: timing 6/6 and current 2/2 observed positives, with false positives
- After shared audit: 38.89% timing and 21.43% current call reduction

`10/12 · D08 · archived search figures; no demonstrated runtime advantage`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Describe fixed Matérn 5/2 GP with alternating UCB and Straddle. Independent arithmetic checked one posterior path. The same small boundary panel is reused across seeds; 95-percent lower recall bounds are about 0.541 and 0.158. Query reduction is call-count arithmetic including calibration and audit in the denominator; no general speedup or calibrated uncertainty follows.
:::

# Controlled failure diagnosis

*Conditional fixture interventions and local observed brackets*

![D09 · archived SPICE intervention plots; no unique physical root cause](results/runs/diagnosis_20261215T123502_565321Z/diagnostic_factorial.png){height=3.7in}

- Probe 51→44 fF: delay improves 11.1291 ps, selected case FAIL→PASS
- Dip 17→12 mV: external peak improves 0.705342 mA, FAIL→PASS

`11/12 · D09 · archived SPICE intervention plots; no unique physical root cause`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Show two 2-by-2 controlled fixture factorials. Selected corrections pass all configured screens. Raw waveform midpoints and half-step checks confirm local brackets of 47.0-47.5 fF and 15.0-15.25 mV. These setting effects do not prove a unique transistor, ESD or layout cause or global monotonic boundary.
:::

# Proposed PhD research extension

*Open problems identified by the preliminary demonstrator*

![D10 · source-derived explanatory gaps · proposed research only](../results/figures/explanatory/research_extension.png){height=3.7in}

- Improve transient robustness and parasitic/fixture integration
- Test cost-aware fidelity and conditional diagnosis, then correlate with hardware

`12/12 · D10 · source-derived explanatory gaps · proposed research only`

::: notes
PROVISIONAL — exact pitch synchronization pending.

Separate existing verified SG13G2 computation from future research. Propose robust numerical transients, integrated layout and fixture parasitics, cost-accounted multi-fidelity testing, conditional attribution and eventual simulation-to-hardware correlation. These are targets for PhD study, not achieved results or guaranteed ATLab resources.
:::
