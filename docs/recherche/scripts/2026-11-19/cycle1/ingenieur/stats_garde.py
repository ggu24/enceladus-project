"""[Ingenieur 19 nov. c1] Statistiques du PLAN.txt : python stats_garde.py T06.jsonl T00.jsonl"""
import sys, json, numpy as np
from scipy import stats
A = {r['i']: r for r in map(json.loads, open(sys.argv[1]))}
B = {r['i']: r for r in map(json.loads, open(sys.argv[2]))} if len(sys.argv) > 2 else {}
ok = lambda r: bool(r['ok'] and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100)
# definitions du projet (2026-11-18/cycle3/experimentateur/stats_k.py l. 28-35) : principal = contact ET h_min > 10 m ET rh_map < 100 m ;
# site vrai = contact ET rh vrai < 100 m ET h_min > 10 m. NB : la definition 'ok' ecrite dans PLAN.txt inclut rh vrai (plus stricte) ; les trois sont donnees.
contact = lambda r: bool(r['td']['landed'] and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274.0)
prim = lambda r: contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
site = lambda r: contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10


def cp_low(k, n, c=0.90): return stats.beta.ppf(1 - c, k, n - k + 1) if k > 0 else 0.0


for nm, D in (('T06 (tmin=0.6, tterm=0.6)', A), ('T00 (tmin=0)', B)):
    if not D: continue
    R = list(D.values()); n = len(R); k = sum(ok(r) for r in R)
    print('== %s : n = %d (graines %d-%d)' % (nm, n, min(D), max(D)))
    kp = sum(prim(r) for r in R); ks = sum(site(r) for r in R)
    print('  principal (projet, stats_k.prim) %d/%d (CP inf 90 %% %.4f) ; site vrai %d/%d ; definition PLAN.txt (ok ET h_min>10 ET rh_map<100) %d/%d (CP inf 90 %% %.4f) ; crash (non pose ou |v_z|>1,5 ou v_h>0,5 ou h_min<=0) %d'
          % (kp, n, cp_low(kp, n), ks, n, k, n, cp_low(k, n), sum((not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5 for r in R)))
    print('  echecs (def. PLAN) :', [(r['i'], r['why'], 'h_min', r['hmin_cont_m'], 'rh_map', r['rh_map_m'], 'rh_vrai', r['td']['rh'], 'bmap_h', r['bmap_h_m']) for r in R if not ok(r)])
    gd = np.array([[r['gd'][q] for q in ('n_check', 'n_bad', 'a', 'b', 'c', 'c_nodes')] for r in R])
    print('  garde-fou : controles %d ; refus (max varsigma fenetre > 1e-4) %d dans %d tirages ; replis a/b/c = %d/%d/%d ; noeuds projetes %d'
          % (gd[:, 0].sum(), gd[:, 1].sum(), int((gd[:, 1] > 0).sum()), gd[:, 2].sum(), gd[:, 3].sum(), gd[:, 4].sum(), gd[:, 5].sum()))
    print('    tirages avec refus :', [(r['i'], [(p['j'], p['g'], p['act']) for p in r['gplan'] if p['act']]) for r in R if r['gd']['n_bad']])
    g1 = np.array([r['gap_it1_max'] for r in R]); gs = np.array([r['gap_sub_max'] for r in R]); ge = np.array([r['gap_exe_max'] for r in R])
    gpl = np.array([p['g'] for r in R for p in r['gplan']])
    print('  1er itere SCvx d\'allumage : max varsigma min/med/max = %.3f/%.3f/%.3f ; dans [0,5;0,95] : %d/%d' % (g1.min(), np.median(g1), g1.max(), int(((g1 >= 0.5) & (g1 <= 0.95)).sum()), n))
    print('  tous sous-problemes : %d resolus ; max varsigma max = %.3f' % (sum(r['gap_sub_n'] for r in R), gs.max()))
    print('  plans controles (fenetre executee, avant repli) : %d ; max varsigma med %.2e, max %.2e ; > 1e-4 : %d' % (len(gpl), np.median(gpl), gpl.max(), int((gpl > 1e-4).sum())))
    print('  commandes executees : max varsigma max = %.2e ; tirages avec > 1e-4 : %d ; min ||T||/T_max execute (freinage) = %.4f' % (ge.max(), int((ge > 1e-4).sum()), min(r['thr_exe_min'] for r in R)))
    fb = [r for r in R if r.get('fb38')]
    th = [r['thr_term'] for r in R]
    print('  phase terminale/filet : min ||T||/T_max min/med = %.4f/%.4f ; max max = %.4f ; tirages au plancher (n_floor>0) : %d (dont filet %d) ; filet declenche : %d %s'
          % (min(t['min'] for t in th), np.median([t['min'] for t in th]), max(t['max'] for t in th), sum(t['n_floor'] > 0 for t in th),
             sum(r['thr_term']['n_floor'] > 0 for r in fb), len(fb), [r['i'] for r in fb]))
    print('    pas au plancher par tirage :', {r['i']: r['thr_term']['n_floor'] for r in R if r['thr_term']['n_floor']})
    vz = np.array([r['td']['vz'] for r in R]); fu = np.array([r['fuel'] for r in R]); hm = np.array([r['hmin_cont_m'] for r in R])
    print('  v_z contact min/med/max = %.3f/%.3f/%.3f ; |v_z|<=1,5 : %d/%d ; ergols moy %.3f (min %.3f max %.3f) kg ; h_min min %.1f m ; t_term med %.1f s'
          % (vz.min(), np.median(vz), vz.max(), int((abs(vz) <= 1.5).sum()), n, fu.mean(), fu.min(), fu.max(), hm.min(), np.median([r['td']['t_term'] for r in R])))
com = sorted(set(A) & set(B))
if com:
    d = np.array([A[i]['fuel'] - B[i]['fuel'] for i in com]); dv = np.array([A[i]['td']['vz'] - B[i]['td']['vz'] for i in com])
    db = np.array([A[i]['fuel_brk'] - B[i]['fuel_brk'] for i in com])
    h = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
    print('== APPARIE T06 - T00 sur %d graines communes' % len(com))
    print('  ergols totaux : moyenne %+.3f kg, IC 95 %% [%+.3f ; %+.3f], min %+.3f max %+.3f ; dont freinage %+.3f kg, terminal %+.3f kg'
          % (d.mean(), d.mean() - h, d.mean() + h, d.min(), d.max(), db.mean(), (d - db).mean()))
    print('  v_z contact : ecart median %+.3f m/s (min %+.3f max %+.3f)' % (np.median(dv), dv.min(), dv.max()))
    print('  concordance par graine : def. PLAN %d/%d ; principal projet %d/%d ; site vrai %d/%d' % (sum(ok(A[i]) == ok(B[i]) for i in com), len(com),
          sum(prim(A[i]) == prim(B[i]) for i in com), len(com), sum(site(A[i]) == site(B[i]) for i in com), len(com)))
    dr = np.array([A[i]['rh_map_m'] - B[i]['rh_map_m'] for i in com]); dh = np.array([A[i]['hmin_cont_m'] - B[i]['hmin_cont_m'] for i in com])
    print('  rh_map : ecart moyen %+.2f m (max |.| %.2f) ; h_min : ecart moyen %+.2f m ; graines au plancher terminal en T06 : ergols T06-T00 %s'
          % (dr.mean(), abs(dr).max(), dh.mean(), {i: round(A[i]['fuel'] - B[i]['fuel'], 3) for i in com if A[i]['thr_term']['n_floor']}))
