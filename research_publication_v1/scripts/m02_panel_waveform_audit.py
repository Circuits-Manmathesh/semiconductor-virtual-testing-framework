"""Check WP07 panel target values directly against archived SPICE waveforms."""

import csv
import hashlib
import json
from pathlib import Path

import numpy as np

from m02_diagnosis_audit import independent_delay, independent_peak

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "results/runs/wp07_20261215T0724Z"
OUT = ROOT / "research_publication_v1/m02_panel_waveform_metrics.csv"


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main():
    cfg = json.loads((RUN / "config.json").read_text())
    with (RUN / "report/panel.csv").open(newline="") as stream:
        panel = list(csv.DictReader(stream))
    results = []
    for row in panel:
        name, dut, metric = row["name"], row["dut"], row["metric"]
        wave = RUN / name / "spice/wave"
        job = json.loads((RUN / name / "spice/job.json").read_text())
        assert job["code"] == 0 and wave.is_file()
        data = np.loadtxt(wave, usecols=(0, 1, 2, 3))
        t, vin, vout, signed_current = data.T
        assert t[0] == 0 and np.isfinite(data).all() and np.all(np.diff(t) > 0)
        a, b, end = (value * 1e-12 for value in cfg["timing"][dut][:3])
        value = (independent_delay(t, vin, vout, dut, a, b, end) if metric == "delay_ps"
                 else independent_peak(t, signed_current, a, end))
        reference = float(row[metric])
        limit = float(cfg["limits"][dut][metric])
        violation = value / limit - 1
        assert abs(value - reference) < (0.02 if metric == "delay_ps" else 1e-5)
        assert abs(violation - float(row["violation"])) < 1e-5
        if violation > 0:
            assert row["screen"] == "FAIL"
        results.append([name, dut, metric, reference, value, value-reference,
                        float(row["violation"]), violation, row["screen"], digest(wave)])
    with OUT.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["name", "dut", "metric", "archived_value", "independent_value", "delta",
                         "archived_violation", "independent_violation", "screen", "wave_sha256"])
        writer.writerows(results)
    print(json.dumps({"panel_cases_checked": len(results),
                      "target_failures": sum(row[7] > 0 for row in results),
                      "full_screen_failures": sum(row[8] == "FAIL" for row in results),
                      "maximum_absolute_metric_delta": max(abs(row[5]) for row in results)}, indent=2))


if __name__ == "__main__":
    main()
