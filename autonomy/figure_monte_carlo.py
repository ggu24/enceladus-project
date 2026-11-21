"""Figures du Monte Carlo (sortie de tests/test_bloc_5.py : autonomy/resultats/bloc_5.npz).

Lancer depuis la racine du repo :  python -m autonomy.figure_monte_carlo  [bloc_5.npz]
Écrit dans <dossier du .npz>/<nom>/ : monte_carlo.png (nuage des arrivées, histogrammes),
sensibilite.png (une erreur à la fois) et tirages.csv (une ligne par vol).
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BLEU, ORANGE = '#2a78d6', '#eb6834'          # palette de référence, slots 1-2 (validés CVD)
ENCRE, GRIS, GRILLE = '#0b0b0b', '#8a8984', '#e6e5e0'

f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'resultats', 'bloc_5.npz')
d = np.load(f)
r = dict(zip([str(k) for k in d['cles']], d['mesures']))
n = len(r['ecart_m'])
ok = r['succes'] > 0.5
out = os.path.splitext(f)[0]
os.makedirs(out, exist_ok=True)
cles = [str(k) for k in d['cles']]
np.savetxt(os.path.join(out, 'tirages.csv'), d['mesures'].T, delimiter=',', header=','.join(cles), comments='',
           fmt='%.6g')

plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE, 'xtick.color': GRIS,
                     'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})


def habille(a, titre, ylab, xlab):
    a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
    a.set_title(titre, fontsize=9, loc='left', color=ENCRE)
    a.set_ylabel(ylab); a.set_xlabel(xlab)


def histo(a, v, titre, xlab, seuil=None, log=False, lab_seuil=''):
    bins = np.logspace(np.log10(max(v.min(), 1e-3)), np.log10(v.max()), 30) if log else 30
    a.hist(v, bins=bins, color=BLEU, edgecolor='white', lw=1)
    if log:
        a.set_xscale('log')
    if seuil is not None:
        a.axvline(seuil, color=ENCRE, lw=1, ls='--')
        a.annotate(lab_seuil, (seuil, a.get_ylim()[1]), xytext=(4, -12), textcoords='offset points', color=ENCRE,
                   fontsize=8)
    p50, p99 = np.median(v), np.percentile(v, 99)
    habille(a, '%s\nmédiane %.3g, 99e pct %.3g' % (titre, p50, p99), 'nombre de vols', xlab)


# ---- 1. vue d'ensemble -------------------------------------------------------------------------------------------
fig, ax = plt.subplots(2, 2, figsize=(13, 9))
a = ax[0, 0]
dessous = r['hauteur_m'] < 0
a.scatter(r['y_m'][~dessous], r['x_m'][~dessous], s=14, color=BLEU, alpha=0.7, lw=0, label='au-dessus du sol à t_N')
a.scatter(r['y_m'][dessous], r['x_m'][dessous], s=18, color=ORANGE, marker='x', lw=1.2, label='sous le sol à t_N')
th = np.linspace(0, 2 * np.pi, 200)
a.plot(float(d['ecart_max_m']) * np.cos(th), float(d['ecart_max_m']) * np.sin(th), color=ENCRE, lw=1)
a.plot(0, 0, '^', color=ENCRE, ms=8)
a.set_aspect('equal', adjustable='datalim')
a.legend(loc='upper right', frameon=False, fontsize=8)
habille(a, '(a) Position à t_N vue de dessus (%d vols) ; cercle : %g m'
        % (n, float(d['ecart_max_m'])), 'x : sud (m)', 'y : est (m)')
histo(ax[0, 1], r['ecart_m'], '(b) Écart au site à t_N', 'm (échelle log)', float(d['ecart_max_m']), True,
      'critère %g m' % float(d['ecart_max_m']))
histo(ax[1, 0], r['vitesse_ms'], '(c) Vitesse à t_N', 'm/s', float(d['vitesse_max_ms']), False,
      'critère %g m/s' % float(d['vitesse_max_ms']))
histo(ax[1, 1], r['ergols_restants_kg'], '(d) Ergols restants à t_N', 'kg', 0.0, False, 'panne sèche')
fig.suptitle('Monte Carlo en boucle ouverte : le même plan volé dans %d réalités tirées au hasard ; succès %.1f %%'
             % (n, 100 * ok.mean()), fontsize=10, color=ENCRE, x=0.01, ha='left')
fig.tight_layout()
fig.savefig(os.path.join(out, 'monte_carlo.png'), dpi=150)
plt.close(fig)

# ---- 2. une erreur à la fois --------------------------------------------------------------------------------------
if len(d['seul_noms']):
    noms = [str(k) for k in d['seul_noms']]
    sig = dict(zip([str(k) for k in d['erreurs']], d['sigma']))
    ie = cles.index('ecart_m')
    med = np.array([np.median(d['seul'][i, ie]) for i in range(len(noms))])
    p99 = np.array([np.percentile(d['seul'][i, ie], 99) for i in range(len(noms))])
    o = np.argsort(p99)
    fig, a = plt.subplots(figsize=(10, 5))
    y = np.arange(len(noms))
    a.barh(y + 0.2, p99[o], height=0.38, color=BLEU, label='99e percentile')
    a.barh(y - 0.2, med[o], height=0.38, color=ORANGE, label='médiane')
    a.set_yticks(y); a.set_yticklabels(['%s (σ = %g)' % (noms[i], sig[noms[i]]) for i in o])
    a.set_xscale('log')
    a.axvline(float(d['ecart_max_m']), color=ENCRE, lw=1, ls='--')
    a.legend(loc='lower right', frameon=False, fontsize=8)
    habille(a, 'Écart au site à t_N avec UNE seule erreur active (les autres à 0) ; tirets : critère %g m'
            % float(d['ecart_max_m']), '', 'm (échelle log)')
    fig.tight_layout()
    fig.savefig(os.path.join(out, 'sensibilite.png'), dpi=150)
    plt.close(fig)

print('figures et tableau : %s/ (monte_carlo.png, sensibilite.png, tirages.csv)' % out)
