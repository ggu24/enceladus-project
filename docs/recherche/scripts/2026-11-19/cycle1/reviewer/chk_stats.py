"""Reviewer, 19 nov. 2026, cycle 1 : recalcul INDEPENDANT (n'importe pas stats_k.py / stats_vert.py / stats_garde.py) des statistiques
des MC de la nuit a partir des .jsonl, meme partiels (paires completes seulement).
Definitions reecrites d'apres stats_k.py du 17 (l. 28-35) : contact = pose ET |vz| <= 1,5 ET vh <= 0,5 ET ergols <= 274 ;
principal = contact ET h_min > 10 m ET rh_carte < 100 m ; site vrai = contact ET td.rh < 100 m ET h_min > 10 m.
Usage : python -I chk_stats.py vert | garde"""
import json, sys, os, math
import numpy as np
from scipy import stats

B = os.path.dirname(os.path.abspath(__file__)) + '/..'


def load(p):
    if not os.path.exists(p): return {}
    out = {}
    for l in open(p):
        l = l.strip()
        if not l: continue
        try: r = json.loads(l)
        except Exception: continue
        out[r['i']] = r
    return out


def exc(r): return 'exc' in r
def contact(r):
    if exc(r): return False
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def crash(r): return exc(r) or (not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5
def cp_lo(k, n, c=0.90): return 0.0 if k == 0 else stats.beta.ppf(1 - c, k, n - k + 1)


def tci(d, c):
    d = np.asarray(d, float); n = len(d)
    if n < 2: return (float('nan'),) * 3
    m = d.mean(); s = d.std(ddof=1) / math.sqrt(n); q = stats.t.ppf(0.5 + c / 2, n - 1); return m, m - q * s, m + q * s


def mcnemar(a, b):   # exact, bilateral, sur les paires discordantes
    n10 = sum(1 for x, y in zip(a, b) if x and not y); n01 = sum(1 for x, y in zip(a, b) if y and not x); n = n10 + n01
    p = 1.0 if n == 0 else min(1.0, 2 * stats.binom.cdf(min(n10, n01), n, 0.5)); return n10, n01, p


def q(x):
    x = [v for v in x if v is not None and v == v]
    return 'n=%d med %.2f min %.2f max %.2f' % (len(x), np.median(x), np.min(x), np.max(x)) if x else 'n/a'


def summ(name, D):
    rs = list(D.values()); n = len(rs)
    if not n: print('%-10s : vide' % name); return
    kp = sum(prim(r) for r in rs); ks = sum(site(r) for r in rs); kc = sum(crash(r) for r in rs)
    fb = [r['i'] for r in rs if r.get('fb38')]
    print('%-10s n=%2d principal %d/%d (CP90 inf %.1f %%) site vrai %d/%d crash %d filet %s' % (name, n, kp, n, 100 * cp_lo(kp, n), ks, n, kc, fb))
    print('            h_min %s ; ergols %s ; vz %s' % (q([r['hmin_cont_m'] for r in rs]), q([r['fuel'] for r in rs]), q([r['td']['vz'] for r in rs])))
    print('            e_z porte %s ; e_vz %s ; rh carte %s ; rh vrai %s' % (q([r.get('gate_ez_m') for r in rs]), q([r.get('gate_evz') for r in rs]),
          q([r['rh_map_m'] for r in rs]), q([r['td']['rh'] for r in rs])))
    if all('nees12' in r for r in rs):
        n12 = [r['nees12'][-1] for r in rs]; print('            NEES12 porte moy %.1f med %.1f' % (np.mean(n12), np.median(n12)))
    if all('bz_hat_m' in r for r in rs):
        print('            biais vertical de carte : erreur |b_z - b_z_hat| %s' % q([abs(r['bmap_z_m'] - r['bz_hat_m']) for r in rs]))
    fails = [(r['i'], 'P' if not prim(r) else '', 'S' if not site(r) else '', r.get('why'), r['hmin_cont_m'], r['rh_map_m'], r['td']['rh'])
             for r in rs if not (prim(r) and site(r))]
    if fails: print('            echecs (graine, P, S, why, h_min, rh carte, rh vrai) :', fails)
    if 'gd' in rs[0]:
        nb = [r['gd']['n_bad'] for r in rs]; ac = [(r['gd']['a'], r['gd']['b'], r['gd']['c']) for r in rs]
        j0 = sum(1 for r in rs if any(g['j'] == 0 and g['act'] for g in r['gplan']))
        print('            garde-fou : tirages avec declenchement %d/%d (dont a j=0 : %d), total %d, (a,b,c) = %s' % (sum(v > 0 for v in nb), n, j0, sum(nb),
              tuple(int(sum(x[i] for x in ac)) for i in range(3))))
        print('            gap_exe_max %s ; gap_it1_max %s ; thr_exe_min %s' % (q([r['gap_exe_max'] for r in rs]), q([r['gap_it1_max'] for r in rs]),
              q([r['thr_exe_min'] for r in rs])))
        tt = [r['thr_term'] for r in rs if r.get('thr_term')]
        if tt: print('            phase terminale ||T||/T_max : min %s ; tirages au plancher %d/%d' % (q([t['min'] for t in tt]), sum(t['n_floor'] > 0 for t in tt), len(tt)))


def paired(nA, A, nB, B_):
    com = sorted(set(A) & set(B_))
    if not com: return
    a = [A[i] for i in com]; b = [B_[i] for i in com]
    for lab, f in (('principal', prim), ('site vrai', site)):
        n10, n01, p = mcnemar([f(x) for x in a], [f(y) for y in b])
        print('   %s - %s (%d paires) %s : %s seul %d, %s seul %d, McNemar exact p = %.3f' % (nB, nA, len(com), lab, nA, n10, nB, n01, p))
    for lab, g in (('ergols kg', lambda r: r['fuel']), ('h_min m', lambda r: r['hmin_cont_m']), ('e_z porte m', lambda r: r.get('gate_ez_m')),
                   ('vz contact', lambda r: r['td']['vz']), ('rh vrai m', lambda r: r['td']['rh']), ('t_term s', lambda r: r['td'].get('t_term'))):
        d = [g(y) - g(x) for x, y in zip(a, b) if g(x) is not None and g(y) is not None and not exc(x) and not exc(y)]
        m, l9, h9 = tci(d, 0.90); _, l5, h5 = tci(d, 0.95)
        print('      d %-12s moy %+.3f IC90 [%+.3f ; %+.3f] IC95 [%+.3f ; %+.3f] min %+.2f max %+.2f' % (lab, m, l9, h9, l5, h5, min(d), max(d)))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'vert'
    if what == 'vert':
        P = B + '/experimentateur/final/VERT_%s.jsonl'; ref = load(P % 'iv'); summ('iv', ref)
        for c in ('vii', 'v', 'vi', 'vii3', 'viii'):
            D = load(P % c)
            if D: summ(c, D); paired('iv', ref, c, D)
    else:
        P = B + '/ingenieur/work/TMIN06_%s_1060_1089.jsonl'; A = load(P % 'T00'); K = load(P % 'T06')
        summ('T00', A); summ('T06', K); paired('T00', A, 'T06', K)
