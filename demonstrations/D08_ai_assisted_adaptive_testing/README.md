# D08 — AI-assisted adaptive testing

**Demonstration:** D08 · evidence-qualified preliminary research

## Engineering objective and motivation

Allocate a finite SPICE query budget to a fixed candidate pool and score the unqueried panel after fitting.

## Electrical principle and formulation

$$
\operatorname{UCB}(x)=\mu(x)+\beta\sigma(x),\qquad \operatorname{Straddle}(x)=\beta\sigma(x)-|\mu(x)|
$$

Reported query-count reduction is relative to the stated finite pool and includes the audit calls in the qualified denominator; it is not a general runtime claim.

## Published implementation boundary

The repository contains the native/evidence artifacts linked below and the independent audit code where listed. It does not include the complete historical WP01–WP07 C++/SystemC-AMS source tree. Historical source locations are provenance records, not accessible code links. See [source availability](../../docs/source_availability.md).

## Native design, configuration and evidence files

- [scores.csv](../../results/runs/wp06_20261215T0712Z/report/scores.csv)
- [predictions.csv](../../results/runs/wp06_20261215T0712Z/report/predictions.csv)
- [trajectory.csv](../../results/runs/wp06_20261215T0712Z/report/trajectory.csv)
- [scores.csv](../../results/runs/wp07_20261215T0724Z/report/scores.csv)
- [predictions.csv](../../results/runs/wp07_20261215T0724Z/report/predictions.csv)
- [search.svg](../../documentation/presentation_materials/intelligent_testing/search.svg)
- [benchmark.svg](../../documentation/presentation_materials/validation/benchmark.svg)
- [m02_search_confusion_recount.json](../../audit/m02_search_confusion_recount.json)
- [m02_search_audit.py](../../research_publication_v1/scripts/m02_search_audit.py)

## Verified result

Independent recount matches 750 predictions and 85 confusion groups. Per seed, observed positives found were 6/6 timing and 2/2 protected-current, with false positives. Qualified query reductions including shared audit calls are 38.89% timing and 21.43% current.

| Target | Observed positives found | Query reduction, including audit calls | Qualification |
|---|---:|---:|---|
| Timing | 6/6 per seed | 38.89% | finite shared panel; false positives remain |
| Protected current | 2/2 per seed | 21.43% | finite shared panel; false positives remain |

[Search audit](../../audit/m02_search_confusion_recount.json) · [audit script](../../research_publication_v1/scripts/m02_search_audit.py) · [WP06 scores](../../results/runs/wp06_20261215T0712Z/report/scores.csv) · [WP07 scores](../../results/runs/wp07_20261215T0724Z/report/scores.csv) · [claims C003/C007/C020/C024](../../audit/claim_registry.csv).

## Figures and visual evidence

![Archived finite-pool adaptive-search trajectory for the documented TT operating slice; one trajectory is illustrative of the recorded run, not population performance](../../documentation/presentation_materials/intelligent_testing/search.svg)

*Figure: Archived finite-pool adaptive-search trajectory for the documented TT operating slice; one trajectory is illustrative of the recorded run, not population performance.*

![Five-seed finite-panel recall, precision and serial-time accounting; shared audit calls are included in the qualified call reduction](../../documentation/presentation_materials/validation/benchmark.svg)

*Figure: Five-seed finite-panel recall, precision and serial-time accounting; shared audit calls are included in the qualified call reduction.*

## Scientific limitations

Shared, finite TT panel; lower recall bounds are approximately 0.541 and 0.158. GP uncertainty is not calibrated; seeds are dependent. No policy-level runtime advantage or population-level recall is established.

## Reproduction and review

The linked results are archived evidence and the cited independent audit outputs. They do not imply a fresh historical campaign. Run only the packaged audit scripts whose dependencies and inputs are present; see [reproducibility notes](../../audit/M04_reproduction_status.md) and the [release evidence index](../../audit/README.md).

## Research relevance

This case establishes a bounded computational foundation and a set of testable follow-up questions for doctoral research. Future extensions are proposals; no specific laboratory equipment, collaboration or industrial qualification is asserted.
