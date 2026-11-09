"""Discretisation de la dynamique pour le SCvx avec ΔV impulsionnels (generique).

Le modele est donne par deux fonctions de (t, x, k), ou k est l'indice de l'intervalle
[t_k, t_k+1] (permet des parametres constants par morceaux, ex. la direction du Soleil) :
    f(t, x, k)   -> dx/dt          (n,)
    jac(t, x, k) -> df/dx          (n, n)

Sur chaque intervalle, avec x_k^+ = x_k + B u_k l'etat juste apres l'impulsion :

    x_{k+1} = Phi_k x_k^+ + z_k,     z_k = Phi_k * integrale de Phi^-1 (f(x) - A x) dt

ou Phi_k est la STM (State Transition Matrix) de dPhi/dt = A Phi, et x(t) la trajectoire non
lineaire issue de la reference X_ref[k] + B U_ref[k]. Exact sur la reference, au 1er ordre autour.
C'est la methode de `ode_acaf2bp_dis.m` + la boucle "discretization" de `landing.m`.
"""
import numpy as np
from scipy.integrate import solve_ivp

# Tolerances de landing.m (odeset Reltol 3e-14, Abstol 1e-20). ode113 (Adams) n'existe pas dans
# scipy : DOP853 (Runge-Kutta d'ordre 8) a la meme tolerance.
RTOL, ATOL, METHOD = 3e-14, 1e-20, "DOP853"


def _integrate(fun, t0, t1, y0, rtol, atol, method, t_eval=None):
    sol = solve_ivp(fun, (t0, t1), y0, method=method, rtol=rtol, atol=atol, t_eval=t_eval)
    if not sol.success:
        raise RuntimeError(f"Echec d'integration sur [{t0}, {t1}] : {sol.message}")
    return sol


def propagate_ballistic(f, tspan, x0, k, rtol=RTOL, atol=ATOL, method=METHOD):
    """Propagation sans controle sur tout tspan, avec les parametres de l'intervalle k.

    Renvoie les etats aux noeuds, (N, n).
    """
    sol = _integrate(lambda t, x: f(t, x, k), tspan[0], tspan[-1], np.asarray(x0, float),
                     rtol, atol, method, t_eval=tspan)
    return sol.y.T


def propagate_impulsive(f, tspan, x0, U, B, rtol=RTOL, atol=ATOL, method=METHOD, n_dense=0):
    """Propagation non lineaire avec une impulsion B @ U[k] au debut de chaque intervalle k.

    Renvoie X (N, n) aux noeuds (X[0] = x0, avant impulsion). Si n_dense > 0, renvoie aussi
    (T, Xd) echantillonnes avec n_dense points par intervalle, pour les graphes et les verifs.
    """
    N = len(tspan)
    X = np.empty((N, len(x0)))
    X[0] = x = np.asarray(x0, float)
    T_d, X_d = [tspan[:1]], [X[:1]]
    for k in range(N - 1):
        x = x + B @ U[k]
        t_eval = np.linspace(tspan[k], tspan[k + 1], n_dense + 1)[1:] if n_dense else None
        sol = _integrate(lambda t, y: f(t, y, k), tspan[k], tspan[k + 1], x, rtol, atol, method,
                         t_eval=t_eval)
        x = sol.y[:, -1]
        X[k + 1] = x
        if n_dense:
            T_d.append(sol.t)
            X_d.append(sol.y.T)
    if n_dense:
        return X, np.concatenate(T_d), np.vstack(X_d)
    return X


def discretize_impulsive(f, jac, tspan, X_ref, U_ref, B, frozen_jacobian=True,
                         rtol=RTOL, atol=ATOL, method=METHOD):
    """Matrices de la dynamique discretisee autour de (X_ref, U_ref).

    Renvoie Ad (N-1, n, n) et zd (N-1, n) tels que x_{k+1} = Ad[k] (x_k + B u_k) + zd[k].

    frozen_jacobian=True : A = jac(X_ref[k]) gardee constante sur l'intervalle (comme
    ode_acaf2bp_dis.m, ou le gradient de gravite est evalue en r_ref). False : A evaluee le long
    de la trajectoire (plus juste quand la dynamique est fortement non lineaire).
    """
    N, n = len(tspan), X_ref.shape[1]
    Ad = np.empty((N - 1, n, n))
    zd = np.empty((N - 1, n))
    y0_tail = np.concatenate([np.eye(n).ravel(), np.zeros(n)])
    for k in range(N - 1):
        A_fix = jac(tspan[k], X_ref[k], k) if frozen_jacobian else None

        def rhs(t, y, k=k, A_fix=A_fix):
            x, Phi = y[:n], y[n:n + n * n].reshape(n, n)
            fx = f(t, x, k)
            A = A_fix if A_fix is not None else jac(t, x, k)
            dy = np.empty_like(y)
            dy[:n] = fx
            dy[n:n + n * n] = (A @ Phi).ravel()
            dy[n + n * n:] = np.linalg.solve(Phi, fx - A @ x)
            return dy

        y0 = np.concatenate([X_ref[k] + B @ U_ref[k], y0_tail])
        y1 = _integrate(rhs, tspan[k], tspan[k + 1], y0, rtol, atol, method).y[:, -1]
        Ad[k] = y1[n:n + n * n].reshape(n, n)
        zd[k] = Ad[k] @ y1[n + n * n:]
    return Ad, zd
