# WP02C schematic research specifications

The supply, process, temperature, input edge and load axes from checkpoint 47e1f1d are retained. Exercise both 1 and 5 pF loads with 25 Ω series resistance, 2 nH series inductance, 100 fF parallel fixture capacitance and 1 MΩ termination. These are assumed bench values. The 5 pF load represents aggregate fixture and receiver capacitance. The undamped LC frequency is about 1.58 GHz at 5 pF. Record both DUT and receiver nodes. Odd stage counts invert and even counts preserve polarity.

The original JSON defined an operating envelope without numerical budget values. The following research budgets were set before the corrected simulation. JSON is the numeric authority.

| Metric | Limit | Rationale |
|---|---:|---|
| Worst propagation at 50% | 12 ns | Allows a 5 pF node to reach half rail at an average current of about 0.25 mA at 1.2 V. |
| Worst 10–90% transition | 24 ns | Allows finite drive across the rail at both polarities. |
| Worst settling | 40 ns | Defines a 2% rail error budget with at least 2 ns of observed in-band response. The corresponding 5 pF one-pole resistance is about 2 kΩ. |
| Input capacitance | 12 fF | Limits loading on the upstream logic. Measure maximum over both input rails at 1 MHz. |
| Energy above ideal load charging | 3 pJ per cycle | At 1.32 V the 5.1 pF capacitive supply energy is about 8.9 pJ. Allow up to 3 pJ overhead including termination and internal switching. |
| Peak drawn current | 40 mA | Schematic stimulus budget for downstream supply-network research. |
| Intrinsic quiescent leakage | 3 µA | Measure DC at both rails without the fixture termination. |
| Gate area proxy | 40 µm² | Limits transistor width growth. Use the sum of total NMOS and PMOS widths times channel length. |

Terminal peaks, duration outside the installed PSP model card screens, ring crossings and rail excursions are recorded separately. Foundry transient reliability remains UNQUALIFIED.
