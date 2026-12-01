"""Guidage 1 : la boucle SCvx complète, depuis la référence « ligne droite ».

1. Itérations : une ligne par itération (rho, Delta, nu, défauts de la vraie dynamique, ergols).
2. Plan final : nu, défauts, relaxation ||u|| <= sigma, poussée <= T_max.
3. Rejeu du plan final dans la vraie dynamique depuis x_i : où arrive-t-on vraiment ?
4. Figure norme_poussee.png : ||T|| du plan au cours du temps, avec T_max (et la borne (1 - marge_poussee) T_max).
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_scvx.test_auto_scvx  [config]
Config : test_auto_scvx.yaml, à côté (ou celle donnée en argument).
Sauvegarde dans autonomy/tests/test_auto_scvxplan.npz ; le tracer : python -m autonomy.figures.plan autonomy/tests/test_auto_scvx
"""
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.scvx import scvx, sauve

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
Xr = sauve(config.resultats(__file__), m, t, xi, s)
xb = config.x_but()
print('REJEU (vraie dynamique) : arrivée à %.3g m du point visé, erreur de vitesse %.3g m/s '
      '(point visé : %s m, %s m/s)' % (np.linalg.norm(Xr[-1, :3] - xb[:3]) * L, np.linalg.norm(Xr[-1, 3:6] - xb[3:]) * L,
                                       np.round(xb[:3] * L, 3), np.round(xb[3:] * L, 3)))

# 4. norme de la poussée du plan : T_k = m_k ||u_k|| (et m_k sigma_k, la relaxation), tenue sur chaque intervalle
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
Tn = np.exp(X[:-1, 6]) * np.linalg.norm(W[:, :3], axis=1) * L
T_plan = (1 - config.SCVX['marge_poussee']) * m.lander.T_max
tm = (t - t[0]) / 60
fig, a = plt.subplots(figsize=(10, 4))
a.step(tm, np.r_[Tn, Tn[-1]], where='post', color='#2a78d6', lw=2, label='|T| = m ||u||')
a.step(tm, np.r_[T, T[-1]], where='post', color='#eb6834', lw=1, ls='--', label='m sigma (relaxation)')
a.axhline(m.lander.T_max, color='#8a8984', lw=0.8, ls='--', label='T_max = %.0f N' % m.lander.T_max)
if T_plan < m.lander.T_max:
    a.axhline(T_plan, color='#8a8984', lw=0.8, ls=':', label='borne du plan (1 - marge) T_max = %.0f N' % T_plan)
a.set_ylim(0, 1.15 * m.lander.T_max)
a.set_xlabel('temps depuis l\'allumage (min)'); a.set_ylabel('N')
a.set_title('Norme de la poussée du plan SCvx (max %.1f N)' % Tn.max(), loc='left', fontsize=10)
a.grid(color='#e6e5e0', lw=0.6); a.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(config.resultats(__file__), 'norme_poussee.png'), dpi=150)
print('figure : %s' % os.path.relpath(os.path.join(config.resultats(__file__), 'norme_poussee.png')))
