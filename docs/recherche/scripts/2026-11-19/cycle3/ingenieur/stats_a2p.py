"""[Ingenieur 19 nov. c3] Statistiques du MC A'' (PLAN.txt). Usage : python stats_a2p.py <dossier des jsonl>"""
import json, sys, numpy as np
from scipy import stats
D = sys.argv[1]
DT = dict(P1=0.02, P2=0.02, P3=0.0, P4=0.0, P5=0.008)
def load(c):
    try: return {r['i']: r for r in map(json.loads, open(f'{D}/A2P_{c}.jsonl'))}
    except FileNotFoundError: return {}
R = {c: load(c) for c in DT}
def cp(k, n, a=0.10):
    lo = stats.beta.ppf(a / 2, k, n - k + 1) if k > 0 else 0.0; hi = stats.beta.ppf(1 - a / 2, k + 1, n - k) if k < n else 1.0; return lo, hi
# definitions contact/crash/principal/site = cycle1/experimentateur/stats_k.py l. 28-35 (copiees comme cycle2/ingenieur/stats_aprime.py l. 7-15)
def contact(r):
    if 'exc' in r: return False
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def iscrash(r):
    if 'exc' in r: return True
    td = r['td']; return bool((not td['landed']) or r['hmin_cont_m'] <= 0 or abs(td['vz']) > 1.5 or td['vh'] > 0.5)
def prin(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site_(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def conv(r, d):
    a = r.get('dh_all') or []
    for q in range(len(a)):
        if all(abs(v - d) < 0.003 for v in a[q:]): return q + 1
    return None
for c, d in DT.items():
    S = R[c]; n = len(S)
    if not n: print(c, 'aucun tirage'); continue
    v = list(S.values()); k = sum(prin(r) for r in v)
    crash = [r['i'] for r in v if iscrash(r)]
    fb = [r['i'] for r in v if r.get('fb38')]
    site = sum(site_(r) for r in v)
    hc = [r['hmin_cont_m'] for r in v]; hn = [r.get('hmin_nodes_m') for r in v if r.get('hmin_nodes_m') is not None]
    gd = {key: sum(r['gd'].get(key, 0) for r in v) for key in ('n_check', 'n_bad', 'a', 'a2', 'b', 'b_ref', 'c')}
    print(f"{c} (delta={d}) n={n} ids {min(S)}-{max(S)} : principal {k}/{n} CP90 bilat [{cp(k,n)[0]:.3f} ; {cp(k,n)[1]:.3f}] ; site vrai {site}/{n} ; crash {len(crash)} {crash} ; filet {len(fb)} {fb}")
    print(f"   h_min continu : min {min(hc):.1f} m, mediane {np.median(hc):.1f} m ; aux noeuds : " + (f"min {min(hn):.1f}, mediane {np.median(hn):.1f} m ; ecart noeuds-continu max {max(r['hmin_nodes_m']-r['hmin_cont_m'] for r in v if r.get('hmin_nodes_m') is not None):.1f} m" if hn else 'n/a'))
    nm = [r['nu_max'] for r in v]; print(f"   nu_max : mediane {np.median(nm):.2g}, max {max(nm):.2g} ; ergols moyenne {np.mean([r['fuel'] for r in v]):.2f} kg ; garde-fou {gd}")
    if v[0].get('dhat'):
        df = [r['dh_final'] for r in v]; cv = [conv(r, d) for r in v]
        print(f"   dh_final : moyenne {np.mean(df):.5f}, min {min(df):.5f}, max {max(df):.5f} ; |dh_f-delta|<0,002 : {sum(abs(x-d)<0.002 for x in df)}/{n} ; convergence (rang du noeud pousse, |dh-delta|<0,003 durablement) mediane {np.median([q for q in cv if q]) if any(cv) else None}, jamais {sum(q is None for q in cv)}")
def pair(a, b, lab):
    ids = sorted(set(R[a]) & set(R[b]))
    if len(ids) < 2: print(lab, 'pas assez de paires'); return
    x = np.array([R[a][i]['fuel'] - R[b][i]['fuel'] for i in ids]); m = x.mean(); s = x.std(ddof=1) / np.sqrt(len(x)); q = stats.t.ppf(0.95, len(x) - 1)
    xx = np.array([R[a][i]['fuel'] - R[b][i]['fuel'] for i in ids if not R[a][i].get('fb38') and not R[b][i].get('fb38')])
    print(f"{lab} : n={len(ids)} ergols {m:+.2f} kg IC t 90 % [{m-q*s:+.2f} ; {m+q*s:+.2f}] ; hors filet (n={len(xx)}) {xx.mean() if len(xx) else float('nan'):+.2f} kg")
pair('P1', 'P2', "P1 (A'' 2 %) - P2 (dhat=1 2 %)"); pair('P3', 'P4', "P3 (A'' 0) - P4 (A 0)"); pair('P5', 'P4', "P5 (A'' 0,8 %) - P4 (A 0)")
# [post hoc, declare] altitude vraie minimale aux noeuds de replanification 12-28 (trace h_m), comme HMID.txt du cycle 2
for c in DT:
    hm = [min(t['h_m'] for t in r['trace'] if 12 <= t['j'] <= 28) for r in R[c].values() if r.get('trace')]
    if hm: print(f"[post hoc] {c} : h vraie min aux noeuds 12-28 : mediane {np.median(hm):.0f} m, min {min(hm):.0f} m, n<200 m : {sum(h < 200 for h in hm)}/{len(hm)}")
for c in ('P1', 'P3', 'P5'):
    v = list(R[c].values())
    if not v: continue
    act = sorted({j for r in v for (j, d, tf, mo) in r.get('dh_plan', []) if d > 0 and abs(tf - (1 - d)) < 1e-9})
    print(f"[post hoc] {c} : noeuds de replanification ou la borne 1-dh est active (beta_j < dh) : {act} ; noeuds ou un SCvx de replanification a ete declenche (saut de dh > dhs) : " + str(sorted({j for r in v for (j, d, tf, mo) in r.get('dh_plan', []) if mo == 'scvx'})) + ' ; n_scvx_replan total ' + str(sum(r.get('n_scvx_replan', 0) for r in v)))
pair('P1', 'P4', "[ajout critique, post hoc] P1 (A'' 2 %) - P4 (A 0)"); pair('P2', 'P4', "[ajout critique, post hoc] P2 (dhat=1 2 %) - P4 (A 0)")
