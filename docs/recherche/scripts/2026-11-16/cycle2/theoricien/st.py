"""Stats P3 vs L2 (graines 40-59), critere pre-enregistre : ok ET h_min > 10 m ; precision site vrai et repere carte."""
import json, sys, numpy as np
from scipy.stats import binom
R = '/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/reviewer/'
def wil(k, n, z=1.96):
    p = k/n; c = (p+z*z/(2*n))/(1+z*z/n); h = z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n); return round(c-h, 3), round(c+h, 3)
P = {d['i']: d for d in map(json.loads, open('V1map_P3.jsonl'))}; L = {d['i']: d for d in map(json.loads, open(R + 'V1map_L2.jsonl'))}
ids = sorted(set(P) & set(L))
crit = lambda d: d['ok'] and d['hmin_cont_m'] > 10
map_ok = lambda d: d['td']['landed'] and d['hmin_cont_m'] > 10 and d.get('rh_map_m', 1e9) < 100 and abs(d['td']['vz']) <= 1.5 and d['td']['vh'] <= 0.5 and d['fuel'] <= 274
for nm, D in (('P3', P), ('L2', L)):
    k = sum(crit(D[i]) for i in ids); km = sum(map_ok(D[i]) for i in ids)
    print(nm, f'n={len(ids)} succes vrai+hmin {k} {wil(k,len(ids))} | carte+hmin {km} {wil(km,len(ids))} | hmin min {min(D[i]["hmin_cont_m"] for i in ids):.1f} m | '
          f'rh vrai med/max {np.median([D[i]["td"]["rh"] for i in ids]):.1f}/{max(D[i]["td"]["rh"] for i in ids):.1f} | rh carte med/max {np.median([D[i].get("rh_map_m",np.nan) for i in ids]):.1f}/{max(D[i].get("rh_map_m",np.nan) for i in ids):.1f} | '
          f'ergols med/max {np.median([D[i]["fuel"] for i in ids]):.1f}/{max(D[i]["fuel"] for i in ids):.1f} | echecs {[(i, D[i]["why"], round(D[i]["hmin_cont_m"],1)) for i in ids if not crit(D[i])]}')
b = sum(crit(L[i]) and not crit(P[i]) for i in ids); c = sum(crit(P[i]) and not crit(L[i]) for i in ids)
print('McNemar L2 seul', b, 'P3 seul', c, 'p', min(1, 2*binom.cdf(min(b, c), b+c, .5)) if b+c else 1)
nu = {}
for i in ids:
    for r in P[i]['trace']: nu[r['j']] = nu.get(r['j'], 0) + (r['nu'] is None or r['nu'] > 1e-3)
print('P3 nu>1e-3 par noeud', {j: c for j, c in nu.items() if c})
