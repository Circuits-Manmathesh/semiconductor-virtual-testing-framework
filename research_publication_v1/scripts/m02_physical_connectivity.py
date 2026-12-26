"""Read-only schematic/LVS/PEX/protection terminal cross-check."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
WP03=ROOT/'results/runs/wp03_20261214T140751_928322729Z'
WP03C=ROOT/'results/runs/wp03c_20261214T153000Z'
OUT=ROOT/'research_publication_v1/m02_physical_connectivity.json'

def devices(path):
    logical=[]
    for line in path.read_text().splitlines():
        if not line or line[0].upper() not in ('X','M') or line.startswith(('.','*')):continue
        t=line.split()
        if len(t)<6 or 'sg13_lv_' not in t[5]:continue
        width=re.search(r'(?i)\bw=([\d.]+)u\b',line)
        ng=re.search(r'(?i)\bng=(\d+)\b',line)
        assert width
        logical.append(dict(pins=t[1:5],kind=t[5],width=float(width[1]),fingers=int(ng[1]) if ng else 1))
    return logical

def canonical(dev,mapping):
    d,g,s,b=[mapping.get(x,x) for x in dev['pins']]
    return (dev['kind'],g,b,tuple(sorted((d,s))))

def main():
    cases=[]
    selected={
      'inverter':(ROOT/'design/inverter/spice/inverter.spice',
                  WP03/'core_selected/inverter/lvs/inverter_extracted.cir',{}),
      'output_driver':(ROOT/'design/output_driver/spice/output_driver.spice',
                  WP03/'core_selected/output_driver/lvs_cdl/output_driver_extracted.cir',
                  {'\\$5':'N1','\\$4':'N2','\\$2':'N3'})}
    for name,(source,extracted,mapping) in selected.items():
        a=devices(source); b=devices(extracted)
        assert len(a)==len(b)==(2 if name=='inverter' else 8),(name,len(a),len(b))
        a_by={canonical(x,{}):x for x in a}; b_by={canonical(x,mapping):x for x in b}
        assert set(a_by)==set(b_by),(name,set(a_by)^set(b_by))
        width_deltas=[]
        for key in a_by:
            schematic=a_by[key]; layout=b_by[key]
            delta=schematic['width']-layout['width']
            assert abs(delta)<=.011,(name,key,delta)
            width_deltas.append(abs(delta))
        # Verify PEX finger inventory and electrical terminal identity.
        pex=ROOT/f'design/wp03/cores/{name}/{name}_rc.spice'
        records=[line.split() for line in pex.read_text().splitlines() if line.startswith('X') and 'sg13_lv_' in line]
        assert len(records)==sum(x['fingers'] for x in a)
        ports=re.search(r'(?im)^\.subckt\s+\S+\s+(.+)$',pex.read_text())
        assert ports and set(ports[1].split())=={'VIN','VOUT','VDD','VSS'}
        cases.append(dict(dut=name,schematic_devices=len(a),lvs_devices=len(b),
                          pex_finger_records=len(records),maximum_printed_width_difference_um=max(width_deltas),
                          source=str(source.relative_to(ROOT)),lvs=str(extracted.relative_to(ROOT)),
                          pex=str(pex.relative_to(ROOT)),status='CONNECTIVITY_MATCH_WITH_WIDTH_ROUNDING'))
    mapping=json.loads((WP03C/'reconciled/mapping.json').read_text())
    hybrid=(WP03C/'reconciled/research_testchip_hybrid.spice').read_text()
    probe_lines={line.split()[0]:line.split() for line in hybrid.splitlines() if line.startswith('Xp03c_')}
    assert len(mapping['devices'])==len(probe_lines)==8
    locations=[];terms=[]
    for device in mapping['devices']:
        t=device['terminals'];line=probe_lines['X'+device['id']]
        assert line[1:4]==[t[p]['spice_node'] for p in ('VDD','PAD','VSS')]
        assert line[4]==device['model'] and line[5]=='m=1'
        assert len({t[p]['dc_net'] for p in ('VDD','PAD','VSS')})==3
        for p in ('VDD','PAD','VSS'):
            assert t[p]['dc_net'] in mapping['primary_ports']
            assert t[p]['location_error_nm']<=5
            locations.append(t[p]['location_error_nm']);terms.append(t[p]['spice_node'])
    assert len(terms)==len(set(terms))==24
    result=dict(cores=cases,protection=dict(devices=8,terminal_records=24,
                max_probe_location_error_nm=max(locations),
                source=str((WP03C/'reconciled/mapping.json').relative_to(ROOT)),
                hybrid=str((WP03C/'reconciled/research_testchip_hybrid.spice').relative_to(ROOT))),
                scope='Independent netlist graph comparison plus archived LVS and probe mapping; no fresh layout extraction or field-solver validation')
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
