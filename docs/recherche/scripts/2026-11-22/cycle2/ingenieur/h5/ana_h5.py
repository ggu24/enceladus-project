"""Analyse des mini-pilote htrn=5 (22 nov. 2026) : A3 (A'' + nurel) contre A'' apparie. Exploratoire (pas de test confirmatoire).
Usage : python3 -I ana_h5.py <dossier h5_1> [<dossier h5_2>] [--test] (les deux moities sont fusionnees)
Criteres identiques a stats_conf3.py (contact, principal, filet = fb38 non vide). Paires = graines presentes dans les DEUX bras."""
import json, os, sys, glob, csv, math
import numpy as np
from scipy import stats
WS = [a for a in sys.argv[1:] if not a.startswith('--')]; W = WS[0]
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(W, 'DELTAS_h5.csv')))}
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
filet = lambda r: bool(r.get('fb38'))
if '--test' in sys.argv: print('DONNEES FACTICES')
for tag in ('H5',):
    def rd(nm):   # fusion des moities ; doublon = 1er garde (signale)
        D = {}
        for w in WS:
            p = os.path.join(w, nm)
            if not os.path.exists(p): continue
            for l in open(p):
                r = json.loads(l)
                if r['i'] in D: print('  ATTENTION doublon %d dans %s' % (r['i'], nm)); continue
                D[r['i']] = r
        return D
    A3 = rd('C2_%s_A3.jsonl' % tag); A2 = rd('C2_%s_A2.jsonl' % tag)
    if not A3: continue
    com = sorted(set(A3) & set(A2)); print('== %s : A3 %d tirages, A\'\' %d, paires %d (%s-%s)' % (tag, len(A3), len(A2), len(com), com[0] if com else '', com[-1] if com else ''))
    for nm, B in (('A3', A3), ("A''", A2)):
        rs = list(B.values()); ko = [r for r in rs if not prim(r)]; fl = [r for r in rs if filet(r)]; h = [r['hmin_cont_m'] for r in rs if not exc(r)]
        print('  %-4s principal %d/%d ; echecs %s ; filets %d %s ; hmin min %.1f med %.1f m ; ergols med %.2f kg'
              % (nm, len(rs) - len(ko), len(rs), [(r['i'], round(100 * DT[r['i']], 2), r.get('why')) for r in ko], len(fl), sorted(r['i'] for r in fl), min(h), np.median(h), np.median([r['fuel'] for r in rs if not exc(r)])))
    b = sum(1 for i in com if prim(A3[i]) and not prim(A2[i])); c = sum(1 for i in com if prim(A2[i]) and not prim(A3[i]))
    print('  paires discordantes : A3 seul %d, A\'\' seul %d ; McNemar exact unilateral (indicatif) p = %.3g' % (b, c, stats.binomtest(b, b + c, 0.5, 'greater').pvalue if b + c else 1.0))
    ok = [i for i in com if not exc(A3[i]) and not exc(A2[i]) and not filet(A3[i]) and not filet(A2[i])]
    for f_, u in (('fuel', 'kg'), ('hmin_cont_m', 'm')):
        d = np.array([A3[i][f_] - A2[i][f_] for i in ok])
        if len(d) > 1:
            m = d.mean(); h_ = stats.t.ppf(0.95, len(d) - 1) * d.std(ddof=1) / math.sqrt(len(d))
            print('  A3 - A\'\' %s (paires sans filet, n=%d) : %+.3f [%+.3f ; %+.3f] %s' % (f_, len(d), m, m - h_, m + h_, u))
    ev = [(i, e[0], e[1], e[2] if len(e) > 2 else None) for i, r in A3.items() for e in (r.get('nurel') or {}).get('rel', [])]
    by = {}
    for e in ev: by[e[1]] = by.get(e[1], 0) + 1
    print('  nurel : %d declenchements dans %d tirages ; par noeud %s ; nu apres > 1e-3 : %s' % (len(ev), len(set(e[0] for e in ev)), dict(sorted(by.items())), [(e[0], e[1]) for e in ev if e[3] is None or e[3] > 1e-3]))
    early = [e for e in ev if e[1] <= 24]
    print('  declenchements aux noeuds <= 24 (avant la zone certifiee 28-38, risque P25 de Q95) : %d' % len(early))
