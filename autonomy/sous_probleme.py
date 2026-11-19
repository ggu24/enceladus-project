"""Bloc 2 : le sous-problème convexe (SOCP) d'une itération du SCvx.

Autour d'une référence (Xb, Wb) et de sa linéarisation (A, B, c) [discretisation.py], on cherche (X, W, nu) :

    min   -100 (z_N - z_0) + lambda * sum_k ||nu_k||_1
    s.c.  x_0 = x_i
          x_{k+1} = A_k x_k + B_k w_k + c_k + S_x nu_k               (dynamique linéarisée + commande virtuelle)
          ||u_k|| <= sigma_k                                          (relaxation sans perte)
          sigma_k <= T_max e^{-zb_k} (1 - (z_k - zb_k))               (poussée max, linéarisée : conservative)
          sigma_k >= T_min e^{-zb_k} (1 - d + d^2 / 2), d = z_k - zb_k (poussée min, si T_min > 0 : convexe)
          z_k >= ln m_dry
          h(rb_k) + n_k . (r_k - rb_k) >= h_plancher   (k >= 1)       (altitude linéarisée : conservative)
          x_N[:6] = x_but                                             (site au repos par défaut)
          ||(x_k - xb_k) / S_x||_inf <= Delta                         (région de confiance)

Mise à l'échelle : on résout sur des variables réduites (x / S_x, u / S_U) pour que le solveur voie des nombres d'ordre 1.
"""
import numpy as np
import cvxpy as cp

SX = np.r_[1.0, 1.0, 1.0, 0.1, 0.1, 0.1, 1.0]   # échelles d'état : 1 km, 0,1 km/s (100 m/s), 1 sur z
SU = 1e-4                                       # échelle de commande : 1e-4 km/s^2 = 0,1 m/s^2
LAMBDA = 1e3                                    # poids de la commande virtuelle
POIDS_ERGOLS = 100.0                            # poids de -(z_N - z_0)


def altitude_lin(m, rb):
    """Altitude h(rb) (km) et verticale locale n = grad h (repère du site) au point de référence rb."""
    rho = m.r_site / m.L + m.C @ rb                 # position vue du centre d'Encelade, axes synodiques
    n_rho = np.linalg.norm(rho)
    return n_rho - m.R / m.L, m.C.T @ rho / n_rho 


def sous_probleme(m, x_init, Xb, Wb, A, B, c, Delta, h_plancher=0.0, x_but=None, lam=LAMBDA):
    """Résout le SOCP. Renvoie un dict : statut, X (N+1, 7), W (N, 4), nu (N, 7, réduit), nu_max, cout_predit."""
    N = len(Wb)
    x_but = np.zeros(6) if x_but is None else np.asarray(x_but, float)
    T_max, T_min = m.lander.T_max / m.L, m.lander.T_min / m.L      # N/kg -> km/s^2 une fois divisé par la masse

    Xs = cp.Variable((N + 1, 7))                    # état réduit
    Us = cp.Variable((N, 3))                        # u réduit
    Ss = cp.Variable(N)                             # sigma réduit
    nu = cp.Variable((N, 7))                        # commande virtuelle (réduite)
    X = cp.multiply(Xs, np.tile(SX, (N + 1, 1)))
    U, S = Us * SU, Ss * SU

    cons = [X[0] == x_init]
    for k in range(N):
        zb = Xb[k, 6]
        cons += [X[k + 1] == A[k] @ X[k] + B[k] @ cp.hstack([U[k], S[k]]) + c[k] + cp.multiply(SX, nu[k]),
                 cp.norm(Us[k]) <= Ss[k],
                 S[k] <= T_max * np.exp(-zb) * (1 - (X[k, 6] - zb))]
        if T_min > 0:
            d = X[k, 6] - zb
            cons += [S[k] >= T_min * np.exp(-zb) * (1 - d + cp.square(d) / 2)]
        if k >= 1:
            hb, n = altitude_lin(m, Xb[k, :3])
            if hb >= 0:                             # référence sous la surface : contrainte relâchée à cette itération
                cons += [hb + n @ (X[k, :3] - Xb[k, :3]) >= h_plancher]
    cons += [X[:, 6] >= np.log(m.lander.m_dry),
             X[N, :6] == x_but,
            cp.max(cp.abs(Xs - Xb / SX)) <= Delta]    # vrai max élément par élément

    cout = -POIDS_ERGOLS * (X[N, 6] - x_init[6]) + lam * cp.sum(cp.abs(nu))
    pb = cp.Problem(cp.Minimize(cout), cons)
    try:
        pb.solve(solver='CLARABEL')
    except cp.SolverError as e:
        return dict(statut='erreur solveur : %s' % e)
    if pb.status not in ('optimal', 'optimal_inaccurate'):
        return dict(statut=pb.status)
    return dict(statut=pb.status, X=X.value, W=np.c_[U.value, S.value], nu=nu.value,
                nu_max=float(np.abs(nu.value).max()), cout_predit=float(pb.value))