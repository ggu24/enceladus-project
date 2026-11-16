"""Cycle 3 : stats V1+beta* (et V1 apparie si present) sur P3 L1 nominal 6,417 m/s, critere pre-enregistre (ANGLE.md)."""
import json, os, numpy as np
from scipy.stats import beta as B, binom
def wil(k, n, z=1.96):
    p = k/n; c = (p+z*z/(2*n))/(1+z*z/n); h = z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n); return round(float(c-h), 3), round(float(c+h), 3)
def cp90(k, n):   # Clopper-Pearson bilateral 90 % (bornes 5 %/95 %)
    return round(float(B.ppf(.05, k, n-k+1)) if k else 0.0, 4), round(float(B.ppf(.95, k+1, n-k)) if k < n else 1.0, 4)
crit = lambda d: d['ok'] and d['hmin_cont_m'] > 10
map_ok = lambda d: d['td']['landed'] and d['hmin_cont_m'] > 10 and d['rh_map_m'] < 100 and abs(d['td']['vz']) <= 1.5 and d['td']['vh'] <= 0.5 and d['fuel'] <= 274
nu36 = lambda d: any(r['j'] == 36 and (r['nu'] is None or r['nu'] > 1e-3) for r in d['trace'])
D = {}
for nm in ('BS_P3', 'V1_P3'):
    if os.path.exists(nm + '.jsonl'): D[nm] = {d['i']: d for d in map(json.loads, open(nm + '.jsonl'))}
for nm, R in D.items():
    ids = sorted(R); n = len(ids); f = np.array([R[i]['fuel'] for i in ids]); h = np.array([R[i]['hmin_cont_m'] for i in ids])
    k = sum(crit(R[i]) for i in ids); km = sum(map_ok(R[i]) for i in ids); kl = int((h < 10).sum())
    print(f"{nm} n={n} graines {ids[0]}-{ids[-1]} | succes vrai+hmin {k}/{n} Wilson95 {wil(k,n)} | carte+hmin {km}/{n} {wil(km,n)}")
    print(f"  ergols med/p95/max {np.median(f):.2f}/{np.percentile(f,95):.2f}/{f.max():.2f} kg, marge a 274 : {274-f.max():.2f} kg")
    print(f"  hmin min/med {h.min():.2f}/{np.median(h):.2f} m ; P(hmin<10) {kl}/{n} Wilson95 {wil(kl,n)} CP90 {cp90(kl,n)}")
    print(f"  nu36>1e-3 : {sum(nu36(R[i]) for i in ids)}/{n} ; nu_max>1e-3 : {sum(R[i]['nu_max']>1e-3 for i in ids)}")
    rv = [R[i]['td']['rh'] for i in ids]; rm = [R[i]['rh_map_m'] for i in ids]
    print(f"  rh vrai med/max {np.median(rv):.1f}/{max(rv):.1f} m (>=100 : {sum(r>=100 for r in rv)}) | rh carte med/max {np.median(rm):.1f}/{max(rm):.1f} m (>=100 : {sum(r>=100 for r in rm)})")
    print(f"  echecs critere : {[(i, R[i]['why'], R[i]['hmin_cont_m']) for i in ids if not crit(R[i])]}")
if len(D) == 2:
    a, b = D['BS_P3'], D['V1_P3']; ids = sorted(set(a) & set(b)); n = len(ids)
    x = sum(nu36(b[i]) and not nu36(a[i]) for i in ids); y = sum(nu36(a[i]) and not nu36(b[i]) for i in ids)
    print(f"apparie n={n} : nu36 V1 {sum(nu36(b[i]) for i in ids)} -> beta* {sum(nu36(a[i]) for i in ids)}, discordants V1 seul {x} / beta* seul {y}, p exact {min(1, 2*binom.cdf(min(x,y), x+y, .5)) if x+y else 1:.3f}")
    d = np.array([a[i]['fuel'] - b[i]['fuel'] for i in ids]); print(f"  ergols beta*-V1 : moy {d.mean():+.2f} kg, IC95 [{d.mean()-1.96*d.std(ddof=1)/np.sqrt(n):+.2f} ; {d.mean()+1.96*d.std(ddof=1)/np.sqrt(n):+.2f}]")
    print(f"  hmin V1/beta* par graine (<15 m d'un cote) : {[(i, b[i]['hmin_cont_m'], a[i]['hmin_cont_m']) for i in ids if min(a[i]['hmin_cont_m'], b[i]['hmin_cont_m'])<15]}")
    xs = sum(crit(b[i]) and not crit(a[i]) for i in ids); ys = sum(crit(a[i]) and not crit(b[i]) for i in ids); print(f"  critere : V1 seul {xs}, beta* seul {ys}")
