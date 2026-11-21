"""Brique 2 : le sous-problème convexe, sur une seule itération.

1. Depuis la référence initiale (« ligne droite »), le SOCP est faisable grâce à la commande virtuelle nu,
   même si la référence n'est pas du tout réalisable.
2. Le plan obtenu respecte les contraintes « dures » : poussée <= T_max, relaxation ||u|| <= sigma, arrivée au site.
3. Une référence qui ne respecte pas les conditions aux bouts rend le SOCP infaisable : nu ne peut rien contre
   la région de confiance + la contrainte d'arrivée.
Lancer depuis la racine du repo :  python -m autonomy.tests.briques.sous_probleme.test_sous_probleme  [config]
Config : test_sous_probleme.yaml, à côté (ou celle donnée en argument).
Sauvegarde le plan (Delta = 1) dans autonomy/tests/briques/sous_probleme/resultats/plan.npz ;
le tracer : python -m autonomy.figures.plan autonomy/tests/briques/sous_probleme/resultats
"""
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
import os
from autonomy.guidage.discretisation import discretise, rejeu, pas_exact
from autonomy.guidage.reference import reference_initiale
from autonomy.guidage.sous_probleme import sous_probleme, verifier_solution

m = config.modele()
L = m.L
xi, t = etat_allumage(m)
N = len(t) - 1

# 1. une itération depuis la référence initiale
Xb, Wb = reference_initiale(m, xi, t)
A, B, c = discretise(m, t, Xb, Wb)
for Delta in (1.0, 0.1):
    tic = time.time()
    r = verifier_solution(sous_probleme(m, xi, Xb, Wb, A, B, c, Delta))
    print('Delta = %-4g : %s en %.2f s | nu_max = %.3g | ergols du plan = %.1f kg | coût prédit = %.1f'
          % (Delta, r['statut'], time.time() - tic, r['nu_max'],
             np.exp(xi[6]) - np.exp(r['X'][-1, 6]), r['cout_predit']))

# 2. contraintes dures sur le plan obtenu (Delta = 1)
r = verifier_solution(sous_probleme(m, xi, Xb, Wb, A, B, c, 1.0))
X, W = r['X'], r['W']
T = np.exp(X[:-1, 6]) * W[:, 3] * L                        # poussée tenue Gamma_k = m_k sigma_k (N)
gap = W[:, 3] - np.linalg.norm(W[:, :3], axis=1)
print('poussée max %.2f N (T_max %.0f N) | max(sigma - ||u||) = %.1e | arrivée : %.1e m, %.1e m/s'
      % (T.max(), m.lander.T_max, gap.max(), np.linalg.norm(X[-1, :3]) * L, np.linalg.norm(X[-1, 3:6]) * L))

# sauvegarde du plan (Delta = 1) + rejeu : ce que donnent vraiment ces poussées dans la vraie dynamique
Xr = rejeu(m, t, xi, W)
# erreur d'un pas : depuis chaque nœud du plan, un pas de vraie dynamique, comparé au nœud suivant du plan
Xp = np.array([pas_exact(m, X[k], W[k], t[k], t[k + 1]) for k in range(N)])
print('rejeu du plan : arrivée à %.2f km et %.1f m/s du site (nu_max = %.3g : le plan n\'est pas encore réalisable)'
      % (np.linalg.norm(Xr[-1, :3]), np.linalg.norm(Xr[-1, 3:6]) * L, r['nu_max']))
out = config.resultats(__file__)
np.savez(os.path.join(out, 'plan.npz'), t=t, X=X, W=W, nu=r['nu'], Xb=Xb, Wb=Wb, Xr=Xr, Xp=Xp, xi=xi, Delta=1.0,
         SX=np.asarray(config.SCVX['sx'], float), L=L, T_max=m.lander.T_max, m_dry=m.lander.m_dry,
         R=m.R / L, r_site=m.r_site / L, C=m.C)
print('plan sauvegardé : %s/plan.npz ; figures : python -m autonomy.figures.plan %s'
      % (os.path.relpath(out), os.path.relpath(out)))

# 3. référence qui ne finit pas au site : le lander « reste » à l'allumage
Xmauv = np.tile(xi, (N + 1, 1)); Wmauv = np.zeros((N, 4))
A2, B2, c2 = discretise(m, t, Xmauv, Wmauv)
r = sous_probleme(m, xi, Xmauv, Wmauv, A2, B2, c2, 1.0)
print('référence absurde (reste en x_i), Delta = 1 :', r['statut'], '|', r.get('diagnostic', ''))