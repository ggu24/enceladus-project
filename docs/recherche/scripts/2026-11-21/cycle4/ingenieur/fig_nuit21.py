"""Figures de la nuit du 21 nov. 2026 (Ingenieur, cycle 4). Lecture seule des donnees du repo ; aucun calcul de simulation.
Usage : nice -n 19 python3 -I fig_nuit21.py <dossier de sortie> [racine docs/recherche/scripts/2026-11-21]
Produit :
  fig21_hmin.png  (a) h_min continu contre delta : A'' (L2 1100-1201, P3 1500-1729) et A (bras A, 1100-1199) ; echecs du critere principal
                  (symbole creux + croix, graine annotee) et filets fb38 (anneau noir) ;
  fig21_dhat16.png (b) erreur signee delta_hat_16 - delta (dh_plan au noeud 16, en %) contre delta, A'' L2 et P3, filets marques ;
  fig21_nurel.png (c) rejeux diag des graines 1129, 1169, 1173 : nu par replanification (log) et delta - delta_hat par noeud,
                  sans nurel (cycle3/verif_resultats/DIAG.jsonl, trait plein) et avec nurel=1e-3 (cycle3/ingenieur/NUREL.jsonl, tirets ;
                  losanges = nu AVANT liberation de la reserve, champ nurel.rel) ;
  FIG21_RESUME.txt : effectifs, echecs, filets, valeurs tracees.
Criteres (identiques a confirmatoire/stats_conf.py l. 26-30) : contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ;
principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ; 'exc' ou pas de 'td' = echec ; filet = champ fb38 non vide."""
import json, os, sys, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

O = sys.argv[1]
R = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21'
os.makedirs(O, exist_ok=True)
CF = os.path.join(R, 'confirmatoire')
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(CF, 'DELTAS_v2.csv')))}
LOG = []


def load(p):
    D = {}
    for k, l in enumerate(open(p)):
        try: r = json.loads(l)
        except Exception: LOG.append('%s ligne %d illisible' % (p, k + 1)); continue
        D[r['i']] = r
    return D


exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r.get('hmin_cont_m') is not None and r['hmin_cont_m'] > 10 and r.get('rh_map_m') is not None and r['rh_map_m'] < 100
filet = lambda r: bool(r.get('fb38'))
hm = lambda r: max(float(r.get('hmin_cont_m') or 0.0), 0.0)

B = {'L2': load(os.path.join(CF, 'res_L2A', 'CONF_L2.jsonl')), 'P3': load(os.path.join(CF, 'res_all', 'CONF_P3.jsonl')),
     'A': load(os.path.join(CF, 'res_L2A', 'CONF_A.jsonl'))}
STY = {'L2': dict(c='#1f77b4', m='o', lab="A'' NRHO L2"), 'P3': dict(c='#2ca02c', m='s', lab="A'' Halo P3 L1"), 'A': dict(c='#ff7f0e', m='^', lab='A (bras A, L2)')}
plt.rcParams.update({'font.size': 9})
RES = []

# (a) ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 4.8)); ymax = 1.0
for b in ('A', 'L2', 'P3'):
    R_ = B[b]; s = STY[b]; ok = [r for r in R_.values() if prim(r)]; ko = [r for r in R_.values() if not prim(r)]; fl = [r for r in R_.values() if filet(r)]
    ax.scatter([100 * DT[r['i']] for r in ok], [hm(r) for r in ok], s=9, c=s['c'], marker=s['m'], alpha=0.55, lw=0, label='%s : %d/%d' % (s['lab'], len(ok), len(R_)))
    if ok: ymax = max(ymax, max(hm(r) for r in ok))
    if fl: ax.scatter([100 * DT[r['i']] for r in fl], [hm(r) for r in fl], s=60, facecolors='none', edgecolors='k', marker='o', lw=0.8, label='filet fb38 (anneau) : %s %d' % (b, len(fl)))
    if ko:
        ax.scatter([100 * DT[r['i']] for r in ko], [hm(r) for r in ko], s=40, facecolors='none', edgecolors=s['c'], marker=s['m'], lw=1.3, label='%s : echec (%d)' % (s['lab'], len(ko)))
        ax.scatter([100 * DT[r['i']] for r in ko], [hm(r) for r in ko], s=18, c='k', marker='x', lw=0.8)
        if b != 'A':
            for r in ko: ax.annotate(str(r['i']), (100 * DT[r['i']], hm(r)), fontsize=6, xytext=(3, 3), textcoords='offset points')
    RES.append('%s : n=%d principal %d echecs %d %s filets %d %s' % (b, len(R_), len(ok), len(ko), sorted(r['i'] for r in ko) if b != 'A' else '(bras A)', len(fl), sorted(r['i'] for r in fl)))
for y, ls in ((10, '-'), (20, '--')):
    ax.axhline(y, color='r', ls=ls, lw=0.9); ax.text(-2.05, y, ' %d m' % y, color='r', va='bottom', fontsize=7)
ax.set_yscale('symlog', linthresh=10); ax.set_ylim(-0.5, 2 * ymax)
ax.set_xlabel(r'deficit de poussee $\delta$ (%)'); ax.set_ylabel(r'$h_{\min}$ continu (m)')
ax.set_title(r"Confirmatoire du 21 nov. : $h_{\min}$ contre $\delta$ (echecs : creux + croix ; filets : anneau)", fontsize=9)
ax.legend(fontsize=6.5, loc='lower right', ncol=2); ax.grid(alpha=0.3, which='both')
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig21_hmin.png'), dpi=130); plt.close(fig)

# (b) ---------------------------------------------------------------------------
def dh16(r):
    for e in r.get('dh_plan') or []:
        if e[0] == 16: return float(e[1])
    return None
fig, ax = plt.subplots(figsize=(7.0, 4.6))
for b in ('L2', 'P3'):
    s = STY[b]; rs = [r for r in B[b].values() if not exc(r) and dh16(r) is not None]
    nf = [r for r in rs if not filet(r)]; fl = [r for r in rs if filet(r)]
    ax.scatter([100 * DT[r['i']] for r in nf], [100 * (dh16(r) - DT[r['i']]) for r in nf], s=9, c=s['c'], marker=s['m'], alpha=0.5, lw=0, label='%s sans filet (n=%d)' % (s['lab'], len(nf)))
    ax.scatter([100 * DT[r['i']] for r in fl], [100 * (dh16(r) - DT[r['i']]) for r in fl], s=46, c=s['c'], marker=s['m'], edgecolors='k', lw=1.0, label='%s filet fb38 (n=%d)' % (s['lab'], len(fl)))
    for r in fl:
        if not prim(r): ax.annotate(str(r['i']), (100 * DT[r['i']], 100 * (dh16(r) - DT[r['i']])), fontsize=6, xytext=(3, -8), textcoords='offset points')
    e_nf = sorted(100 * (dh16(r) - DT[r['i']]) for r in nf); e_fl = sorted(100 * (dh16(r) - DT[r['i']]) for r in fl)
    RES.append('%s dhat16 - delta (%%) : sans filet mediane %+.2f [min %+.2f max %+.2f] ; filets %s' % (b, e_nf[len(e_nf) // 2], e_nf[0], e_nf[-1], ['%+.2f' % v for v in e_fl]))
ax.axhline(0, color='k', lw=0.8)
ax.set_xlabel(r'$\delta$ vrai (%)'); ax.set_ylabel(r'$\hat\delta_{16}-\delta$ (%)  (< 0 : deficit sous-estime)')
ax.set_title(r"Erreur de $\hat\delta$ au noeud 16 (borne du plan, dh_plan) : precurseur des filets", fontsize=9)
ax.legend(fontsize=7); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig21_dhat16.png'), dpi=130); plt.close(fig)

# (c) ---------------------------------------------------------------------------
DG = load(os.path.join(R, 'cycle3', 'verif_resultats', 'DIAG.jsonl')); NU = load(os.path.join(R, 'cycle3', 'ingenieur', 'NUREL.jsonl'))
SEEDS = [1129, 1169, 1173]; COL = dict(zip(SEEDS, ('#d62728', '#9467bd', '#8c564b')))
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.2, 6.4), sharex=True)
FL = 1e-13
for s_ in SEEDS:
    for src, ls, tag in ((DG, '-', 'sans nurel'), (NU, '--', 'nurel=1e-3')):
        if s_ not in src or 'diag' not in src[s_]: LOG.append('graine %d absente de %s' % (s_, tag)); continue
        r = src[s_]; rp = r['diag']['replan']; js = [d['j'] for d in rp]
        nu = [max(d['nu'] if d['nu'] is not None else FL, FL) for d in rp]
        a1.semilogy(js, nu, ls=ls, marker='o' if ls == '-' else None, ms=3, color=COL[s_], label='%d (δ=%+.2f %%) %s : %s' % (s_, 100 * DT[s_], tag, 'filet, ' + ('echec' if not prim(r) else 'succes') if filet(r) else ('succes' if prim(r) else 'echec')))
        a2.plot(js, [100 * (DT[s_] - d['dh']) for d in rp], ls=ls, marker='o' if ls == '-' else None, ms=3, color=COL[s_])
        if tag == 'nurel=1e-3' and r.get('nurel'):
            rel = r['nurel']['rel']; a1.scatter([e[0] for e in rel], [max(e[1] or FL, FL) for e in rel], marker='D', s=22, facecolors='none', edgecolors=COL[s_], zorder=5)
            RES.append('%d nurel : liberations %s' % (s_, [(e[0], '%.1e' % (e[1] or 0), '%.1e' % (e[2] or 0)) for e in rel]))
        RES.append('%d %s : ok=%s filet=%s nu=%s' % (s_, tag, prim(r), filet(r), ['%d:%.0e' % (j, n) for j, n in zip(js, nu)]))
for y, lab in ((1e-3, 'seuil filet fb38 et nurel (1e-3)'),):
    a1.axhline(y, color='k', ls=':', lw=0.9); a1.text(25.5, y * 2.0, lab, fontsize=7)
a1.set_ylabel(r'$\|\nu\|_\infty$ apres la replanification'); a1.set_ylim(FL / 3, 1)
a1.set_title("Rejeux diag (L2) : commande virtuelle et erreur d'estimation de $\\delta$ ; trait plein : confirmatoire, tirets : nurel\n(losanges : $\\nu$ avant liberation de la reserve $\\beta_j$)", fontsize=8.5)
a1.legend(fontsize=6.3, loc='lower left', bbox_to_anchor=(0.0, 0.18), framealpha=0.9); a1.grid(alpha=0.3, which='both')
a2.axhline(0, color='k', lw=0.8); a2.set_xlabel('noeud de replanification $j$'); a2.set_ylabel(r'$\delta-\hat\delta$ (%)'); a2.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig21_nurel.png'), dpi=130); plt.close(fig)

with open(os.path.join(O, 'FIG21_RESUME.txt'), 'w') as f:
    for l in RES + ['NOTE ' + x for x in LOG]: f.write(l + '\n')
print(open(os.path.join(O, 'FIG21_RESUME.txt')).read())
for n in ('fig21_hmin.png', 'fig21_dhat16.png', 'fig21_nurel.png'):
    sz = os.path.getsize(os.path.join(O, n)); print(n, sz // 1024, 'Ko'); assert sz < 500 * 1024
