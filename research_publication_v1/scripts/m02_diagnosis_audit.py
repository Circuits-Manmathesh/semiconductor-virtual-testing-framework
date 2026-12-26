"""Independent diagnosis metric check from frozen SPICE text waveforms.

This intentionally does not import the project's measurement or diagnosis modules.
It checks 50% crossing delay and external supply-port peak current only.
"""

import csv
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "results/runs/diagnosis_20261215T123502_565321Z"
OUT = ROOT / "research_publication_v1"


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def crossings(t, y, level, rising, left, right):
    sense = 1 if rising else -1
    z = sense * (y - level)
    indices = np.where((z[:-1] < 0) & (z[1:] >= 0) & (t[:-1] >= left) & (t[1:] <= right))[0]
    return [float(t[j] - z[j] * (t[j + 1] - t[j]) / (z[j + 1] - z[j])) for j in indices]


def independent_delay(t, vin, vout, dut, a, b, end):
    delays = []
    for left, right, input_rising in ((a, b, True), (b, end, False)):
        input_edges = crossings(t, vin, 0.6, input_rising, left, right)
        output_edges = crossings(t, vout, 0.6, input_rising == (dut == "output_driver"), left, right)
        if len(input_edges) != 1 or not output_edges:
            raise ValueError(f"ambiguous 50% crossing: {dut}, {left}, {right}")
        delays.append((output_edges[0] - input_edges[0]) * 1e12)
    return max(delays)


def independent_peak(t, signed_spice_current, a, end):
    # SPICE's supply voltage-source current has opposite sign to delivered current.
    current = -signed_spice_current
    interior = current[(t >= a) & (t <= end)]
    return float(max(0.0, interior.max(), np.interp(a, t, current), np.interp(end, t, current)) * 1e3)


def main():
    diagnosis = json.loads((RUN / "diagnosis.json").read_text())
    fixture = json.loads((RUN / "fixture_config.json").read_text())
    rows = []
    contrasts = []
    for case in diagnosis["cases"]:
        dut = case["dut"]
        a, b, end = (v * 1e-12 for v in fixture["timing"][dut][:3])
        values = {}
        for corner in ("00", "01", "10", "11"):
            folder = RUN / f"{case['id']}_{corner}"
            measurement = json.loads((folder / "measurement.json").read_text())
            wave = ROOT / measurement["wave"]
            assert sha256(wave) == measurement["wave_sha256"]
            data = np.loadtxt(wave, usecols=(0, 1, 2, 3))
            t, vin, vout, current = data.T
            assert np.isfinite(data).all() and t[0] == 0 and np.all(np.diff(t) > 0)
            delay = independent_delay(t, vin, vout, dut, a, b, end)
            peak = independent_peak(t, current, a, end)
            for metric, computed in (("delay_ps", delay), ("peak_ma", peak)):
                original = measurement[metric]
                rows.append([case["id"], corner, metric, original, computed, computed - original, sha256(wave)])
                if metric == case["metric"]:
                    values[corner] = computed
        contrast = values["11"] - values["10"] - values["01"] + values["00"]
        contrasts.append({"case": case["id"], "metric": case["metric"],
                          "first_intervention_improvement": values["00"] - values["10"],
                          "second_intervention_improvement": values["00"] - values["01"],
                          "interaction": contrast, "reported_interaction": case["interaction"],
                          "all_waveform_metric_deltas_within_tolerance": all(abs(float(r[5])) < (0.02 if r[2] == "delay_ps" else 0.00001)
                                                                   for r in rows if r[0] == case["id"]),
                          "interaction_delta": contrast - case["interaction"]})
    with (OUT / "m02_diagnosis_waveform_metrics.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["case", "factorial_corner", "metric", "archived_value", "independent_value", "delta", "wave_sha256"])
        writer.writerows(rows)
    (OUT / "m02_diagnosis_contrasts.json").write_text(json.dumps(contrasts, indent=2) + "\n")
    print(json.dumps(contrasts, indent=2))


if __name__ == "__main__":
    main()
