"""Apparie AIM1_L2.jsonl (aimmap=1) a experimentateur/FINAL_L2.jsonl (aimmap=0) : rh_map, rh vrai, hmin, ergols, NEES."""
import json, sys, numpy as np
from scipy.stats import wilcoxon
A = {json.loads(l)['i']: json.loads(l) for l in open(sys.argv[1])}
F = {json.loads(l)['i']: json.loads(l) for l in open(sys.argv[2])}
ids = sorted(set(A) & set(F)); print('n apparies', len(ids), ids[0], '-', ids[-1])
def g(D, k): return np.array([D[i][k] if k != 'rh' else D[i]['td']['rh'] for i in ids], float)
def prim(r): td = r['td']; return td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274 and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
for k in ('rh_map_m', 'rh', 'hmin_cont_m', 'fuel', 'bh_hat_m', 'bh_err_m', 'innov_max'):
    a, f = g(A, k), g(F, k); d = a - f
    try: p = wilcoxon(a, f).pvalue
    except Exception: p = np.nan
    print('%-12s aim0 med %.2f max %.2f | aim1 med %.2f max %.2f | diff moy %+.2f med %+.2f | aim1 meilleur %d/%d | Wilcoxon p=%.3g' % (k, np.median(f), f.max(), np.median(a), a.max(), d.mean(), np.median(d), (d < 0).sum(), len(d), p))
print('principal aim0 %d/%d ; aim1 %d/%d' % (sum(prim(F[i]) for i in ids), len(ids), sum(prim(A[i]) for i in ids), len(ids)))
print('site vrai <100 m : aim0 %d ; aim1 %d' % ((g(F, 'rh') < 100).sum(), (g(A, 'rh') < 100).sum()))
print('fb38 declenche aim1 :', sum(A[i].get('fb38') is not None for i in ids), '; exc :', sum('exc' in A[i] for i in ids))
print('corr(d rh_map, bh_hat aim0) = %.2f' % np.corrcoef(g(A, 'rh_map_m') - g(F, 'rh_map_m'), g(F, 'bh_hat_m'))[0, 1])
for i in ids: print(i, 'rh_map %.1f -> %.1f ; rh %.1f -> %.1f ; |b_h| %.1f ; bh_hat %.1f->%.1f ; hmin %.1f -> %.1f' % (F[i]['rh_map_m'], A[i]['rh_map_m'], F[i]['td']['rh'], A[i]['td']['rh'], F[i]['bmap_h_m'], F[i]['bh_hat_m'], A[i]['bh_hat_m'], F[i]['hmin_cont_m'], A[i]['hmin_cont_m']))
