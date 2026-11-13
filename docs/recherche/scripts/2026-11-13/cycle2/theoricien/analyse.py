"""Agregation : selection du meilleur plan de chaque famille sur la graine 1, evaluation sur la graine 2 (sans biais de selection).
Familles : R-a = splice ; R-c = nadir0/* (bissection h_c) ; R-b = mid/* (DDTO) ; Opt = tous les plans.
Usage : python analyse.py  -> table.json + impression"""
import json, glob, collections
fam = {'R-a': lambda p: p == 'splice', 'R-c': lambda p: p.startswith('nadir0'), 'R-b': lambda p: p.startswith('mid'),
       'inspect': lambda p: p.startswith('tiltAB') or p.startswith('overA'), 'Opt': lambda p: True}
rows = []
for f1 in sorted(glob.glob('res_*_s1*.json')):
    f2 = f1.replace('_s1', '_s2')
    try: d1, d2 = json.load(open(f1)), json.load(open(f2))
    except FileNotFoundError: continue
    tag = f1[4:-5].replace('_s1', '')
    for e in sorted({o['eps'] for o in d1['out']}):
        o1 = {o['plan']: o for o in d1['out'] if o['eps'] == e}; o2 = {o['plan']: o for o in d2['out'] if o['eps'] == e}
        r = dict(regime=tag, eps=e, n=o2['splice']['n'])
        for k, fn in fam.items():
            best = max((p for p in o1 if fn(p)), key=lambda p: (o1[p]['succ'], -o1[p]['dv']))
            r[k] = round(o2[best]['succ'], 3); r[k + '_plan'] = best; r[k + '_kg'] = round(o2[best]['fuel_kg'], 2)
            r[k + '_in'] = round(o1[best]['succ'], 3)
        ref = max(r['R-a'], r['R-b'], r['R-c'])
        r['gain_pts'] = round(r['Opt'] - ref, 3); r['gain_rel'] = round((r['Opt'] - ref) / max(ref, 1e-9), 3)
        r['gain_in_pts'] = round(r['Opt_in'] - max(r['R-a_in'], r['R-b_in'], r['R-c_in']), 3)
        rows.append(r)
json.dump(rows, open('table.json', 'w'), indent=1)
for r in rows:
    print(f"{r['regime']:28s} eps={r['eps']:.3f} Ra={r['R-a']:.3f} Rb={r['R-b']:.3f}({r['R-b_plan']}) Rc={r['R-c']:.3f}({r['R-c_plan']}) "
          f"insp={r['inspect']:.3f}({r['inspect_plan']}) Opt={r['Opt']:.3f}({r['Opt_plan']},{r['Opt_kg']}kg) gain={r['gain_pts']:+.3f} [in {r['gain_in_pts']:+.3f}]")
