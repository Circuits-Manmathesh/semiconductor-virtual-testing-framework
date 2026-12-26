# Design-aware diagnostic report

Mode: LIVE_SPICE; fresh SPICE calls: 14

Scope: TT, 27 °C, 1.2 V, assumed fixture. This is a research electrical screen, not fabrication authorization.

## inverter_timing
Target: delay_ps ≤ 120
Baseline: 126.08649432435037 (FAIL)

| Tested parameter | Intervention | Improvement (baseline − changed) | Target |
|---|---:|---:|---|
| probe_ff | 44 | 11.129118282815796 | PASS |
| dip_mv | 4 | -0.927777835530506 | FAIL |

Two-factor interaction: -0.04173474813180178
Correction candidate: {'probe_ff': 44, 'dip_mv': 16}
Corrected target: 114.95737604153457 (PASS); all-screen: PASS
Remaining target margin: 5.042623958465427
Observed boundary brackets: [(47.0, 47.5)]
Fresh correction verified: True
Conditional fixture-parameter effects, not unique transistor/ESD/layout root cause. Untested contributors remain unresolved.

## protected_supply_current
Target: peak_ma ≤ 3
Baseline: 3.3844155078131 (FAIL)

| Tested parameter | Intervention | Improvement (baseline − changed) | Target |
|---|---:|---:|---|
| dip_mv | 12 | 0.70534211099771 | PASS |
| probe_ff | 80 | -0.00430430127051995 | FAIL |

Two-factor interaction: 0.004930199809289881
Correction candidate: {'probe_ff': 100, 'dip_mv': 12}
Corrected target: 2.67907339681539 (PASS); all-screen: PASS
Remaining target margin: 0.32092660318460986
Observed boundary brackets: [(15.0, 15.25)]
Fresh correction verified: True
Conditional fixture-parameter effects, not unique transistor/ESD/layout root cause. Untested contributors remain unresolved.

