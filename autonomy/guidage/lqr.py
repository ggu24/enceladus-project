"""Suivi du plan nominal par LQR à temps variable (équation de Riccati discrète, rétrograde).

Le plan (X, W) du SCvx est figé. En vol, à chaque nœud k, on mesure l'état, on calcule l'écart au plan
dx_k = x_mesuré - X_k, et on corrige la poussée tenue sur [t_k, t_k+1] :
    T_k = T_k,plan - K_k dx_k                 T_k,plan = m_k u_k (poussée du plan, ce que le moteur exécute)

Modèle de l'écart (linéaire, autour du plan) : dx_{k+1} = A_k dx_k + B_k dT_k, avec la POUSSÉE tenue sur l'intervalle
(comme le moteur, et comme pas_exact). On le tire de discretise (bloc 1), écrit pour u = T/m tenu par morceaux :
    A_k (poussée tenue) = A_k (u tenu) - (B_k w_k) e_z'      (retire la dépendance de T = m u en z)
    B_k (poussée)       = B_k / m_k,  puis  Gamma = ||T||   ->  B_T = B_u + B_Gamma T_hat'   (débit massique)

Gains : P_N = QN ;  K_k = (R + B' P_{k+1} B)^{-1} B' P_{k+1} A ;  P_k = Q + A' P_{k+1} (A - B K_k).
Q, QN, R sont donnés en unités SI (m, m/s, ln m ; N) dans config.LQR et convertis ici en unités du modèle (km).
"""
import numpy as np
from autonomy import config
from autonomy.guidage.discretisation import discretise


def poids():
    """(Q, QN, R) en unités SI depuis config.LQR (mode diag : Q = rho diag(q), QN = rho diag(qn), R = diag(r))."""
    lq = config.LQR
    if lq['mode'] == 'diag':
        rho = float(lq['rho'])
        return rho * np.diag(lq['q']), rho * np.diag(lq['qn']), np.diag(np.asarray(lq['r'], float))
    return tuple(np.asarray(lq[k], float) for k in ('Q', 'QN', 'R'))


def modele_ecart(m, t, X, W):
    """(A, B) de l'écart au plan, poussée tenue : A (N, 7, 7), B (N, 7, 3), unités du modèle (km ; T en kg km/s^2)."""
    A, B, _ = discretise(m, t, X, W)
    N = len(W)
    At, Bt = np.empty((N, 7, 7)), np.empty((N, 7, 3))
    for k in range(N):
        mk = np.exp(X[k, 6])
        At[k] = A[k].copy()
        At[k][:, 6] -= B[k] @ W[k]                       # discretise tient u = T/m : on retire dT/dz = T
        Bp = B[k] / mk                                   # dérivées par rapport à p = (T, Gamma) = m_k w_k
        T = mk * W[k, :3]
        nT = np.linalg.norm(T)
        Bt[k] = Bp[:, :3] + (np.outer(Bp[:, 3], T / nT) if nT > 1e-15 else 0.0)   # Gamma = ||T||
    return At, Bt


def gains(m, t, X, W):
    """Gains K (N, 3, 7), unités du modèle : dT = -K dx (dx en km, km/s, ln m ; dT en kg km/s^2 = 1000 N).
    Renvoie aussi P_0 (7, 7), le coût-à-venir initial."""
    L = m.L
    Q_si, QN_si, R_si = poids()
    S = np.diag([L] * 6 + [1.0])                          # dx_SI = S dx_modèle
    Q, QN, R = S @ Q_si @ S, S @ QN_si @ S, L ** 2 * R_si  # dT_N = L dT_modèle
    A, B = modele_ecart(m, t, X, W)
    N = len(W)
    K = np.empty((N, 3, 7))
    P = QN
    for k in range(N - 1, -1, -1):
        BtP = B[k].T @ P
        K[k] = np.linalg.solve(R + BtP @ B[k], BtP @ A[k])
        P = Q + A[k].T @ P @ (A[k] - B[k] @ K[k])
        P = 0.5 * (P + P.T)
    return K, P
