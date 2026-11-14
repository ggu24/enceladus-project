"""Critique c2 : nombre de noeuds relaches et ecart relaxe / exact (u >= 0, majorant de l'ecart vrai ; enumeration 2^8 pour N = 8) en fonction de N,
cas c = 0 (rho' = 0), T0 = 600 N, v0 = -10 et -5 m/s (ecarts 5,28 et 0,57 kg a N = 8 dans p18_c0.jsonl)."""
import json, itertools, numpy as np, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p18_bench.py')).read().split('out = []')[0]; exec(src)
T0 = 600.0
for v0 in (-10.0, -5.0):
    for N in (8, 16, 32, 64):
        r = solve(N, 600.0, 10000.0, v0, 0.0, 'relax'); e = solve(N, 600.0, 10000.0, v0, 0.0, 'exact')
        print(json.dumps(dict(v0=v0, N=N, relax_fuel=None if r is None else round(r['fuel'], 3), n_slack=None if r is None else r['n_slack'],
                              slack_max=None if r is None else round(r['slack_max'], 3), exact_upos_fuel=None if e is None else round(e['fuel'], 3),
                              gap_upos_kg=None if (r is None or e is None) else round(e['fuel'] - r['fuel'], 3))), flush=True)
