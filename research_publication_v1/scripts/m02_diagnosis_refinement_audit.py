"""Independently remeasure archived diagnosis midpoints and half-step checks."""
import json
from pathlib import Path

import numpy as np

from m02_diagnosis_audit import independent_delay, independent_peak, sha256

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "results/runs/diagnosis_20261215T123502_565321Z"
OUT = ROOT / "research_publication_v1/m02_diagnosis_refinement.json"


def main():
    cfg = json.loads((RUN / "fixture_config.json").read_text())
    frozen = json.loads((RUN / "diagnosis_config.json").read_text())
    report = json.loads((RUN / "diagnosis.json").read_text())
    output = []
    for spec, case in zip(frozen["cases"], report["cases"]):
        assert spec["id"] == case["id"]
        a, b, end = (v * 1e-12 for v in cfg["timing"][case["dut"]][:3])
        checked = {}
        for label in ("00", "01", "10", "boundary_midpoint", "00_fine", "01_fine", "10_fine"):
            folder = RUN / f"{case['id']}_{label}"
            if not folder.exists():
                continue
            measured = json.loads((folder / "measurement.json").read_text())
            wave = folder / "spice/wave"
            assert sha256(wave) == measured["wave_sha256"]
            data = np.loadtxt(wave, usecols=(0, 1, 2, 3))
            t, vin, vout, current = data.T
            assert np.isfinite(data).all() and np.all(np.diff(t) > 0)
            if case["metric"] == "delay_ps":
                value = independent_delay(t, vin, vout, case["dut"], a, b, end)
                tolerance = 0.02
            else:
                value = independent_peak(t, current, a, end)
                tolerance = 0.00001
            assert abs(value - measured[case["metric"]]) < tolerance, (folder, value)
            checked[label] = value
        correction = "10" if case["correction_parameter"] == list(spec["interventions"])[0] else "01"
        for label in ("00", correction):
            delta = abs(checked[label] - checked[label + "_fine"])
            assert abs(delta - case["refinement"][label]["delta"]) < tolerance
            assert delta <= spec["tolerance"]
            assert (checked[label] > spec["limit"]) == (checked[label + "_fine"] > spec["limit"])
        midpoint = checked["boundary_midpoint"]
        midpoint_x = sum(spec["boundary_bracket"]) / 2
        sample = [x for x in case["boundary_samples"] if x[0] == midpoint_x]
        assert len(sample) == 1 and abs(sample[0][1] - midpoint) < tolerance
        assert sample[0][2] == ("FAIL" if midpoint > spec["limit"] else "PASS")
        output.append(dict(case=case["id"], metric=case["metric"], midpoint_coordinate=midpoint_x,
                           midpoint_value=midpoint, observed_bracket=case["boundary_brackets"],
                           baseline_half_step_delta=abs(checked["00"] - checked["00_fine"]),
                           correction_half_step_delta=abs(checked[correction] - checked[correction + "_fine"]),
                           tolerance=spec["tolerance"], raw_waveforms_checked=5,
                           status="RAW_VERIFIED"))
    OUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
