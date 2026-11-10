"""Pas de dynamique discrets pour le LCvx, le SCvx et le SDP (covariance steering).

Sur chaque intervalle [t_k, t_k+1], commande w_k tenue constante (ZOH) :

    x_{k+1} = A_k x_k + B_k w_k + c_k                   (nominal : LCvx, SCvx)
    dx_{k+1} = A_k dx_k + B_k dw_k + bruit, Cov = W_k   (ecarts : SDP)

- `lcvx_steps` : modele affine LTI (dynamique linearisee en un point, le site par defaut),
  discretisation exacte par exponentielle de matrice. Un seul probleme convexe.
- `scvx_steps` : modele LTV linearise autour d'une reference (X_ref, W_ref), par integration
  de la STM (State Transition Matrix). Exact sur la reference, au 1er ordre autour.
- W_k : bruit d'acceleration blanc de densite spectrale q [L^2/s^3] sur la vitesse, discretise
  par la methode de Van Loan.

`Steps.dynamics(k, rk, vk, zk, uk, sigmak)` a la meme signature que `LCvx.dynamics` (plus k)
et marche aussi bien avec des tableaux NumPy qu'avec des variables CVXPY.
`Steps.params` contient tout ce qu'il faut pour ecrire les contraintes.
"""
from dataclasses import dataclass, field

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

R_, V_, Z_ = slice(0, 3), slice(3, 6), 6


# --------------------------------------------------------------------------------------------
# Discretisation
# --------------------------------------------------------------------------------------------
def zoh_affine(A, B, c, dt):
    """Discretisation exacte de x' = A x + B w + c, w constant sur dt -> (Ad, Bd, cd)."""
    n, m = B.shape
    M = np.zeros((n + m + 1, n + m + 1))
    M[:n, :n], M[:n, n:n + m], M[:n, -1] = A, B, c
    E = expm(M * dt)
    return E[:n, :n], E[:n, n:n + m], E[:n, -1]


def van_loan_noise(A, G, Qc, dt):
    """Covariance discrete W = int_0^dt e^{A s} G Qc G^T e^{A^T s} ds (methode de Van Loan)."""
    n = A.shape[0]
    M = np.zeros((2 * n, 2 * n))
    M[:n, :n], M[:n, n:], M[n:, n:] = -A, G @ Qc @ G.T, A.T
    E = expm(M * dt)
    Phi = E[n:, n:].T
    W = Phi @ E[:n, n:]
    return 0.5 * (W + W.T)


def zoh_ltv(f, jac_x, B, t, X_ref, W_ref, rtol=1e-11, atol=1e-13):
    """Discretisation autour d'une reference, w tenu constant par intervalle.

    f(x, w), jac_x(x) ; B constante (df/dw). Renvoie A (N, n, n), Bd (N, n, m), c (N, n) tels
    que x_{k+1} = A_k x_k + Bd_k w_k + c_k, exact pour (X_ref[k], W_ref[k]).
    """
    N, n, m = len(t) - 1, X_ref.shape[1], B.shape[1]
    Ad, Bd, cd = np.empty((N, n, n)), np.empty((N, n, m)), np.empty((N, n))
    for k in range(N):
        wk = np.asarray(W_ref[k], float)

        def rhs(s, y, wk=wk):
            x, Phi = y[:n], y[n:n + n * n].reshape(n, n)
            A = jac_x(x)
            dy = np.empty_like(y)
            dy[:n] = f(x, wk)
            dy[n:n + n * n] = (A @ Phi).ravel()
            Pinv = np.linalg.inv(Phi)
            dy[n + n * n:n + n * n + n * m] = (Pinv @ B).ravel()
            dy[n + n * n + n * m:] = Pinv @ (f(x, wk) - A @ x - B @ wk)
            return dy

        y0 = np.concatenate([X_ref[k], np.eye(n).ravel(), np.zeros(n * m + n)])
        sol = solve_ivp(rhs, (t[k], t[k + 1]), y0, method='DOP853', rtol=rtol, atol=atol)
        y1 = sol.y[:, -1]
        Phi = y1[n:n + n * n].reshape(n, n)
        Ad[k] = Phi
        Bd[k] = Phi @ y1[n + n * n:n + n * n + n * m].reshape(n, m)
        cd[k] = Phi @ y1[n + n * n + n * m:]
    return Ad, Bd, cd


# --------------------------------------------------------------------------------------------
# Conteneur
# --------------------------------------------------------------------------------------------
@dataclass
class Steps:
    t: np.ndarray               # (N+1,) instants des noeuds [s]
    A: np.ndarray               # (N, 7, 7)
    B: np.ndarray               # (N, 7, 4)
    c: np.ndarray               # (N, 7)
    W: np.ndarray = None        # (N, 7, 7) covariance du bruit de processus (SDP), ou None
    params: dict = field(default_factory=dict)

    @property
    def N(self):
        return len(self.t) - 1

    @property
    def dt(self):
        return np.diff(self.t)

    def step(self, k, x_k, w_k):
        """x_{k+1} = A_k x_k + B_k w_k + c_k (NumPy ou CVXPY)."""
        return self.A[k] @ x_k + self.B[k] @ w_k + self.c[k]

    def dynamics(self, k, rk, vk, zk, uk, sigmak):
        """Meme interface que LCvx.dynamics : renvoie (r_{k+1}, v_{k+1}, z_{k+1}).

        Ecrit bloc par bloc pour accepter des expressions CVXPY (r[:, k], z[k], ...).
        """
        A, B, c = self.A[k], self.B[k], self.c[k]

        def row(i):
            return (A[i, R_] @ rk + A[i, V_] @ vk + A[i, Z_] * zk
                    + B[i, :3] @ uk + B[i, 3] * sigmak + c[i])
        return row(R_), row(V_), row(Z_)

    def propagate_covariance(self, P0, K=None):
        """P_{k+1} = (A_k + B_k K_k) P_k (A_k + B_k K_k)^T + W_k. K : (N, 4, 7) ou None."""
        P = [np.asarray(P0, float)]
        for k in range(self.N):
            Acl = self.A[k] if K is None else self.A[k] + self.B[k] @ K[k]
            Wk = 0.0 if self.W is None else self.W[k]
            P.append(Acl @ P[-1] @ Acl.T + Wk)
        return np.array(P)


# --------------------------------------------------------------------------------------------
# Construction pour la descente Encelade
# --------------------------------------------------------------------------------------------
def constraint_params(model, t):
    """Parametres numeriques des contraintes (ceux que le LCvx precalcule dans __init__)."""
    ld, L = model.lander, model.L
    alpha = ld.alpha
    # masse si poussee max tout le temps, bornee par m_dry : la contrainte z >= z_dry interdit
    # d'aller plus bas, et une descente avec un long coast (T_min = 0) peut durer plus que
    # m0 / (alpha T_max) ~ 6 h sans que ce profil de reference ait de sens au-dela.
    m_full = np.maximum(ld.m0 - alpha * ld.T_max * t, ld.m_dry)
    z0 = np.log(m_full)                             # profil de reference pour Taylor
    g_site = model.accel(np.zeros(3), np.zeros(3))  # acceleration au site, au repos [L/s^2]
    return dict(
        t=t, dt=np.diff(t), N=len(t) - 1, length_unit=L,
        m0=ld.m0, m_dry=ld.m_dry, z_init=np.log(ld.m0), z_dry=np.log(ld.m_dry),
        rho1=ld.T_min, rho2=ld.T_max, isp=ld.isp, alpha=alpha,
        z0=z0, z_max=np.log(ld.m0 - alpha * ld.T_min * t),
        mu1=ld.T_min * np.exp(-z0) / L, mu2=ld.T_max * np.exp(-z0) / L,   # rho / m_ref [L/s^2]
        g_site=g_site, g0_site=np.linalg.norm(g_site),
        saturn_direction=model.saturn_direction(), C_site_to_syn=model.C,
        r_site_syn=model.r_site / L, n=model.n, saturn=model.saturn, J2=model.J2,
        tide_ratio_site=np.linalg.norm(model._tide_syn(model.r_site)) / (model.Gm / model.R ** 2),
        t_dyn_site=np.sqrt(np.linalg.norm(model.r_site) ** 3 / model.Gm),
    )


def _noise(model, A, dt, accel_psd):
    G = np.zeros((model.NX, 3))
    G[V_, :] = np.eye(3)
    return van_loan_noise(A, G, accel_psd * np.eye(3), dt)


def lcvx_steps(model, tf, N, x_lin=None, accel_psd=None):
    """Pas LTI pour le LCvx : dynamique linearisee en x_lin (site au repos par defaut).

    accel_psd : densite spectrale du bruit d'acceleration [L^2/s^3] pour W_k (SDP), ou None.
    """
    t = np.linspace(0.0, tf, N + 1)
    A, B, c = model.linearize(model.x_site() if x_lin is None else x_lin)
    dt = tf / N
    Ad, Bd, cd = zoh_affine(A, B, c, dt)
    W = None if accel_psd is None else np.repeat(_noise(model, A, dt, accel_psd)[None], N, 0)
    params = constraint_params(model, t)
    params.update(kind='LTI', A_cont=A, B_cont=B, c_cont=c)
    return Steps(t, np.repeat(Ad[None], N, 0), np.repeat(Bd[None], N, 0), np.repeat(cd[None], N, 0),
                 W, params)


def scvx_steps(model, t, X_ref, W_ref, accel_psd=None):
    """Pas LTV autour de (X_ref (N+1, 7), W_ref (N, 4)) : une iteration de SCvx, ou le SDP
    autour du nominal."""
    t = np.asarray(t, float)
    Ad, Bd, cd = zoh_ltv(model.f, model.jac_x, model.B(), t, np.asarray(X_ref, float), W_ref)
    W = None
    if accel_psd is not None:
        W = np.array([_noise(model, model.jac_x(X_ref[k]), t[k + 1] - t[k], accel_psd)
                      for k in range(len(t) - 1)])
    params = constraint_params(model, t)
    params.update(kind='LTV')
    return Steps(t, Ad, Bd, cd, W, params)
