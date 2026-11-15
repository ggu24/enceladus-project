"""Comparaison appariee d'un remede contre sa reference : python cmp2.py REMEDE.jsonl REF.jsonl"""
import json, sys, numpy as np
from scipy.stats import binomtest
def load(p): return {json.loads(l)['i']: json.loads(l) for l in open(p)}
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f'[{100*(c-h):.1f} ; {100*(c+h):.1f}]'
R, B = load(sys.argv[1]), load(sys.argv[2]); ids = sorted(set(R) & set(B)); n = len(ids)
for name, D in ((sys.argv[1], R), (sys.argv[2], B)):
    k = sum(D[i]['ok'] for i in ids); f = np.array([D[i]['fuel'] for i in ids]); rh = np.array([D[i]['td']['rh'] for i in ids if D[i]['td']['landed']])
    g = np.array([D[i]['gate_err_m'] for i in ids]); vz = np.array([abs(D[i]['td']['vz']) for i in ids if D[i]['td']['landed']])
    modes = {}
    for i in ids:
        for w in D[i]['why']: modes[w] = modes.get(w, 0) + 1
    print(f'{name}: {k}/{n} = {100*k/n:.1f} % Wilson {wilson(k,n)} | ergols med {np.median(f):.1f} p95 {np.percentile(f,95):.1f} max {f.max():.1f} | porte med {np.median(g):.1f} max {g.max():.1f} m | rh contact med {np.median(rh):.1f} max {rh.max():.1f} m | |vz| max {vz.max():.2f} | replis {sum(D[i].get("n_fallback",0) for i in ids)} | modes {modes}')
b = sum(B[i]['ok'] and not R[i]['ok'] for i in ids); c = sum(R[i]['ok'] and not B[i]['ok'] for i in ids)
print(f'apparie n={n} : remede gagne {c}, perd {b}, McNemar exact p = {binomtest(min(b,c), b+c, .5).pvalue if b+c else 1:.4f}')
df = [R[i]['fuel'] - B[i]['fuel'] for i in ids if R[i]['ok'] and B[i]['ok']]
print(f'ergols apparies (succes des deux) remede - ref : med {np.median(df):+.2f} kg, min {min(df):+.2f}, max {max(df):+.2f} (n={len(df)})')
for i in ids:
    if not R[i]['ok']: print('  ECHEC remede', i, R[i]['why'], 'porte', R[i]['gate_err_m'], 'nu', round(R[i]['nu_max'], 4), 'replis', R[i].get('n_fallback'), 'hmin', R[i]['hmin_cont_m'], 'td', {k: R[i]['td'][k] for k in ('vz','vh','rh')})
