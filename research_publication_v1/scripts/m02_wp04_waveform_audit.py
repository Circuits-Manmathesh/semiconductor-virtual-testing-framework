"""Independent six-metric WP04 waveform audit; never starts a simulator."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "results/runs/wp04_20261215T064240Z"
EVIDENCE = ROOT / 'results/reference_evidence/wp04_waveforms'
INDEX = {r['case']:r for r in csv.DictReader((EVIDENCE/'index.csv').open())}
OUT = ROOT / "research_publication_v1"
METRICS = ("output_rms_over_supply_pct", "delay_pct", "transition_pct",
           "settling_pct", "energy_pct", "peak_pct")


def window(t, left, right, *channels):
    assert t[0] <= left < right <= t[-1] + 1e-16
    points = np.r_[left, t[(t > left) & (t < right)], right]
    return (points, *(np.interp(points, t, channel) for channel in channels))


def cross(t, y, threshold, rising):
    z = (y-threshold) * (1 if rising else -1)
    indices = np.flatnonzero((z[:-1] < 0) & (z[1:] >= 0))
    return t[indices] - z[indices]*(t[indices+1]-t[indices])/(z[indices+1]-z[indices])


def edge(t, vin, vout, vdd, left, right, rising_input, inverted, dwell):
    t, vin, vout = window(t, left, right, vin, vout)
    trigger = cross(t, vin, vdd/2, rising_input)
    if len(trigger) != 1:
        return {"status":"missing_or_ambiguous_input"}
    output_rising = rising_input != inverted
    progress = vout/vdd if output_rising else 1-vout/vdd
    q10, q50, q90 = (cross(t, progress, q, True) for q in (.1,.5,.9))
    result = {"status":"incomplete_transition"}
    if len(q50): result["delay"] = float((q50[0]-trigger[0])*1e12)
    if not all((len(q10),len(q50),len(q90))) or not q10[0] <= q50[0] <= q90[0]:
        return result
    result["transition"] = float((q90[0]-q10[0])*1e12)
    target = vdd if output_rising else 0.
    err = abs(vout-target)
    outside = np.flatnonzero(err > .02*vdd)
    if len(outside) and outside[-1] == len(t)-1:
        result["status"] = "outside_settling_band"
        return result
    entry = left
    if len(outside):
        j = outside[-1]
        boundary = target + np.sign(vout[j]-target)*.02*vdd
        entry = t[j]+(boundary-vout[j])*(t[j+1]-t[j])/(vout[j+1]-vout[j])
    entry = max(entry,trigger[0])
    if right-entry < dwell:
        result["status"] = "insufficient_settling_observation"
        return result
    result.update(status="ok",settling=float((entry-trigger[0])*1e12))
    return result


def measure(a, case):
    t,vin,vout,current = a[:,:4].T
    stop=case['stop']*1e-12
    assert abs(t[-1]-stop)<1e-16
    t[-1]=stop
    assert np.isfinite(a).all() and np.all(np.diff(t)>0)
    vdd=case['v']; start=case['start']*1e-12;turn=case['turn']*1e-12
    dwell=(200 if case['pad'] else (100 if case['dut']=='inverter' else 2000))*1e-12
    edges=[edge(t,vin,vout,vdd,start,turn,True,case['dut']=='inverter',dwell),
           edge(t,vin,vout,vdd,turn,stop,False,case['dut']=='inverter',dwell)]
    ordered=edges if case['dut']=='inverter' else edges[::-1]
    status='/'.join(e['status'] for e in ordered)
    x,i=window(t,start,stop,current)
    result=dict(status=status,peak=float(max(0,i.max())*1e3),energy=float(vdd*np.trapz(i,x)*1e15))
    for key in ('delay','transition','settling'):
        if all(key in e for e in edges): result[key]=max(e[key] for e in edges)
    return result


def main():
    cases=json.loads((RUN/'cases.json').read_text())
    original={(r['id'],int(r['level'])):r for r in csv.DictReader((RUN/'reports/accuracy.csv').open())}
    output=[]; max_delta=defaultdict(float); partitions=defaultdict(Counter)
    for case in cases:
        path=ROOT/INDEX[case['id']]['spice']
        ref=np.loadtxt(path,usecols=(0,1,2,4 if case['pad'] else 3))
        ref[:,3]*=-1
        reference=measure(ref,case)
        for level in (1,2,3):
            archived=original[(case['id'],level)]
            twin=np.loadtxt(ROOT/INDEX[case['id']][f'M{level}'],usecols=(0,1,2,3))
            got=measure(twin,case)
            if got['status'] != archived['status']:
                raise AssertionError((case['id'],level,got['status'],archived['status']))
            t=twin[:,0]
            delta=(twin[:,2]-np.interp(t,ref[:,0],ref[:,2]))/case['v']
            values=dict(output_rms_over_supply_pct=100*float(np.sqrt(np.trapz(delta**2,t)/t[-1])))
            for key in ('delay','transition','settling','energy','peak'):
                if key in got and key in reference and reference[key]:
                    values[key+'_pct']=100*abs(got[key]/reference[key]-1)
            row=dict(case=case['id'],group=case['group'],level=level,status=got['status'])
            passed=got['status']=='ok/ok'
            for key in METRICS:
                value=values.get(key)
                stored=float(archived[key]) if archived[key] else None
                if (value is None)!=(stored is None):
                    raise AssertionError((case['id'],level,key,value,stored))
                if value is not None:
                    error=abs(value-stored)
                    max_delta[key]=max(max_delta[key],error)
                    if error>1e-7:raise AssertionError((case['id'],level,key,value,stored))
                row[key]=value
                passed &= value is not None and value<=5
            row['six_metric_pass']=bool(passed)
            partitions[(case['group'],level)]["total"]+=1
            partitions[(case['group'],level)]["all_six_pass"]+=bool(passed)
            partitions[(case['group'],level)]["incomplete"]+=got['status']!='ok/ok'
            output.append(row)
    with (OUT/'m02_wp04_waveform_metrics.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=output[0].keys());writer.writeheader();writer.writerows(output)
    report=dict(cases=len(cases),comparisons=len(output),max_absolute_percentage_point_delta=dict(max_delta),
                by_partition_level={f'{g}_M{l}':dict(v) for (g,l),v in sorted(partitions.items())},
                source='archived WP04 reference and M1-M3 waveforms; no simulation run')
    (OUT/'m02_wp04_waveform_summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
