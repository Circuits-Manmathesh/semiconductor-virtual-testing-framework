# WP03 presentation evidence

The original WP03 material derives from run `wp03_20261214T140751_928322729Z`. The intrinsic selected inverter and driver passed 270/270 and 90/90 frozen research points. The filled die passed full installed KLayout DRC and strict LVS. Magic's native PEX omits all eight die protection diodes; WP03C adds a separately verified, project-local hybrid research reference described below.

- The five layout images are KLayout views of the selected GDS exports. Fill layers are hidden for legibility in the die image. Core dimensions and area include guard rings.
- `pvt_correlation` plots each matched schematic and extracted timing result for three inverter loads and two driver RLC loads. The diagonal shows equal delays.
- `worst_delay_waveforms` uses the actual paired traces at SS, 125 °C, 1.08 V and the maximum declared load for each DUT. Waveforms are observed at the same receiver boundary.
- `physical_checks.json` records dimensions, full DRC markers, LVS outcomes and extracted element inventories. `electrical_traceability.csv`, `pre_post_maxima.csv` and the matched matrices give quantitative budgets and PVT data with units.
- The branch-current CSVs report actual extracted resistor currents in the respective maximum-supply-current PVT cases. Use these as current-distribution diagnostics within the modeled operating conditions.

The [engineering record](../../wp03.md) documents decisions, measurement definitions, format assumptions, reproduction and unresolved checks. Foundry reliability is **UNQUALIFIED**. Production and fabrication release remain **ON HOLD**.

## WP03B protection diagnostic

`protection_model_dc.{pdf,svg,png}` plots the actual installed `sg13g2_esd.lib` 27 °C ngspice DC sweeps for both fixed 2 kV cell models with VDD = 1.2 V and PAD = −0.8…2.0 V. Current units are µA, positive into the pad source. Source run `wp03b_20261214T144845_148788903Z`, files `model_reference/*/dc.dat` and `model_reference/model_reference.json`. The shaded nominal pad span is a visualization reference. These plots qualify model behavior only. The 16/24 mapping and 433.4548 fF zero-bias model-junction inventory were WP03B diagnostic findings; the gate was BLOCKED at that checkpoint. [WP03B record](../../wp03b.md) preserves its failed unit-fixture LVS checks.

## WP03C protected electrical reference

The nine `wp03c_*.{pdf,svg,png}` figure sets (27 files) and source-linked tables derive only from `wp03c_20261214T153000Z`. [`wp03c_figures.json`](wp03c_figures.json) gives each figure's raw source checksum, operating conditions, units and interpretation; [`wp03c_tables.json`](wp03c_tables.json) indexes the CSV datasets and source hashes.

- `wp03c_inverter_nominal` and `wp03c_output_driver_nominal` compare actual protected schematic/extracted pad voltage and rail current at TT, 27 °C, 1.2 V, 20 ps slew and 10 fF/5 pF loads; the driver also includes the specified 25 Ω, 2 nH, 100 fF fixture.
- `wp03c_terminal_resistance` shows all 24 GDS terminal-to-external-port distributed RC paths (28.1459–45.9953 Ω). `wp03c_capacitance_cv` compares the model-only, analytical and incremental hybrid C–V at 1 MHz and 0.2/0.6/1.0 V pad biases. `wp03c_fill_capacitance` shows installed-Magic effective output-pad C, access versus officially filled die; field-solver correlation is unavailable.
- `wp03c_focused_delay` shows the sampled five-corner protected-access delay conditions and labels the separately Gear-recovered SF point. `wp03c_full_die_nominal`, `wp03c_terminal_stress` and `wp03c_focused_terminal_stress` show actual complete-die waveforms and all six MOS terminal-voltage maxima across TT nominal, FF light and SS heavy conditions. The dashed 1.6 V line is a compact-model screen, not a foundry lifetime limit.
- `wp03c_electrical.csv`, `wp03c_die_electrical.csv`, `wp03c_mos_stress.csv` and `wp03c_protection_stress.csv` retain individual measured values and operating conditions; `wp03c_terminal_mapping.csv` and `wp03c_capacitance.csv` preserve source-linked extraction and AC data. The extracted inverter exceeds the frozen 3.0 mA standalone protected peak-current research screen. Successful measurement does not imply specification compliance.

The [WP03C engineering record](../../wp03c.md) defines the hybrid method, failed attempts, frozen design checks and limitations. Foundry reliability is **UNQUALIFIED**. Production and fabrication release remain **ON HOLD**.
