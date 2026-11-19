"""Test du bloc 2 : le sous-problème convexe, sur une seule itération.

1. Depuis la référence initiale (« ligne droite »), le SOCP est faisable grâce à la commande virtuelle nu,
   même si la référence n'est pas du tout réalisable.
2. Le plan obtenu respecte les contraintes « dures » : poussée <= T_max, relaxation ||u|| <= sigma, arrivée au site.
3. Une référence qui ne respecte pas les conditions aux bouts rend le SOCP infaisable : nu ne peut rien contre
   la région de confiance + la contrainte d'arrivée.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_bloc_2  [config]
Config : autonomy/tests/configs/bloc_2.yaml (ou celle donnée en argument).
"""
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else 'bloc_2')
from autonomy.etat_initial import etat_allumage
from autonomy.discretisation import discretise
from autonomy.reference import reference_initiale
from autonomy.sous_probleme import sous_probleme

m = config.modele()
L = m.L
xi, t = etat_allumage(m)
N = len(t) - 1

# 1. une itération depuis la référence initiale
Xb, Wb = reference_initiale(m, xi, t)
A, B, c = discretise(m, t, Xb, Wb)
for Delta in (1.0, 0.1):
    tic = time.time()
    r = sous_probleme(m, xi, Xb, Wb, A, B, c, Delta)
    print('Delta = %-4g : %s en %.2f s | nu_max = %.3g | ergols du plan = %.1f kg | coût prédit = %.1f'
          % (Delta, r['statut'], time.time() - tic, r['nu_max'],
             np.exp(xi[6]) - np.exp(r['X'][-1, 6]), r['cout_predit']))

# 2. contraintes dures sur le plan obtenu (Delta = 1)
r = sous_probleme(m, xi, Xb, Wb, A, B, c, 1.0)
X, W = r['X'], r['W']
T = np.exp(X[:-1, 6]) * W[:, 3] * L                        # poussée tenue Gamma_k = m_k sigma_k (N)
gap = W[:, 3] - np.linalg.norm(W[:, :3], axis=1)
print('poussée max %.2f N (T_max %.0f N) | max(sigma - ||u||) = %.1e | arrivée : %.1e m, %.1e m/s'
      % (T.max(), m.lander.T_max, gap.max(), np.linalg.norm(X[-1, :3]) * L, np.linalg.norm(X[-1, 3:6]) * L))

# 3. référence qui ne finit pas au site : le lander « reste » à l'allumage
Xmauv = np.tile(xi, (N + 1, 1)); Wmauv = np.zeros((N, 4))
A2, B2, c2 = discretise(m, t, Xmauv, Wmauv)
print('référence absurde (reste en x_i), Delta = 1 :', sous_probleme(m, xi, Xmauv, Wmauv, A2, B2, c2, 1.0)['statut'])