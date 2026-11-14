"""Comparaison appariee (memes graines) des MC du Reviewer (cycle 1, 14 nov.) avec la reference mcB_beta3 / mcB_dispAknow_beta3 du 13."""
import json, sys, numpy as np
REF = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-13/cycle5/reviewer/'
def load(f): return {r['i']: r for r in map(json.loads, open(f)) if r}
def wil(k, n, z=1.96):
    p = k / n; c = (p + z*z/(2*n)) / (1 + z*z/n); h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n); return 100*(c-h), 100*(c+h)
sets = {'B_ref(13 nov)': REF+'mcB_beta3.jsonl', 'B_dispB_navA(13 nov)': REF+'mcB_dispAknow_beta3.jsonl'}
for a in sys.argv[1:]: sets[a.split('/')[-1]] = a
D = {k: load(v) for k, v in sets.items()}
common = sorted(set.intersection(*[set(d) for d in D.values()]))
print('tirages communs (apparies) :', len(common), common[:5], '...')
for k, d in D.items():
    for lab, ids in (('tous', sorted(d)), ('communs', common)):
        R = [d[i] for i in ids]; n = len(R)
        if n == 0: continue
        ok = np.array([r['ok'] for r in R]); mr = np.array([r['miss_r_m'] for r in R]); mv = np.array([r['miss_v_ms'] for r in R]); hm = np.array([r['hmin_m'] for r in R])
        ok_ns = (mr < 100) & (mv < 1)
        lo, hi = wil(ok.sum(), n)
        print(f"{k:28s} {lab:7s} n={n:3d} succes={100*ok.mean():5.1f}% [{lo:.0f}-{hi:.0f}]  sans_surface={100*ok_ns.mean():5.1f}%  "
              f"echec r={int((mr>=100).sum())} v={int((mv>=1).sum())} surf={int((hm<=-10).sum())}  miss_r p50={np.median(mr):.1f} m  miss_v p50={np.median(mv):.3f}  hmin p50={np.median(hm):.1f}  cpu={np.mean([r['cpu'] for r in R]):.1f}s  nu p50={np.median([r['nu_max'] for r in R]):.2e}")
