"""Succes (critere Reviewer et critere Orbilander |vz|<2, vh<0,5 m/s), Wilson 95 %, temps de replanification. Usage : python stats.py f1.jsonl ..."""
import sys, json, math, numpy as np
def wil(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(c - h, 2), round(c + h, 2)
for f in sys.argv[1:]:
    R = [json.loads(l) for l in open(f) if l.startswith('{"gate')]
    k = sum(r['ok'] for r in R); n = len(R)
    ko = sum(1 for r in R if r['td'] and r['td']['landed'] and r['hmin_cont_m'] > 0 and abs(r['td']['vz']) < 2 and r['td']['vh'] < 0.5 and r['td']['rh'] < 100 and r['fuel'] <= 274)
    tr = [r.get('t_replan_med_s') for r in R if r.get('t_replan_med_s') is not None]; trm = [r.get('t_replan_max_s') for r in R if r.get('t_replan_max_s') is not None]
    print(f.split('/')[-1], f'{k}/{n}', wil(k, n), f'Orbilander {ko}/{n}', 'fuel med/max', round(float(np.median([r['fuel'] for r in R])), 2) if R else None, max([r['fuel'] for r in R]) if R else None,
          'nu_max med', f"{np.median([r['nu_max'] for r in R]):.1e}" if R else None, 'replan med/max [s]', round(float(np.median(tr)), 3) if tr else None, max(trm) if trm else None,
          'echecs', [r['why'] for r in R if not r['ok']])
