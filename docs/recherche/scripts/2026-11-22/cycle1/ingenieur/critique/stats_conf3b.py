"""Statistiques du confirmatoire v3, A3 = A''' (22 nov. 2026 ; derive de stats_conf.py du 21 par diff minimal). Ecrit et hache AVANT le premier tirage.
Definitions reprises de chk_c3.py (20 nov., Reviewer) : contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ;
principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ; site vrai = contact ET td.rh<100 ET hmin>10 ;
crash = exc OU non pose OU hmin<=0 OU |vz|>1,5 OU vh>0,5 ; filet = champ fb38 non vide. CP unilaterale 90 %.
Strates (plan v2, table uniforme stratifiee) : D = delta >= 0,5 % ; B = delta < 0,5 % ; N = |delta| <= 0,5 % (pres du nominal).
H1 : L2 au plus 1 echec (n=390) ; H1' : P3 0 echec (n=230) ; H2' : McNemar exact unilateral (A3 meilleur que A2 = A'') sur les paires 3100-3299 ; (j) nurel.
n analyse = tirages contigus depuis la 1re graine du bloc (controle doublons/trous).
Usage : python3 -I stats_conf.py <dossier W>
[22 nov. c1, Ingenieur] COPIE stats_conf3b.py (le fichier hache stats_conf3.py reste intact) : R1 libelles A3 / A'' (au lieu de A'' / A),
R3 regle CP>=99,0 %% sur n contigus (v2c C1) imprimee a cote de la regle litterale, R4 doublons : le PREMIER enregistrement est garde. Aucun autre changement."""
import json, os, sys, math, csv
import numpy as np
from scipy import stats
W = sys.argv[1]
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(W, 'DELTAS_v3.csv')))}
def load(nm, first):
    p = os.path.join(W, nm); L = []
    if os.path.exists(p):
        for l in open(p):
            try: L.append(json.loads(l))
            except Exception: print('  ligne illisible dans', nm)
    ids = [r['i'] for r in L]
    dup = len(ids) - len(set(ids)); D = {}
    for r in L: D.setdefault(r['i'], r)   # [c1b R4] le PREMIER enregistrement est garde (aucun tirage refait selon le plan), comme chk_conf3.py
    n = 0
    while first + n in D: n += 1
    hors = [i for i in D if not (first <= i < first + n)]
    print('%s : %d lignes, %d doublons, contigus %d (%d-%d), hors contiguite %s' % (nm, len(L), dup, n, first, first + n - 1, sorted(hors)[:10]))
    return {i: D[i] for i in range(first, first + n)}
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def crash(r): return exc(r) or (not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5
filet = lambda r: bool(r.get('fb38'))
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
def cpi(k, n):  # IC bilateral 90 % Clopper-Pearson d'une proportion k/n
    lo = 0.0 if k == 0 else stats.beta.ppf(0.05, k, n - k + 1); hi = 1.0 if k == n else stats.beta.ppf(0.95, k + 1, n - k)
    return '%d/%d = %.1f %% [%.1f ; %.1f]' % (k, n, 100 * k / n, 100 * lo, 100 * hi)
def tci(d):
    d = np.asarray(d, float); n = len(d)
    if n < 2: return 'n<2'
    m = d.mean(); h = stats.t.ppf(0.95, n - 1) * d.std(ddof=1) / math.sqrt(n); return '%+.2f [%+.2f ; %+.2f] (n=%d)' % (m, m - h, m + h, n)
STR = {'D': lambda d: d >= 0.005, 'B': lambda d: d < 0.005, 'N': lambda d: abs(d) <= 0.005}
def bloc(nm, R, a2=True):
    rs = [R[k] for k in sorted(R)]; n = len(rs)
    print('\n== %s : n = %d' % (nm, n))
    if not n: return
    kp = sum(map(prim, rs))
    print('  principal %d/%d, echecs %d, CP90u %.2f %%' % (kp, n, n - kp, 100 * cp(kp, n)))
    for r in rs:
        if not prim(r):
            print('   ECHEC graine %d delta %+.4f exc %s hmin %s rh_map %s td %s fuel %s filet %s why %s' % (r['i'], DT[r['i']], r.get('exc'), r.get('hmin_cont_m'), r.get('rh_map_m'), r.get('td'), r.get('fuel'), r.get('fb38'), r.get('why')))
    ok = [r for r in rs if not exc(r)]; h = np.array([r['hmin_cont_m'] for r in ok])
    print('  (a) site vrai %s' % cpi(sum(map(site, rs)), n))
    print('  (b) hmin>=20 m %s ; hmin min %.1f, 1er centile %.1f, mediane %.1f' % (cpi(int((h >= 20).sum()), n), h.min(), np.percentile(h, 1), np.median(h)))
    print('  (c) filet %s' % cpi(sum(map(filet, rs)), n))
    print('  (d) crash %d' % sum(map(crash, rs)))
    gb = [r['i'] for r in ok if r.get('gd', {}).get('n_bad', 0) > 0]
    print('  (e) n_exe_gap>0 : %d ; gd n_bad>0 : %d %s ; replis a/b/c : %s' % (sum(1 for r in ok if r.get('n_exe_gap', 0) > 0), len(gb), gb[:10],
          tuple(sum(r.get('gd', {}).get(x, 0) for r in ok) for x in 'abc')))
    if a2:
        e = [abs(r['dh_final'] - DT[r['i']]) for r in ok if r.get('dh_final') is not None]
        if e: print('  (f) |dh_final - delta| mediane %.4f max %.4f (n=%d)' % (np.median(e), max(e), len(e)))
        x = np.array([DT[r['i']] * 100 for r in ok]); y = np.array([r['fuel'] for r in ok])
        if len(x) > 2: s = stats.linregress(x, y); print('  (g) ergols = %.2f + %.3f kg/%% * delta (r=%.2f), ergols med %.2f' % (s.intercept, s.slope, s.rvalue, np.median(y)))
    tv = [(r['i'], r['tov']) for r in ok if isinstance(r.get('tov'), dict) and r['tov'].get('nb', 0) > 0]
    print('  (h) tov nb>0 : %d %s' % (len(tv), tv[:10]))
    for s_, f in STR.items():
        sub = [r for r in rs if f(DT[r['i']])]
        if sub:
            hs = np.array([r['hmin_cont_m'] for r in sub if not exc(r)])
            print('  (i) strate %s : principal %d/%d (CP90u %.2f %%), hmin>=20 %d/%d, hmin min %.1f, filet %d' % (s_, sum(map(prim, sub)), len(sub), 100 * cp(sum(map(prim, sub)), len(sub)),
                  int((hs >= 20).sum()), len(sub), hs.min() if len(hs) else float('nan'), sum(map(filet, sub))))
L2 = load('CONF3_L2.jsonl', 3100); A = load('CONF3_A2.jsonl', 3100); P3 = load('CONF3_P3.jsonl', 3500)
bloc('L2 (A3)', L2); bloc('A2 (bras A\'\')', A); bloc('P3 (A3)', P3)
print('\n== Hypotheses')
k2 = len(L2) - sum(map(prim, L2.values())); print('  H1  (L2, <=1 echec) : %d echecs sur %d -> litteral %s ; regle CP>=99,0 %% sur n contigus (v2c C1) -> %s (borne %.3f %%)' % (k2, len(L2), 'ACCEPTEE' if k2 <= 1 and len(L2) == 390 else ('non atteinte' if k2 > 1 else 'n incomplet (%d/390)' % len(L2)), 'ACCEPTEE' if len(L2) and cp(len(L2) - k2, len(L2)) >= 0.990 else 'REJETEE', 100 * cp(len(L2) - k2, len(L2)) if len(L2) else float('nan')))
k3 = len(P3) - sum(map(prim, P3.values())); print('  H1\' (P3, 0 echec)   : %d echecs sur %d -> litteral %s ; regle CP>=99,0 %% sur n contigus (v2c C1) -> %s (borne %.3f %%)' % (k3, len(P3), 'ACCEPTEE' if k3 == 0 and len(P3) == 230 else ('non atteinte' if k3 > 0 else 'n incomplet (%d/230)' % len(P3)), 'ACCEPTEE' if len(P3) and cp(len(P3) - k3, len(P3)) >= 0.990 else 'REJETEE', 100 * cp(len(P3) - k3, len(P3)) if len(P3) else float('nan')))
c = sorted(set(L2) & set(A))
if c:
    n10 = sum(prim(L2[k]) and not prim(A[k]) for k in c); n01 = sum(prim(A[k]) and not prim(L2[k]) for k in c)
    p = 1.0 if n10 + n01 == 0 else float(stats.binom.sf(n10 - 1, n10 + n01, 0.5))
    print('  H2\' : %d paires ; A3 seul %d, A\'\' seul %d ; McNemar exact unilateral p = %.3g' % (len(c), n10, n01, p))
    for s_, f in STR.items():
        cs = [k for k in c if f(DT[k])]
        print('      strate %s : %d paires, echecs A3 %d, echecs A\'\' %d' % (s_, len(cs), sum(not prim(L2[k]) for k in cs), sum(not prim(A[k]) for k in cs)))
    cc = [k for k in c if contact(L2[k]) and contact(A[k])]
    d = [L2[k]['fuel'] - A[k]['fuel'] for k in cc]
    if len(d) > 1:
        print('  ergols A3 - A\'\' (paires avec contact des deux, filets COMPRIS : relevees au filet) : %s ; Wilcoxon bil. p = %.3g' % (tci(d), stats.wilcoxon(d).pvalue if any(d) else 1.0))
    cn = [k for k in cc if abs(DT[k]) <= 0.005]
    if len(cn) > 1: print('  ergols A3 - A\'\', strate N (|delta|<=0,5 %%) : %s' % tci([L2[k]['fuel'] - A[k]['fuel'] for k in cn]))

# (j) [v3] declenchements de nurel et hmin apparie A3 - A2 (A3 = A''' = A'' + nurel ; A2 = A'')
print('\n== Co-critere (j)')
for nm, R_ in (('L2', L2), ('P3', P3)):
    rel = [(k, len(R_[k].get('nurel', {}).get('rel', []))) for k in sorted(R_) if not exc(R_[k])]
    print('  (j) %s : graines avec nurel declenche %d/%d, liberations %d' % (nm, sum(1 for _, x in rel if x), len(rel), sum(x for _, x in rel)))
cj = [k for k in c if not exc(L2[k]) and not exc(A[k]) and not filet(L2[k]) and not filet(A[k])]
if cj:
    dh = np.array([L2[k]['hmin_cont_m'] - A[k]['hmin_cont_m'] for k in cj]); df = [L2[k]['fuel'] - A[k]['fuel'] for k in cj]
    print('  (j) hmin A3 - A2 (paires sans filet, n=%d) : min %+.2f, 1er centile %+.2f, moyenne %s ; ergols A3 - A2 %s' % (len(cj), dh.min(), np.percentile(dh, 1), tci(dh), tci(df)))
if c:
    import math as _m
    # Newcombe apparie (methode 10) IC 90 %% de p(A3) - p(A2) (taux de succes du critere principal)
    n = len(c); a = sum(prim(L2[k]) and prim(A[k]) for k in c); b = n10; cc_ = n01; d_ = n - a - b - cc_
    z = 1.6449
    def wil(x, m):
        p_ = x / m; den = 1 + z * z / m; ctr = (p_ + z * z / (2 * m)) / den; h_ = z * _m.sqrt(p_ * (1 - p_) / m + z * z / (4 * m * m)) / den; return ctr - h_, ctr + h_
    p1, p2 = (a + b) / n, (a + cc_) / n; l1, u1 = wil(a + b, n); l2, u2 = wil(a + cc_, n)
    A_ = (a + b) * (cc_ + d_) * (a + cc_) * (b + d_); C_ = a * d_ - b * cc_
    phi = 0.0 if A_ == 0 else (max(C_ - n / 2, 0) if C_ > 0 else (min(C_ + n / 2, 0) if C_ < 0 else 0)) / _m.sqrt(A_)
    dd = p1 - p2
    lo = dd - _m.sqrt((p1 - l1) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2) + (u2 - p2) ** 2)
    hi = dd + _m.sqrt((u1 - p1) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2) + (p2 - l2) ** 2)
    print('  H2\' Newcombe apparie IC 90 %% de p(A3) - p(A2) : %+.4f [%+.4f ; %+.4f]' % (dd, lo, hi))
