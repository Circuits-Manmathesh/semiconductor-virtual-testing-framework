# WP04 review figures

Run `wp04_20261215T064240Z` compares compiled SystemC-AMS models against WP03 and conditional WP03C SPICE. [Methods and limitations](../../wp04.md) and [source index](../../../design/wp04/interface.json) give the electrical boundaries and SHA-256 references.

![Nominal cycles](cycles.png)

TT 27 °C, 1.2 V, 20 ps, inverter 10 fF and driver 5 pF. Intrinsic driver includes the RLC fixture. Standalone access panels use direct loads. M0 illustrates logic only.

![Held-out errors](test_errors.png)

Median errors over 18 FF conditions show the improvement from nonlinear charge and current. M3 meets all six sampled research targets. M1 has 11 incomplete settling measurements across the full dataset. Seven known standalone protected inverter peak-current violations persist. Fabrication remains on hold.

The PDF and SVG versions accompany each PNG. The CSVs provide individual comparisons (accuracy), grouped medians (median), half-step differences (convergence) and nominal single-process wall times (benchmark). Columns use ps for timing, mA for peak, fJ for energy, fF for capacitance, mV for excursions, V for stress and supply, seconds for runtime and percent for errors. Load is fF for inverter and pF for driver. Empty cells denote unavailable or inapplicable measurements. The fixture flag distinguishes the external network.
