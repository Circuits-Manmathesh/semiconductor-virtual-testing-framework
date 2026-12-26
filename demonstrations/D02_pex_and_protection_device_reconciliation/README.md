# D02 — PEX and protection-device reconciliation

**Demonstration:** D02 · evidence-qualified preliminary research

## Engineering objective and motivation

Preserve the interconnect network while adding installed protection-device models at physically identified terminals.

## Electrical principle and formulation

$$
L\mathbf v=\mathbf b,\qquad R_{\mathrm{eff}}=\frac{V_{\mathrm{terminal}}}{I_{\mathrm{test}}},\qquad C_{\mathrm{inc}}=-\frac{\operatorname{Im}(I)}{2\pi f}
$$

The terminal resistance solve is structural/resistive. The incremental capacitance comparison is component-level and does not validate a field solution.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [inverter_rc.spice](../../design/wp03/cores/inverter/inverter_rc.spice)
- [output_driver_rc.spice](../../design/wp03/cores/output_driver/output_driver_rc.spice)
- [research_testchip_hybrid.spice](../../results/runs/wp03c_20261214T153000Z/reconciled/research_testchip_hybrid.spice)
- [mapping.json](../../results/runs/wp03c_20261214T153000Z/reconciled/mapping.json)
- [terminal_resistance.json](../../results/runs/wp03c_20261214T153000Z/reconciled/terminal_resistance.json)
- [m02_pex_reconciliation.json](../../audit/m02_pex_reconciliation.json)
- [m02_pex_audit.py](../../research_publication_v1/scripts/m02_pex_audit.py)
- [wp03c_terminal_mapping.csv](../../documentation/presentation_materials/physical_design/wp03c_terminal_mapping.csv)

## Verified result

Eight protection devices map to 24 terminals. Independent resistor-network solution spans 28.145909–45.995306 Ω. Three reverse-bias component capacitance comparisons agree within 0.072376%.

| Quantity | Independently verified value | Qualification |
|---|---:|---|
| Protection instances / terminals | 8 / 24 | mapping and hybrid network |
| Effective terminal resistance | 28.145909–45.995306 Ω | resistor graph only |
| Reverse-bias capacitance-pair difference | ≤0.072376% | three component checks; no field-solver calibration |

[PEX audit](../../audit/m02_pex_reconciliation.json) · [mapping](../../results/runs/wp03c_20261214T153000Z/reconciled/mapping.json) · [audit script](../../research_publication_v1/scripts/m02_pex_audit.py) · [claims C010, C012, C013, C022](../../audit/claim_registry.csv).

## Figures and visual evidence

![Effective resistor-path resistance from each of 24 recovered protection terminals to the die port; no ESD transient or field-solver claim](../../documentation/presentation_materials/physical_design/wp03c_terminal_resistance.svg)

*Figure: Effective resistor-path resistance from each of 24 recovered protection terminals to the die port; no ESD transient or field-solver claim.*

![Archived 1 MHz extracted capacitance comparison for access and die structures; capacitance ownership remains qualified](../../documentation/presentation_materials/physical_design/wp03c_fill_capacitance.svg)

*Figure: Archived 1 MHz extracted capacitance comparison for access and die structures; capacitance ownership remains qualified.*

## Scientific limitations

The original 16/24 probe failure is preserved. Structural reconciliation does not establish extraction accuracy, floating-fill field accuracy, dynamic ESD behavior, or foundry qualification.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
