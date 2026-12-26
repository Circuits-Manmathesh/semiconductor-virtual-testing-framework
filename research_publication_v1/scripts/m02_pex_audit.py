"""Independent resistor-path and small-signal arithmetic audit of WP03C."""

import json
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import splu

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "results/runs/wp03c_20261214T153000Z"
OUT = ROOT / "research_publication_v1/m02_pex_reconciliation.json"


def main():
    mapping = json.loads((RUN / "reconciled/mapping.json").read_text())
    reference = json.loads((RUN / "reconciled/terminal_resistance.json").read_text())
    netlist = (RUN / "reconciled/research_testchip_hybrid.spice").read_text().splitlines()
    resistors = []
    nodes = set()
    devices = []
    for line in netlist:
        fields = line.split()
        if not fields:
            continue
        if line.startswith("R"):
            _, a, b, value = fields[:4]
            value = float(value)
            assert value > 0 and np.isfinite(value)
            resistors.append((a, b, value))
            nodes.update((a, b))
        elif line.startswith("X") and fields[-2].startswith("diode"):
            devices.append(fields)
    terminals = [(device["id"], pin, item["spice_node"], item["dc_net"])
                 for device in mapping["devices"]
                 for pin, item in device["terminals"].items()]
    assert len(terminals) == 24 and len(mapping["devices"]) == 8
    assert all(a in nodes and b in nodes for _, _, a, b in terminals)
    names = sorted(nodes)
    index = {name: i for i, name in enumerate(names)}
    ii, jj, vv = [], [], []
    for a, b, resistance in resistors:
        i, j, conductance = index[a], index[b], 1 / resistance
        ii.extend((i, j, i, j)); jj.extend((i, j, j, i))
        vv.extend((conductance, conductance, -conductance, -conductance))
    n = len(names)
    lap = coo_matrix((vv, (ii, jj)), shape=(n, n)).tocsr()
    adjacency = lap.copy()
    adjacency.data[:] = 1
    _, component = connected_components(adjacency, directed=False)
    observed = {(row["device"], row["terminal"]): row["effective_resistance_ohm"]
                for row in reference["terminals"]}
    computed = {}
    for port in sorted(set(port for _, _, _, port in terminals)):
        source = index[port]
        active = np.flatnonzero(component == component[source])
        retained = active[active != source]
        local = {global_index: k for k, global_index in enumerate(retained)}
        factor = splu(lap[retained][:, retained].tocsc())
        for device, pin, node, target_port in terminals:
            if target_port != port:
                continue
            target = index[node]
            assert component[target] == component[source]
            current = np.zeros(len(retained)); current[local[target]] = 1.0
            voltage = factor.solve(current)
            computed[(device, pin)] = float(voltage[local[target]])
    deltas = {f"{device}:{pin}": computed[(device, pin)] - original
              for (device, pin), original in observed.items()}
    assert len(deltas) == 24
    max_delta = max(abs(v) for v in deltas.values())

    cap = json.loads((RUN / "capacitance/results.json").read_text())
    cap_rows = []
    for row in cap["rows"]:
        bias = row["pad_bias_v"]
        def raw(kind):
            line = (RUN / f"capacitance/{kind}_{bias:g}/admittance.dat").read_text().splitlines()[0].split()
            frequency, signed_imaginary_current = map(float, line[:2])
            return -signed_imaginary_current / (2 * np.pi * frequency) * 1e15
        pair, hybrid, bare = (raw(kind) for kind in ("model_pair", "hybrid", "bare_diagnostic"))
        cap_rows.append({"bias_v": bias, "pair_ff": pair,
                         "hybrid_minus_bare_ff": hybrid-bare,
                         "reported_pair_ff": row["model_pair_ff"],
                         "reported_incremental_ff": row["extracted_incremental_ff"]})
    report = {"resistor_count": len(resistors), "mapped_protection_devices": len(mapping["devices"]),
              "terminal_count": len(deltas), "resistance_min_ohm": min(computed.values()),
              "resistance_max_ohm": max(computed.values()),
              "max_resistance_difference_ohm": max_delta,
              "mapping_capacitance_element_delta_f": mapping["probed_magic_capacitance"]["element_sum_f"]-
                                                     mapping["original_magic_capacitance"]["element_sum_f"],
              "capacitance_rows": cap_rows,
              "limitations": "Arithmetic and resistor topology only; does not calibrate Magic capacitance or PDK junction models."}
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
