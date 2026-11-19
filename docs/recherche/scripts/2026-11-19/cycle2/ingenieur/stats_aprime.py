"""[Ingenieur 19 nov. c2] statistiques du PLAN.txt (A'). Definitions contact/crash/prim/site = cycle1/experimentateur/stats_k.py l. 28-35 (copiees).
python stats_aprime.py  (lit work/APRIME_R*.jsonl et les references VERT_iv / VERT_vii du cycle 1)"""
import json, os, numpy as np
from scipy.stats import beta as B, t as T
H = os.path.dirname(os.path.abspath(__file__)); C1 = H + '/../../cycle1/experimentateur/final/'
def load(p): return {r['i']: r for r in (json.loads(l) for l in open(p) if l.strip())} if os.path.exists(p) else {}
def exc(r): return 'exc' in r
def contact(r):
    if exc(r): return False
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def crash(r):
    if exc(r): return True
    td = r['td']; return bool((not td['landed']) or r['hmin_cont_m'] <= 0 or abs(td['vz']) > 1.5 or td['vh'] > 0.5)
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def cp(k, n, c=0.90):
    a = (1 - c) / 2; return (0.0 if k == 0 else B.ppf(a, k, n - k + 1), 1.0 if k == n else B.ppf(1 - a, k + 1, n - k))
def ict(d):
    d = np.asarray(d, float); n = len(d); m = d.mean(); s = d.std(ddof=1) if n > 1 else np.nan; h = T.ppf(0.95, n - 1) * s / np.sqrt(n) if n > 1 else np.nan
    return '%+.2f kg [%+.2f ; %+.2f] (IC t 90 %%, n=%d)' % (m, m - h, m + h, n)
def q(x): return 'med %.3g min %.3g max %.3g' % (np.median(x), np.min(x), np.max(x)) if len(x) else 'n/a'
def conv(r, dth):
    a = r.get('dh_all') or []
    for k in range(len(a)):
        if all(abs(v - dth) < 0.002 for v in a[k:]): return k + 1
    return None
REF = load(C1 + 'VERT_iv.jsonl'); V7 = load(C1 + 'VERT_vii.jsonl')
DTH = dict(R1=0.02, R2=0.0, R3=0.02, R4p=0.02)   # amendement 1 : R4 remplace par R4' (dh0=0,02)
RS = {c: load(H + '/work/APRIME_%s.jsonl' % c) for c in DTH}
RS['R3'].update(load(H + '/work/APRIME_R3b.jsonl'))   # amendement 2 : R3 complete sur 1010-1029
def split(D):   # [post hoc, declare] groupes selon delta_hat utilise par la borne au noeud 4 (0 : aucune mesure motorisee avant la 1re replanification)
    a = [r for r in D.values() if r.get('dh_plan') and r['dh_plan'][0][1] == 0]; b = [r for r in D.values() if r.get('dh_plan') and r['dh_plan'][0][1] > 0]
    return '  [post hoc] dh(4)=0 : n=%d principal %d filet %d ; dh(4)>0 : n=%d principal %d filet %d' % (len(a), sum(map(prim, a)), sum(r.get('fb38') is not None for r in a),
        len(b), sum(map(prim, b)), sum(r.get('fb38') is not None for r in b))
for c, D in RS.items():
    if not D: print('[%s] aucun tirage' % c); continue
    rs = [D[i] for i in sorted(D)]; n = len(rs); k = sum(map(prim, rs)); ks = sum(map(site, rs)); kc = sum(map(crash, rs))
    lo, hi = cp(k, n); los, his = cp(ks, n)
    print('[%s] delta=%.2f dhat=%s n=%d graines %d..%d' % (c, DTH[c], rs[0].get('dhat'), n, rs[0]['i'], rs[-1]['i']))
    print('  principal %d/%d (CP 90 %% [%.3f ; %.3f]) ; site vrai %d/%d [%.3f ; %.3f] ; crash %d ; echecs principal : %s ; echecs site : %s' %
          (k, n, lo, hi, ks, n, los, his, kc, [r['i'] for r in rs if not prim(r)], [r['i'] for r in rs if not site(r)]))
    print('  h_min %s m ; v_z contact %s m/s ; nu_max %s ; filet %d %s' % (q([r['hmin_cont_m'] for r in rs]), q([r['td']['vz'] for r in rs if r['td']['landed']]),
          q([r['nu_max'] for r in rs]), sum(r.get('fb38') is not None for r in rs), [(r['i'], r['fb38']['j']) for r in rs if r.get('fb38')]))
    print('  rh_map %s m ; rh vrai %s m ; ergols %s kg' % (q([r['rh_map_m'] for r in rs]), q([r['td']['rh'] for r in rs]), q([r['fuel'] for r in rs])))
    dh = [r['dh_final'] for r in rs if 'dh_final' in r]; cv = [conv(r, DTH[c]) for r in rs]
    print('  delta_hat final %s ; |delta_hat-delta| max %.4f ; convergence (n-ieme mesure motorisee ou |dh-delta|<0,002 et y reste) %s ; jamais : %d' %
          (q(dh), max(abs(v - DTH[c]) for v in dh), q([v for v in cv if v]), sum(v is None for v in cv)))
    print('  borne planif. au noeud 4 : delta_hat %s ; SCvx de replanification %s' % (q([r['dh_plan'][0][1] for r in rs if r.get('dh_plan')]) if rs[0].get('dh_plan') else 'n/a',
          q([r.get('n_scvx_replan', 0) for r in rs])))
    gd = [r['gd'] for r in rs]
    print('  garde-fou : plans controles %d, refuses %d (a %d, b %d, c %d) ; graines refusees %s ; gap_exe_max %.3g' % (sum(g['n_check'] for g in gd), sum(g['n_bad'] for g in gd),
          sum(g['a'] for g in gd), sum(g['b'] for g in gd), sum(g['c'] for g in gd), [r['i'] for r in rs if r['gd']['n_bad']], max(r['gap_exe_max'] for r in rs)))
    if c in ('R1',): print(split(D))
    ii = [i for i in D if i in REF]; print('  ergols vs VERT_iv (ref. delta=0) apparies : ' + ict([D[i]['fuel'] - REF[i]['fuel'] for i in ii]) +
          ' ; hors filet : ' + ict([D[i]['fuel'] - REF[i]['fuel'] for i in ii if D[i].get('fb38') is None and REF[i].get('fb38') is None]))
    if c in ('R1', 'R3', 'R4p') and RS['R2']:
        jj = [i for i in D if i in RS['R2']]; print('  ergols vs R2 (A\' delta=0) apparies : ' + ict([D[i]['fuel'] - RS['R2'][i]['fuel'] for i in jj]))
    if c in ('R3', 'R4p') and RS['R1']:
        jj = [i for i in D if i in RS['R1']]; print(('  ergols %s - R1 apparies : ' % c) + ict([D[i]['fuel'] - RS['R1'][i]['fuel'] for i in jj]) +
              ' ; principal R1 sur ces graines %d/%d' % (sum(prim(RS['R1'][i]) for i in jj), len(jj)))
print('[ref VERT_iv] principal %d/%d site %d ; [VERT_vii delta=0,02 sans remede] principal %d/%d crash %d' % (sum(map(prim, REF.values())), len(REF), sum(map(site, REF.values())),
      sum(map(prim, V7.values())), len(V7), sum(map(crash, V7.values()))))
