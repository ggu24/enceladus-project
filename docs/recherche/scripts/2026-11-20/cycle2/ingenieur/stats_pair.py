"""[Ingenieur 20 nov. c1] Statistiques appariees (PLAN_Q1.txt / PLAN_C2.txt). Definitions contact/crash/principal = stats_a2p.py du 19 nov.
Usage : python stats_pair.py LAB1=f1.jsonl LAB2=f2.jsonl ... -- A:B C:D (paires a comparer, A - B)"""
import json, sys, numpy as np
from scipy import stats
a = sys.argv[1:]; k_ = a.index('--'); FILES = dict(x.split('=', 1) for x in a[:k_]); PAIRS = [x.split(':') for x in a[k_ + 1:]]
R = {c: {r['i']: r for r in map(json.loads, open(f)) if 'i' in r} for c, f in FILES.items()}
def cp(k, n, al=0.10):
    lo = stats.beta.ppf(al / 2, k, n - k + 1) if k > 0 else 0.0; hi = stats.beta.ppf(1 - al / 2, k + 1, n - k) if k < n else 1.0; return lo, hi
def contact(r):
    if 'exc' in r: return False
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def iscrash(r):
    if 'exc' in r: return True
    td = r['td']; return bool((not td['landed']) or r['hmin_cont_m'] <= 0 or abs(td['vz']) > 1.5 or td['vh'] > 0.5)
def prin(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site_(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
for c, S in R.items():
    v = list(S.values()); n = len(v)
    if not n: print(c, 'vide'); continue
    k = sum(prin(r) for r in v); crash = [r['i'] for r in v if iscrash(r)]; fb = [r['i'] for r in v if r.get('fb38')]
    fail = [(r['i'], round(r['hmin_cont_m'], 1), round(r['rh_map_m'], 1)) for r in v if not prin(r)]
    hc = [r['hmin_cont_m'] for r in v]
    gd = {key: sum(r['gd'].get(key, 0) for r in v) for key in ('n_check', 'n_bad', 'a', 'a2', 'b', 'b_ref', 'c')}
    print(f"{c} n={n} ids {min(S)}-{max(S)} : principal {k}/{n} CP90 bilat [{cp(k,n)[0]:.3f} ; {cp(k,n)[1]:.3f}] ; echecs {fail} ; site vrai {sum(site_(r) for r in v)}/{n} ; crash {len(crash)} {crash} ; filet {len(fb)} {fb}")
    print(f"   h_min continu : min {min(hc):.1f} m (graine {v[int(np.argmin(hc))]['i']}), mediane {np.median(hc):.1f} m ; ergols moyenne {np.mean([r['fuel'] for r in v]):.2f} kg ; nu_max max {max(r['nu_max'] for r in v):.2g} ; garde-fou {gd}"
          + (f" ; dh_final moy {np.mean([r['dh_final'] for r in v]):.5f}" if v[0].get('dhat') else '') + (f" ; dpl_final moy {np.mean([r['dpl_final'] for r in v]):.5f} min {min(r['dpl_final'] for r in v):.5f} max {max(r['dpl_final'] for r in v):.5f}" if 'dpl_final' in v[0] else '')
          + (f" ; n_scvx_replan total {sum(r.get('n_scvx_replan', 0) for r in v)}" if v[0].get('dhat') else ''))
def ic(x):
    x = np.asarray(x, float); m = x.mean(); s = x.std(ddof=1) / np.sqrt(len(x)); q = stats.t.ppf(0.95, len(x) - 1); return m, m - q * s, m + q * s
for A, B in PAIRS:
    ids = sorted(set(R[A]) & set(R[B]))
    if len(ids) < 2: print(A, '-', B, 'pas assez de paires'); continue
    f = ic([R[A][i]['fuel'] - R[B][i]['fuel'] for i in ids]); h = ic([R[A][i]['hmin_cont_m'] - R[B][i]['hmin_cont_m'] for i in ids])
    xx = [R[A][i]['fuel'] - R[B][i]['fuel'] for i in ids if not R[A][i].get('fb38') and not R[B][i].get('fb38')]
    pa = [prin(R[A][i]) for i in ids]; pb = [prin(R[B][i]) for i in ids]
    b10 = sum(x and not y for x, y in zip(pa, pb)); b01 = sum(y and not x for x, y in zip(pa, pb))
    p = stats.binomtest(b10, b10 + b01, 0.5).pvalue if b10 + b01 else 1.0
    hd = [R[A][i]['hmin_cont_m'] - R[B][i]['hmin_cont_m'] for i in ids]
    print(f"{A} - {B} : n={len(ids)} ergols {f[0]:+.2f} kg IC t 90 % [{f[1]:+.2f} ; {f[2]:+.2f}] (hors filet n={len(xx)} {np.mean(xx):+.2f}) ; h_min {h[0]:+.1f} m IC t 90 % [{h[1]:+.1f} ; {h[2]:+.1f}], mediane {np.median(hd):+.1f}, >0 : {sum(d > 0 for d in hd)}/{len(hd)} ; "
          f"principal discordances A seul {b10}, B seul {b01}, McNemar exact p={p:.3g}")
