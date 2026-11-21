import json, sys, csv
from scipy import stats
import numpy as np
W, P = sys.argv[1], sys.argv[2]
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(P + '/DELTAS_PIL.csv'))}
def load(f):
    D = {}
    try:
        for l in open(f):
            try: r = json.loads(l); D[r['i']] = r
            except Exception: pass
    except FileNotFoundError: pass
    return D
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
N, Z, P3 = load(W + '/PIL_N.jsonl'), load(W + '/PIL_0.jsonl'), load(W + '/P3_NONE.jsonl')
for nm, D in (('PP-N (nurel)', N), ('PP-0 (A″)', Z), ('P3-N', P3)):
    rs = [D[k] for k in sorted(D)]
    if not rs: print(nm, 'vide'); continue
    h = [r['hmin_cont_m'] for r in rs if not exc(r)]
    print('%s : n=%d principal %d/%d filet %d hmin min %.1f nurel declenche %d' % (nm, len(rs), sum(map(prim, rs)), len(rs), sum(1 for r in rs if r.get('fb38')), min(h), sum(1 for r in rs if r.get('nurel', {}).get('rel'))))
    for r in rs:
        if not prim(r) or r.get('fb38'): print('   graine %d delta %s prim %s filet %s hmin %.1f td %s' % (r['i'], DT.get(r['i']), prim(r), bool(r.get('fb38')), r.get('hmin_cont_m', -1), r.get('td')))
c = sorted(set(N) & set(Z))
if c:
    n10 = sum(prim(N[k]) and not prim(Z[k]) for k in c); n01 = sum(prim(Z[k]) and not prim(N[k]) for k in c)
    f10 = sum((not N[k].get('fb38')) and bool(Z[k].get('fb38')) for k in c); f01 = sum(bool(N[k].get('fb38')) and not Z[k].get('fb38') for k in c)
    print('paires %d : principal nurel seul %d, A″ seul %d (McNemar unil. p=%.3g) ; filet supprime %d, cree %d' % (len(c), n10, n01, stats.binom.sf(n10 - 1, n10 + n01, .5) if n10 + n01 else 1, f10, f01))
    cc = [k for k in c if contact(N[k]) and contact(Z[k]) and not Z[k].get('fb38')]
    d = np.array([N[k]['fuel'] - Z[k]['fuel'] for k in cc]); dh = np.array([N[k]['hmin_cont_m'] - Z[k]['hmin_cont_m'] for k in cc])
    if len(d) > 1: print('ergols nurel - A″ (paires sans filet en A″, n=%d) : moy %+.3f, med %+.3f, max |.| %.3f ; hmin moy %+.2f' % (len(d), d.mean(), np.median(d), abs(d).max(), dh.mean()))
