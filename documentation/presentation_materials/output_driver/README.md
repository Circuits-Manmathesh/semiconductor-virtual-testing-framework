# WP02C presentation evidence

The four-stage non-inverting SG13G2 driver passed both the full finalist sweep and the 90-point canonical verification. Worst delay was 2.056 ns and 2% settling was 6.440 ns. The 5 pF fixture case at low supply and high temperature sets these timing maxima. The three-stage candidate offers smaller gate area and lower excess energy at nearly the same delay while inverting the input.

| Artifact | Conditions and interpretation |
|---|---|
| `optimization` | 30 candidates across three scout conditions. Axes show the gate area proxy in µm² and maximum 50% delay in ns. Rings mark the full-envelope finalists. |
| `pvt` | Canonical Xschem results, five process corners, three temperatures, three supplies and two load values. Curves show maximum delay and settling across temperature in ns. |
| `fixture_response` | TT, 27 °C, 1.2 V and 5 pF, comparing the ideal capacitor with the nominal RLC path. Voltage in V versus time in ns. |
| `transient_stress` | SS, −40 °C, 1.32 V and 1 pF at the peak absolute terminal-voltage condition. Panels show both input transitions and the driver/fixture voltage difference. |
| `canonical_matrix.csv`, `finalists.csv` | Metric-level evidence with units in column names and case locations in the canonical matrix. |
| `traceability.csv`, `job_accounting.json` | Frozen research criteria and actual outcomes, plus previous-run reuse and simulator execution counts. |

Figures are available as PDF, SVG and PNG. All use source run `wp02c_20261214T135519_532690996Z`. `sources.sha256` pins report inputs. The separately archived diagnostic run `wp02c_20261214T134338Z` contributed no qualified measurements. Native Xschem and SPICE artifacts are under `design/output_driver`. Foundry reliability remains **UNQUALIFIED** and physical-design release remains **ON HOLD**.
