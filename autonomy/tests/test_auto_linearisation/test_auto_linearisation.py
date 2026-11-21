"""Brique 1 : la linéarisation (A, B, c) est-elle exacte au 1er ordre ?

1. Référence : depuis l'allumage, poussée à 60 % de T_max opposée à la vitesse (n'importe quelle trajectoire convient).
2. En (Xb[k], Wb[k]), A x + B w + c doit redonner exactement l'état suivant du rejeu.
3. On perturbe (x_k, w_k) d'un pas eps : l'écart entre le vrai pas et la prédiction linéaire doit être en eps^2
   (diviser eps par 2 => écart divisé par ~4).
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_linearisation.test_auto_linearisation  [config]
Config : test_auto_linearisation.yaml, à côté (ou celle donnée en argument).
"""
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.discretisation import pas_exact, discretise

m = config.modele()
L, Tmax = m.L, m.lander.T_max
xi, t = etat_allumage(m)
N = len(t) - 1
print('allumage : t = %.0f s, altitude %.1f km, vitesse %.1f m/s, masse %.1f kg'
      % (t[0], (np.linalg.norm(m.r_site / L + m.C @ xi[:3]) - m.R / L), np.linalg.norm(xi[3:6]) * L, np.exp(xi[6])))

# 1. trajectoire de référence
Xb, Wb = [xi], []
for k in range(N):
    x = Xb[-1]
    u = -0.6 * Tmax / np.exp(x[6]) / L * x[3:6] / np.linalg.norm(x[3:6])   # km/s^2
    Wb.append(np.r_[u, np.linalg.norm(u)])
    Xb.append(pas_exact(m, x, Wb[-1], t[k], t[k + 1]))
Xb, Wb = np.array(Xb), np.array(Wb)

tic = time.time()
A, B, c = discretise(m, t, Xb, Wb)
print('discretise : %d intervalles en %.1f s' % (N, time.time() - tic))

# 2. exactitude en la référence
e0 = max(np.linalg.norm(A[k] @ Xb[k] + B[k] @ Wb[k] + c[k] - Xb[k + 1]) for k in range(N)) * L
print('écart en la référence : %.2e m' % e0)

# 3. ordre de l'erreur : perturbation dans une direction fixe, de taille eps
rng = np.random.default_rng(0)
d = lambda n: (lambda v: v / np.linalg.norm(v))(rng.standard_normal(n))
dx = np.r_[1.0 * d(3), 1e-3 * d(3), 0.01 * rng.standard_normal()]       # eps = 1 : 1 km, 1 m/s, 1 % de masse
du = 0.1 * Tmax / np.exp(xi[6]) / L * d(3)                               # eps = 1 : 10 % de T_max
dw = np.r_[du, np.linalg.norm(du)]
print('\n  eps    erreur max position    erreur max vitesse    rapport')
prev = None
for eps in (1.0, 0.5, 0.25, 0.125):
    er = ev = 0.0
    for k in range(N):
        xk, wk = Xb[k] + eps * dx, Wb[k] + eps * dw
        vrai = pas_exact(m, xk, wk, t[k], t[k + 1])
        lin = A[k] @ xk + B[k] @ wk + c[k]
        er, ev = max(er, np.linalg.norm(vrai[:3] - lin[:3]) * L), max(ev, np.linalg.norm(vrai[3:6] - lin[3:6]) * L)
    print('%6.3f   %12.3e m     %12.3e m/s     %s' % (eps, er, ev, '%.2f' % (prev / er) if prev else '-'))
    prev = er