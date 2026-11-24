"""Q103 : tableau a deux criteres (principal pre-enregistre = site cartographie ; site vrai) pour C0-C3.
Experimentateur, 24 nov. 2026, cycle 1. Lit seulement les jsonl bruts commites dans docs/recherche/scripts/.
Definitions recopiees mot pour mot de 2026-11-22/confirmatoire/stats_conf3.py l. 27-33 (identiques dans
2026-11-22/cycle1/experimentateur/recalc_chiffres.py l. 17-19 et 2026-11-23/cycle2/experimentateur/ana_fbv_pilote.py) :
  contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ; principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ;
  site vrai = contact ET td.rh<100 ET hmin_cont_m>10 ; filet = champ fb38 non vide. CP unilaterale 90 %.
Colonne supplementaire : champ `ok` du simulateur (compare au site vrai).
n analyse = tirages contigus depuis la 1re graine (comme stats_conf3.py load) ; bras fbv : 1re occurrence par graine.
Usage : python3 -I q103_deux_criteres.py [--md sortie.md]"""
import json, os, sys
import numpy as np
from scipy import stats
R0 = '/home/claude/enceladus-project/docs/recherche/scripts'
def readm(fs):
    L = []
    for f in fs:
        for k, l in enumerate(open(os.path.join(R0, f))):
            try: L.append(json.loads(l))
            except Exception: print('  ligne %d illisible dans %s' % (k + 1, f))
    return L
def load_contig(fs, first):
    L = readm(fs); ids = [r['i'] for r in L]; D = {}
    for r in L: D.setdefault(r['i'], r)
    n = 0
    while first + n in D: n += 1
    hors = sorted(i for i in D if not (first <= i < first + n))
    print('  %s : %d lignes, %d doublons, contigus %d (%d-%d), hors contiguite %s' % ('+'.join(os.path.basename(f) for f in fs), len(L), len(ids) - len(set(ids)), n, first, first + n - 1, hors[:12]))
    return {i: D[i] for i in range(first, first + n)}
def load_set(fs, seeds=None):
    L = readm(fs); ids = [r['i'] for r in L]; D = {}
    for r in L: D.setdefault(r['i'], r)
    print('  %s : %d lignes, %d graines, doublons %s' % ('+'.join(os.path.basename(f) for f in fs), len(L), len(D), sorted({i for i in ids if ids.count(i) > 1})[:10]))
    return D if seeds is None else {i: D[i] for i in seeds}
def union(*Ds):
    U = {}
    for D in Ds:
        for k, v in D.items(): assert k not in U, k; U[k] = v
    return U
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
filet = lambda r: bool(r.get('fb38'))
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
ROWS = []
def bloc(camp, chain, orb, D, note=''):
    rs = [D[k] for k in sorted(D)]; n = len(rs); ks = sorted(D)
    kp = sum(map(prim, rs)); kt = sum(map(site, rs)); ko = sum(bool(r.get('ok')) for r in rs)
    ok_vs_site = sum(bool(r.get('ok')) != site(r) for r in rs)
    nx = [r for r in rs if not exc(r)]
    h = np.array([r['hmin_cont_m'] for r in nx]); f = np.array([r['fuel'] for r in nx])
    nf = sum(map(filet, rs))
    # manques du site vrai parmi les succes principaux : sans filet / avec filet
    miss = [r for r in rs if prim(r) and not site(r)]
    row = dict(camp=camp, chain=chain, orb=orb, seeds='%d-%d' % (ks[0], ks[-1]) if ks == list(range(ks[0], ks[-1] + 1)) else '%d seeds' % n, n=n,
               kp=kp, cpp=100 * cp(kp, n), kt=kt, cpt=100 * cp(kt, n), ko=ko, okd=ok_vs_site, hmin=h.min(), fmean=f.mean(), fmax=f.max(), nf=nf,
               nexc=n - len(nx), miss=len(miss), miss_f=sum(map(filet, miss)), fails=[r['i'] for r in rs if not prim(r)], note=note)
    ROWS.append(row)
    print('%-4s %-16s %-7s %-11s n=%3d | principal %3d/%d CP90u %.2f %% | site vrai %3d/%d CP90u %.2f %% | ok %3d (ok!=site vrai : %d) | hmin min %.1f m | ergols moy %.1f max %.1f kg | filets %d | exc %d | succes principal hors site vrai %d (dont filet %d) | echecs principal %s'
          % (camp, chain, orb, row['seeds'], n, kp, n, row['cpp'], kt, n, row['cpt'], ko, ok_vs_site, row['hmin'], row['fmean'], row['fmax'], nf, row['nexc'], row['miss'], row['miss_f'], row['fails'][:12]))
    return row
print('== Chargement')
c0a = load_contig(['2026-11-17/cycle1/experimentateur/FINAL_L2.jsonl'], 190)
c0b = load_contig(['2026-11-17/cycle3/experimentateur/C_L2.jsonl'], 440)
c0c = load_contig(['2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl'], 730)
c0p = load_contig(['2026-11-17/cycle1/experimentateur/FINAL_P3.jsonl'], 190)
c1l = load_contig(['2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl'], 1100)
c1a = load_contig(['2026-11-21/confirmatoire/res_L2A/CONF_A.jsonl'], 1100)
c1p = load_contig(['2026-11-21/confirmatoire/res_all/CONF_P3.jsonl'], 1500)
c2l = load_contig(['2026-11-22/confirmatoire/res/CONF3_L2.jsonl'], 3100)
c2a = load_contig(['2026-11-22/confirmatoire/res/CONF3_A2.jsonl'], 3100)
c2p = load_contig(['2026-11-22/confirmatoire/res/CONF3_P3.jsonl'], 3500)
c3a = load_contig(['2026-11-23/cycle2/ingenieur/code/FBV_A2_p1.jsonl', '2026-11-23/cycle2/ingenieur/code/FBV_A2_p2.jsonl'], 5000)
c3f = load_set(['2026-11-23/cycle2/ingenieur/code/FBV_V_q1.jsonl', '2026-11-23/cycle2/ingenieur/code/FBV_V_q2.jsonl'])
net = sorted(i for i in c3a if filet(c3a[i]))
print('  C3 : graines a filet en A\'\' : %d %s ; toutes rejouees en fbv : %s' % (len(net), net, all(i in c3f for i in net)))
print('\n== Tableau (criteres de stats_conf3.py)')
bloc('C0', 'A', 'NRHO-L2', union(c0a, c0b, c0c), 'cumul 190-419, 440-499, 730-789')
bloc('C0a', 'A', 'NRHO-L2', c0a, 'dont 190-419')
bloc('C0', 'A', 'Halo-P3', c0p)
bloc('C1', "A''", 'NRHO-L2', c1l, 'H1 rejetee (futilite)')
bloc('C1', 'A', 'NRHO-L2', c1a, 'bras apparie H2')
bloc('C1', "A''", 'Halo-P3', c1p)
bloc('C2', "A'''", 'NRHO-L2', c2l)
bloc('C2', "A'''", 'Halo-P3', c2p)
bloc('C2', "A''", 'NRHO-L2', c2a, 'bras apparie H2prime')
bloc('C2p', "A'''", 'NRHO-L2', {i: c2l[i] for i in c2a}, 'A3 sur les memes 200 graines')
bloc('C3', "A''", 'NRHO-L2', c3a, 'pilote')
bloc('C3n', "A''", 'NRHO-L2', {i: c3a[i] for i in net}, '25 graines a filet')
bloc('C3n', "A''+fbv", 'NRHO-L2', {i: c3f[i] for i in net}, '25 paires fbv')
# composite : A'' + fbv sur 400 (fbv sur les graines a filet, A'' identique ailleurs par construction du plan) -- descriptif
comp = {i: (c3f[i] if i in net else c3a[i]) for i in c3a}
bloc('C3c', "A''+fbv*", 'NRHO-L2', comp, 'composite descriptif : fbv sur graines a filet, A\'\' ailleurs')
# McNemar sur les deux criteres, campagnes appariees
def mcn(nm, X, Y, ks):
    for cn, fn in (('principal', prim), ('site vrai', site)):
        b = sum(fn(X[k]) and not fn(Y[k]) for k in ks); c = sum(fn(Y[k]) and not fn(X[k]) for k in ks)
        p = stats.binom.cdf(c, b + c, 0.5) if b + c else 1.0
        print('  %-28s %-9s : X seul %d, Y seul %d, McNemar exact unilateral p = %.3g' % (nm, cn, b, c, p))
print('\n== Comparaisons appariees, deux criteres (X meilleur que Y)')
mcn("C1 A'' vs A (1100-1199)", c1l, c1a, sorted(c1a))
mcn("C2 A''' vs A'' (3100-3299)", c2l, c2a, sorted(c2a))
mcn("C3 A''+fbv vs A'' (25 filets)", c3f, c3a, net)
if '--md' in sys.argv:
    out = sys.argv[sys.argv.index('--md') + 1]
    with open(out, 'w') as F:
        F.write('| Campaign | Chain | Orbit | Seeds | n | Primary (mapped site) | LB$_{90}$ | True site | LB$_{90}$ | min $h_{\\min}$ (m) | Propellant mean / max (kg) | Net activations |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n')
        for r in ROWS:
            F.write('| %s | %s | %s | %s | %d | %d/%d | %.2f %% | %d/%d | %.2f %% | %.1f | %.1f / %.1f | %d |\n' % (r['camp'], r['chain'].replace("'", '′'), r['orb'], r['seeds'], r['n'], r['kp'], r['n'], r['cpp'], r['kt'], r['n'], r['cpt'], r['hmin'], r['fmean'], r['fmax'], r['nf']))
    print('\nmarkdown ecrit :', out)
