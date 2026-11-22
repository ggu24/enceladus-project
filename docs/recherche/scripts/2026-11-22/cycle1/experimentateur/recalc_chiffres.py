#!/usr/bin/env python3
"""Recalcul independant des chiffres cles (cycle 1, 22 nov.). Lit seulement des jsonl commites dans docs/recherche/scripts/.
Criteres = chk_c3.py / stats_conf.py : contact = pose & |vz|<=1,5 & vh<=0,5 & ergols<=274 ;
principal = contact & hmin_cont_m>10 & rh_map_m<100 ; site vrai = contact & td.rh<100 & hmin>10. CP unilaterale 90 %."""
import json, csv, os, sys, math
import numpy as np
from scipy import stats
S = '/home/claude/enceladus-project/docs/recherche/scripts/'
def load(*fs):
    D = {}
    for f in fs:
        for l in open(S + f):
            if l.strip():
                r = json.loads(l); D[r['i']] = r
    return D
exc = lambda r: 'exc' in r or 'td' not in r or not isinstance(r['td'], dict)
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
filet = lambda r: bool(r.get('fb38'))
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
def tci(d):
    d = np.asarray(d, float); n = len(d); m = d.mean(); h = stats.t.ppf(0.95, n - 1) * d.std(ddof=1) / math.sqrt(n)
    return '%+.2f [%+.2f ; %+.2f] (n=%d, t 90 %% bil.)' % (m, m - h, m + h, n)
def bloc(nm, D):
    R = list(D.values()); n = len(R); k = sum(map(prim, R)); ks = sum(map(site, R)); nf = sum(map(filet, R))
    fu = [r['fuel'] for r in R if contact(r)]; hm = [r['hmin_cont_m'] for r in R if not exc(r)]
    ii = sorted(D)
    print('%-34s graines %d-%d n=%d | principal %d/%d (CP90u %.2f %%) | site vrai %d/%d | filets %d | ergols med %.1f max %.1f kg | hmin min %.1f med %.1f m'
          % (nm, ii[0], ii[-1], n, k, n, 100 * cp(k, n), ks, n, nf, np.median(fu), max(fu), min(hm), np.median(hm)))
    return R
print('== 1. Confirmatoire configuration A (17-18 nov.)')
L2a = load('2026-11-17/cycle1/experimentateur/FINAL_L2.jsonl', '2026-11-17/cycle3/experimentateur/C_L2.jsonl',
           '2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl')
bloc('A L2 cumul (190-419,440-499,730-789)', L2a)
bloc('  dont 190-419', load('2026-11-17/cycle1/experimentateur/FINAL_L2.jsonl'))
bloc('A P3 (190-419)', load('2026-11-17/cycle1/experimentateur/FINAL_P3.jsonl'))
print('\n== 2. Klumpp contre convexe (60 paires 730-789)')
K = load('2026-11-18/cycle1/experimentateur/K/K_L2_730_789.jsonl'); F = load('2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl')
bloc('Klumpp', K); bloc('Convexe A', F)
c = sorted(set(K) & set(F)); cc = [i for i in c if contact(K[i]) and contact(F[i])]
print('  ergols K - A : %s ; mediane %+.2f' % (tci([K[i]['fuel'] - F[i]['fuel'] for i in cc]), np.median([K[i]['fuel'] - F[i]['fuel'] for i in cc])))
print('\n== 3. Seuil de deficit sans remede (configuration A)')
for nm in ['SEUIL_S0', 'SEUIL_S05', 'SEUIL_S10', 'SEUIL_S15']:
    D = load('2026-11-19/cycle2/experimentateur/final/%s.jsonl' % nm); dt = sorted({(r.get('vert') or {}).get('dthr') for r in D.values()})
    R = bloc('%s dthr=%s' % (nm, dt), D); print('      crash (hmin<=0 ou non pose ou vz/vh hors) : %d' % sum(exc(r) or not r['td']['landed'] or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5 for r in R))
for nm in ['ENV_R0', 'ENV_P08', 'ENV_M10']:
    D = load('2026-11-19/cycle3/experimentateur/vert/%s.jsonl' % nm); dt = sorted({(r.get('vert') or {}).get('dthr') for r in D.values()})
    bloc('%s dthr=%s' % (nm, dt), D)
print('\n== 4. Confirmatoire A\'\' (21 nov.)')
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(S + '2026-11-21/confirmatoire/DELTAS_v2.csv'))}
L2 = load('2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl'); A = load('2026-11-21/confirmatoire/res_L2A/CONF_A.jsonl'); P3 = load('2026-11-21/confirmatoire/res_all/CONF_P3.jsonl')
bloc('A\'\' L2', L2); bloc('A (bras apparie)', A); bloc('A\'\' P3', P3)
c = sorted(set(L2) & set(A)); n10 = sum(prim(L2[k]) and not prim(A[k]) for k in c); n01 = sum(prim(A[k]) and not prim(L2[k]) for k in c)
print('  H2 : %d paires ; A\'\' seul %d ; A seul %d ; McNemar exact unilateral p = %.3g' % (len(c), n10, n01, stats.binom.sf(n10 - 1, n10 + n01, 0.5)))
cs = [k for k in c if DT[k] >= 0.005]
print('  strate delta >= 0,5 %% : %d paires ; A\'\' %d/%d ; A %d/%d' % (len(cs), sum(prim(L2[k]) for k in cs), len(cs), sum(prim(A[k]) for k in cs), len(cs)))
cc = [k for k in c if contact(L2[k]) and contact(A[k])]
print('  ergols A\'\' - A (contacts des deux) : %s' % tci([L2[k]['fuel'] - A[k]['fuel'] for k in cc]))
cn = [k for k in cc if abs(DT[k]) <= 0.005]; print('  ergols A\'\' - A, |delta|<=0,5 %% : %s' % tci([L2[k]['fuel'] - A[k]['fuel'] for k in cn]))
print('  echecs L2 :', [k for k in L2 if not prim(L2[k])], ' filets parmi echecs :', [k for k in L2 if not prim(L2[k]) and filet(L2[k])])
print('  echecs P3 :', [k for k in P3 if not prim(P3[k])], ' tous filets :', all(filet(P3[k]) for k in P3 if not prim(P3[k])))
print('  CP90u bilateral-free : 224/230 -> %.2f %% ; 99/102 -> %.2f %%' % (100 * cp(224, 230), 100 * cp(99, 102)))
print('\n== 5. nurel sur graines neuves (pre-pilote 2860-2899 + pilote 2800-2859)')
N = load('2026-11-21/cycle3/prepilote/PP_N.jsonl', '2026-11-21/cycle4/pilote/PIL_N.jsonl')
Z = load('2026-11-21/cycle3/prepilote/PP_0.jsonl', '2026-11-21/cycle4/pilote/PIL_0.jsonl')
bloc('A\'\'\' (nurel=1e-3)', N); bloc('A\'\' memes graines', Z)
bloc('  pre-pilote nurel', load('2026-11-21/cycle3/prepilote/PP_N.jsonl')); bloc('  pilote nurel', load('2026-11-21/cycle4/pilote/PIL_N.jsonl'))
bloc('  pre-pilote A\'\'', load('2026-11-21/cycle3/prepilote/PP_0.jsonl')); bloc('  pilote A\'\'', load('2026-11-21/cycle4/pilote/PIL_0.jsonl'))
cc = [k for k in sorted(set(N) & set(Z)) if contact(N[k]) and contact(Z[k])]
print('  ergols nurel - A\'\' : %s' % tci([N[k]['fuel'] - Z[k]['fuel'] for k in cc]))
print('  nurel declenche (rel non vide) : %d/%d' % (sum(bool((N[k].get('nurel') or {}).get('rel')) for k in N), len(N)))
print('\n== 6. nurel sur graines vues (echecs ou filets du confirmatoire)')
NU = load('2026-11-21/cycle3/ingenieur/NUREL.jsonl'); P3N = load('2026-11-21/cycle3/prepilote/P3_N.jsonl')
cibles_L2 = sorted(k for k in L2 if (not prim(L2[k])) or filet(L2[k])); cibles_P3 = sorted(k for k in P3 if not prim(P3[k]))
print('  cibles L2 (echec ou filet A\'\') :', cibles_L2); print('  NUREL.jsonl graines :', sorted(NU), {k: NU[k].get('nurel', {}).get('thr') if isinstance(NU[k].get('nurel'), dict) else NU[k].get('nurel') for k in NU})
print('  NUREL cibles L2 : principal sans filet %d/%d' % (sum(prim(NU[k]) and not filet(NU[k]) for k in cibles_L2 if k in NU), sum(k in NU for k in cibles_L2)))
print('  P3_N graines :', sorted(P3N), ' cibles P3 :', cibles_P3, ' principal sans filet %d/%d' % (sum(prim(P3N[k]) and not filet(P3N[k]) for k in cibles_P3 if k in P3N), sum(k in P3N for k in cibles_P3)))
print('\n== 7. Seuil a 50 % (interpolation lineaire entre 0,5 % [1030-1059] et 0,8 % [2060-2089], graines differentes)')
S05 = list(load('2026-11-19/cycle2/experimentateur/final/SEUIL_S05.jsonl').values()); P08 = list(load('2026-11-19/cycle3/experimentateur/vert/ENV_P08.jsonl').values())
for nm, f in [('principal', prim), ('principal sans filet', lambda r: prim(r) and not filet(r))]:
    a, b = sum(map(f, S05)) / 30, sum(map(f, P08)) / 30
    x = 0.5 + (a - 0.5) / (a - b) * 0.3 if a > 0.5 > b else float('nan')
    print('  %-22s : %.2f a 0,5 %% ; %.2f a 0,8 %% ; 50 %% vers %.2f %%' % (nm, a, b, x))
