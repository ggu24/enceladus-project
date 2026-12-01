"""Robustesse 1 : Monte Carlo en boucle ouverte sur le plan nominal (SCvx + cône).

1. Plan nominal : boucle SCvx avec les valeurs nominales (ce que le guidage croit).
2. Monte Carlo : n_tirages vols du MÊME plan dans des « réalités » tirées au hasard (monte_carlo.sigma) ;
   statistiques à t_N (écart au site, hauteur, vitesse, ergols restants) et taux de succès.
3. Une erreur à la fois : quelle erreur domine ?
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_monte_carlo_ouvert.test_auto_monte_carlo_ouvert  [config]
Config : test_auto_monte_carlo_ouvert.yaml, à côté. Sauvegarde : autonomy/tests/test_auto_monte_carlo_ouvertmonte_carlo.npz ;
le tracer : python -m autonomy.figures.monte_carlo autonomy/tests/test_auto_monte_carlo_ouvert
"""
import os
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.scvx import scvx, exige_converge, grandeurs_plan
from autonomy.analyse.monte_carlo import monte_carlo, une_erreur_a_la_fois, ERREURS, resume

m = config.modele()
xi, t = etat_allumage(m)
mc = config.MONTE_CARLO

# 1. plan nominal
s = exige_converge(scvx(m, xi, t, verbose=False), m, xi)
X, W = s['X'], s['W']
print('plan nominal : %s en %d itérations, ergols %.2f kg (marge %.2f kg), cône %s'
      % (s['statut'], s['iterations'], np.exp(xi[6]) - np.exp(X[-1, 6]), np.exp(X[-1, 6]) - m.lander.m_dry,
         'à %.0f°' % config.CONE['angle_deg'] if config.CONE['actif'] else 'inactif'))
print('sigma :', ', '.join('%s %g' % kv for kv in mc['sigma'].items()))

# 2. Monte Carlo, toutes les erreurs ensemble
tic = time.time()
r = monte_carlo(m, t, xi, X, W)
n = len(r['succes'])
print('\n%d vols en %.0f s (boucle ouverte, graine %d)' % (n, time.time() - tic, mc['graine']))
print('  mesure à t_N                moyenne    écart-type     médiane     99e pct         max')
for k, u in [('ecart_m', 'm'), ('hauteur_m', 'm'), ('vitesse_ms', 'm/s'), ('erreur_vitesse_ms', 'm/s'), ('descente_ms', 'm/s'),
             ('horizontale_ms', 'm/s'), ('ergols_restants_kg', 'kg'), ('hauteur_min_m', 'm')]:
    v = r[k]
    print('  %-22s %4s %10.2f %12.2f %11.2f %11.2f %11.2f' % (k, u, v.mean(), v.std(), np.median(v),
          np.percentile(v, 99), v.max()))
p = r['succes'].mean()
c = mc['succes']
print('\nSUCCÈS : %.1f %% ± %.1f %% (écart au point visé <= %g m, erreur de vitesse <= %g m/s, ergols >= 0, jamais sous le sol)'
      % (100 * p, 100 * np.sqrt(max(p * (1 - p), 1e-12) / n), c['ecart_m'], c['vitesse_ms']))
print('  échecs : écart %d | vitesse %d | ergols épuisés %d | sous le sol %d'
      % ((r['ecart_m'] > c['ecart_m']).sum(), (r['erreur_vitesse_ms'] > c['vitesse_ms']).sum(),
         (r['ergols_restants_kg'] < 0).sum(), (r['hauteur_min_m'] < 0).sum()))

# 3. une erreur à la fois
seul = une_erreur_a_la_fois(m, t, xi, X, W)
if seul:
    print('\nUNE ERREUR À LA FOIS (%d vols chacune) :' % mc['n_par_erreur'])
    print('  erreur (1 sigma)              écart médian   écart 99e pct   |v| 99e pct   succès')
    for nom, rs in sorted(seul.items(), key=lambda kv: -np.percentile(kv[1]['ecart_m'], 99)):
        print('  %-14s %-10g %12.1f m %13.1f m %11.2f m/s %7.0f %%'
              % (nom, mc['sigma'][nom], np.median(rs['ecart_m']), np.percentile(rs['ecart_m'], 99),
                 np.percentile(rs['vitesse_ms'], 99), 100 * rs['succes'].mean()))

# sauvegarde
cles = [k for k in r if k != 'tirages']
out = config.resultats(__file__)
np.savez(os.path.join(out, 'monte_carlo.npz'), cles=np.array(cles), mesures=np.array([r[k] for k in cles], float),
         seul_noms=np.array(list(seul)), seul=np.array([[seul[k][c] for c in cles] for k in seul], float)
         if seul else np.zeros((0, len(cles), 0)), sigma=np.array([mc['sigma'][k] for k in ERREURS]),
         erreurs=np.array(ERREURS), ecart_max_m=c['ecart_m'], vitesse_max_ms=c['vitesse_ms'], graine=mc['graine'])
config.ecrit_resume(out, dict(grandeurs_plan(m, t, xi, s), **resume(r)))
print('\nrésultats sauvegardés : %s/monte_carlo.npz ; figures : python -m autonomy.figures.monte_carlo %s'
      % (os.path.relpath(out), os.path.relpath(out)))
