"""Rebuild WP04 zero-origin charge surfaces from preserved AC data."""

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "results/runs/wp04_20261215T064240Z"
OUT = ROOT / "research_publication_v1/m02_charge_reconstruction.json"


def cumulative_trapezoids(values, axis, spacing):
    left = np.take(values, np.arange(values.shape[axis]-1), axis=axis)
    right = np.take(values, np.arange(1, values.shape[axis]), axis=axis)
    increments = (left + right) * (spacing / 2)
    cumulative = np.cumsum(increments, axis=axis)
    padshape = list(values.shape); padshape[axis] = 1
    return np.concatenate((np.zeros(padshape), cumulative), axis=axis)


def main():
    results = []
    for folder in sorted(RUN.iterdir()):
        if not folder.is_dir() or not (folder/"zero.txt").is_file():
            continue
        header = (folder/"zero.txt").open().readline().split()
        n, models, low, step = int(header[0]), int(header[1]), float(header[2]), float(header[3])
        axis = low + step*np.arange(n)
        zero = int(np.flatnonzero(abs(axis)<1e-12)[0])
        dc = np.loadtxt(folder/"dc.dat")[:, 1:].reshape(n, n, -1)
        gate = np.loadtxt(folder/"g.dat")[:, 1:].reshape(n, n, -1)/(2*np.pi*1e6)
        drain = np.loadtxt(folder/"d.dat")[:, 1:].reshape(n, n, -1)/(2*np.pi*1e6)
        saved = np.loadtxt(folder/"zero.txt",skiprows=1).reshape(n,n,-1)
        assert n == 26 and models == 14 and dc.shape[-1] == 3*models+3
        assert gate.shape == dc.shape == drain.shape and saved.shape[-1] == 2*dc.shape[-1]
        gate_int = cumulative_trapezoids(gate, 0, step)
        gate_int -= gate_int[zero:zero+1]
        drain_int = cumulative_trapezoids(drain, 1, step)
        drain_int -= drain_int[:, zero:zero+1]
        first = gate_int[:,zero:zero+1] + drain_int
        second = drain_int[zero:zero+1] + gate_int
        mean_charge = (first+second)/2
        row = {"corner_temperature":folder.name,"grid_n":n,"mos_geometries":models,
               "voltage_min_v":float(axis[0]),"voltage_max_v":float(axis[-1]),
               "grid_step_v":step,"ac_frequency_hz":1e6,
               "max_current_difference_a":float(np.max(abs(saved[:,:,0::2]-dc))),
               "max_charge_difference_c":float(np.max(abs(saved[:,:,1::2]-mean_charge))),
               "max_path_difference_fc":float(np.max(abs(first-second))*1e15),
               "max_origin_charge_c":float(np.max(abs(saved[zero,zero,1::2]))),
               "max_normal_quadrant_path_difference_fc":float(np.max(abs(first[zero:,zero:]-second[zero:,zero:]))*1e15)}
        results.append(row)
    OUT.write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))


if __name__ == "__main__":main()
