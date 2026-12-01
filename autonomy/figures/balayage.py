"""Figures d'un balayage de paramètres (balayage.npz écrit par autonomy/analyse/balayage.py).

Lancer depuis la racine du repo :  python -m autonomy.figures.balayage  autonomy/balayages/<nom>
Écrit dans ce dossier :
  1 paramètre (ou combinaison zip) : balayage.png, une case par grandeur en fonction du paramètre ;
  2 paramètres en grille           : balayage.png, une carte par grandeur ;
  plus de 2                        : balayage_<paramètre>.png, chaque grandeur en fonction de chaque paramètre.
Les grandeurs constantes sur tout le balayage ne sont pas tracées. Points non convergés en orange ; points en échec
(le test a planté) : croix orange en bas de chaque case.
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

BLEU, ORANGE = '#2a78d6', '#eb6834'          # palette de référence, slots 1-2 (validés CVD)
ENCRE, GRIS, GRILLE = '#0b0b0b', '#8a8984', '#e6e5e0'
SEQ = LinearSegmentedColormap.from_list('bleu', ['#cde2fb', '#86b6ef', '#3987e5', '#1c5cab', '#0d366b'])  # 1 teinte
REUSSI = ('convergé', 'ok')

if len(sys.argv) < 2:
    sys.exit('donner un dossier de balayage, ex. python -m autonomy.figures.balayage autonomy/balayages/t_b')
a = sys.argv[1]
f = os.path.join(a, 'balayage.npz') if os.path.isdir(a) else a
out = os.path.dirname(os.path.abspath(f))
d = np.load(f)
cles, P, G, V = list(d['cles']), d['params'], list(d['grandeurs']), d['valeurs']
statut, mode = d['statut'], str(d['combinaison'])
ok = np.isin(statut, REUSSI)
echec = np.all(~np.isfinite(V), axis=1) if len(G) else np.ones(len(P), bool)
nom = os.path.basename(out)

# grandeurs tracées : au moins une valeur finie, et pas constantes
garde = [j for j in range(len(G)) if np.isfinite(V[:, j]).any() and np.nanmax(V[:, j]) - np.nanmin(V[:, j]) >
         1e-5 * np.nanmax(np.abs(V[:, j]))]
constantes = [G[j] for j in range(len(G)) if j not in garde and np.isfinite(V[:, j]).any()]

plt.rcParams.update({'font.size': 8, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE, 'xtick.color': GRIS,
                     'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})


def cases(n):
    nc = min(4, max(1, n))
    nl = int(np.ceil(n / nc))
    fig, ax = plt.subplots(nl, nc, figsize=(3.4 * nc, 2.5 * nl + 0.6), squeeze=False)
    for x in ax.flat[n:]:
        x.set_visible(False)
    return fig, list(ax.flat)


def titre(fig, txt):
    n_ok = ok.sum()
    sous = '%d/%d points réussis' % (n_ok, len(P))
    if constantes:
        sous += ' ; constantes (non tracées) : ' + ', '.join('%s = %.5g' % (g, np.nanmean(V[:, G.index(g)]))
                                                            for g in constantes)
    fig.suptitle('%s — %s\n%s' % (nom, txt, sous), fontsize=9, color=ENCRE, x=0.01, ha='left')


def sauve(fig, fichier):
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(os.path.join(out, fichier), dpi=150)
    plt.close(fig)
    print('figure : %s' % os.path.relpath(os.path.join(out, fichier)))


def contre(i, fichier):
    """Chaque grandeur en fonction du paramètre i."""
    x = P[:, i]
    o = np.argsort(x, kind='stable')
    fig, ax = cases(len(garde))
    for a, j in zip(ax, garde):
        y = V[:, j]
        a.plot(x[o], y[o], '-', color=BLEU, lw=1.5, zorder=2)
        a.plot(x[ok], y[ok], 'o', color=BLEU, ms=3, zorder=3)
        nok = ~ok & np.isfinite(y)
        if nok.any():
            a.plot(x[nok], y[nok], 'o', color=ORANGE, ms=5, mec='white', mew=0.8, zorder=4, label='non convergé')
        if echec.any():
            a.plot(x[echec], np.full(echec.sum(), 0.0), 'x', color=ORANGE, ms=6, mew=1.5, zorder=4,
                   transform=a.get_xaxis_transform(), clip_on=False, label='échec du test')
        a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
        a.set_title(G[j], fontsize=8, loc='left', color=ENCRE)
        a.set_xlabel(cles[i])
    h = {l: hd for a in ax for hd, l in zip(*a.get_legend_handles_labels())}
    if h:
        fig.legend(h.values(), h.keys(), loc='upper right', bbox_to_anchor=(0.99, 0.99), frameon=False, fontsize=8)
    titre(fig, 'grandeurs en fonction de %s' % cles[i])
    sauve(fig, fichier)


def carte():
    """Deux paramètres en grille : une carte par grandeur."""
    xs, ys = np.unique(P[:, 0]), np.unique(P[:, 1])
    ix, iy = np.searchsorted(xs, P[:, 0]), np.searchsorted(ys, P[:, 1])

    def bords(v):
        if len(v) == 1:
            return np.array([v[0] - 0.5, v[0] + 0.5])
        m = 0.5 * (v[1:] + v[:-1])
        return np.r_[2 * v[0] - m[0], m, 2 * v[-1] - m[-1]]
    fig, ax = cases(len(garde))
    for a, j in zip(ax, garde):
        Z = np.full((len(ys), len(xs)), np.nan)
        Z[iy, ix] = V[:, j]
        im = a.pcolormesh(bords(xs), bords(ys), np.ma.masked_invalid(Z), cmap=SEQ, shading='flat')
        fig.colorbar(im, ax=a, fraction=0.05, pad=0.02).outline.set_visible(False)
        nok = ~ok
        if nok.any():
            a.plot(P[nok, 0], P[nok, 1], 'x', color=ORANGE, ms=5, mew=1.5)
        a.set_title(G[j], fontsize=8, loc='left', color=ENCRE)
        a.set_xlabel(cles[0]); a.set_ylabel(cles[1])
    titre(fig, 'cartes en fonction de %s et %s (croix orange : non convergé ou échec ; blanc : pas de valeur)'
          % (cles[0], cles[1]))
    sauve(fig, 'balayage.png')


if not garde:
    sys.exit('rien à tracer : aucune grandeur ne varie sur le balayage (%d/%d points réussis)' % (ok.sum(), len(P)))
if len(cles) == 1 or mode == 'zip':
    contre(0, 'balayage.png')
elif len(cles) == 2:
    carte()
else:
    for i, k in enumerate(cles):
        contre(i, 'balayage_%s.png' % k.split('.')[-1])
