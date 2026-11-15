# Controle rho' = 0 (c = 0) a T0 plus eleve pour avoir des cas faisables. Derive de p18_target.py.
"""Balayage cible (N=8, enumeration 2^8 des signes) autour de la frontiere de faisabilite : c=0 (rho'=0) contre c>0 (rho'<0).
Reutilise p18_bench.solve. Usage : python p18_target.py"""
import json, itertools, numpy as np, sys, os
sys.argv = ['x']; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p18_bench.py')).read().split('out = []')[0]; exec(src)
for T0 in (600.0, 700.0, 800.0):
  c = 0.0
  if True:
    for v0 in np.linspace(-5, -35, 7):
        r = solve(8, 600.0, 10000.0, v0, c, 'relax')
        if r is None: continue
        best = None
        for sg in itertools.product((1, -1), repeat=8):
            q = solve(8, 600.0, 10000.0, v0, c, 'exact', np.array(sg))
            if q and (best is None or q['fuel'] < best['fuel']): best = q
        print(json.dumps(dict(c=c, T0=T0, v0=round(float(v0), 2), relax_fuel=round(r['fuel'], 4), relax_slack_max=round(r['slack_max'], 4),
              exact_best_fuel=None if best is None else round(best['fuel'], 4), gap_kg=None if best is None else round(best['fuel'] - r['fuel'], 4))), flush=True)
