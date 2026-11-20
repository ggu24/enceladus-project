"""[Experimentateur 20 nov. c1] Stats E1-E4 (PLAN.txt). Definitions contact/crash/principal/site = cycle3/ingenieur/stats_a2p.py l. 12-21 (copiees)."""
import json, sys, numpy as np
from scipy import stats
E = '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/experimentateur/work'
Y = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-19/cycle3'
def load(p):
    try: return {r['i']: r for r in map(json.loads, open(p))}
    except FileNotFoundError: return {}
def contact(r):
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def iscrash(r):
    td = r['td']; return bool((not td['landed']) or r['hmin_cont_m'] <= 0 or abs(td['vz']) > 1.5 or td['vh'] > 0.5)
def prin(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site_(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def cpl(k, n, a=0.10): return stats.beta.ppf(a, k, n - k + 1) if k > 0 else 0.0   # CP unilateral inferieur 90 %
REF = dict(R0=load(f'{Y}/experimentateur/vert/ENV_R0.jsonl'), M10=load(f'{Y}/experimentateur/vert/ENV_M10.jsonl'), P1=load(f'{Y}/ingenieur/work/A2P_P1.jsonl'), P4=load(f'{Y}/ingenieur/work/A2P_P4.jsonl'))
def pair(A, B, lab, key='fuel'):
    ids = sorted(set(A) & set(B))
    if len(ids) < 2: print('   ', lab, 'pas assez de paires'); return
    x = np.array([A[i][key] - B[i][key] for i in ids]); m = x.mean(); s = x.std(ddof=1) / np.sqrt(len(x)); q = stats.t.ppf(0.95, len(x) - 1)
    print(f"    {lab} [{key}] : n={len(ids)} {m:+.2f} IC t 90 % [{m-q*s:+.2f} ; {m+q*s:+.2f}]")
SER = dict(E1=('R0', 'M10'), E2=('R0', 'M10'), E3=('P1', 'P4'), E4=('P1', 'P4'))
for c, refs in SER.items():
    S = load(f'{E}/{c}.jsonl'); n = len(S)
    if not n: print(c, 'aucun tirage'); continue
    v = list(S.values()); k = sum(prin(r) for r in v)
    crash = [r['i'] for r in v if iscrash(r)]; fb = [r['i'] for r in v if r.get('fb38')]; site = sum(site_(r) for r in v)
    fails = {r['i']: (r['why'], round(r['hmin_cont_m'], 1), r['rh_map_m'], r['td']['vz'], r['td']['vh']) for r in v if not prin(r)}
    hc = [r['hmin_cont_m'] for r in v]
    gd = {key: sum(r['gd'].get(key, 0) for r in v) for key in ('n_check', 'n_bad', 'a', 'a2', 'b', 'b_ref', 'c')}
    df = [r['dh_final'] for r in v]
    print(f"{c} n={n} ids {min(S)}-{max(S)} : principal {k}/{n} CP90 unilat inf {cpl(k,n):.3f} ; site vrai {site}/{n} ; crash {len(crash)} {crash} ; filet {len(fb)} {fb}")
    print(f"    echecs {fails}")
    print(f"    h_min continu : min {min(hc):.1f} m, mediane {np.median(hc):.1f} m ; ergols moy {np.mean([r['fuel'] for r in v]):.2f} kg ; nu_max med {np.median([r['nu_max'] for r in v]):.2g} max {max(r['nu_max'] for r in v):.2g}")
    print(f"    dh_final moy {np.mean(df):.5f} min {min(df):.5f} max {max(df):.5f} ; garde-fou {gd} ; tirages avec plan refuse (n_bad>0) {sum(r['gd']['n_bad']>0 for r in v)}")
    if v[0].get('tov'):
        T = [r['tov'] for r in v]
        print(f"    poussee vraie > T_max : freinage nb total {sum(t['nb'] for t in T)} (tirages {sum(t['nb']>0 for t in T)}), max ratio {max(t['rb'] for t in T):.4f} ; formule non plafonnee nb_unc {sum(t['nb_unc'] for t in T)} max {max(t['rb_unc'] for t in T):.4f} ; terminale nt {sum(t['nt'] for t in T)} max {max(t['rt'] for t in T):.4f}")
    for rf in refs:
        R = REF[rf]; kk = sum(prin(R[i]) for i in S if i in R)
        print(f"    ref {rf} sur les memes graines : principal {kk}/{len(set(S)&set(R))}")
        pair(S, R, f'{c} - {rf}'); pair(S, R, f'{c} - {rf}', 'hmin_cont_m')
