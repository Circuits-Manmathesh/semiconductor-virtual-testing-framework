# Source availability and provenance boundary

This public release includes the native design artifacts, extracted and reconciled networks, archived evidence, and the independent M02 audit scripts listed below. It does **not** include the complete historical WP01–WP07 C++ and SystemC-AMS implementation tree. Consequently, those implementation files cannot be opened from this repository and are not represented here as accessible source. Historical commit identifiers and paths in audit metadata document provenance only.

## Included executable audit source

- [WP04 waveform metric audit](../research_publication_v1/scripts/m02_wp04_waveform_audit.py)
- [Physical connectivity audit](../research_publication_v1/scripts/m02_physical_connectivity.py)
- [PEX reconciliation audit](../research_publication_v1/scripts/m02_pex_audit.py)
- [Charge reconstruction audit](../research_publication_v1/scripts/m02_charge_audit.py)
- [Search statistics audit](../research_publication_v1/scripts/m02_search_audit.py)
- [Diagnosis audit](../research_publication_v1/scripts/m02_diagnosis_audit.py)
- [Diagnosis refinement audit](../research_publication_v1/scripts/m02_diagnosis_refinement_audit.py)
- [Diagnosis screening audit](../research_publication_v1/scripts/m02_diagnosis_screen_audit.py)
- [WP07 panel waveform audit](../research_publication_v1/scripts/m02_panel_waveform_audit.py)

## Included implementation-adjacent artifacts

The release contains native Xschem schematics, GDS layouts, SPICE design decks, extracted RC networks, the reconciled hybrid network and mapping, configuration JSON, archived waveforms, and verification outputs. See the [design tree](../design/), [results](../results/), and [audit index](../audit/README.md).

## Reproduction consequence

Archived-evidence audits and data review can be performed from this repository. A clean rebuild of the historical C++ solver or SystemC-AMS executable cannot be performed from this release because their source files are absent. Toolchain notes and external PDK requirements do not change that source-availability boundary. Do not interpret existing logs or binary artifacts as proof of source rebuildability.
