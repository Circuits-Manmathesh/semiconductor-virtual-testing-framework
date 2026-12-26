# Research evidence from WP01 through WP07

## Evidence chain

| Stage | Result and source |
|---|---|
| WP01 | [715/715 official regressions](../../wp01.md) and [RC reference](../infrastructure/metrics.csv). At 5 ns step the 1 µs time constant errors were 0.000154% in ngspice and 0.00104% in AMS. |
| WP02 | [Inverter](../circuit_design/README.md) and [PVT](../pvt/README.md). Nine schematic budgets met over 270 points. [Transient screening](../reliability/README.md) leaves reliability open. |
| WP02C | [Driver optimization](../output_driver/README.md). Four stages, 90 canonical conditions and 2.056 ns maximum schematic delay. |
| WP03 | [Physical verification and extraction](../physical_design/README.md). Guarded inverter and driver occupy 126.43 and 603.95 µm². [Matched matrices](../physical_design/pre_post_maxima.csv) show worst inverter delay increasing from 109.54 to 113.46 ps and driver delay from 2055.73 to 2116.83 ps. |
| WP03C | [Hybrid reconciliation](../../wp03c.md). Eight diodes, 24 terminal mappings. Protection ownership is distinct from geometric RC. Floating fill remains uncertain. |
| WP04 | [Fidelity comparison](../digital_twins/README.md). M3 met six targets on 86/86 sampled cases. [Single-cycle nominal timings](../digital_twins/benchmark.csv) imply approximately 16× and 10.7× speed ratios for inverter and driver. These exclude calibration and differ from system cost. |
| WP05 | [Fixture comparison](../virtual_ate/README.md). Intrinsic inverter delay rose from 33.60 to 203.69 ps with assumed RLC access and 100 fF probe. |
| WP06 | [Discovery benchmark](../intelligent_testing/README.md). Frozen search found the current and timing regions. Sobol exceeded primary adaptive timing recall. |

## WP07 independent validation

Source `results/runs/wp07_20261215T0724Z/report` at TT, 27 °C, nominal 1.2 V. All plots use [archived tables](panel.csv). See [study design, budgets and findings](../../wp07.md). PDF and SVG versions accompany each PNG.

![Electrical audit](electrical.png)

Peak windows separate supply restoration and switching. The diagnostic error plot includes gate misses. The ADC panel isolates sampling and front-end shift within the simulated instrument.

![Equal-budget comparison](benchmark.png)

Vertical lines give the range across five seeds. Serial simulator times include calibration and a shared audit charged to each policy. Optimizer times are tabulated separately. GP here means SPICE-only.

- [Panel](panel.csv) and [peak windows](peaks.csv) give measurements and diagnostic residuals in suffix units. Peak windows include WP06 access calibration at 1 and 10 mV dip.
- [Queries](queries.csv), [predictions](predictions.csv), [per-seed scores](scores.csv) and [means](summary.csv) use normalized excess, probabilities, fractions and seconds. Primary false denotes an ablation. Blank precision is undefined.
- [Bracket tests](edges.csv) report interpolated locations and errors in axis units only for bracketed samples. [Historical margin](wp06_margin.csv) examines prior timing predictions at 47 fF, using Euclidean distance in normalized coordinates.
- [Numerical refinement](refinement.csv) reports two extra M3 runs and four SPICE checks from the run's diagnostics directory. The metric column gives units for the reference and refined values. No diagnostic result changes a scored prediction.
