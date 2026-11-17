"""Ciblage du periapse par desorbitation impulsionnelle a l'apoapse (Q51).

Inconnues y = (dv [3] en km/s, T en s) ; equations : r(T) = (0, 0, h_p) dans le repere du site (km) et
(r(T) - r_c) . v(T) = 0 (periapse vrai, r_c = centre d'Encelade = (0, 0, -R)).

`target_homot` : Newton amorti (|dT| <= 600 s, |dv| <= 5 m/s par pas) avec homotopie du periapse naturel vers
(0, 0, h_p) -- copie de o9.target (docs/recherche/scripts/2026-11-13/cycle4/theoricien/o9.py) reprise dans
scripts/2026-11-16/cycle3/theoricien/mc_term_TR.py. Le Newton direct (`seq.target`) peut s'arreter sans converger
sans alerte (Halo P3 L1 : periapse manque de 1 641 m au cycle 2 du 16 nov.) : `check_target` leve alors
`TargetingError` au lieu de laisser construire un nominal faux.
"""
import numpy as np

TOL_M = 1.0      # m, erreur de position admise au periapse (cf. check_target)
TOL_RV = 1e-5    # residu admis sur la condition de periapse (r - r_c).v * 1e2 (unites du modele)


class TargetingError(RuntimeError):
    """Le ciblage du periapse n'a pas converge."""


def ball(model, x, t0, t1):
    """Arc balistique (poussee nulle) de t0 a t1 dans `model` (memes tolerances que seq.ball)."""
    if t1 == t0: return np.array(x, float)
    return model.propagate(x, np.array([t0, t1]), np.zeros((1, 4)), rtol=1e-11, atol=1e-11)[-1]


def target_homot(model, x0, hp, tp, nstep=4, itmax=60):
    """Renvoie (dv, T, err_m, rv) : increment de vitesse (modele), instant du periapse, erreur de position (m), residu r.v."""
    L = float(model.L)   # unite de longueur du modele (m par unite ; 1e3 : km)
    Pf = np.r_[0, 0, hp]; rc = np.r_[0, 0, -model.R / L]

    def F(P, y):
        x = x0.copy(); x[3:6] += y[:3]; xe = ball(model, x, 0.0, y[3])
        return np.r_[xe[:3] - P, (xe[:3] - rc) @ xe[3:6] * 1e2]

    def newton(P, y):
        for it in range(itmax):
            f = F(P, y)
            if np.linalg.norm(f[:3]) < 1e-6 and abs(f[3]) < 1e-7: break
            J = np.empty((4, 4)); h = np.r_[1e-7, 1e-7, 1e-7, 1e-2]
            for j in range(4):
                yp = y.copy(); yp[j] += h[j]; J[:, j] = (F(P, yp) - f) / h[j]
            dy = np.linalg.solve(J, -f); dy *= min(1.0, 600.0 / max(abs(dy[3]), 1e-9), 5e-3 / max(np.linalg.norm(dy[:3]), 1e-12)); s_ = 1.0
            while s_ > 1e-3 and np.linalg.norm(F(P, y + s_ * dy)) >= np.linalg.norm(f): s_ *= 0.5
            y = y + s_ * dy
        return y

    y = np.r_[0, 0, 0, tp]; P0 = ball(model, x0, 0.0, tp)[:3]
    for lam in np.linspace(1.0 / nstep, 1.0, nstep):
        y = newton((1 - lam) * P0 + lam * Pf, y)
    fF = F(Pf, y)
    return y[:3], y[3], float(np.linalg.norm(fF[:3]) * L), float(abs(fF[3]))


def check_target(err_m, rv=0.0, tol_m=TOL_M, tol_rv=TOL_RV, what=''):
    """Leve TargetingError si err_m > tol_m (ou NaN) ou rv > tol_rv.

    tol_m = 1 m : l'homotopie converge a ~5e-6 m (L2 et P3) ; l'echec silencieux observe manquait le periapse de
    1 641 m ; 1 m est 300 fois sous l'erreur d'estime a l'allumage (300 m, scenario B) et 30 fois sous la porte (30 m)."""
    if not np.isfinite(err_m) or err_m > tol_m or rv > tol_rv:
        raise TargetingError('ciblage non converge %s: erreur au periapse %.3g m (tol %.3g m), |r.v| = %.2e' % (what, err_m, tol_m, rv))
    return err_m
