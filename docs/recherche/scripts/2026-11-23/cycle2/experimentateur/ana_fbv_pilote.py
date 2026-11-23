"""Analyse du pilote pre-enregistre A'' / A''+fbv (PLAN_FILET_FBV_24_v0.md, Reviewer, 23 nov. cycle 1). Ecrit et hache AVANT les resultats
(Experimentateur, 23 nov. cycle 2), teste sur des donnees factices construites a partir de CONF3_A2.jsonl.
Definitions recopiees de stats_conf3.py (22 nov., l. 2-4 et 34-40) et de stats_tw.py (23 nov., cycle 1, ingenieur/mc_tw) :
  contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ; principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ;
  site vrai = contact ET td.rh<100 ET hmin>10 ; crash = exc OU non pose OU hmin<=0 OU |vz|>1,5 OU vh>0,5 ; filet = champ fb38 non vide ;
  CP unilaterale 90 % ; strates D = delta>=0,5 %, B = delta<0,5 %, N = |delta|<=0,5 %.
Bras A'' : graines contigues depuis --first (n analyse = tirages contigus, rien d'exclu). Bras fbv : rejoue seulement sur les graines a filet
de A'' + 10 graines de controle ; les graines sans filet hors controle sont, par construction du plan (l. 9), identiques a A'' (paires concordantes).
Sorties : H3 (McNemar exact unilateral sur les paires a filet), garde-fou ergols (>274 kg, bras fbv), echecs vz / vh, hmin, strates,
non-regression (controles compares feuille a feuille par cmp_id.py du 22, exclusions cpu, t_replan_med_s, fbtrace, fbv),
marge d'arret a azc au declenchement (prediction de l'issue A'') et marge physique du bras fbv.
Amendement v1 (Reviewer, cycle 2) applique : L2 = controles (un controle a filet compte dans L1 et L2, compare seulement s'il n'a pas de filet) ;
invalidation si une difference sur un controle sans filet OU si fb38 differe sur une graine de L1 ; ensemble analyse = plus long prefixe contigu
5000..N du bras 1 tel que toutes les graines de L1 et L2 <= N ont leur rejeu fbv (rien apres N n'est lu pour H3).
Usage : python3 -I ana_fbv_pilote.py --a A1.jsonl[,A2.jsonl] --f F1.jsonl[,F2.jsonl] --deltas DELTAS.csv [--first 5000] [--n 400] [--csv paires.csv]
(ex. pilote : --a code/FBV_A2_p1.jsonl,code/FBV_A2_p2.jsonl --f code/FBV_V_q1.jsonl,code/FBV_V_q2.jsonl --deltas code/DELTAS_fbv.csv)"""
import json, os, sys, csv, math, argparse, subprocess, tempfile
import numpy as np
from scipy import stats

CMP_ID = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/cycle2/ingenieur/tw/cmp_id.py'
CTRL = [5007, 5049, 5091, 5133, 5175, 5217, 5259, 5301, 5343, 5385]          # graines de controle (consigne du cycle 2)
EXCL = 'fbtrace,fbv'                    # + cpu, t_replan_med_s exclus d'office par cmp_id.py ; fbv = champ ajoute par le patch (diff l. 43)
AZC, VTD, A_PHYS, FBV0, FBVH, FUELMAX = 0.04, 1.5, 0.066, 1.0, 20.0, 274.0   # A_PHYS : T_max/m - g median, fbtrace du cycle 1 (ana_fbv2_sortie.txt)

ap = argparse.ArgumentParser(); ap.add_argument('--a', required=True); ap.add_argument('--f', required=True); ap.add_argument('--deltas', required=True)
ap.add_argument('--first', type=int, default=5000); ap.add_argument('--n', type=int, default=400); ap.add_argument('--csv'); ap.add_argument('--ctrl', default=None)
A_ = ap.parse_args()
ctrl = CTRL if A_.ctrl is None else [int(x) for x in A_.ctrl.split(',')]
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(A_.deltas))}

def readj(p):
    L = []
    for k, l in enumerate(open(p)):
        try: L.append(json.loads(l))
        except Exception: print('  ligne %d illisible dans %s' % (k + 1, p))
    return L
def readm(ps):
    L = []
    for p in ps.split(','): L += readj(p)
    return L
def load_a(p, first):
    L = readm(p); ids = [r['i'] for r in L]; D = {r['i']: r for r in L}; n = 0
    while first + n in D: n += 1
    hors = sorted(i for i in D if not (first <= i < first + n))
    print('%s : %d lignes, %d doublons, contigus %d (%d-%d), hors contiguite %s' % (os.path.basename(p), len(L), len(ids) - len(set(ids)), n, first, first + n - 1, hors[:10]))
    return {i: D[i] for i in range(first, first + n)}
def load_f(p):
    L = readm(p); ids = [r['i'] for r in L]; dup = sorted({i for i in ids if ids.count(i) > 1})
    print('%s : %d lignes, %d graines, doublons %s' % (os.path.basename(p), len(L), len(set(ids)), dup[:10]))
    D = {}
    for r in L: D.setdefault(r['i'], r)          # 1re occurrence (rien n'est refait)
    return D

exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def crash(r): return exc(r) or (not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5
filet = lambda r: bool(r.get('fb38'))
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
def cpi(k, n):
    if n == 0: return '0/0'
    lo = 0.0 if k == 0 else stats.beta.ppf(0.05, k, n - k + 1); hi = 1.0 if k == n else stats.beta.ppf(0.95, k + 1, n - k)
    return '%d/%d = %.1f %% [%.1f ; %.1f]' % (k, n, 100 * k / n, 100 * lo, 100 * hi)
STR = {'D': lambda d: d >= 0.005, 'B': lambda d: d < 0.005, 'N': lambda d: abs(d) <= 0.005}
def strate(i): d = DT.get(i); return '?' if d is None else ('D' if d >= 0.005 else 'B') + ('N' if abs(d) <= 0.005 else '')
fail_vz = lambda r: (not exc(r)) and abs(r['td']['vz']) > 1.5
fail_vh = lambda r: (not exc(r)) and r['td']['vh'] > 0.5
over = lambda r: (not exc(r)) and r['fuel'] > FUELMAX
def why(r):
    if exc(r): return 'exc'
    w = [x for x, c in (('pose', not r['td']['landed']), ('vz', fail_vz(r)), ('vh', fail_vh(r)), ('ergols', over(r)), ('hmin', r['hmin_cont_m'] <= 10), ('rh_map', r['rh_map_m'] >= 100)) if c]
    return '+'.join(w) or '-'
def marge_azc(b): return b['h_m'] - (b['vz'] ** 2 - VTD ** 2) / (2 * AZC)                       # marge_azc.py (cycle 1), l. 18
def a_phys(r):
    ft = r.get('fbtrace')
    if ft:
        c = ft['cols']; row = ft['rows'][0]
        try: return float(row[c.index('umax')]) - float(row[c.index('gz_est')])
        except Exception: pass
    return A_PHYS
def marge_fbv(b, a): return (b['h_m'] - FBVH) - (b['vz'] ** 2 - FBV0 ** 2) / (2 * a)            # arret a v0 = 1 m/s avant fbvh = 20 m, autorite physique

def bloc(nm, rs):
    n = len(rs); print('\n== %s : n = %d' % (nm, n))
    if not n: return
    kp = sum(map(prim, rs)); ok = [r for r in rs if not exc(r)]; h = np.array([r['hmin_cont_m'] for r in ok]); fu = np.array([r['fuel'] for r in ok])
    print('  principal %d/%d, echecs %d, CP90u %.2f %%' % (kp, n, n - kp, 100 * cp(kp, n)))
    print('  site vrai %s ; filet %s ; crash %d ; exc %d' % (cpi(sum(map(site, rs)), n), cpi(sum(map(filet, rs)), n), sum(map(crash, rs)), n - len(ok)))
    if len(h): print('  hmin min %.1f (graine %d), 1er centile %.1f, mediane %.1f ; hmin<=10 : %d' % (h.min(), ok[int(h.argmin())]['i'], np.percentile(h, 1), np.median(h), int((h <= 10).sum())))
    if len(fu): print('  ergols moy %.2f, max %.2f (graine %d), >274 : %d' % (fu.mean(), fu.max(), ok[int(fu.argmax())]['i'], int((fu > FUELMAX).sum())))
    print('  echecs en vz %d, en vh %d, ergols %d' % (sum(map(fail_vz, rs)), sum(map(fail_vh, rs)), sum(map(over, rs))))
    for r in rs:
        if not prim(r):
            print('   ECHEC graine %d strate %s delta %s filet %s | %s | td %s fuel %s hmin %s rh_map %s' % (r['i'], strate(r['i']), DT.get(r['i']), bool(r.get('fb38')), why(r),
                  {k: r['td'][k] for k in ('landed', 'vz', 'vh', 'rh')} if not exc(r) else r.get('exc'), r.get('fuel'), r.get('hmin_cont_m'), r.get('rh_map_m')))
    for s_, f in STR.items():
        sub = [r for r in rs if r['i'] in DT and f(DT[r['i']])]
        if sub: print('  strate %s : principal %d/%d (CP90u %.2f %%), filet %d, echecs vz %d vh %d' % (s_, sum(map(prim, sub)), len(sub), 100 * cp(sum(map(prim, sub)), len(sub)),
                      sum(map(filet, sub)), sum(map(fail_vz, sub)), sum(map(fail_vh, sub))))
    nd = [r['i'] for r in rs if r['i'] not in DT]
    if nd: print('  ATTENTION graines sans delta dans la table : %s' % nd[:10])

print('# ana_fbv_pilote.py :', ' '.join(sys.argv[1:]))
A = load_a(A_.a, A_.first); F = load_f(A_.f)
# amendement v1 par. 6 : prefixe contigu 5000..N avec tous les rejeux de L1 et L2 <= N presents
need = [i for i in sorted(A) if (filet(A[i]) or i in ctrl) and i not in F]
if need:
    N = need[0] - 1; print('  PREFIXE (amendement v1 par. 6) : rejeu fbv absent pour %s ; ensemble analyse %d-%d' % (need[:10], A_.first, N))
    A = {i: A[i] for i in A if i <= N}; F = {i: F[i] for i in F if i <= N}
else: print('  PREFIXE (amendement v1 par. 6) : tous les rejeux L1/L2 presents ; ensemble analyse %d-%d' % (A_.first, A_.first + len(A) - 1))
ctrl = [g for g in ctrl if g in A]
TMP = tempfile.mkdtemp(prefix='ana_fbv_'); FA = os.path.join(TMP, 'A.jsonl'); FF = os.path.join(TMP, 'F.jsonl')
open(FA, 'w').write(''.join(json.dumps(A[i]) + '\n' for i in sorted(A))); open(FF, 'w').write(''.join(json.dumps(F[i]) + '\n' for i in sorted(F)))
if len(A) != A_.n: print('  ATTENTION n contigu A\'\' = %d different du n prevu %d (n analyse = tirages contigus)' % (len(A), A_.n))
fil = [i for i in sorted(A) if filet(A[i])]
bloc('A\'\' (bras 1)', [A[i] for i in sorted(A)])
bloc('A\'\'+fbv (bras 2, graines rejouees seulement)', [F[i] for i in sorted(F)])

# --- couverture du bras fbv
print('\n== Couverture du bras fbv')
manq = [i for i in fil if i not in F]; mctl = [i for i in ctrl if i not in F]
extra = sorted(i for i in F if i not in fil and i not in ctrl); horsA = sorted(i for i in F if i not in A)
print('  filets A\'\' : %d ; rejoues en fbv : %d ; MANQUANTS %s' % (len(fil), len(fil) - len(manq), manq))
print('  controles presents %d/%d ; manquants %s ; controles qui sont des filets A\'\' : %s' % (len(ctrl) - len(mctl), len(ctrl), mctl, [i for i in ctrl if i in A and filet(A[i])]))
print('  graines fbv ni filet ni controle : %s ; hors du bloc A\'\' contigu : %s' % (extra[:10], horsA[:10]))
nf_f = [i for i in sorted(F) if i in A and filet(F[i]) != filet(A[i])]
print('  graines ou le declenchement differe entre bras (doit etre vide, plan l. 9) : %s' % nf_f)
dfb = [i for i in fil if i in F and filet(F[i]) and F[i]['fb38'] != A[i]['fb38']]
print('  filets dont l\'etat au declenchement (fb38) differe : %s' % dfb)

# --- non-regression : controles feuille a feuille (cmp_id.py du 22)
print('\n== Non-regression (cmp_id.py, exclus cpu, t_replan_med_s, %s)' % EXCL)
nreg = []
for g in [i for i in sorted(F) if i in A and not filet(A[i])]:
    # cmp_id lit des fichiers : on lui passe les deux jsonl tels quels (il prend la 1re ligne de la graine dans chacun)
    p = subprocess.run([sys.executable, '-I', CMP_ID, FA, FF, str(g), EXCL], capture_output=True, text=True)
    print('  ' + (p.stdout.strip() or p.stderr.strip()) + ('  [controle]' if g in ctrl else '  [HORS PLAN]'))
    if p.returncode != 0: nreg.append(g)
    p2 = subprocess.run([sys.executable, '-I', CMP_ID, FA, FF, str(g), 'fbtrace'], capture_output=True, text=True)
    if p2.returncode != 0 and p.returncode == 0: print('     (note : avec fbv non exclu, %s)' % p2.stdout.strip().split(' : ')[-1][:120])
nok = sum(1 for g in ctrl if g in F and g not in nreg)
cf = [g for g in ctrl if g in A and filet(A[g])]
print('  controles sans filet identiques %d/%d (controles a filet, comptes dans L1 : %s) ; graines differentes : %s' % (nok - len(cf), len(ctrl) - len(cf), cf, nreg))
inval = bool(nreg) or bool(dfb) or bool(nf_f)
print('  VERDICT non-regression (amendement v1 par. 3) : %s' % ('RUN INVALIDE (difference sur controle %s, fb38 different %s, declenchement different %s)' % (nreg, dfb, nf_f) if inval else 'RUN VALIDE'))

# --- paires a filet : H3
print('\n== H3 : paires a filet (A\'\' filet ET rejouee en fbv)')
P = [i for i in fil if i in F]
n10 = [i for i in P if prim(F[i]) and not prim(A[i])]; n01 = [i for i in P if prim(A[i]) and not prim(F[i])]
n11 = sum(prim(A[i]) and prim(F[i]) for i in P); n00 = [i for i in P if not prim(A[i]) and not prim(F[i])]
pv = 1.0 if not (n10 or n01) else float(stats.binom.sf(len(n10) - 1, len(n10) + len(n01), 0.5))
print('  table de McNemar (n = %d paires a filet) :' % len(P))
print('                 fbv succes  fbv echec')
print('    A\'\' succes   %9d  %9d' % (n11, len(n01)))
print('    A\'\' echec    %9d  %9d' % (len(n10), len(n00)))
print('  fbv seul %d %s ; A\'\' seul %d %s ; echecs des deux %s' % (len(n10), n10[:20], len(n01), n01, n00))
print('  McNemar exact unilateral (fbv meilleur) p = %.4g -> H3 %s' % (pv, 'ACCEPTEE (p < 0,05)' if pv < 0.05 else 'NON ACCEPTEE'))
print('  (rappel plan l. 22 : il faut >= 5 discordantes fbv seul contre 0 ; ici %d contre %d)' % (len(n10), len(n01)))
kA = sum(prim(A[i]) for i in P); kF = sum(prim(F[i]) for i in P)
print('  filets rattrapes : A\'\' %s ; A\'\'+fbv %s' % (cpi(kA, len(P)), cpi(kF, len(P))))
# taux sur le bloc complet (graines sans filet hors controle : identiques par construction, NON verifie hors des 10 controles)
nA = len(A); kAt = sum(prim(A[i]) for i in A); kFt = kAt - kA + kF
print('  bloc complet (n = %d ; hors filets, issue fbv := issue A\'\' [SUPPOSE, plan l. 9]) : A\'\' %d/%d (CP90u %.2f %%) ; A\'\'+fbv %d/%d (CP90u %.2f %%)'
      % (nA, kAt, nA, 100 * cp(kAt, nA), kFt, nA, 100 * cp(kFt, nA)))

# --- garde-fou ergols et co-criteres (bras fbv)
print('\n== Garde-fou ergols et co-criteres (bras fbv)')
ov = [(i, F[i]['fuel']) for i in sorted(F) if over(F[i])]
fuF = [(F[i]['fuel'], i) for i in P if not exc(F[i])]
print('  DEPASSEMENTS de %.0f kg : %d %s -> garde-fou %s' % (FUELMAX, len(ov), ov, 'TENU' if not ov else 'NON TENU (a rapporter en tete, plan l. 23)'))
if fuF: print('  ergols fbv sur les filets : min %.2f, mediane %.2f, max %.2f (graine %d), marge au budget %.2f kg' % (min(fuF)[0], np.median([x for x, _ in fuF]), max(fuF)[0], max(fuF)[1], FUELMAX - max(fuF)[0]))
dfu = [F[i]['fuel'] - A[i]['fuel'] for i in P if not exc(F[i]) and not exc(A[i])]
if dfu: print('  ergols fbv - A\'\' (paires a filet) : mediane %+.2f, min %+.2f, max %+.2f kg (A\'\' en echec : ergols au contact precoce)' % (np.median(dfu), min(dfu), max(dfu)))
evh = [i for i in P if fail_vh(F[i])]; evz = [i for i in P if fail_vz(F[i])]
hF = [(F[i]['hmin_cont_m'], i) for i in F if not exc(F[i])]; hA = [(A[i]['hmin_cont_m'], i) for i in A if not exc(A[i])]
print('  echecs fbv en vh (>0,5 m/s) : %d %s ; en vz : %d %s ; crash fbv sur filets : %d' % (len(evh), evh, len(evz), evz, sum(crash(F[i]) for i in P)))
print('  vh au contact fbv (filets) : max %.3f m/s' % max([F[i]['td']['vh'] for i in P if not exc(F[i])] or [float('nan')]))
if hF and hA: print('  hmin min : A\'\' %.1f (graine %d), fbv %.1f (graine %d) -> co-critere hmin>10 %s' % (min(hA)[0], min(hA)[1], min(hF)[0], min(hF)[1], 'TENU' if min(hA)[0] > 10 and min(hF)[0] > 10 else 'NON TENU'))
regle = 'remede NON simple : perspective seulement (plan l. 34)' if (ov or len(evh) >= 2) else 'pas de declencheur de la regle l. 34'
print('  regle plan l. 34 (>=1 depassement ou >=2 echecs vh) : %s' % regle)

# --- strates
print('\n== Paires a filet par strate')
for s_, f in STR.items():
    cs = [i for i in P if i in DT and f(DT[i])]
    print('  strate %s : %d paires ; echecs A\'\' %d, echecs fbv %d ; fbv seul %d, A\'\' seul %d ; ergols fbv max %s' % (s_, len(cs), sum(not prim(A[i]) for i in cs), sum(not prim(F[i]) for i in cs),
          sum(i in n10 for i in cs), sum(i in n01 for i in cs), '%.2f' % max(F[i]['fuel'] for i in cs) if cs else '-'))

# --- marge d'arret au declenchement
print('\n== Marge d\'arret au declenchement (azc = %.2f m/s2, vtd = %.1f m/s ; marge_azc.py du cycle 1)' % (AZC, VTD))
print('  %5s %3s %6s %6s %5s %8s %8s %6s | %-7s %-12s | %-7s %-12s' % ('i', 'st', 'h', 'vz', 'vh', 'm_azc', 'm_fbv', 'a_phy', 'A\'\'', 'pourquoi', 'fbv', 'pourquoi'))
rows = []; tab = {}
for i in sorted(fil, key=lambda i: marge_azc(A[i]['fb38'])):
    b = A[i]['fb38']; m = marge_azc(b); f = F.get(i); a = a_phys(f) if f else A_PHYS; mf = marge_fbv(b, a)
    tab.setdefault((m > 0, prim(A[i])), []).append(i)
    rows.append(dict(i=i, strate=strate(i), h_m=b['h_m'], vz=b['vz'], vh=b['vh'], marge_azc=round(m, 2), marge_fbv=round(mf, 2), a_phys=round(a, 4),
                     ok_A=int(prim(A[i])), td_vz_A=A[i]['td']['vz'] if not exc(A[i]) else '', td_vh_A=A[i]['td']['vh'] if not exc(A[i]) else '', fuel_A=A[i].get('fuel'),
                     ok_F='' if f is None else int(prim(f)), td_vz_F='' if f is None or exc(f) else f['td']['vz'], td_vh_F='' if f is None or exc(f) else f['td']['vh'], fuel_F='' if f is None else f.get('fuel')))
    print('  %5d %3s %6.1f %6.2f %5.2f %+8.1f %+8.1f %6.4f | %-7s %-12s | %-7s %-12s' % (i, strate(i), b['h_m'], b['vz'], b['vh'], m, mf, a, 'OK' if prim(A[i]) else 'ECHEC', why(A[i]),
          '-' if f is None else ('OK' if prim(f) else 'ECHEC'), '-' if f is None else why(f)))
good = len(tab.get((True, True), [])) + len(tab.get((False, False), []))
print('  table (marge>0, issue A\'\' OK) : %s' % {k: len(v) for k, v in sorted(tab.items())})
print('  prediction de l\'issue A\'\' par le signe de la marge : %d/%d correctes ; erreurs : marge>0 et echec %s ; marge<0 et succes %s'
      % (good, len(fil), tab.get((True, False), []), tab.get((False, True), [])))
mfp = [r['marge_fbv'] for r in rows]
if mfp: print('  marge physique fbv : min %+.1f m ; negatives %d (prediction : echec en vz du bras fbv)' % (min(mfp), sum(x < 0 for x in mfp)))
if A_.csv and rows:
    with open(A_.csv, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('  table des paires ecrite : %s' % A_.csv)

# --- synthese des decisions (plan v0 par. 4, amendement v1 par. 3 et 6)
print('\n== SYNTHESE')
print('  ensemble analyse : %d-%d (n = %d) ; paires a filet %d ; controles sans filet compares %d' % (A_.first, A_.first + len(A) - 1, len(A), len(P), len(ctrl) - len(cf)))
print('  [1] validite (non-regression) : %s' % ('INVALIDE -> aucune decision' if inval else 'valide'))
print('  [2] garde-fou ergols : %s' % ('NON TENU : %s' % ov if ov else 'tenu (0 depassement)'))
print('  [3] H3 : %s (fbv seul %d, A\'\' seul %d, p = %.4g)' % ('sans objet (run invalide)' if inval else ('ACCEPTEE' if pv < 0.05 else 'non acceptee'), len(n10), len(n01), pv))
print('  [4] co-criteres : hmin>10 %s ; echecs vh fbv %d ; crash fbv sur filets %d ; regle l. 34 : %s' % ('tenu' if hF and hA and min(hA)[0] > 10 and min(hF)[0] > 10 else 'NON TENU',
      len(evh), sum(crash(F[i]) for i in P), regle))
print('  [5] marge d\'arret azc (exploratoire, pas une decision) : %d/%d issues A\'\' predites' % (good, len(fil)))
