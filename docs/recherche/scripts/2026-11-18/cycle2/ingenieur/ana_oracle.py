"""Analyse de ORACLE_930_959.jsonl (+ A optionnel : jsonl de mc_final.py sur les memes graines). IC 90 % t de Student bilateral."""
import json, sys, numpy as np
from scipy import stats
R = [json.loads(l) for l in open(sys.argv[1])]
A = {}
if len(sys.argv) > 2:
    for l in open(sys.argv[2]):
        r = json.loads(l)
        if 'exc' in r: continue
        td = r['td']; p = td.get('landed') and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100 and r['fuel'] <= 274
        A[r['i']] = (r['fuel'], bool(p))
def ic(x):
    x = np.asarray(x, float); n = len(x); m = x.mean(); h = stats.t.ppf(0.95, n - 1) * x.std(ddof=1) / np.sqrt(n); return '%.2f [%.2f ; %.2f] (n=%d, mediane %.2f, min %.2f, max %.2f)' % (m, m - h, m + h, n, np.median(x), x.min(), x.max())
ok = [r for r in R if r['oracle'] is not None]
print('graines', len(R), 'K pose (principal)', sum(r['K']['P'] for r in R), 'oracle defini', len(ok))
print('K-oracle - K (kg) :', ic([r['oracle']['fuel'] - r['K']['fuel'] for r in ok]))
print('retard oracle d (s) :', ic([r['d_oracle'] for r in ok]))
print('t_ign K (s) moy %.1f ; t_ign oracle moy %.1f' % (np.mean([r['t_ign_K'] for r in ok]), np.mean([r['t_ign_K'] + r['d_oracle'] for r in ok])))
mg = [r['oracle']['marge_recov_s'] for r in ok]; mv = [m for m in mg if m is not None]
print('marge de reprise a l oracle (s) : sans reprise %d ; min %.1f moy %.1f' % (len(mg) - len(mv), min(mv), np.mean(mv)))
print('K fige 930-959 : ergols', ic([r['K']['fuel'] for r in R]), '; oracle :', ic([r['oracle']['fuel'] for r in ok]))
print('n_noroot K moy %.1f, >0 : %d' % (np.mean([r['K']['n_noroot'] for r in R]), sum(r['K']['n_noroot'] > 0 for r in R)))
print('premier echec : d =', [max(x['d'] for x in r['runs']) for r in ok])
if A:
    pa = [r for r in ok if r['i'] in A and A[r['i']][1]]
    print('A pose', sum(v[1] for v in A.values()), '/', len(A))
    print('K - A (kg)        :', ic([r['K']['fuel'] - A[r['i']][0] for r in pa if r['K']['P']]))
    print('K-oracle - A (kg) :', ic([r['oracle']['fuel'] - A[r['i']][0] for r in pa]))
