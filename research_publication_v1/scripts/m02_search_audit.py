"""Recount archived WP07 prediction labels without importing search code."""

import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "results/runs/wp07_20261215T0724Z/report"
OUT = ROOT / "research_publication_v1"


def read(name):
    with (BASE / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    panel = {r["name"]: r for r in read("panel.csv")}
    predictions = read("predictions.csv")
    scores = {(r["dut"], r["seed"], r["method"]): r for r in read("scores.csv")}
    oracle_path = ROOT / "results/runs/wp06_20261215T0712Z/report/oracle.csv"
    with oracle_path.open(newline="") as stream:
        oracle = list(csv.DictReader(stream))
    pool_size = {dut: sum(r["dut"] == dut and r["split"] == "pool" for r in oracle)
                 for dut in ("access", "inverter")}
    grouped = defaultdict(list)
    for row in predictions:
        assert row["name"] in panel
        truth = float(row["truth"])
        assert abs(truth - float(panel[row["name"]]["violation"])) < 1e-12
        grouped[(row["dut"], row["seed"], row["method"])].append(row)
    results = []
    for key, rows in sorted(grouped.items()):
        counts = {"tp": 0, "fp": 0, "tn": 0, "fn": 0}
        names = set()
        for row in rows:
            assert row["name"] not in names
            names.add(row["name"])
            observed = float(row["truth"]) > 0
            predicted = float(row["mu"]) > 0
            counts["tp" if observed and predicted else
                   "fp" if predicted else "fn" if observed else "tn"] += 1
        reference = scores[key]
        for name, value in counts.items():
            assert value == int(reference[name]), (key, name, value, reference[name])
        recall = counts["tp"] / (counts["tp"] + counts["fn"])
        precision = counts["tp"] / (counts["tp"] + counts["fp"]) if counts["tp"] + counts["fp"] else None
        assert abs(recall - float(reference["recall"])) < 1e-12
        assert precision is None or abs(precision - float(reference["precision"])) < 1e-12
        # This audits arithmetic and bookkeeping; archived timing is not a new runtime measurement.
        assert int(reference["queries"]) + int(reference["calibration_calls"]) + int(reference["audit_calls"]) == int(reference["spice_total"])
        total_search = int(reference["queries"]) + int(reference["calibration_calls"])
        assert abs(1 - total_search / pool_size[key[0]] - float(reference["reduction"])) < 1e-12
        assert abs(1 - int(reference["spice_total"]) / (pool_size[key[0]] + int(reference["audit_calls"]))
                   - float(reference["reduction_with_audit"])) < 1e-12
        results.append({"dut": key[0], "seed": key[1], "method": key[2], **counts,
                        "recall": recall, "precision": precision,
                        "spice_total": int(reference["spice_total"]),
                        "audit_calls": int(reference["audit_calls"])})
    path = OUT / "m02_search_confusion_recount.json"
    path.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps({"prediction_rows_checked": len(predictions), "groups_checked": len(results),
                      "panel_cases": len(panel), "pool_size": pool_size, "mismatches": 0,
                      "adaptive": [r for r in results if r["method"] == "adaptive"]}, indent=2))


if __name__ == "__main__":
    main()
