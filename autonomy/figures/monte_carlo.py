"""Figures du Monte Carlo (monte_carlo.npz écrit par les tests Monte Carlo de autonomy/tests/).

Lancer depuis la racine du repo :  python -m autonomy.figures.monte_carlo  autonomy/tests/test_auto_<nom>
Écrit dans ce dossier : monte_carlo.png (nuage des arrivées, histogrammes),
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


def fichier_resultat(nom):
    """Argument de la ligne de commande : un dossier de test (autonomy/tests/test_auto_<nom>) ou le .npz."""
    import glob
    if len(sys.argv) < 2:
        dispo = sorted(os.path.relpath(os.path.dirname(p)) for p in
                       glob.glob(os.path.join(os.path.dirname(__file__), '..', 'tests', '**', nom),
                                 recursive=True))
        sys.exit('donner un dossier de résultats, ex. python -m autonomy.figures.%s %s\ndisponibles : %s'
                 % (os.path.splitext(os.path.basename(__file__))[0], dispo[0] if dispo else '...', ', '.join(dispo)))
    a = sys.argv[1]
    return os.path.join(a, nom) if os.path.isdir(a) else a

f = fichier_resultat('monte_carlo.npz')
d = np.load(f)
r = dict(zip([str(k) for k in d['cles']], d['mesures']))
n = len(r['ecart_m'])
ok = r['succes'] > 0.5
out = os.path.dirname(os.path.abspath(f))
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
histo(ax[0, 1], r['ecart_m'], '(b) Écart au point visé à t_N', 'm (échelle log)', float(d['ecart_max_m']), True,
      'critère %g m' % float(d['ecart_max_m']))
KV = 'erreur_vitesse_ms' if 'erreur_vitesse_ms' in r else 'vitesse_ms'   # anciens fichiers : vitesse brute
histo(ax[1, 0], r[KV], '(c) Erreur de vitesse à t_N (par rapport au point visé)', 'm/s', float(d['vitesse_max_ms']), False,
      'critère %g m/s' % float(d['vitesse_max_ms']))
histo(ax[1, 1], r['ergols_restants_kg'], '(d) Ergols restants à t_N', 'kg', 0.0, False, 'panne sèche')
TITRE = str(d['titre']) if 'titre' in d else 'boucle ouverte'
fig.suptitle('Monte Carlo (%s) : le même plan volé dans %d réalités tirées au hasard ; succès %.1f %%'
             % (TITRE, n, 100 * ok.mean()), fontsize=10, color=ENCRE, x=0.01, ha='left')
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
    fig, a = plt.subplots(figsize=(10, 0.5 * len(noms) + 1.5))
    y = np.arange(len(noms))
    if 'ref_seul' in d:                                       # comparaison : 99e percentile, référence vs ce test
        ref = np.array([np.nanpercentile(d['ref_seul'][i, ie], 99) if np.isfinite(d['ref_seul'][i, ie]).any()
                        else np.nan for i in range(len(noms))])
        o = np.argsort(np.where(np.isfinite(ref), ref, p99))
        a.barh(y + 0.2, ref[o], height=0.38, color=ORANGE, label='%s, 99e pct' % str(d['ref_titre']))
        a.barh(y - 0.2, p99[o], height=0.38, color=BLEU, label='%s, 99e pct' % TITRE)
        for j, i in enumerate(o):
            if not np.isfinite(ref[i]):
                a.annotate('non lue en boucle ouverte', (p99[i], j + 0.2), xytext=(4, -3), textcoords='offset points',
                           color=GRIS, fontsize=8)
    else:
        o = np.argsort(p99)
        a.barh(y + 0.2, p99[o], height=0.38, color=BLEU, label='99e percentile')
        a.barh(y - 0.2, med[o], height=0.38, color=ORANGE, label='médiane')
    a.set_yticks(y); a.set_yticklabels(['%s (σ = %g)' % (noms[i], sig[noms[i]]) for i in o])
    a.set_xscale('log')
    a.axvline(float(d['ecart_max_m']), color=ENCRE, lw=1, ls='--')
    a.legend(loc='lower right', frameon=False, fontsize=8)
    habille(a, 'Écart au point visé à t_N avec UNE seule erreur active (les autres à 0) ; tirets : critère %g m'
            % float(d['ecart_max_m']), '', 'm (échelle log)')
    fig.tight_layout()
    fig.savefig(os.path.join(out, 'sensibilite.png'), dpi=150)
    plt.close(fig)

# ---- 3. comparaison avec une référence (ex. boucle ouverte), mêmes tirages ------------------------------------------
if 'ref_mesures' in d:
    rr = dict(zip(cles, d['ref_mesures']))
    RT = str(d['ref_titre'])
    fig, ax = plt.subplots(2, 2, figsize=(13, 9))
    for a, k, titre, xlab, seuil, log in [(ax[0, 0], 'ecart_m', '(a) Écart au point visé à t_N', 'm (échelle log)',
                                           float(d['ecart_max_m']), True),
                                          (ax[0, 1], KV, '(b) Erreur de vitesse à t_N', 'm/s (échelle log)',
                                           float(d['vitesse_max_ms']), True),
                                          (ax[1, 0], 'ergols_restants_kg', '(c) Ergols restants à t_N', 'kg', 0.0, False)]:
        for v, col, ls, lab, sv in [(rr[k], ORANGE, '--', RT, rr['succes']), (r[k], BLEU, '-', TITRE, r['succes'])]:
            vs = np.sort(v)
            a.step(np.maximum(vs, 1e-6) if log else vs, np.arange(1, len(vs) + 1) / len(vs), where='post', color=col,
                   ls=ls, lw=2, label='%s : médiane %.3g, 99e pct %.3g' % (lab, np.median(v), np.percentile(v, 99)))
        if log:
            a.set_xscale('log')
        a.axvline(seuil, color=ENCRE, lw=1, ls=':')
        a.set_ylim(0, 1.02)
        a.legend(loc='lower right' if k != 'ergols_restants_kg' else 'upper left', frameon=False, fontsize=8)
        habille(a, titre + ' : proportion de vols sous la valeur (pointillés : critère)', 'proportion de vols', xlab)
    a = ax[1, 1]
    a.scatter(r['y_m'], r['x_m'], s=12, color=BLEU, alpha=0.6, lw=0, label=TITRE)
    lim = np.percentile(r['ecart_m'], 95) * 1.1
    a.plot(float(d['ecart_max_m']) * np.cos(th), float(d['ecart_max_m']) * np.sin(th), color=ENCRE, lw=1)
    a.plot(0, 0, '^', color=ENCRE, ms=8)
    a.set_xlim(-lim, lim); a.set_ylim(-lim, lim); a.set_aspect('equal')
    habille(a, '(d) %s : position à t_N vue de dessus (95 %% des vols) ; cercle : %g m'
            % (TITRE, float(d['ecart_max_m'])), 'x : sud (m)', 'y : est (m)')
    fig.suptitle('%s vs %s, mêmes %d réalités : succès %.1f %% contre %.1f %%'
                 % (TITRE, RT, n, 100 * ok.mean(), 100 * (rr['succes'] > 0.5).mean()),
                 fontsize=10, color=ENCRE, x=0.01, ha='left')
    fig.tight_layout()
    fig.savefig(os.path.join(out, 'comparaison.png'), dpi=150)
    plt.close(fig)

# ---- 4. biais de poussée tiré, saturation (si les tirages sont sauvegardés : test_lqr) -----------------------------
if 'biais' in d:
    b = 100 * d['biais']                                      # %
    tsat = r['saturation'] * float(d['duree_s'])              # s passées à saturer la poussée
    ec = np.maximum(r['ecart_m'], 1e-3)
    faible = b < 0                                            # moteur plus faible que prévu
    fig, ax = plt.subplots(1, 3, figsize=(16, 5.2))
    a = ax[0]
    if 'ref_mesures' in d:
        a.scatter(b, np.maximum(rr['ecart_m'], 1e-3), s=12, color=ORANGE, marker='x', lw=1, alpha=0.7, label=RT)
    a.scatter(b, ec, s=12, color=BLEU, alpha=0.7, lw=0, label=TITRE)
    a.set_yscale('log'); a.axhline(float(d['ecart_max_m']), color=ENCRE, lw=1, ls=':'); a.axvline(0, color=GRIS, lw=0.8)
    a.legend(loc='lower right', frameon=False, fontsize=8)
    habille(a, '(a) Écart au point visé à t_N selon le biais de poussée tiré\n(pointillés : critère %g m)'
            % float(d['ecart_max_m']), 'écart au point visé (m, échelle log)', 'biais de poussée (%, < 0 : moteur trop faible)')
    a = ax[1]
    a.scatter(b, tsat, s=12, color=BLEU, alpha=0.7, lw=0)
    a.axvline(0, color=GRIS, lw=0.8)
    habille(a, '(b) %s : temps passé à saturer la poussée\n(commande ramenée à T_max = %.0f N)'
            % (TITRE, float(d['T_max'])), 'temps en saturation (s, sur %.0f s de freinage)' % float(d['duree_s']),
            'biais de poussée (%, < 0 : moteur trop faible)')
    a = ax[2]
    a.scatter(tsat[faible], ec[faible], s=12, color=BLEU, alpha=0.7, lw=0, label='biais < 0 (moteur trop faible)')
    a.scatter(tsat[~faible], ec[~faible], s=14, facecolors='none', edgecolors=GRIS, lw=0.8,
              label='biais >= 0 (moteur trop fort)')
    a.set_yscale('log'); a.axhline(float(d['ecart_max_m']), color=ENCRE, lw=1, ls=':')
    a.legend(loc='lower right', frameon=False, fontsize=8)
    habille(a, '(c) %s : écart au point visé selon le temps en saturation' % TITRE, 'écart au point visé (m, échelle log)',
            'temps en saturation (s)')
    fig.suptitle('%s, %d vols : médiane de l\'écart %.3g m si biais < 0, %.3g m si biais >= 0 ; temps en saturation '
                 'médian %.0f s' % (TITRE, n, np.median(ec[faible]), np.median(ec[~faible]), np.median(tsat)),
                 fontsize=10, color=ENCRE, x=0.01, ha='left')
    fig.tight_layout()
    fig.savefig(os.path.join(out, 'biais.png'), dpi=150)
    plt.close(fig)

print('figures et tableau : %s/ (monte_carlo.png, sensibilite.png, %s%stirages.csv)'
      % (out, 'comparaison.png, ' if 'ref_mesures' in d else '', 'biais.png, ' if 'biais' in d else ''))
