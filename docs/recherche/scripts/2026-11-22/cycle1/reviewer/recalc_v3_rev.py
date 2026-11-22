"""recalc_v3_rev.py -- Reviewer, nuit du 22 nov. 2026, cycle 1. Recalcul INDEPENDANT du confirmatoire v3 (A3 = A''' = A'' + nurel=1e-3).
N'importe ni stats_conf3.py ni chk_conf3.py. Ecrit et hache AVANT la fin du confirmatoire (SHA_GABARIT_v3.txt).
Definitions (plan v3 par. 3, critere principal du 17) :
  contact  = pas d'exception ET td.landed ET |td.vz| <= 1,5 ET td.vh <= 0,5 ET fuel <= 274
  principal = contact ET hmin_cont_m > 10 ET rh_map_m < 100 ; le filet (fb38 non vide) compte comme succes
Regles : H1  = borne CP unilaterale 90 % de (n-k)/n >= 0,990 sur les n tirages contigus L2 3100.. (n=390 <=> k<=1)
         H1' = meme regle sur P3 3500.. (n=230 <=> k=0)
         H2' = McNemar exact unilateral (A3 meilleur que A'') sur les paires communes 3100-3299
         Futilite : k_f >= 3 sur L2 3100-3199
Doublons : le PREMIER enregistrement est garde (aucun tirage refait). H_stop : option hstop=HH:MM:SS + prog=<progress.txt> ;
on ne garde alors que les blocs dont la ligne "<tag> <bloc> fin HH:MM:SS" est <= H_stop (n contigu a H_stop).
Usage : python3 -I recalc_v3_rev.py <dossier W> [hstop=06:35:00 prog=<chemin progress.txt>]"""
import json, os, sys, csv, math
from scipy import stats

W = sys.argv[1]
kw = dict(a.split('=', 1) for a in sys.argv[2:])
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(W, 'DELTAS_v3.csv')))}

def blocs_finis(tag):
    """Blocs (premiere graine) termines avant H_stop selon progress.txt ; None si pas de H_stop."""
    if 'hstop' not in kw: return None
    hs = kw['hstop']; ok = set()
    for l in open(kw['prog']):
        p = l.split()
        if len(p) >= 4 and p[0] == tag and p[2] == 'fin' and p[3] <= hs: ok.add(int(p[1]))
    return ok

def charge(nm, first, nmax, tag):
    seen = {}; bad = 0; dup = []
    p = os.path.join(W, nm)
    if os.path.exists(p):
        for l in open(p):
            if not l.strip(): continue
            try: r = json.loads(l)
            except ValueError: bad += 1; continue
            if r['i'] in seen: dup.append(r['i'])
            else: seen[r['i']] = r
    fin = blocs_finis(tag)
    n = 0
    while n < nmax and (first + n) in seen and (fin is None or (first + n) // 10 * 10 in fin): n += 1
    print('[%s] illisibles %d, doublons %s, n contigu %d (%d..%d)%s' % (nm, bad, dup[:5], n, first, first + n - 1, '' if fin is None else ' [coupe a H_stop %s]' % kw['hstop']))
    return {first + k: seen[first + k] for k in range(n)}

def exc(r): return 'exc' in r or 'td' not in r or r.get('td') is None
def contact(r):
    if exc(r): return False
    t = r['td']; return bool(t['landed']) and abs(t['vz']) <= 1.5 and t['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] is not None and r['hmin_cont_m'] > 10 and r['rh_map_m'] is not None and r['rh_map_m'] < 100
def filet(r): return bool(r.get('fb38'))
def cp_low(s, n): return 0.0 if s == 0 else float(stats.beta.ppf(0.10, s, n - s + 1))

def strate(d): return ('D' if d >= 0.005 else 'B') + ('N' if abs(d) <= 0.005 else '')

def resume(nm, R):
    n = len(R); k = sum(not prim(r) for r in R.values()); nf = sum(filet(r) for r in R.values())
    b = cp_low(n - k, n) if n else float('nan')
    print('%s : n=%d, echecs %d %s, borne CP90u %.3f %% -> %s ; filets %d (%.1f %%)' % (nm, n, k, [i for i in R if not prim(R[i])][:12], 100 * b,
          'ACCEPTEE' if n and b >= 0.990 else 'REJETEE', nf, 100 * nf / n if n else float('nan')))
    for s in 'DBN':
        sub = [r for i, r in R.items() if s in strate(DT[i])]
        if sub: print('   strate %s : %d tirages, echecs %d, filets %d' % (s, len(sub), sum(not prim(r) for r in sub), sum(filet(r) for r in sub)))
    h = sorted(r['hmin_cont_m'] for r in R.values() if not exc(r) and r.get('hmin_cont_m') is not None)
    if h: print('   hmin min %.2f ; 1er centile (rang %d) %.2f ; part >= 20 m %d/%d' % (h[0], max(0, int(0.01 * len(h))), h[max(0, int(0.01 * len(h)))], sum(x >= 20 for x in h), n))
    return k, n

L2 = charge('CONF3_L2.jsonl', 3100, 390, 'L2'); A = charge('CONF3_A2.jsonl', 3100, 200, 'A2'); P3 = charge('CONF3_P3.jsonl', 3500, 230, 'P3')
print('\n--- H1 / H1\'')
resume('L2 A3 (H1)', L2); resume('A2 = A\'\' (bras apparie)', A); resume('P3 A3 (H1\')', P3)
kf = [i for i in range(3100, 3200) if i in L2 and not prim(L2[i])]
print('\n--- Futilite : k_f = %d sur %d presents %s -> %s' % (len(kf), sum(i in L2 for i in range(3100, 3200)), kf, 'ARRET' if len(kf) >= 3 else 'continue'))
c = sorted(set(L2) & set(A))
if c:
    b = sum(prim(L2[i]) and not prim(A[i]) for i in c); cc = sum(prim(A[i]) and not prim(L2[i]) for i in c)
    p = 1.0 if b + cc == 0 else sum(math.comb(b + cc, j) for j in range(b, b + cc + 1)) / 2.0 ** (b + cc)
    print('\n--- H2\' : %d paires ; A3 seul succes %d, A\'\' seul succes %d ; McNemar exact unilateral p = %.4g -> %s' % (len(c), b, cc, p, 'significatif (p<0,05)' if p < 0.05 else 'non significatif'))
    for s in 'DBN':
        cs = [i for i in c if s in strate(DT[i])]
        print('   strate %s : %d paires ; echecs A3 %d ; echecs A\'\' %d ; filets A3 %d ; filets A\'\' %d' % (s, len(cs), sum(not prim(L2[i]) for i in cs), sum(not prim(A[i]) for i in cs), sum(filet(L2[i]) for i in cs), sum(filet(A[i]) for i in cs)))
    for lab, sel in (('toutes paires sans exception', lambda i: True), ('paires sans filet', lambda i: not filet(L2[i]) and not filet(A[i]))):
        cj = [i for i in c if not exc(L2[i]) and not exc(A[i]) and sel(i)]
        if cj:
            dh = sorted(L2[i]['hmin_cont_m'] - A[i]['hmin_cont_m'] for i in cj)
            print('   (j) hmin A3 - A\'\' (%s, n=%d) : min %+.2f, 1er centile %+.2f, mediane %+.2f' % (lab, len(cj), dh[0], dh[int(0.01 * len(dh))], dh[len(dh) // 2]))
    cf = [i for i in c if contact(L2[i]) and contact(A[i])]
    if cf:
        df = [L2[i]['fuel'] - A[i]['fuel'] for i in cf]; m = sum(df) / len(df)
        cfn = [i for i in cf if not filet(L2[i]) and not filet(A[i])]; mn = sum(L2[i]['fuel'] - A[i]['fuel'] for i in cfn) / max(1, len(cfn))
        print('   ergols A3 - A\'\' : moyenne %+.3f kg (contact des deux, n=%d) ; %+.3f kg (sans filet, n=%d)' % (m, len(cf), mn, len(cfn)))
for nm, R in (('L2', L2), ('P3', P3)):
    rel = [len((R[i].get('nurel') or {}).get('rel', [])) for i in R if not exc(R[i])]
    sansn = sum(1 for i in R if not exc(R[i]) and 'nurel' not in R[i])
    print('   (j) %s : nurel declenche sur %d/%d graines, %d liberations ; enregistrements sans champ nurel : %d (attendu 0)' % (nm, sum(1 for x in rel if x), len(rel), sum(rel), sansn))
print('   controle bras A\'\' : enregistrements AVEC champ nurel : %d (attendu 0)' % sum(1 for r in A.values() if 'nurel' in r))
