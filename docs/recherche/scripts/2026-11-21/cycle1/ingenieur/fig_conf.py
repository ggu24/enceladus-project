"""Figures du confirmatoire A'' (21 nov. 2026, Ingenieur cycle 1 de nuit). Lecture seule de W.
Usage : nice -n 19 python3 -I fig_conf.py <dossier W> <dossier de sortie>
Lit CONF_L2.jsonl, CONF_A.jsonl, CONF_P3.jsonl, DELTAS_v2.csv (graine,bloc,delta) ; ecrit
  fig_hmin.png  (a) hmin_cont_m contre delta, A'' L2 / A'' P3 / A, lignes 10 m et 20 m, echecs du critere principal marques ;
  fig_fuel.png  (b) ergols contre delta, A'' vs A sur les paires communes 1100-1199 (segments de paire) ;
  fig_dhat.png  (c) dh_final contre delta (A'' L2 et P3), droite y = x ;
  FIG_RESUME.txt : effectifs, echecs, lignes ignorees.
Criteres repris a l'identique de docs/recherche/scripts/2026-11-21/confirmatoire/stats_conf.py :
  contact = td.landed ET |td.vz|<=1,5 ET td.vh<=0,5 ET fuel<=274 ; principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ;
  ligne avec 'exc' ou sans 'td' = echec (tracee a hmin = 0 si hmin absent, marqueur croix).
Toutes les lignes lisibles sont tracees (pas de filtre de contiguite : stats_conf.py fait ce controle)."""
import json, os, sys, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

W, O = sys.argv[1], sys.argv[2]
os.makedirs(O, exist_ok=True)
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(W, 'DELTAS_v2.csv')))}
LOG = []


def load(nm):
    p = os.path.join(W, nm); D = {}
    if not os.path.exists(p): LOG.append('%s absent' % nm); return D
    for k, l in enumerate(open(p)):
        try: r = json.loads(l)
        except Exception: LOG.append('%s ligne %d illisible' % (nm, k + 1)); continue
        if r.get('i') not in DT: LOG.append('%s graine %s sans delta dans DELTAS_v2.csv' % (nm, r.get('i'))); continue
        if r['i'] in D: LOG.append('%s graine %d en double (derniere gardee)' % (nm, r['i']))
        D[r['i']] = r
    return D


exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r.get('hmin_cont_m') is not None and r['hmin_cont_m'] > 10 and r.get('rh_map_m') is not None and r['rh_map_m'] < 100
def num(r, k, dflt=None):
    v = r.get(k); return dflt if v is None else float(v)


B = {'L2': load('CONF_L2.jsonl'), 'A': load('CONF_A.jsonl'), 'P3': load('CONF_P3.jsonl')}
STY = {'L2': dict(c='#1f77b4', m='o', lab="A'' NRHO L2"), 'P3': dict(c='#2ca02c', m='s', lab="A'' Halo P3 L1"), 'A': dict(c='#ff7f0e', m='^', lab='A (bras A, L2)')}
plt.rcParams.update({'font.size': 9})

# (a) hmin contre delta -------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ymax = 1.0
for b in ('A', 'L2', 'P3'):
    R = B[b]; s = STY[b]
    ok = [r for r in R.values() if prim(r)]; ko = [r for r in R.values() if not prim(r)]
    if ok:
        ax.scatter([100 * DT[r['i']] for r in ok], [r['hmin_cont_m'] for r in ok], s=10, c=s['c'], marker=s['m'], alpha=0.6, lw=0,
                   label='%s : %d/%d principal' % (s['lab'], len(ok), len(R)))
        ymax = max(ymax, max(r['hmin_cont_m'] for r in ok))
    if ko:
        ax.scatter([100 * DT[r['i']] for r in ko], [max(num(r, 'hmin_cont_m', 0.0), 0.0) if not exc(r) else max(num(r, 'hmin_cont_m', 0.0), 0.0) for r in ko],
                   s=46, facecolors='none', edgecolors=s['c'], marker=s['m'], lw=1.3, label='%s : echec (%d)' % (s['lab'], len(ko)))
        ax.scatter([100 * DT[r['i']] for r in ko], [max(num(r, 'hmin_cont_m', 0.0), 0.0) for r in ko], s=22, c='k', marker='x', lw=0.9)
        for r in ko:
            ax.annotate(str(r['i']), (100 * DT[r['i']], max(num(r, 'hmin_cont_m', 0.0), 0.0)), fontsize=6, xytext=(3, 3), textcoords='offset points')
for y, ls in ((10, '-'), (20, '--')):
    ax.axhline(y, color='r', ls=ls, lw=0.9); ax.text(ax.get_xlim()[0], y, ' %d m' % y, color='r', va='bottom', fontsize=7)
ax.set_yscale('symlog', linthresh=10); ax.set_ylim(-0.5, 2 * ymax)
ax.set_xlabel(r'deficit de poussee $\delta$ (%)'); ax.set_ylabel(r'$h_{\min}$ continu (m)')
ax.set_title(r"$h_{\min}$ contre $\delta$ (echecs du critere principal : symbole creux + croix, graine annotee)")
ax.legend(fontsize=7, loc='upper right'); ax.grid(alpha=0.3, which='both')
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig_hmin.png'), dpi=130); plt.close(fig)

# (b) ergols contre delta, paires A'' vs A ----------------------------------
fig, ax = plt.subplots(figsize=(7.5, 4.6))
pc = sorted(k for k in set(B['L2']) & set(B['A']) if 1100 <= k <= 1199 and not exc(B['L2'][k]) and not exc(B['A'][k]))
for k in pc: ax.plot([100 * DT[k]] * 2, [B['A'][k]['fuel'], B['L2'][k]['fuel']], color='0.75', lw=0.7, zorder=1)
for b in ('A', 'L2'):
    s = STY[b]; ok = [k for k in pc if prim(B[b][k])]; ko = [k for k in pc if not prim(B[b][k])]
    ax.scatter([100 * DT[k] for k in ok], [B[b][k]['fuel'] for k in ok], s=14, c=s['c'], marker=s['m'], lw=0, label='%s (%d paires)' % (s['lab'], len(pc)), zorder=2)
    if ko: ax.scatter([100 * DT[k] for k in ko], [B[b][k]['fuel'] for k in ko], s=46, facecolors='none', edgecolors=s['c'], marker=s['m'], lw=1.3, label='%s : echec (%d)' % (s['lab'], len(ko)), zorder=3)
ax.axhline(274, color='r', lw=0.9); ax.text(ax.get_xlim()[0], 274, ' 274 kg (critere)', color='r', va='bottom', fontsize=7)
ax.set_xlabel(r'$\delta$ (%)'); ax.set_ylabel('ergols consommes (kg)')
ax.set_title(r"Ergols contre $\delta$ : A'' vs A, paires 1100-1199 (segment = meme graine)")
ax.legend(fontsize=7); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig_fuel.png'), dpi=130); plt.close(fig)

# (c) dh_final contre delta ---------------------------------------------------
fig, ax = plt.subplots(figsize=(5.6, 5.0))
xs = []
for b in ('L2', 'P3'):
    s = STY[b]; rs = [r for r in B[b].values() if not exc(r) and r.get('dh_final') is not None]
    ok = [r for r in rs if prim(r)]; ko = [r for r in rs if not prim(r)]
    ax.scatter([100 * DT[r['i']] for r in ok], [100 * r['dh_final'] for r in ok], s=10, c=s['c'], marker=s['m'], alpha=0.6, lw=0, label='%s (n=%d)' % (s['lab'], len(rs)))
    if ko: ax.scatter([100 * DT[r['i']] for r in ko], [100 * r['dh_final'] for r in ko], s=46, facecolors='none', edgecolors=s['c'], marker=s['m'], lw=1.3, label='%s : echec (%d)' % (s['lab'], len(ko)))
    xs += [100 * DT[r['i']] for r in rs]
if xs:
    a, c = min(xs + [-0.1]), max(xs + [0.1]); ax.plot([a, c], [a, c], 'k-', lw=0.8, label=r'$\hat\delta=\delta$')
yl = ax.get_ylim()
for y in (-5, 10):   # bornes du RLS [-0,05 ; 0,10], tracees seulement si dans la plage des donnees
    if yl[0] <= y <= yl[1]: ax.axhline(y, color='0.5', ls=':', lw=0.8)
ax.set_xlabel(r'$\delta$ vrai (%)'); ax.set_ylabel(r'$\hat\delta$ final (%)')
ax.set_title(r"$\hat\delta$ final contre $\delta$ (pointilles : bornes RLS si atteintes)", fontsize=9)
ax.legend(fontsize=7); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(O, 'fig_dhat.png'), dpi=130); plt.close(fig)

with open(os.path.join(O, 'FIG_RESUME.txt'), 'w') as f:
    for b in ('L2', 'A', 'P3'):
        R = B[b]; ko = sorted(k for k, r in R.items() if not prim(r))
        f.write('%s : %d lignes, principal %d, echecs %d %s\n' % (b, len(R), len(R) - len(ko), len(ko), ko[:30]))
    f.write('paires L2/A 1100-1199 tracees : %d\n' % len(pc))
    for l in LOG: f.write('NOTE ' + l + '\n')
print(open(os.path.join(O, 'FIG_RESUME.txt')).read())
for n in ('fig_hmin.png', 'fig_fuel.png', 'fig_dhat.png'): print(n, os.path.getsize(os.path.join(O, n)) // 1024, 'Ko')
