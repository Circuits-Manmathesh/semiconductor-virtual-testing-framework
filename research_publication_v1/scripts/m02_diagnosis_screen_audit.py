"""Independent full-screen metrics for the two archived corrective interventions."""

import csv
import json
from pathlib import Path

import numpy as np

from m02_diagnosis_audit import crossings, independent_delay, independent_peak

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "results/runs/diagnosis_20261215T123502_565321Z"
OUT = ROOT / "research_publication_v1/m02_diagnosis_screen_metrics.csv"


def window(t, y, left, right):
    mask = (t > left) & (t < right)
    times = np.r_[left, t[mask], right]
    return times, np.r_[np.interp(left, t, y), y[mask], np.interp(right, t, y)]


def edge_metrics(t, vin, vout, dut, left, right, input_rising, dwell):
    times, x = window(t, vin, left, right)
    _, y = window(t, vout, left, right)
    source = crossings(times, x, 0.6, input_rising, left, right)
    rising = input_rising == (dut == "output_driver")
    progress = y if rising else 1.2-y
    p10 = crossings(times, progress, 0.12, True, left, right)
    p50 = crossings(times, progress, 0.6, True, left, right)
    p90 = crossings(times, progress, 1.08, True, left, right)
    if len(source) != 1 or not all((p10, p50, p90)):
        raise ValueError("missing edge")
    assert p10[0] <= p50[0] <= p90[0]
    target = 1.2 if rising else 0.0
    error = abs(y-target)
    outside = np.flatnonzero(error > 0.024)
    if len(outside) and outside[-1] == len(times)-1:
        raise ValueError("incomplete settling")
    entry = left
    if len(outside):
        j = outside[-1]
        boundary = target + np.sign(y[j]-target)*0.024
        entry = times[j] + (boundary-y[j])*(times[j+1]-times[j])/(y[j+1]-y[j])
    entry = max(entry, source[0])
    if right-entry < dwell:
        raise ValueError("insufficient dwell")
    return (p50[0]-source[0])*1e12, (p90[0]-p10[0])*1e12, (entry-source[0])*1e12


def measure(wave, cfg, dut):
    data = np.loadtxt(wave, usecols=(0, 1, 2, 3, 8))
    t, vin, vout, signed_current, source_v = data.T
    a, b, end = (q*1e-12 for q in cfg["timing"][dut][:3])
    dwell = {"inverter":100, "access":200, "output_driver":2000}[dut]*1e-12
    edges = [edge_metrics(t,vin,vout,dut,a,b,True,dwell),
             edge_metrics(t,vin,vout,dut,b,end,False,dwell)]
    assert abs(max(e[0] for e in edges)-independent_delay(t,vin,vout,dut,a,b,end))<1e-7
    tw, current = window(t, -signed_current, a, end)
    _, voltage = window(t, source_v, a, end)
    return {"delay_ps":max(e[0] for e in edges),
            "transition_ps":max(e[1] for e in edges),
            "settling_ps":max(e[2] for e in edges),
            "peak_ma":independent_peak(t,signed_current,a,end),
            "energy_pj":float(np.trapz(current*voltage,tw)*1e12)}


def main():
    cfg = json.loads((RUN/"fixture_config.json").read_text())
    cases = json.loads((RUN/"diagnosis_config.json").read_text())["cases"]
    rows = []
    for case in cases:
        dut = case["dut"]
        correction = "10" if next(iter(case["interventions"])) == case["correction"] else "01"
        for label, corner in (("baseline", "00"), ("correction", correction)):
            folder = RUN/f"{case['id']}_{corner}"
            archived = json.loads((folder/"measurement.json").read_text())
            metrics = measure(folder/"spice/wave", cfg, dut)
            failed = []
            for metric, limit in cfg["limits"][dut].items():
                value = metrics[metric]
                assert abs(value-archived[metric]) < (0.02 if metric.endswith("_ps") else 1e-5)
                if value>limit:failed.append(metric)
                rows.append([case["id"],label,corner,metric,archived[metric],value,value-archived[metric],limit,value>limit])
            predicted = "FAIL" if failed else "PASS"
            assert predicted == archived["screen"], (case["id"],label,predicted,archived["screen"])
            print(case["id"],label,predicted,"violations",failed)
    with OUT.open("w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(["case","condition","factorial_corner","metric","archived_value","independent_value","delta","limit","violated"])
        writer.writerows(rows)
    print("screen_metric_rows",len(rows))


if __name__ == "__main__":
    main()
