"""Départ sur la NRHO et ciblage de la désorbitation (Newton + homotopie).

Repris de l'ancien autonomy/ (apoapsis_scvx.start_state, time_to_periapsis ; targeting.target_homot), sans changement
de calcul, pour que guidage_v2 ne dépende plus que de simulation/.

Inconnues y = (dv [km/s, 3 composantes], tau [s]) ; équations F(y) = 0 :
    r(tau) = P (point visé, repère du site)      et      (r(tau) - r_c) . v(tau) = 0 (vrai périapse)
avec r_c = (0, 0, -R) le centre d'Encelade vu du site. Homotopie : la cible passe de P_0 (passage naturel) à
P_f = (0, 0, h_p) en n_etapes, chaque Newton repartant de la solution précédente.
"""
import numpy as np
from autonomy import config
from simulation.boone import boone_orbits

# tolérances, pas et amortissement : autonomy/config/autonomy.yaml, section ciblage


class TargetingError(RuntimeError):
    """Le ciblage du périapse n'a pas convergé."""


def ball(m, x, t0, t1):
    """Arc balistique (poussée nulle) de t0 à t1."""
    if t1 == t0:
        return np.array(x, float)
    return m.propagate(x, np.array([t0, t1]), np.zeros((1, 4)), rtol=1e-11, atol=1e-11)[-1]


def etat_apoapse(m, orbite):
    """État [r, v, ln m0] à l'apoapse (point le plus éloigné d'Encelade) de l'orbite de Boone, repère du site."""
    cr = config.cr3bp()                                     # valeurs de config.SIM (config de test comprise)
    o = boone_orbits(cr, [orbite], table=config.orbites())[orbite]
    d = np.linalg.norm(o.state_vec[:, :3] - np.asarray(cr.m2_pos), axis=1)
    return m.from_cr3bp(o.state_vec[np.argmax(d), :6])


def temps_periapse(m, x0, tmax=None, n=None):
    """Instant du passage le plus proche du site sur l'arc naturel (échantillonné sur n points de [0, tmax])."""
    tmax = config.CIBLAGE['horizon_periapse'] if tmax is None else tmax
    n = config.CIBLAGE['n_points_periapse'] if n is None else n
    t = np.linspace(0.0, tmax, n)
    X = m.propagate(x0, t, np.zeros((n - 1, 4)), rtol=1e-10, atol=1e-12)
    return t[np.argmin(np.linalg.norm(X[:, :3], axis=1))]


def cibler(m, x0, h_p, t_p, n_etapes=None, itmax=None):
    """Renvoie (dv, tau, err_m, rv) : incrément de vitesse, instant du périapse, erreur de position (m), résidu r.v."""
    c = config.CIBLAGE
    n_etapes = c['n_etapes'] if n_etapes is None else n_etapes
    itmax = c['itmax'] if itmax is None else itmax
    L = float(m.L)
    Pf = np.r_[0.0, 0.0, h_p] # point visé (repère du site, km)
    rc = np.r_[0.0, 0.0, -m.R / L] # centre d'Encelade vu du site (repère du site, km)

    def F(P, y):
        x = x0.copy(); x[3:6] += y[:3] # ajout de dv à l'état initial
        xe = ball(m, x, 0.0, y[3]) # arc balistique jusqu'à l'instant du périapse
        return np.r_[xe[:3] - P, (xe[:3] - rc) @ xe[3:6] * 1e2]

    def newton(P, y):
        h = np.r_[c['pas_dv'], c['pas_dv'], c['pas_dv'], c['pas_tau']]   # pas des différences finies (dv en km/s, tau en s)
        for _ in range(itmax):
            f = F(P, y)
            if np.linalg.norm(f[:3]) < c['tol_position'] and abs(f[3]) < c['tol_periapse']: # convergence : 1 mm et 0.1 mm/s
                break
            J = np.empty((4, 4))
            for j in range(4):
                yp = y.copy(); yp[j] += h[j]
                J[:, j] = (F(P, yp) - f) / h[j] # jacobienne par différences finies
            dy = np.linalg.solve(J, -f)
            # amortissement : |d tau| <= 600 s et |d dv| <= 5 m/s par pas
            dy *= min(1.0, c['max_pas_tau'] / max(abs(dy[3]), 1e-9), c['max_pas_dv'] / max(np.linalg.norm(dy[:3]), 1e-12)) # limite le pas de tau et de dv
            s = 1.0
            while s > c['s_min'] and np.linalg.norm(F(P, y + s * dy)) >= np.linalg.norm(f):   # recherche linéaire
                s *= 0.5
            y = y + s * dy
        return y

    y = np.r_[0.0, 0.0, 0.0, t_p]                            # départ : ne rien faire, arriver au passage naturel
    P0 = ball(m, x0, 0.0, t_p)[:3]
    for kappa in np.linspace(1.0 / n_etapes, 1.0, n_etapes): # deroule de l'homotopie : P0 -> Pf
        y = newton((1 - kappa) * P0 + kappa * Pf, y)         # la solution précédente sert de départ
    f = F(Pf, y)
    return y[:3], y[3], float(np.linalg.norm(f[:3]) * L), float(abs(f[3])) # retourne dv (km/s), tau (s), erreur de position (m), résidu r.v


def verifier(err_m, rv=0.0, quoi=''):
    """Lève TargetingError si le ciblage n'a pas convergé (au lieu de construire un nominal faux)."""
    if not np.isfinite(err_m) or err_m > config.CIBLAGE['tol_m'] or rv > config.CIBLAGE['tol_rv']:
        raise TargetingError('ciblage non convergé %s : erreur au périapse %.3g m, |r.v| = %.2e' % (quoi, err_m, rv))
    return err_m