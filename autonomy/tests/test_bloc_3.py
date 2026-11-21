"""Test du bloc 3 : la boucle SCvx complète, depuis la référence « ligne droite ».

1. Itérations : une ligne par itération (rho, Delta, nu, défauts de la vraie dynamique, ergols).
2. Plan final : nu, défauts, relaxation ||u|| <= sigma, poussée <= T_max.
3. Rejeu du plan final dans la vraie dynamique depuis x_i : où arrive-t-on vraiment ?
Lancer depuis la racine du repo :  python -m autonomy.tests.test_bloc_3  [config]
Config : autonomy/tests/configs/bloc_3.yaml (ou celle donnée en argument).
Sauvegarde dans autonomy/resultats/bloc_3.npz ; le tracer : python -m autonomy.figure_plan autonomy/resultats/bloc_3.npz
"""
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else 'bloc_3')
from autonomy.etat_initial import etat_allumage
from autonomy.scvx import scvx, sauve

m = config.modele()
L = m.L
xi, t = etat_allumage(m)
N = len(t) - 1

# 1. boucle
tic = time.time()
s = scvx(m, xi, t)
print('\n%s en %d itérations, %.1f s' % (s['statut'], s['iterations'], time.time() - tic))

# 2. plan final
X, W = s['X'], s['W']
T = np.exp(X[:-1, 6]) * W[:, 3] * L
gap = W[:, 3] - np.linalg.norm(W[:, :3], axis=1)
print('plan final : |nu|max = %.2e | défaut max %.3g m, %.3g m/s | max(sigma - ||u||) = %.1e | poussée max %.2f N '
      '(T_max %.0f N) | ergols %.2f kg'
      % (np.abs(s['nu']).max(), np.linalg.norm(s['D'][:, :3], axis=1).max() * L,
         np.linalg.norm(s['D'][:, 3:6], axis=1).max() * L, gap.max(), T.max(), m.lander.T_max,
         np.exp(xi[6]) - np.exp(X[-1, 6])))

# 3. rejeu depuis x_i (+ sauvegarde pour figure_plan)
Xr = sauve('bloc_3', m, t, xi, s)
print('REJEU (vraie dynamique) : arrivée à %.3g m du site, %.3g m/s'
      % (np.linalg.norm(Xr[-1, :3]) * L, np.linalg.norm(Xr[-1, 3:6]) * L))
