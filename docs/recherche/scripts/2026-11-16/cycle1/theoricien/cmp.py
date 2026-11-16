"""Comparaison appariee V1 / VB : succes, Wilson 95 %, McNemar exact, ergols, ecart au contact, nu>1e-3 par noeud. Usage : python cmp.py A.jsonl B.jsonl"""
import sys, json, numpy as np, collections
from scipy.stats import binom
ld = lambda f: {d['i']: d for d in map(json.loads, open(f))}
A, B = ld(sys.argv[1]), ld(sys.argv[2]); ids = sorted(set(A) & set(B))
def wil(k, n, z=1.96):
    p = k / n; c = (p + z*z/(2*n)) / (1 + z*z/n); h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n); return c - h, c + h
for nm, D in ((sys.argv[1], A), (sys.argv[2], B)):
    k = sum(D[i]['ok'] for i in ids); lo, hi = wil(k, len(ids))
    nu = collections.Counter(); 
    for i in ids:
        for r in D[i]['trace']: nu[r['j']] += (r['nu'] is None or r['nu'] > 1e-3)
    rh = np.array([D[i]['td']['rh'] for i in ids]); fu = np.array([D[i]['fuel'] for i in ids])
    print(f'{nm}: {k}/{len(ids)} Wilson [{lo:.3f}, {hi:.3f}] | ergols moy {fu.mean():.2f} kg (max {fu.max():.2f}) | ecart contact med {np.median(rh):.1f} m, p95 {np.quantile(rh,.95):.1f}, max {rh.max():.1f} m'
          f' | echecs {[ (i, D[i]["why"]) for i in ids if not D[i]["ok"]]} | nu>1e-3 par noeud {dict(sorted((j,c) for j,c in nu.items() if c))} | n_fallback {sum(D[i]["n_fallback"] for i in ids)}')
b = sum(A[i]['ok'] and not B[i]['ok'] for i in ids); c = sum(B[i]['ok'] and not A[i]['ok'] for i in ids)
p = min(1.0, 2 * binom.cdf(min(b, c), b + c, 0.5)) if b + c else 1.0
df = np.array([B[i]['fuel'] - A[i]['fuel'] for i in ids]); dr = np.array([B[i]['td']['rh'] - A[i]['td']['rh'] for i in ids])
print(f'McNemar exact : A seul ok = {b}, B seul ok = {c}, p = {p:.3f}')
print(f'ergols B - A : moy {df.mean():+.3f} kg, ET {df.std(ddof=1):.3f}, IC95 [{df.mean()-1.96*df.std(ddof=1)/np.sqrt(len(df)):+.3f}, {df.mean()+1.96*df.std(ddof=1)/np.sqrt(len(df)):+.3f}]')
print(f'ecart contact B - A : med {np.median(dr):+.2f} m, moy {dr.mean():+.2f} m')
