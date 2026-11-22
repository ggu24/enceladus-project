"""[EN, paper version, 22 Nov. 2026 cycle 3 : English labels, A''' / A'' in mathtext, outputs fig22_conf3_*.png ; same data and criteria]
Figures du confirmatoire v3 (A''' = A'' + nurel=1e-3), 22 nov. 2026 (Ingenieur, cycle 1). Lecture seule ; aucun calcul de simulation.
Usage : nice -n 19 python3 -I fig_conf3.py <dossier W> <dossier de sortie> [--test]
Entree (W) : CONF3_L2.jsonl (A3, NRHO L2, 3100-3489), CONF3_A2.jsonl (A'', NRHO L2, 3100-3299, bras apparie),
             CONF3_P3.jsonl (A3, Halo P3 L1, 3500-3729), DELTAS_v3.csv (graine,bloc,delta).
Produit (dans le dossier de sortie) :
  fig22_conf3_hmin.png   (a) h_min continu contre delta : A3 L2, A3 P3, A'' (bras apparie) ; echecs du critere principal (creux + croix,
                   graine annotee) ; filets fb38 (anneau noir) ;
  fig22_conf3_pairs.png (b) paires A3 - A'' (graines communes L2/A2) : difference d'ergols (kg) et de h_min (m) contre delta, moyenne et IC t 90 % ;
                   paires discordantes (un seul bras reussit) marquees ;
  fig22_conf3_nurel.png  (c) declenchements de nurel par noeud de replanification (L2 et P3) ; hachure : nu apres liberation encore > seuil ;
  FIG22_RESUME.txt : effectifs, echecs, filets, paires, declenchements (valeurs tracees).
Criteres (identiques a stats_conf3.py l. 2-3 et 32-37) : contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ;
principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ; 'exc' ou pas de 'td' = echec ; filet = champ fb38 non vide.
Ne lit QUE les graines contigues depuis la 1re graine du bloc (meme regle que stats_conf3.py) ; les autres sont comptees et signalees.
--test : bandeau 'DONNEES FACTICES' sur chaque figure (essai sur le pilote reetiquete)."""
import json, os, sys, csv, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats

W, O = sys.argv[1], sys.argv[2]; TEST = '--test' in sys.argv
os.makedirs(O, exist_ok=True)
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(W, 'DELTAS_v3.csv')))}
LOG, RES = [], []


def load(nm, first):
    p = os.path.join(W, nm); D = {}; nl = 0
    if not os.path.exists(p): LOG.append('%s absent' % nm); return {}
    for k, l in enumerate(open(p)):
        nl += 1
        try: r = json.loads(l)
        except Exception: LOG.append('%s ligne %d illisible' % (nm, k + 1)); continue
        if r['i'] in D: LOG.append('%s doublon graine %d' % (nm, r['i']))
        D[r['i']] = r
    n = 0
    while first + n in D: n += 1
    hors = sorted(i for i in D if not (first <= i < first + n))
    if hors: LOG.append('%s : %d graines hors contiguite ignorees %s' % (nm, len(hors), hors[:10]))
    RES.append('%s : %d lignes, contigues %d (%d-%d)' % (nm, nl, n, first, first + n - 1))
    return {i: D[i] for i in range(first, first + n)}


exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r.get('hmin_cont_m') is not None and r['hmin_cont_m'] > 10 and r.get('rh_map_m') is not None and r['rh_map_m'] < 100
filet = lambda r: bool(r.get('fb38'))
hm = lambda r: float(r['hmin_cont_m']) if (not exc(r) and r.get('hmin_cont_m') is not None) else 0.0
d100 = lambda r: 100 * DT[r['i']]


def tci(d):
    d = np.asarray(d, float); n = len(d)
    if n < 2: return float('nan'), float('nan'), n
    m = d.mean(); h = stats.t.ppf(0.95, n - 1) * d.std(ddof=1) / math.sqrt(n); return m, h, n


B = {'L2': load('CONF3_L2.jsonl', 3100), 'P3': load('CONF3_P3.jsonl', 3500), 'A2': load('CONF3_A2.jsonl', 3100)}
for b, R_ in B.items():   # coherence orbite / table
    for r in R_.values():
        if r['i'] not in DT: LOG.append('%s graine %d absente de DELTAS_v3.csv' % (b, r['i']))
        want = 'Halo P3 L1' if b == 'P3' else 'NRHO L2'
        if r.get('orb') and r['orb'] != want: LOG.append('%s graine %d orb=%s (attendu %s)' % (b, r['i'], r['orb'], want)); break
STY = {'L2': dict(c='#1f77b4', m='o', lab="$A'''$, NRHO L2"), 'P3': dict(c='#2ca02c', m='s', lab="$A'''$, Halo P3 L1"), 'A2': dict(c='#ff7f0e', m='^', lab="$A''$, NRHO L2 (paired arm)")}
plt.rcParams.update({'font.size': 9})
def banner(fig):
    if TEST: fig.text(0.5, 0.5, 'FAKE DATA (relabelled pilot)', ha='center', va='center', fontsize=22, color='r', alpha=0.18, rotation=20)

# (a) ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 4.8)); ymax = 20.0
for b in ('A2', 'L2', 'P3'):
    R_ = B[b]; s = STY[b]
    if not R_: continue
    ok = [r for r in R_.values() if prim(r)]; ko = [r for r in R_.values() if not prim(r)]; fl = [r for r in R_.values() if filet(r)]
    ax.scatter([d100(r) for r in ok], [hm(r) for r in ok], s=9, c=s['c'], marker=s['m'], alpha=0.55, lw=0, label='%s: %d/%d' % (s['lab'], len(ok), len(R_)))
    if ok: ymax = max(ymax, max(hm(r) for r in ok))
    if fl: ax.scatter([d100(r) for r in fl], [hm(r) for r in fl], s=60, facecolors='none', edgecolors='k', marker='o', lw=0.8, label='node-38 safety net (ring): %s %d' % (STY[b]['lab'], len(fl)))
    if ko:
        ax.scatter([d100(r) for r in ko], [hm(r) for r in ko], s=40, facecolors='none', edgecolors=s['c'], marker=s['m'], lw=1.3, label='%s: failure (%d)' % (s['lab'], len(ko)))
        ax.scatter([d100(r) for r in ko], [hm(r) for r in ko], s=18, c='k', marker='x', lw=0.8)
        for r in ko: ax.annotate(str(r['i']), (d100(r), hm(r)), fontsize=6, xytext=(3, 3), textcoords='offset points')
    RES.append('(a) %s : n=%d principal %d echecs %d %s filets %d %s' % (b, len(R_), len(ok), len(ko), sorted(r['i'] for r in ko), len(fl), sorted(r['i'] for r in fl)))
    h = np.array([hm(r) for r in R_.values() if not exc(r)])
    if len(h): RES.append('    hmin : min %.1f, 1er centile %.1f, mediane %.1f m' % (h.min(), np.percentile(h, 1), np.median(h)))
for y, ls in ((10, '-'), (20, '--')):
    ax.axhline(y, color='r', ls=ls, lw=0.9); ax.text(-2.05, y, ' %d m' % y, color='r', va='bottom', fontsize=7)
ax.set_yscale('symlog', linthresh=10); ax.set_ylim(-1, 2 * ymax); ax.set_xlim(-2.1, 2.1)
ax.set_xlabel(r'thrust deficit $\delta$ (%)'); ax.set_ylabel(r'continuous $h_{\min}$ (m)')
ax.set_title(r"Confirmatory MC (pre-registered): minimum altitude vs thrust deficit" + "\n" + r"$A'''$ = $A''$ + reserve release on infeasibility (failures: open + cross; safety net: ring; for net cases $h_{\min}$ is taken before the net)", fontsize=8)
ax.legend(fontsize=6.5, loc='lower right', ncol=2); ax.grid(alpha=0.3, which='both'); banner(fig)
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig22_conf3_hmin.png'), dpi=130); plt.close(fig)

# (b) ---------------------------------------------------------------------------
com = sorted(set(B['L2']) & set(B['A2'])); ok2 = [i for i in com if not exc(B['L2'][i]) and not exc(B['A2'][i])]
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.2, 6.2), sharex=True)
if ok2:
    x = np.array([100 * DT[i] for i in ok2])
    dF = np.array([B['L2'][i]['fuel'] - B['A2'][i]['fuel'] for i in ok2]); dH = np.array([hm(B['L2'][i]) - hm(B['A2'][i]) for i in ok2])
    disc = [(i, prim(B['L2'][i]), prim(B['A2'][i])) for i in com if prim(B['L2'][i]) != prim(B['A2'][i])]
    fA2 = np.array([filet(B['A2'][i]) for i in ok2])
    for a, d, lab, u in ((a1, dF, 'ergols', 'kg'), (a2, dH, r'$h_{\min}$', 'm')):
        a.scatter(x[~fA2], d[~fA2], s=10, c='#1f77b4', lw=0, alpha=0.6, label=r"pairs, no net in $A''$ (n=%d)" % (~fA2).sum())
        a.scatter(x[fA2], d[fA2], s=40, c='#d62728', marker='D', edgecolors='k', lw=0.6, label=r"pairs, net in $A''$ (n=%d)" % fA2.sum())
        m, h_, n = tci(d); a.axhline(0, color='k', lw=0.8)
        if n >= 2: a.axhspan(m - h_, m + h_, color='#1f77b4', alpha=0.15); a.axhline(m, color='#1f77b4', lw=1)
        a.set_ylabel(r"$A'''-A''$: %s (%s)" % ('propellant' if u == 'kg' else lab, u)); a.grid(alpha=0.3)
        a.set_title('%s: mean %+.2f %s, 90%% t-CI [%+.2f, %+.2f], n=%d (all pairs)' % ('propellant' if u == 'kg' else lab, m, u, m - h_, m + h_, n), fontsize=8.5)
        RES.append('(b) %s A3-A\'\' : moyenne %+.3f [%+.3f ; %+.3f] %s n=%d ; mediane %+.3f ; min %+.3f max %+.3f' % (lab.replace('$', ''), m, m - h_, m + h_, u, n, np.median(d), d.min(), d.max()))
        # h_min d'un tirage a filet = h_min AVANT le filet (fin du plan au noeud 38) : non comparable ; on donne aussi les paires sans filet dans aucun bras
        nf = np.array([not filet(B['L2'][i]) and not filet(B['A2'][i]) for i in ok2])
        m2, h2, n2 = tci(d[nf])
        RES.append('    %s, paires sans filet dans aucun bras : moyenne %+.3f [%+.3f ; %+.3f] %s n=%d' % (lab.replace('$', ''), m2, m2 - h2, m2 + h2, u, n2))
        if n2 >= 2: a.set_title(a.get_title() + '\npairs without net in either arm: mean %+.2f %s, 90%% t-CI [%+.2f, %+.2f], n=%d' % (m2, u, m2 - h2, m2 + h2, n2), fontsize=8)
        if u == 'm': a.set_yscale('symlog', linthresh=5)
    for i, p3, p2 in disc:
        if False and i in ok2: a2.annotate('%d %s' % (i, "A''' only" if p3 else "A'' only"), (100 * DT[i], hm(B['L2'][i]) - hm(B['A2'][i])), fontsize=6, xytext=(3, 3), textcoords='offset points')
    RES.append("(b) paires communes %d (sans exc %d) ; discordantes %d : A3 seul %s ; A'' seul %s" % (len(com), len(ok2), len(disc), [i for i, p3, _ in disc if p3], [i for i, p3, _ in disc if not p3]))
    a1.legend(fontsize=7)
else:
    LOG.append('(b) aucune paire commune L2/A2')
a2.set_xlabel(r'$\delta$ (%)'); banner(fig)
fig.suptitle(r"Paired differences $A'''-A''$ (NRHO L2, same seeds and same $\delta$)", fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig22_conf3_pairs.png'), dpi=130); plt.close(fig)

# (c) ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 4.2)); nodes = None; bot = None; w = 1.6
for k, b in enumerate(('L2', 'P3')):
    R_ = B[b]; ev = []; nd = 0; thr = None
    for r in R_.values():
        nr = r.get('nurel')
        if not nr: continue
        thr = nr.get('thr', thr); rel = nr.get('rel') or []
        if rel: nd += 1
        for e in rel:
            ev.append((int(e[0]), e[1], e[2] if len(e) > 2 else None, filet(r), prim(r)))
    if not R_: continue
    if thr is None: LOG.append('(c) %s : aucun champ nurel (bloc lance sans nurel ?)' % b); thr = 1e-3
    js = sorted(set(e[0] for e in ev)); cnt = {j: sum(1 for e in ev if e[0] == j) for j in js}
    bad = {j: sum(1 for e in ev if e[0] == j and (e[2] is None or e[2] > thr)) for j in js}
    xs = np.array(js) + (k - 0.5) * w
    ax.bar(xs, [cnt[j] for j in js], width=w, color=STY[b]['c'], alpha=0.75, label='%s: %d releases in %d/%d runs' % (STY[b]['lab'], len(ev), nd, len(R_)))
    ax.bar(xs, [bad[j] for j in js], width=w, facecolor='none', edgecolor='k', hatch='////', lw=0.6, label=r'%s: $\nu$ still > %.0e after release (%d)' % (STY[b]['lab'], thr, sum(bad.values())) if sum(bad.values()) else None)
    RES.append('(c) %s : %d declenchements sur %d tirages (%d avec >=1) ; par noeud %s ; nu apres > seuil %s ; dans un tirage a filet %d, a echec %d'
               % (b, len(ev), len(R_), nd, cnt, {j: v for j, v in bad.items() if v}, sum(1 for e in ev if e[3]), sum(1 for e in ev if not e[4])))
ax.set_xlabel('replanning node $j$'); ax.set_ylabel('reserve releases'); ax.set_xticks(range(0, 41, 4)); ax.set_xlim(-1, 41)
ax.set_title(r"Reserve releases of $A'''$ ($\|\nu\|_\infty > 10^{-3}$ after $k_{\max}$ iterations: reserve $\beta_j$ released for this plan)", fontsize=8.5)
ax.legend(fontsize=7); ax.grid(alpha=0.3, axis='y'); banner(fig)
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig22_conf3_nurel.png'), dpi=130); plt.close(fig)

with open(os.path.join(O, 'FIG22_RESUME.txt'), 'w') as f:
    if TEST: f.write('DONNEES FACTICES : essai sur le pilote du 21 reetiquete ; delta de DELTAS_v3.csv, PAS celui des tirages\n')
    for l in RES + ['NOTE ' + x for x in LOG]: f.write(l + '\n')
print(open(os.path.join(O, 'FIG22_RESUME.txt')).read())
for n in ('fig22_conf3_hmin.png', 'fig22_conf3_pairs.png', 'fig22_conf3_nurel.png'):
    sz = os.path.getsize(os.path.join(O, n)); print(n, sz // 1024, 'Ko'); assert sz < 500 * 1024, n
