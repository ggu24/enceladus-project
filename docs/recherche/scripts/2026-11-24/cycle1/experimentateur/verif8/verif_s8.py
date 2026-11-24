"""Verification des chiffres [REPRIS] du papier v0.3, sec. 8.1-8.6, contre les jsonl bruts (Experimentateur, 24 nov., cycle 1).
Definitions : stats_conf3.py l. 27-33. Usage : python3 -I verif_s8.py > verif_s8_sortie.txt"""
import json, os, csv, math
import numpy as np
from scipy import stats
R0 = '/home/claude/enceladus-project/docs/recherche/scripts'
def L(*fs):
    D = {}
    for f in fs:
        for l in open(os.path.join(R0, f)):
            r = json.loads(l); D.setdefault(r['i'], r)
    return D
def DT(f): return {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(R0, f)))}
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def crash(r): return exc(r) or (not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5
filet = lambda r: bool(r.get('fb38'))
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
def tci(d):
    d = np.asarray(d, float); n = len(d); m = d.mean(); h = stats.t.ppf(0.95, n - 1) * d.std(ddof=1) / math.sqrt(n); return '%+.3f [%+.3f ; %+.3f] (n=%d)' % (m, m - h, m + h, n)
print('== 8.1 C0')
C0L = L('2026-11-17/cycle1/experimentateur/FINAL_L2.jsonl', '2026-11-17/cycle3/experimentateur/C_L2.jsonl', '2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl')
C0P = L('2026-11-17/cycle1/experimentateur/FINAL_P3.jsonl')
for nm, D in (('L2', C0L), ('P3', C0P)):
    R = list(D.values()); print(' %s n=%d principal %d site %d ergols mediane %.1f (contact) / %.1f (tous) hmin min %.1f filets %d' % (nm, len(R), sum(map(prim, R)), sum(map(site, R)),
        np.median([r['fuel'] for r in R if contact(r)]), np.median([r['fuel'] for r in R]), min(r['hmin_cont_m'] for r in R), sum(map(filet, R))))
print('== 8.2 Klumpp (730-789)')
K = L('2026-11-18/cycle1/experimentateur/K/K_L2_730_789.jsonl'); F = L('2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl')
ks = sorted(set(K) & set(F)); print(' K principal %d/%d, convexe %d/%d ; K - convexe ergols %s' % (sum(prim(K[k]) for k in ks), len(ks), sum(prim(F[k]) for k in ks), len(ks), tci([K[k]['fuel'] - F[k]['fuel'] for k in ks])))
print('== 8.3 C1')
D2 = DT('2026-11-21/confirmatoire/DELTAS_v2.csv')
C1L = L('2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl'); C1A = L('2026-11-21/confirmatoire/res_L2A/CONF_A.jsonl'); C1P = L('2026-11-21/confirmatoire/res_all/CONF_P3.jsonl')
for nm, D in (('L2 A2', C1L), ('P3 A2', C1P)):
    fl = [k for k in sorted(D) if not prim(D[k])]; print(' %s echecs %s, tous avec filet : %s ; filets %d' % (nm, fl, all(filet(D[k]) for k in fl), sum(map(filet, D.values()))))
sD = [k for k in C1A if D2[k] >= 0.005]; print(' strate delta>=0,5 %%: A2 %d/%d, A %d/%d' % (sum(prim(C1L[k]) for k in sD), len(sD), sum(prim(C1A[k]) for k in sD), len(sD)))
print('== 8.4 nurel graines neuves')
N = L('2026-11-21/cycle3/prepilote/PP_N.jsonl', '2026-11-21/cycle4/pilote/PIL_N.jsonl'); Z = L('2026-11-21/cycle3/prepilote/PP_0.jsonl', '2026-11-21/cycle4/pilote/PIL_0.jsonl')
print(' A3 %d/%d filets %d CP90u %.2f %% ; A2 %d/%d filets %d' % (sum(map(prim, N.values())), len(N), sum(map(filet, N.values())), 100 * cp(sum(map(prim, N.values())), len(N)), sum(map(prim, Z.values())), len(Z), sum(map(filet, Z.values()))))
NU = L('2026-11-21/cycle3/ingenieur/NUREL.jsonl', '2026-11-21/cycle3/prepilote/P3_N.jsonl'); print(' graines vues nurel : %d/%d principal, filets %d' % (sum(map(prim, NU.values())), len(NU), sum(map(filet, NU.values()))))
print('== 8.5 C2')
D3 = DT('2026-11-22/confirmatoire/DELTAS_v3.csv')
L2 = L('2026-11-22/confirmatoire/res/CONF3_L2.jsonl'); A2 = L('2026-11-22/confirmatoire/res/CONF3_A2.jsonl'); P3 = L('2026-11-22/confirmatoire/res/CONF3_P3.jsonl')
disc = [k for k in sorted(A2) if prim(L2[k]) and not prim(A2[k])]
print(' discordants %s ; A2 : filet %s ; |vz|>1,5 %s ; vh>0,5 %s' % (disc, [filet(A2[k]) for k in disc], [abs(A2[k]['td']['vz']) > 1.5 for k in disc], [A2[k]['td']['vh'] > 0.5 for k in disc]))
st = lambda d: ('D' if d >= 0.005 else 'B') + ('N' if abs(d) <= 0.005 else '')
print(' strates des echecs A2 : %s' % [(k, st(D3[k])) for k in disc])
cj = [k for k in A2 if not filet(A2[k]) and not filet(L2[k]) and contact(A2[k]) and contact(L2[k])]
cj2 = [k for k in A2 if not filet(A2[k]) and not filet(L2[k]) and not exc(A2[k]) and not exc(L2[k])]
print(' ergols A3-A2, paires sans filet et contact des deux : %s ; sans filet (toutes) : %s' % (tci([L2[k]['fuel'] - A2[k]['fuel'] for k in cj]), tci([L2[k]['fuel'] - A2[k]['fuel'] for k in cj2])))
dh = np.array([L2[k]['hmin_cont_m'] - A2[k]['hmin_cont_m'] for k in cj2]); print(' hmin A3-A2 sans filet : min %+.2f, 1er centile %+.2f (n=%d)' % (dh.min(), np.percentile(dh, 1), len(dh)))
for nm, D in (('L2', L2), ('P3', P3)):
    rel = [len((D[k].get('nurel') or {}).get('rel') or []) for k in D]; print(' %s liberations : %d tirages, %d liberations' % (nm, sum(x > 0 for x in rel), sum(rel)))
h = np.array([r['hmin_cont_m'] for r in L2.values()]); print(' L2 hmin>=20 : %d/%d = %.1f %% ; <20 : %s' % ((h >= 20).sum(), len(h), 100 * (h >= 20).mean(), [(k, L2[k]['hmin_cont_m'], filet(L2[k])) for k in L2 if L2[k]['hmin_cont_m'] < 20]))
print(' filets L2 A3 %d/390, A2 %d/200, A3 sur 3100-3299 %d %s ; P3 %d/230, strates %s, n strate D P3 = %d' % (sum(map(filet, L2.values())), sum(map(filet, A2.values())), sum(filet(L2[k]) for k in A2),
      [k for k in A2 if filet(L2[k])], sum(map(filet, P3.values())), [st(D3[k]) for k in P3 if filet(P3[k])], sum(D3[k] >= 0.005 for k in P3)))
print(' crash A3 L2 %d P3 %d ; A2 %d' % (sum(map(crash, L2.values())), sum(map(crash, P3.values())), sum(map(crash, A2.values()))))
e = np.array([abs(L2[k]['dh_final'] - D3[k]) for k in L2 if L2[k].get('dh_final') is not None]); print(' |dh_final - delta| L2 : mediane %.3f %%, max %.3f %%' % (100 * np.median(e), 100 * e.max()))
print('== 8.6 T/W')
for f in ('2026-11-23/cycle1/ingenieur/mc_tw/TW_T1000.jsonl', '2026-11-23/cycle1/ingenieur/mc_tw/TW_T400.jsonl'):
    D = L(f); R = list(D.values()); print(' %s : seeds %d-%d, principal %d/%d, filets %d, crash %d, ergols>274 %d' % (os.path.basename(f), min(D), max(D), sum(map(prim, R)), len(R), sum(map(filet, R)), sum(map(crash, R)), sum((not exc(r)) and r['fuel'] > 274 for r in R)))
print('== 8.6 TRN tardif (h5)')
for arm in ('A3', 'A2'):
    D = L('2026-11-22/cycle3/h5/h5_1/C2_H5_%s.jsonl' % arm, '2026-11-22/cycle3/h5/h5_2/C2_H5_%s.jsonl' % arm); R = list(D.values()); k = sum(map(prim, R))
    print(' %s : graines %d-%d n=%d principal %d CP90u %.2f %% filets %d site vrai %d' % (arm, min(D), max(D), len(R), k, 100 * cp(k, len(R)), sum(map(filet, R)), sum(map(site, R))))
print('== 8.6 temps de calcul (TI_A3)')
D = L('2026-11-22/cycle3/instr/TI_A3.jsonl'); print(' n=%d principal %d, t_replan_med_s mediane %.2f' % (len(D), sum(map(prim, D.values())), np.median([r['t_replan_med_s'] for r in D.values()])))
print('== 8.5 cause des manques du site vrai (C2 A3 L2) : erreur du biais de carte bh_err_m')
for nm, D in (('L2', L2), ('P3', P3)):
    mi = [r for r in D.values() if prim(r) and not site(r)]; hi = [r for r in D.values() if site(r)]
    print(' %s : manques %d (filet %d) ; rh_map max %.0f m ; bh_err manques min %.0f mediane %.0f ; bh_err succes site vrai mediane %.0f, >= 77 m : %d/%d' % (nm, len(mi), sum(map(filet, mi)),
          max(r['rh_map_m'] for r in mi), min(r['bh_err_m'] for r in mi), np.median([r['bh_err_m'] for r in mi]), np.median([r['bh_err_m'] for r in hi]), sum(r['bh_err_m'] >= 77 for r in hi), len(hi)))
