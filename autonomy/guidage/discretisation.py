"""Bloc 1 : pas exact à poussée tenue, rejeu, et sa linéarisation exacte au 1er ordre.

Notations (repère du site, longueurs en km) :
  x = (r, v, z) avec z = ln m        w = (u, sigma) avec u = T/m et sigma >= ||u||
Sur [t_k, t_k+1] on tient constants  T_k = m_k u_k  et  Gamma_k = m_k sigma_k  (m_k = e^{z_k}),
donc u(t) = T_k / m(t) et sigma(t) = Gamma_k / m(t) : c'est ce que fait un vrai moteur.
"""
import numpy as np
from scipy.integrate import solve_ivp

NX, NW = 7, 4

def pas_exact(m, x, w, t0, t1, rtol=1e-11, atol=1e-11, method='DOP853'):
    """Un pas non linéaire à poussée tenue : x(t1) à partir de x(t0) = x et de la commande w = (u, sigma)."""
    p = np.exp(x[6]) * np.asarray(w, float)            # p = (T_k, Gamma_k), tenus sur l'intervalle
    rhs = lambda s, y: m.f(y, p * np.exp(-y[6]))       # w(t) = p / m(t)
    sol = solve_ivp(rhs, (t0, t1), np.asarray(x, float), method=method, rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError('pas_exact : intégration ratée sur [%.0f, %.0f] s : %s' % (t0, t1, sol.message))
    return sol.y[:, -1]


def pas_dense(m, x, w, t0, t1, t_eval, rtol=1e-11, atol=1e-13):
    """Comme pas_exact, mais renvoie les états aux instants t_eval de [t0, t1] (len(t_eval), 7)."""
    p = np.exp(x[6]) * np.asarray(w, float)
    rhs = lambda s, y: m.f(y, p * np.exp(-y[6]))
    sol = solve_ivp(rhs, (t0, t1), np.asarray(x, float), method='DOP853', rtol=rtol, atol=atol, t_eval=t_eval)
    if not sol.success:
        raise RuntimeError('pas_dense : intégration ratée sur [%.0f, %.0f] s : %s' % (t0, t1, sol.message))
    return sol.y.T


def rejeu(m, t, x0, W, rtol=1e-11, atol=1e-11, method='DOP853'):
    """Applique les commandes W (N, 4) depuis x0 dans la vraie dynamique ; renvoie les états aux nœuds (N+1, 7).
    rtol, atol, method : intégrateur du rejeu seul (solve_ivp ; défaut = celui de pas_exact)."""
    X = [np.asarray(x0, float)]
    for k in range(len(t) - 1):
        X.append(pas_exact(m, X[-1], W[k], t[k], t[k + 1], rtol=rtol, atol=atol, method=method))
    return np.array(X)


def discretise(m, t, Xb, Wb, rtol=1e-10, atol=1e-12):
    """Linéarise pas_exact autour de la référence (Xb, Wb) :
        x_{k+1} ~ A[k] x_k + B[k] w_k + c[k]     (égalité exacte en x_k = Xb[k], w_k = Wb[k]).

    On intègre sur chaque intervalle l'état et ses sensibilités :
        Phi = d x(t) / d x(t_k)      (7x7)      Psi = d x(t) / d p      (7x4)
    puis on remonte à (x_k, w_k) par p = e^{z_k} w_k, d'où dp/dw_k = m_k I et dp/dz_k = p.
    """
    N = len(t) - 1
    Bc = m.B()                          # df/dw (constante) : u entre dans v', sigma dans z'
    a = m.lander.alpha * m.L            # z' = -a sigma
    A, B, c = np.empty((N, NX, NX)), np.empty((N, NX, NW)), np.empty((N, NX))
    for k in range(N):
        p = np.exp(Xb[k, 6]) * np.asarray(Wb[k], float)

        def rhs(s, y):
            x = y[:NX]
            Phi = y[NX:NX + NX * NX].reshape(NX, NX)
            Psi = y[NX + NX * NX:].reshape(NX, NW)
            em = np.exp(-x[6])                          # 1 / m(t)
            J = m.jac_x(x).copy()                       # df/dx à commande w fixée
            J[3:6, 6] -= p[:3] * em                     # + dépendance de u = T e^{-z} en z
            J[6, 6] += a * p[3] * em                    # + dépendance de sigma = Gamma e^{-z} en z
            return np.concatenate([m.f(x, p * em), (J @ Phi).ravel(), (J @ Psi + Bc * em).ravel()])

        y0 = np.concatenate([Xb[k], np.eye(NX).ravel(), np.zeros(NX * NW)])
        sol = solve_ivp(rhs, (t[k], t[k + 1]), y0, method='DOP853', rtol=rtol, atol=atol)
        if not sol.success:
            raise RuntimeError('discretise : intégration ratée sur l\'intervalle %d [%.0f, %.0f] s : %s'
                               % (k, t[k], t[k + 1], sol.message))
        y1 = sol.y[:, -1]
        Phi = y1[NX:NX + NX * NX].reshape(NX, NX)
        Psi = y1[NX + NX * NX:].reshape(NX, NW)
        A[k] = Phi
        A[k][:, 6] += Psi @ p                           # dp/dz_k = p
        B[k] = Psi * np.exp(Xb[k, 6])                   # dp/dw_k = m_k I
        c[k] = y1[:NX] - A[k] @ Xb[k] - B[k] @ Wb[k]
    return A, B, c