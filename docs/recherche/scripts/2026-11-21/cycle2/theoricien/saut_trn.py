"""Cycle 2 : saut d'estime attendu (sigma) aux noeuds 16-28 sous prior/biais vrai fixe dans le site s_b = 31 vs 100 ug (modele de l'EKF du confirmatoire : 9 etats, pas de b_v).
Saut au noeud j = sqrt(diag(P_pred - P_post)) (ecart-type de la correction de Kalman). Jouet lineaire de obs6.py (memes hypotheses)."""
import io, contextlib, numpy as np
from scipy.linalg import expm
with contextlib.redirect_stdout(io.StringIO()):
    import obs6 as O
ug = O.ug
def jumps(sbs):
    out = O.run(bang=True, sbs=sbs, sbv=1e-3, sd=1e-6, thr=False)   # canal poussee coupe : navigation seule (delta hors EKF)
    res = {}
    for j in range(5, 38):
        Rj, uj = O.frame(j - 1)
        F = np.zeros((13, 13)); F[:3, 3:6] = np.eye(3); F[3:6, :3] = O.G; F[3:6, 6:9] = -np.eye(3); F[3:6, 9:12] = -Rj
        Ph = expm(F * O.dt); Qd = np.zeros((13, 13)); Qd[3:6, 3:6] = O.QA * O.dt * np.eye(3); Qd[6:12, 6:12] = O.QB * O.dt * np.eye(6)
        Pp = Ph @ out[j - 1] @ Ph.T + Qd; dP = np.diag(Pp - out[j])
        res[j] = (np.sqrt(max(dP[0] + dP[1], 0)), np.sqrt(max(dP[3] + dP[4], 0)), np.sqrt(max(dP[2], 0)), np.sqrt(max(dP[5], 0)),
                  np.sqrt(out[j - 1][3, 3] + out[j - 1][4, 4]))
    return res
A, B = jumps(30.6), jumps(100.0)
print(' j  h(km) | saut horiz. r (m)  31ug / 100ug | saut horiz. v (m/s) 31 / 100 | saut vert. v (m/s) 31 / 100 | sigma v_h avant maj 31 / 100')
for j in (8, 12, 16, 20, 24, 25, 26, 28, 32, 36):
    a, b = A[j], B[j]
    print(f'{j:2d} {O.hh[j]/1e3:6.2f} | {a[0]:7.1f} / {b[0]:7.1f}  (x{b[0]/max(a[0],1e-9):.2f}) | {a[1]:.3f} / {b[1]:.3f} (x{b[1]/max(a[1],1e-9):.2f}) | {a[3]:.3f} / {b[3]:.3f} | {a[4]:.3f} / {b[4]:.3f}')
