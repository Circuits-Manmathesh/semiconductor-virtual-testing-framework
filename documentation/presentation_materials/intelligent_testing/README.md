# WP06 review evidence

Source `results/runs/wp06_20261215T0712Z/report` from d975093. TT, 27 °C, 1.2 V, 20 ps input, extracted inverter and standalone protected access. [Methods, conditions and disposition](../../wp06.md).

![SPICE failures and search trajectories](search.png)

[PDF](search.pdf) · [SVG](search.svg). Blue paths connect successive seed 61 adaptive queries. Lower curves show best observed signed excess over the screen, with overlapping traces for tied strategies. The current limit is crossed between 14 and 16 mV of dip. Probe loading crosses the timing limit near 47 fF. Sobol outperformed primary adaptive timing recall. The current task missed the savings target.

| File | Reading |
|---|---|
| [Oracle](oracle.csv) | SPICE measurements with units in headers, target versus electrical status, incomplete edges and wave hashes |
| [Anchors](anchors.csv) | Signed fractional M3 violations, including two rejected current estimates |
| [Trajectory](trajectory.csv) | Search order, acquisition, normalized violation and cost in seconds |
| [Predictions](predictions.csv) | Held-out signed truth, posterior, standard deviation, probability and uncertainty flags |
| [Edges](edges.csv) | Adjacent endpoint brackets, interpolated position and absolute error in axis units, grouped by dip in mV for timing |
| [Scores](scores.csv) and [means](summary.csv) | Per-seed and mean fractions, counts and serial seconds. Blank precision or crossing means undefined |
| [Refinement](comparison.csv) | Same run, refinement/comparison.csv. Both marginal labels survived half-step SPICE |

Use `make wp06_demo OPTIONS="--console"` for headless interactive playback. Archived data only.
