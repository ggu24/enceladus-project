"""Correctif d'AFFICHAGE des strates de ana_fbv_pilote.py (hache, cycle 2, laisse intact) -- Experimentateur, cycle 3, 23 nov. 2026.
Constat : dans le hache, STR = {D: d>=0,005 ; B: d<0,005 ; N: |d|<=0,005} (l. 66, copie de la definition du plan, l. 6 de la docstring) :
D et B forment une partition, N est une sous-strate CHEVAUCHANTE (presque entierement dans B), et strate(i) (l. 67) concatene les etiquettes
('BN' = B et N). Les comptes D+B+N = 10+15+3 = 28 paires (et 150+250+100 = 500 graines) comptent donc deux fois les graines N.
Ici : meme lecture, partition explicite en trois strates disjointes  D : d >= 0,5 % ; N : |d| <= 0,5 % et d < 0,5 % ; B- : d < -0,5 %,
plus la ligne B (= N u B-) du hache pour retrouver ses chiffres. Definitions de succes recopiees du hache (stats_conf3.py).
Usage (depuis ce dossier) : python3 -I strates_corrige.py [--code ../../cycle2/ingenieur/code]"""
import json, csv, os, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('--code', default=os.path.join('..', '..', 'cycle2', 'ingenieur', 'code')); a = ap.parse_args()
C = a.code if os.path.isabs(a.code) else os.path.join(HERE, a.code)
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(C, 'DELTAS_fbv.csv')))}
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def rd(fs): return [json.loads(l) for f in fs for l in open(os.path.join(C, f))]
A = {}
for r in rd(['FBV_A2_p1.jsonl', 'FBV_A2_p2.jsonl']):
    if 5000 <= r['i'] < 5400: A.setdefault(r['i'], r)
F = {r['i']: r for r in rd(['FBV_V_q1.jsonl', 'FBV_V_q2.jsonl'])}
P = sorted(i for i in A if A[i].get('fb38') and i in F)
PART = [('D  (d >= +0,5 %)', lambda d: d >= 0.005), ('N  (|d| <= 0,5 %, d < +0,5 %)', lambda d: abs(d) <= 0.005 and d < 0.005),
        ('B- (d < -0,5 %)', lambda d: d < -0.005), ('[B du hache = N u B-]', lambda d: d < 0.005)]
lab = lambda i: next(n.split()[0] for n, f in PART[:3] if f(DT[i]))
print('graines A\'\' : %d ; paires a filet : %d ; d = +0,005 exactement : %d' % (len(A), len(P), sum(DT[i] == 0.005 for i in A)))
print('\n== A\'\' (bras 1), partition disjointe')
tot = 0
for n, f in PART:
    sub = [A[i] for i in A if f(DT[i])]
    if not n.startswith('['): tot += len(sub)
    print('  %-30s : n %3d, principal %3d, filets %2d, echecs %2d' % (n, len(sub), sum(map(prim, sub)), sum(bool(r.get('fb38')) for r in sub), sum(not prim(r) for r in sub)))
print('  somme des trois strates disjointes : %d (doit valoir %d)' % (tot, len(A)))
print('\n== Paires a filet, partition disjointe')
tot = 0
for n, f in PART:
    cs = [i for i in P if f(DT[i])]
    if not n.startswith('['): tot += len(cs)
    print('  %-30s : %2d paires ; echecs A\'\' %d, echecs fbv %d ; ergols fbv max %s ; graines %s' % (n, len(cs), sum(not prim(A[i]) for i in cs),
          sum(not prim(F[i]) for i in cs), '%.2f' % max(F[i]['fuel'] for i in cs) if cs else '-', cs))
print('  somme des trois strates disjointes : %d (doit valoir %d)' % (tot, len(P)))
print('\n  etiquette corrigee des graines marquees BN dans le hache : %s' % {i: lab(i) for i in P if abs(DT[i]) <= 0.005})
