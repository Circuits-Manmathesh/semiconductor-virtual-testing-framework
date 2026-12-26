# D01 — IC design and physical verification

**Demonstration:** D01 · evidence-qualified preliminary research

## Engineering objective and motivation

Establish whether compact CMOS logic cells can be designed, laid out and structurally checked before virtual test modeling.

## Electrical principle and formulation

$$
i_R=\frac{v_i-v_j}{R},\qquad i_C=C\frac{d(v_i-v_j)}{dt}
$$

The extracted network uses distributed two-terminal resistors and capacitors; device connectivity is checked separately from physical signoff.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [inverter.sch](../../design/inverter/xschem/inverter.sch)
- [output_driver.sch](../../design/output_driver/xschem/output_driver.sch)
- [inverter.spice](../../design/inverter/spice/inverter.spice)
- [output_driver.spice](../../design/output_driver/spice/output_driver.spice)
- [inverter.gds](../../design/wp03/cores/inverter/inverter.gds)
- [output_driver.gds](../../design/wp03/cores/output_driver/output_driver.gds)
- [research_testchip.gds](../../design/wp03/integration/research_testchip.gds)
- [inverter_rc.spice](../../design/wp03/cores/inverter/inverter_rc.spice)
- [output_driver_rc.spice](../../design/wp03/cores/output_driver/output_driver_rc.spice)
- [inverter.log](../../results/runs/wp03_20261214T140751_928322729Z/core_selected/inverter/lvs/inverter.log)
- [m02_physical_connectivity.json](../../audit/m02_physical_connectivity.json)
- [m02_physical_connectivity.py](../../research_publication_v1/scripts/m02_physical_connectivity.py)

## Verified result

Selected filled-die DRC reports zero violations within the logged rule switches and selected LVS passes. Standalone core DRC retains density/fill failures. Independent graph matching gives 2/2 inverter and 8/8 driver logical devices; the driver contains 12 extracted MOS finger records.

| Check | Archived result | Qualification |
|---|---:|---|
| Inverter logical device graph | 2/2 matched | selected design only |
| Driver logical device graph | 8/8 matched; 12 PEX fingers | maximum printed width difference 0.01 µm |
| Filled-die DRC | 0 recorded violations | logged rule switches; not foundry signoff |
| Standalone core DRC | failed density/fill rules | original failure retained |

[Connectivity audit](../../audit/m02_physical_connectivity.json) · [audit script](../../research_publication_v1/scripts/m02_physical_connectivity.py) · [claim registry](../../audit/claim_registry.csv) (C001, C009, C021).

## Figures and visual evidence

![Original SG13G2 inverter layout view](../../documentation/presentation_materials/physical_design/inverter_layout.png)

*Figure: Original SG13G2 inverter layout view. The scale bar is part of the archived figure; this is not a fabricated-device image.*

![Original four-stage output-driver layout view](../../documentation/presentation_materials/physical_design/output_driver_layout.png)

*Figure: Original four-stage output-driver layout view. DRC/LVS scope and core density failures are reported below.*

![Archived PVT correlation figure; simulation comparison only, with scope and exclusions in the audit record](../../documentation/presentation_materials/physical_design/pvt_correlation.svg)

*Figure: Archived PVT correlation figure; simulation comparison only, with scope and exclusions in the audit record.*

## Scientific limitations

No foundry signoff, fabrication readiness, reliability qualification, or physical transistor-orientation measurement is claimed.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
