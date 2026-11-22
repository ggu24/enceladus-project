"""chk_conf3.py -- v3 (22 nov. 2026) : chk_conf.py du 21 avec plages/noms v3 seulement (diff minimal ; bras apparie = A'', 200 paires 3100-3299 ; dans les sorties 'A' = A'' et 'A''' = A3).
chk_conf.py -- Reviewer, nuit du 21 nov. 2026, cycle 1. Recalcul INDEPENDANT du confirmatoire A'' (n'importe PAS stats_conf.py).
[22 nov. c1, Ingenieur] COPIE chk_conf3b.py (chk_conf3.py hache intact) : R1 seulement, libelles des sorties H2 / strates / ergols en A3 / A'' (au lieu de A'' / A).
(R3 et R4 deja conformes dans chk_conf3.py : regle CP imprimee, premier doublon garde.)
Ecrit et hache AVANT la fin du confirmatoire, sans regard sur $SCRATCH/conf/run_conf/*.jsonl (teste sur donnees factices / jsonl du 20).

Definitions (reecrites depuis chk_c3.py du 20 nov. et PLAN_CONFIRMATOIRE_A2P_v0.md par. 4-5, plan v2 par. 4, v2a C2, v2b A6-A7) :
  exc      = champ 'exc' present OU champ 'td' absent                      (compte echec ET crash)
  contact  = non exc ET td.landed ET |td.vz| <= 1,5 m/s ET td.vh <= 0,5 m/s ET fuel <= 274 kg
  principal= contact ET hmin_cont_m > 10 m ET rh_map_m < 100 m
  (a) site vrai = contact ET td.rh < 100 m ET hmin_cont_m > 10 m           (definition chk_c3 ; variante v0 « principal ET td.rh<100 » aussi imprimee)
  (b) hmin_cont_m >= 20 m (seuil declare : >= 99 % des tirages)
  (c) filet = champ fb38 non vide (seuil declare A'' : <= 2 %)
  (d) crash = exc OU non pose OU hmin_cont_m <= 0 OU |vz| > 1,5 OU vh > 0,5 (0 attendu)
  (e) n_exe_gap > 0 (commandes executees a ecart > gthr = 1e-4) ; gd.n_bad > 0 ; replis a/b/c
  (f) |dh_final - delta| mediane, max, et correlation de Spearman contre delta
  (g) ergols = a + b * delta[%] (regression, A'' seul) ; A'' - A apparie (contact des deux), IC t 90 %, Wilcoxon bilateral ; idem strate N
  (h) tov.nb > 0 liste
  (i) strates : D = delta >= 0,5 % ; B = delta < 0,5 % ; N = |delta| <= 0,5 %
  H1  (L2)  : litteral plan v2 = k_echec <= 1 ET n = 390 ; regle CP (amendement v2c propose) = borne CP unilaterale 90 % >= 0,990 sur n contigus
  H1' (P3)  : litteral = 0 echec ET n = 230 ; regle CP idem
  H2        : McNemar exact unilateral (A'' meilleur que A) sur paires communes 1100-1199 ; + Newcombe apparie (methode 10) IC 90 % de la difference de taux
  Futilite  : echecs du critere principal sur L2 graines 1100-1199 ; >= 3 => arret de L2 (v2 par. 4, v2b A6)
  n analyse : tirages contigus depuis la 1re graine du bloc ; doublons et lignes illisibles signales ; aucun tirage exclu.
Usage : python3 -I chk_conf.py <dossier W>  [L2=CONF_L2.jsonl A=CONF_A.jsonl P3=CONF_P3.jsonl table=DELTAS_v2.csv]
        python3 -I chk_conf.py --selftest
"""
import json, os, sys, math, csv
import numpy as np
from scipy import stats

# ---------- statistiques (CP recalculee aussi par bisection sur la binomiale, pour controle) ----------
def cp_low(s, n, a=0.10):
    """borne inferieure CP unilaterale (1-a) du taux de succes s/n"""
    if n == 0: return float('nan')
    if s == 0: return 0.0
    b = float(stats.beta.ppf(a, s, n - s + 1))
    lo, hi = 0.0, 1.0                      # controle : p tel que P(X >= s | n, p) = a
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if stats.binom.sf(s - 1, n, m) < a: lo = m
        else: hi = m
    assert abs(b - 0.5 * (lo + hi)) < 1e-7, (s, n, b, lo, hi)
    return b
def cp_two(s, n, a=0.10):
    lo = 0.0 if s == 0 else float(stats.beta.ppf(a / 2, s, n - s + 1))
    hi = 1.0 if s == n else float(stats.beta.ppf(1 - a / 2, s + 1, n - s))
    return lo, hi
def fmt_k(k, n):
    if n == 0: return '0/0'
    lo, hi = cp_two(k, n); return '%d/%d = %.1f %% [IC90 %.1f ; %.1f]' % (k, n, 100.0 * k / n, 100 * lo, 100 * hi)
def mcnemar_uni(b, c):
    """b = A'' seul succes, c = A seul succes ; p = P(X >= b), X ~ Bin(b+c, 1/2)"""
    m = b + c
    if m == 0: return 1.0
    return sum(math.comb(m, j) for j in range(b, m + 1)) / 2.0 ** m
def wilson(x, n, z):
    if n == 0: return (float('nan'),) * 2
    p = x / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - h) / d, (c + h) / d
def newcombe_paired(a, b, c, d, conf=0.90):
    """Newcombe (1998, Stat. Med. 17:873, methode 10) : IC de p1 - p2, p1 = (a+b)/n (A''), p2 = (a+c)/n (A).
    a = deux succes, b = A'' seul, c = A seul, d = deux echecs."""
    n = a + b + c + d; z = stats.norm.ppf(0.5 + conf / 2)
    p1, p2 = (a + b) / n, (a + c) / n; l1, u1 = wilson(a + b, n, z); l2, u2 = wilson(a + c, n, z)
    den = (a + b) * (c + d) * (a + c) * (b + d); phi = 0.0 if den == 0 else (a * d - b * c) / math.sqrt(den)
    th = p1 - p2
    L = th - math.sqrt(max(0.0, (p1 - l1) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2) + (u2 - p2) ** 2))
    U = th + math.sqrt(max(0.0, (u1 - p1) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2) + (p2 - l2) ** 2))
    return th, max(-1.0, L), min(1.0, U)
def t90(x):
    x = np.asarray(x, float); n = len(x)
    if n < 2: return 'n<2'
    m = x.mean(); h = stats.t.ppf(0.95, n - 1) * x.std(ddof=1) / math.sqrt(n)
    return '%+.3f [%+.3f ; %+.3f] (n=%d)' % (m, m - h, m + h, n)

# ---------- criteres par tirage ----------
def is_exc(r): return ('exc' in r) or ('td' not in r) or (r.get('td') is None)
def hmin(r): v = r.get('hmin_cont_m'); return float('-inf') if v is None else float(v)
def is_contact(r):
    if is_exc(r): return False
    t = r['td']; return bool(t.get('landed')) and abs(t['vz']) <= 1.5 and t['vh'] <= 0.5 and r['fuel'] <= 274
def is_prim(r): return is_contact(r) and hmin(r) > 10 and r.get('rh_map_m', float('inf')) < 100
def is_site(r): return is_contact(r) and r['td']['rh'] < 100 and hmin(r) > 10
def is_site_v0(r): return is_prim(r) and r['td']['rh'] < 100
def is_crash(r):
    if is_exc(r): return True
    t = r['td']; return (not t.get('landed')) or hmin(r) <= 0 or abs(t['vz']) > 1.5 or t['vh'] > 0.5
def is_net(r): return bool(r.get('fb38'))
STRATA = (('D', lambda d: d >= 0.005), ('B', lambda d: d < 0.005), ('N', lambda d: abs(d) <= 0.005))

# ---------- chargement ----------
def read_block(path, first, nmax):
    recs, bad = [], 0
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                if not line.strip(): continue
                try: recs.append(json.loads(line))
                except ValueError: bad += 1
    seen, dups = {}, []
    for r in recs:
        if r['i'] in seen: dups.append(r['i'])
        else: seen[r['i']] = r
    n = 0
    while n < nmax and (first + n) in seen: n += 1
    out = {first + k: seen[first + k] for k in range(n)}
    extra = sorted(i for i in seen if i not in out)
    print('[%s] lignes %d, illisibles %d, doublons %s, contigus n=%d (%d..%d), hors contiguite %s' % (
        os.path.basename(path), len(recs), bad, dups[:10], n, first, first + n - 1, extra[:10]))
    if dups: print('   ATTENTION doublons : le 1er enregistrement est garde (aucun tirage refait selon le plan)')
    return out

def report_block(name, R, DT, a2=True):
    keys = sorted(R); rs = [R[k] for k in keys]; n = len(rs)
    print('\n=== %s : n = %d' % (name, n))
    if n == 0: return {}
    kp = sum(is_prim(r) for r in rs)
    print('  PRINCIPAL %d/%d, echecs %d, CP90 unilaterale %.2f %%' % (kp, n, n - kp, 100 * cp_low(kp, n)))
    for r in rs:
        if not is_prim(r):
            print('   echec %d delta %+.4f exc=%s contact=%s hmin=%s rh_map=%s td=%s fuel=%s filet=%s why=%s' % (
                r['i'], DT[r['i']], r.get('exc'), is_contact(r), r.get('hmin_cont_m'), r.get('rh_map_m'), r.get('td'), r.get('fuel'), r.get('fb38'), r.get('why')))
    h = np.array([hmin(r) for r in rs])               # exc -> -inf : compte comme < 20 m
    hf = h[np.isfinite(h)]
    print('  (a) site vrai (chk_c3) %s ; variante v0 (principal ET td.rh<100) %s' % (fmt_k(sum(is_site(r) for r in rs), n), fmt_k(sum(is_site_v0(r) for r in rs), n)))
    if len(hf):
        print('  (b) hmin>=20 m %s [seuil >= 99 %% : %s] ; min %.2f, 1er centile %.2f, mediane %.2f' % (
            fmt_k(int((h >= 20).sum()), n), 'TENU' if (h >= 20).mean() >= 0.99 else 'NON TENU', hf.min(), np.percentile(hf, 1), np.median(hf)))
    kn = sum(is_net(r) for r in rs)
    print('  (c) filet %s%s' % (fmt_k(kn, n), (' [seuil <= 2 %% : %s]' % ('TENU' if kn / n <= 0.02 else 'NON TENU')) if a2 else ''))
    print('  (d) crash %d %s' % (sum(is_crash(r) for r in rs), [r['i'] for r in rs if is_crash(r)][:10]))
    ok = [r for r in rs if not is_exc(r)]
    print('  (e) n_exe_gap>0 : %d ; gd.n_bad>0 : %d ; replis (a,b,c) = %s' % (
        sum(r.get('n_exe_gap', 0) > 0 for r in ok), sum((r.get('gd') or {}).get('n_bad', 0) > 0 for r in ok),
        tuple(sum((r.get('gd') or {}).get(x, 0) for r in ok) for x in 'abc')))
    if a2:
        pr = [(DT[r['i']], r['dh_final']) for r in ok if r.get('dh_final') is not None]
        if pr:
            e = np.array([abs(b - a) for a, b in pr]); x = np.array([a for a, b in pr])
            rho = stats.spearmanr(x, e).correlation if len(pr) > 2 else float('nan')
            print('  (f) |dh_final - delta| mediane %.5f max %.5f (n=%d), Spearman contre delta %.2f' % (np.median(e), e.max(), len(e), rho))
        if len(ok) > 2:
            x = np.array([100 * DT[r['i']] for r in ok]); y = np.array([r['fuel'] for r in ok]); s = stats.linregress(x, y)
            print('  (g) ergols = %.3f + %.4f kg/%% x delta (r=%.3f) ; mediane %.3f kg' % (s.intercept, s.slope, s.rvalue, np.median(y)))
    tv = [(r['i'], r['tov']) for r in ok if isinstance(r.get('tov'), dict) and r['tov'].get('nb', 0) > 0]
    print('  (h) tov.nb>0 : %d %s' % (len(tv), tv[:10]))
    for nm, f in STRATA:
        sub = [r for r in rs if f(DT[r['i']])]
        if not sub: continue
        ks = sum(is_prim(r) for r in sub); hs = np.array([hmin(r) for r in sub])
        print('  (i) strate %s : principal %d/%d (CP90u %.2f %%), hmin>=20 %d/%d, hmin min %.2f, filet %d, site %d' % (
            nm, ks, len(sub), 100 * cp_low(ks, len(sub)), int((hs >= 20).sum()), len(sub), hs.min(), sum(is_net(r) for r in sub), sum(is_site(r) for r in sub)))
    return {r['i']: is_prim(r) for r in rs}

def hyp(name, R, nfull, kmax):
    n = len(R); k = sum(not is_prim(r) for r in R.values())
    lit = 'ACCEPTEE' if (k <= kmax and n == nfull) else ('REJETEE (k=%d > %d)' % (k, kmax) if k > kmax else 'NON DECIDABLE au sens litteral (n=%d < %d)' % (n, nfull))
    b = cp_low(n - k, n) if n else float('nan')
    rule = 'ACCEPTEE' if (n and b >= 0.990) else 'REJETEE'
    print('  %s : %d echecs sur %d ; litteral v2 -> %s ; regle CP>=99,0 %% (v2c) -> %s (borne %.3f %%)' % (name, k, n, lit, rule, 100 * b))
    return k, n

def main(W, L2f='CONF3_L2.jsonl', Af='CONF3_A2.jsonl', P3f='CONF3_P3.jsonl', tab='DELTAS_v3.csv'):
    DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(W, tab)))}
    L2 = read_block(os.path.join(W, L2f), 3100, 390); A = read_block(os.path.join(W, Af), 3100, 200); P3 = read_block(os.path.join(W, P3f), 3500, 230)
    # controle de la table : delta vrai du tirage = delta de la table (vert.dthr)
    for nm, R in (('L2', L2), ('A', A), ('P3', P3)):
        mm = [r['i'] for r in R.values() if isinstance(r.get('vert'), dict) and r['vert'].get('dthr') is not None and abs(r['vert']['dthr'] - DT[r['i']]) > 5e-7]
        print('  controle delta table/tirage %s : %d discordances %s' % (nm, len(mm), mm[:10]))
    report_block("L2 (A3 = A''')", L2, DT); report_block("A2 (bras A'', sans nurel)", A, DT); report_block("P3 (A3)", P3, DT)
    print('\n=== Futilite (L2, graines 3100-3199)')
    f100 = [i for i in range(3100, 3200) if i in L2 and not is_prim(L2[i])]
    print('  echecs %d sur %d disponibles %s -> %s' % (len(f100), sum(i in L2 for i in range(3100, 3200)), f100, 'ARRET DE L2 (>=3)' if len(f100) >= 3 else 'pas d\'arret'))
    print('\n=== Hypotheses')
    hyp('H1  L2 (<=1 echec / 390)', L2, 390, 1); hyp("H1' P3 (0 echec / 230)", P3, 230, 0)
    com = sorted(set(L2) & set(A))
    if com:
        a = sum(is_prim(L2[k]) and is_prim(A[k]) for k in com); b = sum(is_prim(L2[k]) and not is_prim(A[k]) for k in com)
        c = sum(is_prim(A[k]) and not is_prim(L2[k]) for k in com); d = len(com) - a - b - c
        th, lo, hi = newcombe_paired(a, b, c, d)
        print('  H2 : %d paires ; deux succes %d, A3 seul %d, A\'\' seul %d, deux echecs %d ; McNemar exact unilateral p = %.3g' % (len(com), a, b, c, d, mcnemar_uni(b, c)))
        print('       difference de taux A3 - A\'\' = %+.3f [IC90 Newcombe apparie %+.3f ; %+.3f]' % (th, lo, hi))
        for nm, f in STRATA:
            cs = [k for k in com if f(DT[k])]
            print('       strate %s : %d paires ; echecs A3 %d ; echecs A\'\' %d' % (nm, len(cs), sum(not is_prim(L2[k]) for k in cs), sum(not is_prim(A[k]) for k in cs)))
        cc = [k for k in com if is_contact(L2[k]) and is_contact(A[k])]
        dd = [L2[k]['fuel'] - A[k]['fuel'] for k in cc]
        if len(dd) > 1:
            wp = stats.wilcoxon(dd).pvalue if any(abs(x) > 0 for x in dd) else 1.0
            print('  ergols A3 - A\'\' (contact des deux, filets COMPRIS : relevees au filet) : %s kg ; Wilcoxon bilateral p = %.3g' % (t90(dd), wp))
            dn = [L2[k]['fuel'] - A[k]['fuel'] for k in cc if abs(DT[k]) <= 0.005]
            print('  ergols A3 - A\'\', strate N : %s kg' % t90(dn))

# ---------- auto-test (donnees factices + jsonl du 20 nov. ; jamais run_conf) ----------
def selftest():
    import tempfile
    # 1) statistiques connues
    assert abs(cp_low(389, 390) - 0.99010) < 5e-5 and abs(cp_low(230, 230) - 0.99004) < 5e-5 and abs(cp_low(29, 30) - 0.876) < 1e-3
    assert abs(mcnemar_uni(11, 1) - 13 / 4096) < 1e-12 and mcnemar_uni(0, 0) == 1.0 and abs(mcnemar_uni(3, 0) - 0.125) < 1e-12
    th, lo, hi = newcombe_paired(a=60, b=30, c=2, d=8, conf=0.95); assert lo < th < hi and abs(th - 0.28) < 1e-12
    # Newcombe : pas de valeur publiee verifiee ici [SUPPOSE] ; controle de coherence : b=c => IC symetrique autour de 0 ; phi=0 (independance) => ~ IC non apparie
    th1, lo1, hi1 = newcombe_paired(40, 5, 5, 50, conf=0.90); assert abs(th1) < 1e-12 and abs(lo1 + hi1) < 1e-9
    th2, lo2, hi2 = newcombe_paired(53, 8, 2, 3, conf=0.95)
    print('selftest stats OK ; Newcombe 53/8/2/3 (95 %%) : %.4f [%.4f ; %.4f]' % (th2, lo2, hi2))
    # 2) donnees factices : 390 L2 (2 echecs dont 1 exception), 100 A, 230 P3 avec trou en 1600
    T = tempfile.mkdtemp(prefix='chkconf_', dir=os.path.dirname(os.path.abspath(__file__)))
    rng = np.random.default_rng(1)
    def rec(i, ok=True, net=False):
        return dict(i=i, td=dict(landed=True, vz=-1.0, vh=0.1, rh=50.0), hmin_cont_m=40.0 if ok else 8.0, rh_map_m=30.0, fuel=225.0 + rng.normal(0, .1),
                    fb38={'j': 38} if net else None, n_exe_gap=0, gd=dict(n_bad=0, a=0, b=0, c=0), dh_final=0.0, tov=dict(nb=0))
    with open(os.path.join(T, 'DELTAS_v2.csv'), 'w') as f:
        f.write('graine,bloc,delta\n')
        for i in range(1100, 1490): f.write('%d,L2,%.6f\n' % (i, -0.02 + 0.04 * (i - 1100) / 389))
        for i in range(1500, 1730): f.write('%d,P3,%.6f\n' % (i, 0.001))
    with open(os.path.join(T, 'CONF_L2.jsonl'), 'w') as f:
        for i in range(1100, 1490):
            r = {'i': i, 'exc': 'Boom'} if i == 1150 else rec(i, ok=(i != 1480), net=(i % 50 == 0))
            f.write(json.dumps(r) + '\n')
        f.write('pas du json\n'); f.write(json.dumps(rec(1101)) + '\n')       # ligne illisible + doublon
    with open(os.path.join(T, 'CONF_A.jsonl'), 'w') as f:
        for i in range(1100, 1200): f.write(json.dumps(rec(i, ok=(i % 3 != 0))) + '\n')
    with open(os.path.join(T, 'CONF_P3.jsonl'), 'w') as f:
        for i in list(range(1500, 1600)) + list(range(1601, 1730)): f.write(json.dumps(rec(i)) + '\n')
    print('\n##### FACTICE (attendu : L2 2 echecs/390 -> H1 rejetee ; futilite 1 echec -> pas d\'arret ; P3 n=100 contigu -> H1\' non decidable, CP 97,7 % ; H2 b=33 c=0 ou 1)')
    main(T)
    # 3) jsonl du 20 nov. reetiquetes : S2 (A'' 100 ug, delta=0) -> L2 1100.. ; S3 (A) -> A 1100.. ; S1 (A'' delta=2 %) -> P3 1500..
    Y = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-20/cycle2/experimentateur/work'
    U = tempfile.mkdtemp(prefix='chkconf20_', dir=os.path.dirname(os.path.abspath(__file__)))
    tab = {}
    for src, dst, first in (('S2.jsonl', 'CONF_L2.jsonl', 1100), ('S3.jsonl', 'CONF_A.jsonl', 1100), ('S1.jsonl', 'CONF_P3.jsonl', 1500)):
        R = sorted((json.loads(l) for l in open(os.path.join(Y, src))), key=lambda r: r['i'])
        with open(os.path.join(U, dst), 'w') as f:
            for k, r in enumerate(R):
                d = (r.get('vert') or {}).get('dthr') or 0.0
                r['vert'] = dict(r.get('vert') or {}, dthr=d); r['i'] = first + k; tab[first + k] = d; f.write(json.dumps(r) + '\n')
    with open(os.path.join(U, 'DELTAS_v2.csv'), 'w') as f:
        f.write('graine,bloc,delta\n')
        for i in sorted(tab): f.write('%d,X,%.6f\n' % (i, tab[i]))
    print('\n##### JSONL DU 20 (attendu, CHECKS_C2.txt l. 7 et 9 : S2 30/30 hmin min 31,1 ; S3 30/30 hmin min 32,3 ; S1 fichier = graines 2010-2029, 20 lignes)')
    main(U)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest': selftest()
    else:
        kw = dict(a.split('=', 1) for a in sys.argv[2:])
        main(sys.argv[1], kw.get('L2', 'CONF3_L2.jsonl'), kw.get('A', 'CONF3_A2.jsonl'), kw.get('P3', 'CONF3_P3.jsonl'), kw.get('table', 'DELTAS_v3.csv'))
