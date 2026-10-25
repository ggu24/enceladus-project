"""Guidage d'atterrissage par SCvx avec ΔV impulsionnels : port de la boucle de `landing.m`.

A chaque iteration on linearise la dynamique autour de la reference (X_ref, U_ref)
(voir discretization.py) et on resout le SOCP (Second-Order Cone Program) :

    min   sum_{k,j} s_kj + w1 * t_N
    s.c.  x_{k+1} = Ad_k (x_k + B u_k) + zd_k            dynamique (u_0 n'y entre pas, cf. [MATLAB])
          x_0 = x0,   r_N = r_f                           conditions aux limites (dures)
          |u_kj| <= s_kj <= dv_max,  s_kj = 0 si force    ΔV par axe + impulsion min (heuristique)
          ||r_N - r_f|| <= t_N                            (redondant avec r_N = r_f)
          ||r_wp - r_wp*|| <= tol_r, ||v_wp|| <= tol_v    waypoint (point de maintien)
          rw_k^T W r_k >= 1  (k < wp - 1)                 KOZ : demi-espace tangent a l'ellipsoide
          ||r_k - r_f|| <= n^T (r_k - r_f) / cos(phi)      cone de glide slope (k >= wp)
          ||v_N|| <= vf_max                               vitesse au contact

KOZ = Keep-Out Zone. Le cout L1 correspond a des propulseurs alignes sur les axes.

Le port reproduit volontairement le comportement du MATLAB, y compris ses ecarts a un SCvx
"standard" (reperes [MATLAB]) : pas de trust region ni de virtual control, test d'activation
de la KOZ sur le dernier noeud, etc. Voir autonomy/READ.md.
"""
from dataclasses import dataclass, field
import time

import cvxpy as cp
import numpy as np

from autonomy.scvx.discretization import (ATOL, METHOD, RTOL, discretize_impulsive,
                                          propagate_impulsive)

VS = 1e3    # le SOCP est pose en km et m/s (au lieu de km/s) pour le conditionnement numerique


@dataclass
class ImpulsiveLandingProblem:
    """Donnees du probleme. Unites : km, km/s, s. Indices de noeuds a partir de 0."""
    tspan: np.ndarray           # (N,) instants des noeuds
    x0: np.ndarray              # (6,) etat initial
    xf: np.ndarray              # (6,) etat final (seule la position est imposee)
    idx_wp: int                 # noeud du waypoint
    x_wp: np.ndarray            # (6,) etat vise au waypoint
    wp_tol_r: float             # tolerance de position au waypoint
    wp_tol_v: float             # tolerance de vitesse au waypoint
    dv_min: float               # ΔV min par axe (impulsion min des propulseurs)
    dv_max: float               # ΔV max par axe
    koz_axes: np.ndarray        # (3,) demi-axes de la KOZ (ellipsoide centre en 0)
    r_approach: float           # rayon de la sphere d'approche autour du site
    gsc_axis: np.ndarray        # (3,) axe unitaire du cone de glide slope
    gsc_half_angle: float       # demi-angle du cone [deg]
    vf_max: float               # vitesse max au contact
    w1: float = 10.0            # poids de l'erreur de position finale
    w2: float = 0.0             # poids de l'erreur de vitesse finale (cout non lineaire seulement)
    B: np.ndarray = field(default_factory=lambda: np.vstack([np.zeros((3, 3)), np.eye(3)]))


@dataclass
class SCvxOptions:
    max_iter: int = 100             # N_scvx
    tol_r: float = 1e-3             # critere d'arret : ecart max SOCP / propagation [km]
    max_fail: int = 10              # echecs consecutifs du solveur toleres
    frozen_jacobian: bool = True    # cf. discretize_impulsive
    rtol: float = RTOL
    atol: float = ATOL
    method: str = METHOD
    solver: str = "CLARABEL"
    solver_opts: dict = field(default_factory=lambda: dict(tol_gap_abs=1e-10, tol_gap_rel=1e-10,
                                                            tol_feas=1e-10, max_iter=500))
    verbose: bool = True


@dataclass
class SCvxResult:
    X: np.ndarray               # (N, 6) etats de la derniere solution du SOCP
    U: np.ndarray               # (N, 3) ΔV aux noeuds [km/s]
    X_nonlin: np.ndarray        # (N, 6) propagation non lineaire de U
    converged: bool
    n_iter: int
    runtime: float              # [s]
    history: list               # une entree (dict) par iteration


def ellipsoid_points(X_ref, axes):
    """Point de l'ellipsoide de meme azimut/elevation que chaque position de reference.

    (onEllipsoid de landing.m : parametrisation (az, el) de l'ellipsoide, pas la projection
    radiale exacte ; identique pour une sphere.)
    """
    r = X_ref[:, :3]
    az = np.arctan2(r[:, 1], r[:, 0])
    el = np.arctan2(r[:, 2], np.hypot(r[:, 0], r[:, 1]))
    return np.column_stack([axes[0] * np.cos(el) * np.cos(az),
                            axes[1] * np.cos(el) * np.sin(az),
                            axes[2] * np.sin(el)])


def solve_subproblem(p, Ad, zd, forced_zero, koz_active, rw, solver="CLARABEL", solver_opts=None):
    """Resout le SOCP d'une iteration. Renvoie (status, X [km, km/s], U [km/s], S, objectif)."""
    N, w = len(p.tspan), p.idx_wp
    Tsc = np.diag([1.0, 1.0, 1.0, VS, VS, VS])          # physique -> unites du solveur
    Tinv = np.diag([1.0, 1.0, 1.0, 1 / VS, 1 / VS, 1 / VS])
    B = p.B

    X = cp.Variable((N, 6))     # [km, m/s]
    U = cp.Variable((N, 3))     # [m/s]
    S = cp.Variable((N, 3))     # [m/s], s >= |u| (cout L1)
    tN = cp.Variable()          # [km]
    rf = p.xf[:3]

    cons = [X[0] == Tsc @ p.x0, X[N - 1, :3] == rf]
    # [MATLAB] Bd n'a pas de bloc pour u_0 : la 1re impulsion utile est au noeud 1 (2 en MATLAB),
    # et u_{N-1} n'apparait dans aucune equation.
    for k in range(N - 1):
        Ak = Tsc @ Ad[k] @ Tinv
        xk_plus = X[k] + (B @ U[k] if k > 0 else 0)
        cons.append(X[k + 1] == Ak @ xk_plus + Tsc @ zd[k])

    cons += [S >= 0, S <= p.dv_max * VS, cp.abs(U) <= S, tN >= 0]
    if forced_zero.any():
        cons.append(S[forced_zero] == 0)

    if koz_active:
        W = np.diag(1.0 / p.koz_axes ** 2)
        for k in range(w - 1):
            cons.append((2 * rw[k] @ W) @ X[k, :3] >= 1 + rw[k] @ W @ rw[k])

    cons.append(cp.norm(X[N - 1, :3] - rf) <= tN)
    cons += [cp.norm(X[w, :3] - p.x_wp[:3]) <= p.wp_tol_r,
             cp.norm(X[w, 3:] - VS * p.x_wp[3:]) <= VS * p.wp_tol_v]
    cos_phi = np.cos(np.deg2rad(p.gsc_half_angle))
    for k in range(w, N - 1):
        cons.append(cp.norm(X[k, :3] - rf) <= (p.gsc_axis @ (X[k, :3] - rf)) / cos_phi)
    cons.append(cp.norm(X[N - 1, 3:]) <= VS * p.vf_max)

    # objectif MATLAB (km/s + km) multiplie par VS
    prob = cp.Problem(cp.Minimize(cp.sum(S) + VS * p.w1 * tN), cons)
    try:
        prob.solve(solver=solver, **(solver_opts or {}))
    except cp.SolverError as e:
        return f"solver_error: {e}", None, None, None, np.nan
    if prob.status not in ("optimal", "optimal_inaccurate"):
        return prob.status, None, None, None, np.nan
    Xs = X.value @ Tinv
    return prob.status, Xs, U.value / VS, S.value / VS, prob.value / VS


def solve_impulsive_landing(p, f, jac, X_ref, U_ref, opts=None):
    """Boucle SCvx de landing.m. f, jac : dynamique au format de discretization.py.

    X_ref (N, 6), U_ref (N, 3) : reference initiale (landing.m : trajectoire balistique et
    U_ref = dv_min partout).
    """
    o = opts or SCvxOptions()
    N = len(p.tspan)
    X_ref, U_ref = np.array(X_ref, float), np.array(U_ref, float)
    integ = dict(rtol=o.rtol, atol=o.atol, method=o.method)
    log = print if o.verbose else (lambda *a, **k: None)

    flag_infeasible, n_fail = False, 0
    history, last, converged = [], None, False
    t_start = time.perf_counter()
    for it in range(1, o.max_iter + 1):
        Ad, zd = discretize_impulsive(f, jac, p.tspan, X_ref, U_ref, p.B,
                                      frozen_jacobian=o.frozen_jacobian, **integ)
        rw = ellipsoid_points(X_ref, p.koz_axes)
        # [MATLAB] le test "dans la sphere d'approche" utilise l'indice i reste de la boucle
        # precedente (= dernier noeud) : la KOZ est active ssi r_ref(t_f) est a moins de
        # r_approach du site, et alors sur tous les noeuds avant le waypoint.
        koz_active = np.linalg.norm(X_ref[-1, :3] - p.xf[:3]) <= p.r_approach
        # heuristique d'impulsion min : les composantes sous dv_min a l'iteration precedente
        # sont forcees a 0 (sauf si le solveur vient d'echouer)
        forced = (np.abs(U_ref) < p.dv_min) & (not flag_infeasible)

        status, xi, ui, si, obj = solve_subproblem(p, Ad, zd, forced, koz_active, rw,
                                                   o.solver, o.solver_opts)
        if xi is None:
            flag_infeasible = True
            n_fail += 1
            log(f"SCvx it {it:3d} | solveur : {status} -> on relache l'impulsion min")
            history.append(dict(it=it, status=status))
            if n_fail == o.max_fail:
                raise RuntimeError(f"Le solveur a echoue {n_fail} iterations consecutives.")
            continue
        flag_infeasible, n_fail = False, 0

        # |u| <= s = 0 impose u = 0 ; un point interieur rend ~1e-12 : on remet les zeros exacts
        # (c'est ce que ferait le presolve de MOSEK en eliminant ces variables)
        ui[forced] = 0.0
        X_nl = propagate_impulsive(f, p.tspan, p.x0, ui, p.B, **integ)
        err_r = np.linalg.norm(xi[:, :3] - X_nl[:, :3], axis=1).max()
        J_nl = (si.sum() + p.w1 * np.linalg.norm(X_nl[-1, :3] - p.xf[:3])
                + p.w2 * np.linalg.norm(X_nl[-1, 3:] - p.xf[3:]))
        dv = np.linalg.norm(ui, axis=1).sum()
        history.append(dict(it=it, status=status, obj=obj, J_nonlin=J_nl, err_r_max=err_r,
                            dv_total=dv, n_forced=int(forced.sum()), koz_active=bool(koz_active)))
        log(f"SCvx it {it:3d} | {status:8s} | err_r_max = {err_r * 1e3:10.4f} m | "
            f"ΔV = {dv * 1e3:8.5f} m/s | forces a 0 : {forced.sum():3d} | KOZ {'on' if koz_active else 'off'}")
        last = (xi, ui, X_nl)

        if err_r <= o.tol_r:
            if np.any((ui != 0) & (np.abs(ui) < p.dv_min)):
                log("             violation de l'impulsion min -> on force ces composantes a 0")
                U_ref = ui.copy()      # [MATLAB] X_ref n'est pas mis a jour dans ce cas
            else:
                converged = True
                break
        else:
            X_ref, U_ref = xi.copy(), ui.copy()

    runtime = time.perf_counter() - t_start
    if last is None:
        raise RuntimeError("Aucune solution du SOCP.")
    log(f"SCvx {'converge' if converged else 'NON converge'} en {it} iterations, {runtime:.1f} s")
    xi, ui, X_nl = last
    return SCvxResult(xi, ui, X_nl, converged, it, runtime, history)
