"""Guidage 2 : boucle SCvx avec cône d'approche (glide slope) sur les derniers nœuds.

1. Boucle SCvx (même sortie que test_auto_scvx, plus la violation du cône à chaque itération).
2. Cône aux nœuds : angle d'élévation vu du site, beta_k = atan(r3 / ||(r1, r2)||), doit être >= angle du cône.
3. Cône entre les nœuds : le rejeu en continu de l'arrivée (3 derniers intervalles) reste-t-il dans le cône ?
4. Rejeu du plan final depuis x_i : arrivée au site.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_cone.test_auto_cone  [config]
Config : test_auto_cone.yaml, à côté (cone.actif: true). Sauvegarde : autonomy/tests/test_auto_coneplan.npz ;
le tracer : python -m autonomy.figures.plan autonomy/tests/test_auto_cone
"""
import os
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.scvx import scvx, sauve
from autonomy.guidage.sous_probleme import noeuds_cone

m = config.modele()
L = m.L
xi, t = etat_allumage(m)
N = len(t) - 1
a = config.CONE['angle_deg']
if not config.CONE['actif']:
    print('ATTENTION : cone.actif est false dans cette config, le test ne vérifie rien de plus que test_auto_scvx')

# 1. boucle
tic = time.time()
s = scvx(m, xi, t)
X, W = s['X'], s['W']
print('\n%s en %d itérations, %.1f s | ergols %.2f kg' % (s['statut'], s['iterations'], time.time() - tic,
                                                          np.exp(xi[6]) - np.exp(X[-1, 6])))

# 2. cône aux nœuds
print('\ncône à %.0f° sur les nœuds %d..%d :' % (a, noeuds_cone(N)[0], N - 1))
print('  nœud   t_N - t    distance   hauteur   élévation β')
for k in noeuds_cone(N):
    dh = np.linalg.norm(X[k, :2]) * L
    print('  %3d   %6.0f s  %8.1f m  %7.1f m   %6.1f°  %s' % (k, t[-1] - t[k], np.linalg.norm(X[k, :3]) * L,
          X[k, 2] * L, np.degrees(np.arctan2(X[k, 2], np.linalg.norm(X[k, :2]))), '' if
          np.degrees(np.arctan2(X[k, 2], np.linalg.norm(X[k, :2]))) >= a - 1e-6 else '<-- HORS DU CÔNE'))

# 3 et 4. rejeu (sauvegarde comprise), puis cône entre les nœuds sur l'arrivée en continu
out = config.resultats(__file__)
Xr = sauve(out, m, t, xi, s)
d = np.load(os.path.join(out, 'plan.npz'))
Xd = d['Xd']
dist = np.linalg.norm(Xd[:, :3], axis=1) * L
ok = dist > 0.01
beta = np.degrees(np.arctan2(Xd[ok, 2], np.linalg.norm(Xd[ok, :2], axis=1)))
i = int(np.argmin(beta))
print('entre les nœuds (3 derniers intervalles, en continu) : élévation min %.1f° à %.1f m du site %s'
      % (beta[i], dist[ok][i], '(dans le cône)' if beta[i] >= a - 0.5 else '<-- SORT DU CÔNE entre les nœuds'))
xb = config.x_but()
print('REJEU (vraie dynamique) : arrivée à %.3g m du point visé, erreur de vitesse %.3g m/s '
      '(point visé : %s m, %s m/s)' % (np.linalg.norm(Xr[-1, :3] - xb[:3]) * L, np.linalg.norm(Xr[-1, 3:6] - xb[3:]) * L,
                                       np.round(xb[:3] * L, 3), np.round(xb[3:] * L, 3)))
