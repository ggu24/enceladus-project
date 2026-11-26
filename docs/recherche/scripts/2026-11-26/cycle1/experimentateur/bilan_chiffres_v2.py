"""bilan_chiffres_v2.py (v2 : hachage par prefixe, ligne v4, C3 conditionnel, figure a deux panneaux) -- recalcul unique des chiffres du BILAN (17 nuits), Experimentateur, 26 nov. 2026, cycle 1.
Aucune simulation : lit seulement les jsonl bruts commites dans docs/recherche/scripts/ et les fichiers de plan/prevision.
Derive de 2026-11-24/cycle1/experimentateur/q103/q103_deux_criteres.py (chargement contigu, criteres) et de
2026-11-22/cycle1/experimentateur/recalc_chiffres.py (Klumpp apparie).
Definitions recopiees de 2026-11-22/confirmatoire/stats_conf3.py l. 27-33 :
  contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ; principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ;
  site vrai = contact ET td.rh<100 ET hmin_cont_m>10 ; filet = champ fb38 non vide. CP unilaterale 90 % = beta.ppf(0,10, k, n-k+1).
McNemar exact unilateral : p = P(Bin(b+c, 1/2) <= c), b = discordantes favorables a X.
Usage : python3 -I bilan_chiffres.py [--md tableau.md] [--fig fig.png]"""
import json, os, sys, math, hashlib
import numpy as np
from scipy import stats
R0 = '/home/claude/enceladus-project/docs/recherche/scripts'
J = lambda *p: os.path.join(R0, *p)

# ---------------------------------------------------------------- chargement
def readm(fs):
    L = []
    for f in fs:
        for k, l in enumerate(open(J(f))):
            if not l.strip(): continue
            try: L.append(json.loads(l))
            except Exception: print('  ligne %d illisible dans %s' % (k + 1, f))
    return L
def load_contig(fs, first):
    L = readm(fs); ids = [r['i'] for r in L]; D = {}
    for r in L: D.setdefault(r['i'], r)
    n = 0
    while first + n in D: n += 1
    hors = sorted(i for i in D if not (first <= i < first + n))
    print('  %-44s %4d lignes, %d doublons, contigus %d (%d-%d), hors contiguite %s' % ('+'.join(os.path.basename(f) for f in fs), len(L), len(ids) - len(set(ids)), n, first, first + n - 1, hors[:8]))
    return {i: D[i] for i in range(first, first + n)}
def load_set(fs):
    L = readm(fs); D = {}
    for r in L: D.setdefault(r['i'], r)
    print('  %-44s %4d lignes, %d graines' % ('+'.join(os.path.basename(f) for f in fs), len(L), len(D)))
    return D
def union(*Ds):
    U = {}
    for D in Ds:
        for k, v in D.items(): assert k not in U, k; U[k] = v
    return U

# ---------------------------------------------------------------- criteres (stats_conf3.py l. 27-33)
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
filet = lambda r: bool(r.get('fb38'))
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
def mcn(X, Y, ks, fn):
    b = sum(fn(X[k]) and not fn(Y[k]) for k in ks); c = sum(fn(Y[k]) and not fn(X[k]) for k in ks)
    return b, c, (float(stats.binom.cdf(c, b + c, 0.5)) if b + c else 1.0)

# ---------------------------------------------------------------- 1. hachages des plans (recalcules maintenant)
def sha(p): return hashlib.sha256(open(J(p), 'rb').read()).hexdigest()
PLANS = [  # campagne, fichier de plan, fichier SHA ou le hachage est enregistre, nom attendu dans le fichier SHA
    ('C0 190-419', '2026-11-17/cycle1/experimentateur/PREREG.txt', None, None),
    ('C0 440-499', '2026-11-17/cycle3/experimentateur/PREREG3.txt', '2026-11-17/cycle3/experimentateur/SHA_PREREG3.txt', 'PREREG3.txt'),
    ('C0 730-789 + Klumpp', '2026-11-18/cycle1/experimentateur/PREREG.txt', '2026-11-18/cycle1/experimentateur/SHA_PREREG.txt', 'PREREG.txt'),
    ('Klumpp (amendement A2)', '2026-11-18/cycle1/experimentateur/PREREG.txt', '2026-11-18/cycle1/experimentateur/SHA_PREREG_A2.txt', 'PREREG.txt'),
    ('C1 plan v2', '2026-11-21/confirmatoire/PLAN_CONFIRMATOIRE_A2P_v2.md', '2026-11-21/confirmatoire/SHA_PLAN_v2.txt', 'PLAN_CONFIRMATOIRE_A2P_v2.md'),
    ('C2 plan v3', '2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md', '2026-11-22/confirmatoire/SHA_v3.txt', 'PLAN_CONFIRMATOIRE_A3P_v3.md'),
    ('C2 stats_conf3.py', '2026-11-22/confirmatoire/stats_conf3.py', '2026-11-22/confirmatoire/SHA_v3.txt', 'stats_conf3.py'),
    ('C3 plan fbv v0', '2026-11-23/cycle1/reviewer/PLAN_FILET_FBV_24_v0.md', '2026-11-23/cycle1/reviewer/SHA_PLAN_FILET_24.txt', 'PLAN_FILET_FBV_24_v0.md'),
    ('C3 amendement v1', '2026-11-23/cycle2/reviewer/AMENDEMENT_FBV_v1.md', '2026-11-23/cycle2/reviewer/SHA_AMENDEMENT_FBV_v1.txt', 'AMENDEMENT_FBV_v1.md'),
    ('C3 previsions Expe', '2026-11-23/cycle2/experimentateur/PREVISIONS_PILOTE_FBV.md', '2026-11-23/cycle2/experimentateur/PREVISIONS_PILOTE_FBV.sha256', 'PREVISIONS_PILOTE_FBV.md'),
    ('C3 previsions Theo', '2026-11-23/cycle2/theoricien/PREVISIONS_PILOTE_FBV.md', '2026-11-23/cycle2/theoricien/PREVISIONS_PILOTE_FBV.sha256', 'PREVISIONS_PILOTE_FBV.md'),
]
print('== 1. Hachages des plans et previsions (sha256 recalcule maintenant contre le fichier SHA enregistre)')
HASHOK = {}
for nm, plan, shaf, key in PLANS:
    if not os.path.exists(J(plan)): print('  %-24s plan absent : %s' % (nm, plan)); HASHOK[nm] = 'absent'; continue
    h = sha(plan)
    if shaf is None: print('  %-24s %s : sha %s ; AUCUN fichier SHA -> plan NON hache' % (nm, plan, h[:12])); HASHOK[nm] = 'non hache'; continue
    rec = [l.split()[0] for l in open(J(shaf)) if len(l.split()) >= 2 and os.path.basename(l.split()[-1]) == key and len(l.split()[0]) == 64]
    st = 'IDENTIQUE' if h in rec else ('DIFFERENT' if rec else 'nom absent du fichier SHA')
    if st == 'DIFFERENT':
        Lb = open(J(plan), 'rb').read().split(b'\n')
        for k in range(1, len(Lb) + 1):
            for t in (b'\n'.join(Lb[:k]), b'\n'.join(Lb[:k]) + b'\n'):
                if hashlib.sha256(t).hexdigest() in rec: st = 'PREFIXE INTACT (%d premieres lignes sur %d), amende en fin de fichier' % (k, len(Lb)); break
            if st != 'DIFFERENT': break
    HASHOK[nm] = st
    print('  %-24s %s : actuel %s, enregistre %s -> %s' % (nm, os.path.basename(plan), h[:12], ','.join(x[:12] for x in rec) or '-', st))

# ---------------------------------------------------------------- 2. donnees
print('\n== 2. Chargement des jsonl bruts')
c0a = load_contig(['2026-11-17/cycle1/experimentateur/FINAL_L2.jsonl'], 190)
c0b = load_contig(['2026-11-17/cycle3/experimentateur/C_L2.jsonl'], 440)
c0c = load_contig(['2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl'], 730)
c0p = load_contig(['2026-11-17/cycle1/experimentateur/FINAL_P3.jsonl'], 190)
v4 = load_contig(['2026-11-17/cycle3/experimentateur/v4/V4_L2.jsonl'], 500)
kl = load_contig(['2026-11-18/cycle1/experimentateur/K/K_L2_730_789.jsonl'], 730)
c1l = load_contig(['2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl'], 1100)
c1a = load_contig(['2026-11-21/confirmatoire/res_L2A/CONF_A.jsonl'], 1100)
c1p = load_contig(['2026-11-21/confirmatoire/res_all/CONF_P3.jsonl'], 1500)
c2l = load_contig(['2026-11-22/confirmatoire/res/CONF3_L2.jsonl'], 3100)
c2a = load_contig(['2026-11-22/confirmatoire/res/CONF3_A2.jsonl'], 3100)
c2p = load_contig(['2026-11-22/confirmatoire/res/CONF3_P3.jsonl'], 3500)
c3a = load_contig(['2026-11-23/cycle2/ingenieur/code/FBV_A2_p1.jsonl', '2026-11-23/cycle2/ingenieur/code/FBV_A2_p2.jsonl'], 5000)
c3f = load_set(['2026-11-23/cycle2/ingenieur/code/FBV_V_q1.jsonl', '2026-11-23/cycle2/ingenieur/code/FBV_V_q2.jsonl'])
net = sorted(i for i in c3a if filet(c3a[i]))
print('  C3 : %d graines a filet en A\'\', toutes rejouees en fbv : %s' % (len(net), all(i in c3f for i in net)))
c0l = union(c0a, c0b, c0c)

# ---------------------------------------------------------------- 3. tableau
ROWS = []
def bloc(camp, chain, orb, D, plan, dec, cond=False):
    rs = [D[k] for k in sorted(D)]; n = len(rs)
    kp = sum(map(prim, rs)); kt = sum(map(site, rs)); nf = sum(map(filet, rs))
    okd = sum(bool(r.get('ok')) != site(r) for r in rs)
    nx = [r for r in rs if not exc(r)]; h = np.array([r['hmin_cont_m'] for r in nx]); f = np.array([r['fuel'] for r in nx])
    r = dict(camp=camp, chain=chain, orb=orb, n=n, kp=kp, cpp=100 * cp(kp, n), kt=kt, cpt=100 * cp(kt, n), nf=nf, plan=plan, dec=dec,
             cond=cond, hmin=h.min(), h20=int((h >= 20).sum()), fmax=f.max(), fails=[x['i'] for x in rs if not prim(x)], failnet=sum(filet(x) for x in rs if not prim(x)))
    ROWS.append(r)
    print('  %-4s %-8s %-7s n=%3d | principal %3d CP90 %6.2f %% | site vrai %3d CP90 %6.2f %% | filets %2d (echecs princ. %d dont filet %d) | hmin min %.1f, >=20 m %d/%d | ergols max %.1f | ok!=site %d'
          % (camp, chain, orb, n, kp, r['cpp'], kt, r['cpt'], nf, n - kp, r['failnet'], r['hmin'], r['h20'], n, r['fmax'], okd))
    return r
print('\n== 3. Tableau (n, k, CP 90 %% unilaterale, deux criteres)')
k_c1 = len(c1l) - sum(map(prim, c1l.values())); k_c1_100 = sum(not prim(c1l[i]) for i in range(1100, 1200))
k_c2 = len(c2l) - sum(map(prim, c2l.values())); k_c2p = len(c2p) - sum(map(prim, c2p.values())); k_c1p = len(c1p) - sum(map(prim, c1p.values()))
b2, c2_, p2 = mcn(c1l, c1a, sorted(c1a), prim); b2p, c2p_, p2p = mcn(c2l, c2a, sorted(c2a), prim); b3, c3_, p3 = mcn(c3f, c3a, net, prim)
bk, ck, pk = mcn(kl, c0c, sorted(kl), prim)
bloc('C0', 'A', 'NRHO-L2', c0l, '190–419 non haché ; 440–499 et 730–789 haché, préfixe intact, amendé en fin de fichier (1)', 'CP %.2f %% >= 99 %% (critere carte)' % (100 * cp(sum(map(prim, c0l.values())), len(c0l))))
bloc('C0', 'A', 'Halo-P3', c0p, 'non haché (2)', '0 echec, CP %.2f %%' % (100 * cp(sum(map(prim, c0p.values())), len(c0p))))
bloc('v4', 'A v4', 'NRHO-L2', v4, 'PREREG v4 du 17 (non revérifié ici)', 'pré-enregistrée, non décisionnelle (config. corrigée, hors cumul C0)')
bloc('Klmp', 'K', 'NRHO-L2', kl, 'haché, préfixe intact, amendé en fin de fichier (3)', 'K %d vs A %d discordantes, p=%.2g' % (bk, ck, pk))
bloc('Klmp', 'A', 'NRHO-L2', c0c, 'haché, préfixe intact, amendé en fin de fichier (3)', 'bras convexe apparie')
bloc('C1', "A''", 'NRHO-L2', c1l, 'oui', 'H1 rejetee (futilite : %d echecs dans 1100-1199, regle >= 3)' % k_c1_100)
bloc('C1', 'A', 'NRHO-L2', c1a, 'oui', 'H2 confirmee %d vs %d, p=%.3g' % (b2, c2_, p2))
bloc('C1', "A''", 'Halo-P3', c1p, 'oui', "H1' rejetee (%d echecs, regle 0)" % k_c1p)
bloc('C2', "A'''", 'NRHO-L2', c2l, 'oui', 'H1 %s (%d echec, regle <= 1 sur 390)' % ('acceptee' if k_c2 <= 1 and len(c2l) == 390 else 'NON', k_c2))
bloc('C2', "A'''", 'Halo-P3', c2p, 'oui', "H1' %s (%d echec, regle 0 sur 230)" % ('acceptee' if k_c2p == 0 and len(c2p) == 230 else 'NON', k_c2p))
bloc('C2', "A''", 'NRHO-L2', c2a, 'oui', "H2' %d vs %d, p=%.3g" % (b2p, c2p_, p2p))
bloc('C3', "A''", 'NRHO-L2', c3a, 'oui', 'pilote, %d filets' % len(net))
bloc('C3', "A''", 'L2 filets', {i: c3a[i] for i in net}, 'oui', 'conditionnel au déclenchement du filet, n = 25 ; bras de reference H3', cond=True)
bloc('C3', "A''+fbv", 'L2 filets', {i: c3f[i] for i in net}, 'oui', 'conditionnel au déclenchement du filet, n = 25 ; H3 %s %d vs %d, p=%.3g (regle p<0,05 et >=5 vs 0)' % ('acceptee' if p3 < 0.05 and b3 >= 5 and c3_ == 0 else 'NON', b3, c3_, p3), cond=True)

# ---------------------------------------------------------------- 4. McNemar apparies, deux criteres
print('\n== 4. McNemar exact unilateral (X meilleur que Y), critere principal et site vrai')
MC = []
for nm, X, Y, ks in [("H2  : C1 A'' vs A (1100-1199)", c1l, c1a, sorted(c1a)), ("H2' : C2 A''' vs A'' (3100-3299)", c2l, c2a, sorted(c2a)),
                     ("H3  : C3 A''+fbv vs A'' (25 filets)", c3f, c3a, net), ('Klumpp vs A (730-789)', kl, c0c, sorted(kl)), ('A vs Klumpp (730-789)', c0c, kl, sorted(kl))]:
    for cn, fn in (('principal', prim), ('site vrai', site)):
        b, c, p = mcn(X, Y, ks, fn); MC.append((nm, cn, b, c, p))
        print('  %-36s %-9s : X seul %2d, Y seul %2d, n paires %3d, p = %.3g' % (nm, cn, b, c, len(ks), p))

# ---------------------------------------------------------------- 5. Klumpp : ergols apparies
print('\n== 5. Klumpp apparie (60 paires 730-789) : ergols K - A')
cc = [i for i in sorted(kl) if contact(kl[i]) and contact(c0c[i])]
d = np.array([kl[i]['fuel'] - c0c[i]['fuel'] for i in cc]); n = len(d); m = d.mean(); s = d.std(ddof=1)
for lv in (0.90, 0.95):
    h = stats.t.ppf(0.5 + lv / 2, n - 1) * s / math.sqrt(n); print('  moyenne %+.2f kg, IC %d %% t bilateral [%+.2f ; %+.2f] (n=%d paires a contact)' % (m, 100 * lv, m - h, m + h, n))
w = stats.wilcoxon(d); print('  mediane %+.2f, min %+.2f, max %+.2f ; Wilcoxon signe-rang p = %.2g ; paires K > A : %d/%d' % (np.median(d), d.min(), d.max(), w.pvalue, int((d > 0).sum()), n))
KL = dict(m=m, lo=m - stats.t.ppf(0.95, n - 1) * s / math.sqrt(n), hi=m + stats.t.ppf(0.95, n - 1) * s / math.sqrt(n), n=n)

# ---------------------------------------------------------------- 6. previsions declarees contre issues
print('\n== 6. Previsions declarees (fichiers haches) contre issues recalculees')
c2h = np.array([r['hmin_cont_m'] for r in c2l.values() if not exc(r)])
fbvmax = max(c3f[i]['fuel'] for i in net)
PRED = [  # (source, prevision, P declaree ou intervalle, issue, tenue ?)
    ('C1 PLAN_v2 l.60 + ADDENDUM l.6', 'H1 L2 acceptee', 0.6, 'rejetee (futilite)', 0),
    ('C1 PLAN_v2 l.61', 'A : ~35 echecs/100', None, '%d echecs/100' % (100 - sum(map(prim, c1a.values()))), int(abs(100 - sum(map(prim, c1a.values())) - 35) <= 5)),
    ('C1 PLAN_v2 l.62', 'H2 : p < 1e-8', None, 'p = %.3g' % p2, int(p2 < 1e-8)),
    ('C2 PLAN_v3 l.61', 'H1 acceptee', 0.5, 'acceptee' if k_c2 <= 1 else 'rejetee', int(k_c2 <= 1)),
    ('C2 PLAN_v3 l.63', "H1' acceptee", 0.35, 'acceptee' if k_c2p == 0 else 'rejetee', int(k_c2p == 0)),
    ('C2 PLAN_v3 l.64', "bras A'' : 3-10 echecs/200", None, '%d' % (200 - sum(map(prim, c2a.values()))), int(3 <= 200 - sum(map(prim, c2a.values())) <= 10)),
    ('C2 PLAN_v3 l.64', "H2' p<0,05", 0.75, 'p = %.3g' % p2p, int(p2p < 0.05)),
    ('C2 PLAN_v3 l.65', "filet A''' 0-2 %", None, '%d/%d = %.1f %%' % (sum(map(filet, c2l.values())), len(c2l), 100 * sum(map(filet, c2l.values())) / len(c2l)), int(sum(map(filet, c2l.values())) / len(c2l) <= 0.02)),
    ('C2 PLAN_v3 l.65', "hmin min A''' 15-22 m", None, '%.1f m' % c2h.min(), int(15 <= c2h.min() <= 22)),
    ('C2 PLAN_v3 l.65', "co-critere (b) hmin>=20 m sur >=99 %", 0.6, '%d/%d = %.1f %%' % ((c2h >= 20).sum(), len(c2h), 100 * (c2h >= 20).mean()), int((c2h >= 20).mean() >= 0.99)),
    ('C3 PLAN_FILET l.30', 'H3 p<0,05', 0.8, 'p = %.3g' % p3, int(p3 < 0.05)),
    ('C3 PLAN_FILET l.30', 'fbv 0-3 echecs', None, '%d' % c3_ if False else '%d' % sum(not prim(c3f[i]) for i in net), int(sum(not prim(c3f[i]) for i in net) <= 3)),
    ('C3 AMENDEMENT_v1 l.29', "filets A'' 24-36/400", None, '%d' % len(net), int(24 <= len(net) <= 36)),
    ('C3 AMENDEMENT_v1 l.29', "echecs A'' 10-20", None, '%d' % (400 - sum(map(prim, c3a.values()))), int(10 <= 400 - sum(map(prim, c3a.values())) <= 20)),
    ('C3 AMENDEMENT_v1 l.29', 'ergols fbv max 255-272 kg', None, '%.1f' % fbvmax, int(255 <= fbvmax <= 272)),
    ('C3 AMENDEMENT_v1 l.29', '>=1 depassement 274 kg', 0.2, 'non', 0),
    ('C3 PREV_Expe P1 l.7', "filets A'' 30 [20;40]", None, '%d' % len(net), int(20 <= len(net) <= 40)),
    ('C3 PREV_Expe P2 l.8', "echecs A'' 14 [8;21]", None, '%d' % (400 - sum(map(prim, c3a.values()))), int(8 <= 400 - sum(map(prim, c3a.values())) <= 21)),
    ('C3 PREV_Expe P5 l.11', 'fbv 0 echec', 0.6, '%d' % sum(not prim(c3f[i]) for i in net), int(sum(not prim(c3f[i]) for i in net) == 0)),
    ('C3 PREV_Expe P6 l.12', 'p unilateral < 0,05', 0.92, 'p = %.3g' % p3, int(p3 < 0.05)),
    ('C3 PREV_Expe P7 l.13', 'ergols fbv max 266 [258;276]', None, '%.1f' % fbvmax, int(258 <= fbvmax <= 276)),
]
br = []
for src, pv, P, iss, ok in PRED:
    if P is None: v = 'TENUE' if ok else 'MANQUEE'
    else:
        br.append((P - ok) ** 2); v = 'evenement %s ; P du bon cote : %s ; Brier %.3f' % ('survenu' if ok else 'non survenu', 'oui' if (P >= 0.5) == bool(ok) else 'NON', (P - ok) ** 2)
    print('  %-26s %-38s P=%-5s issue %-22s -> %s' % (src, pv, '-' if P is None else P, iss, v))
nI = [x for x in PRED if x[2] is None]; nP = [x for x in PRED if x[2] is not None]
print('  previsions par intervalle/seuil tenues %d/%d ; probabilistes du bon cote %d/%d ; score de Brier moyen %.3f (0,25 = toujours 0,5)'
      % (sum(x[4] for x in nI), len(nI), sum((x[2] >= 0.5) == bool(x[4]) for x in nP), len(nP), np.mean(br)))

# ---------------------------------------------------------------- 7. sorties
if '--md' in sys.argv:
    out = sys.argv[sys.argv.index('--md') + 1]
    with open(out, 'w') as F:
        F.write('| Campagne | Chaîne | Orbite | Plan haché ? | $n$ | $k$ (site cartographié) | CP 90 % | $k$ (site vrai) | CP 90 % | Filets | Décision |\n|---|---|---|---|---|---|---|---|---|---|---|\n')
        for r in ROWS:
            F.write(('| %s | %s | %s | %s | %d | %d | %.2f %% | %d | %.2f %% | %d | ' % (r['camp'].replace('Klmp', 'Klumpp'), r['chain'].replace("'", '′'), r['orb'], r['plan'], r['n'], r['kp'], r['cpp'], r['kt'], r['cpt'], r['nf'])).replace('.', ',') + r['dec'].replace("'", '′') + ' |\n')
        F.write('\nKlumpp − A (60 paires, ergols) : %+.2f kg, IC 90 %% $t$ bilatéral [%+.2f ; %+.2f].\n' % (KL['m'], KL['lo'], KL['hi']))
        F.write('\n| Comparaison appariée | Critère | X seul | Y seul | McNemar exact unilatéral $p$ |\n|---|---|---|---|---|\n')
        for nm, cn, b, c, p in MC: F.write('| %s | %s | %d | %d | %.3g |\n' % (nm.replace("'", '′'), cn, b, c, p))
    print('\nmarkdown ecrit :', out)
if '--fig' in sys.argv:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    out = sys.argv[sys.argv.index('--fig') + 1]
    base = [r for r in ROWS if not (r['camp'] == 'Klmp' and r['chain'] == 'A')]
    S1 = [r for r in base if not r['cond']]; S2 = [r for r in base if r['cond']]
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(7.2, 8.0), dpi=110, gridspec_kw=dict(height_ratios=[len(S1), len(S2) + 0.8]))
    def panel(ax, sel, seuil):
        lab = ['%s %s %s\n(n=%d)' % (r['camp'].replace('Klmp', 'Klumpp'), r['chain'].replace("'", '′'), r['orb'], r['n']) for r in sel]
        y = np.arange(len(sel))[::-1]
        for yy, r in zip(y, sel):
            ax.plot([r['cpp'], 100], [yy + 0.13] * 2, color='black', lw=1.6)
            ax.plot([r['cpt'], 100], [yy - 0.13] * 2, color='0.55', lw=1.6, ls=(0, (3, 1.5)))
            ax.plot(r['cpp'], yy + 0.13, 'o', mfc='black', mec='black', ms=6)
            ax.plot(r['cpt'], yy - 0.13, 's', mfc='white', mec='black', ms=6)
            ax.text(101.0, yy + 0.13, '%d/%d' % (r['kp'], r['n']), va='center', fontsize=7)
            ax.text(101.0, yy - 0.13, '%d/%d' % (r['kt'], r['n']), va='center', fontsize=7, color='0.35')
        if seuil:
            ax.axvline(99, color='black', lw=1, ls=':'); ax.text(98.6, -0.55, 'seuil 99 %', fontsize=8, ha='right', va='center')
        ax.set_yticks(y); ax.set_yticklabels(lab, fontsize=7.5); ax.set_xlim(30, 104); ax.set_ylim(-0.7, len(sel) - 0.2)
        ax.grid(axis='x', color='0.88', lw=0.6)
    panel(ax, S1, True); panel(ax2, S2, False)
    ax.plot([], [], 'o-', color='black', label='critère principal (site cartographié)'); ax.plot([], [], 's--', color='0.55', mfc='white', mec='black', label='site vrai')
    ax.legend(loc='upper left', fontsize=7.5, frameon=True)
    ax.set_title('(a) Campagnes pré-enregistrées : fiabilité, comparée au seuil 99 %', fontsize=9)
    ax2.set_title('(b) C3 : conditionnel au déclenchement du filet (n = 25), pas une fiabilité de chaîne', fontsize=9)
    ax2.set_xlabel('Borne inférieure de Clopper-Pearson unilatérale à 90 % (%)', fontsize=9)
    fig.tight_layout(); fig.savefig(out); print('figure ecrite :', out, os.path.getsize(out), 'octets')
