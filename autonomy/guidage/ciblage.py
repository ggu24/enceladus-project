"""Départ sur la NRHO et ciblage de la désorbitation (Newton + homotopie).

NRHO : orbite de halo quasi rectiligne (Near Rectilinear Halo Orbit) autour d'Encelade, calculée dans le CR3BP
(problème restreint des 3 corps Saturne-Encelade-sonde) ; on la lit dans la table des orbites de Boone.

Repris de l'ancien autonomy/ (apoapsis_scvx.start_state, time_to_periapsis ; targeting.target_homot), sans changement
de calcul, pour que guidage_v2 ne dépende plus que de simulation/.

Inconnues y = (dv [km/s, 3 composantes], tau [s]) ; équations F(y) = 0 :
    r(tau) = P (point visé, repère du site)      et      (r(tau) - r_c) . v(tau) = 0 (vrai périapse)
avec r_c = (0, 0, -R) le centre d'Encelade vu du site. Homotopie : la cible passe de P_0 (passage naturel) à
P_f = (0, 0, h_p) en n_etapes, chaque Newton repartant de la solution précédente.

Fonctions principales (appelées par etat_initial._charge et vol_complet.chaine) :
    etat_apoapse -> temps_periapse -> cibler -> verifier ; ball sert partout pour les arcs sans poussée.
"""
import numpy as np
from autonomy import config
from simulation.boone import boone_orbits

# tolérances, pas et amortissement : autonomy/config/autonomy.yaml, section ciblage


class TargetingError(RuntimeError):
    """Le ciblage du périapse n'a pas convergé.

    Levée par verifier() quand l'erreur de position au périapse ou le résidu r.v dépassent les tolérances
    (config.CIBLAGE['tol_m'], ['tol_rv']) : on préfère s'arrêter plutôt que construire un nominal faux.
    """


def ball(m, x, t0, t1):
    """Arc balistique (poussée nulle) de t0 à t1.

    Propage l'état sans commande dans la vraie dynamique non linéaire (m.propagate, tolérances 1e-11).
    Sert à évaluer F dans cibler, et à aller de la désorbitation jusqu'à l'allumage dans etat_initial.

    Entrées :
        m  : modèle de dynamique (EnceladusDescent, config.modele())
        x  : état de départ (7,) = [r (3, km), v (3, km/s), z = ln m], repère du site
        t0 : instant de départ (s)
        t1 : instant d'arrivée (s) ; t1 < t0 propage en arrière ; t1 == t0 renvoie une copie de x
    Sortie :
        état (7,) à t1, mêmes unités que x (la masse ne change pas : pas de poussée)
    """
    # cas trivial : pas de propagation, on renvoie une copie en flottants
    if t1 == t0:
        return np.array(x, float)
    # un seul intervalle [t0, t1] avec commande nulle ; on garde le dernier état
    return m.propagate(x, np.array([t0, t1]), np.zeros((1, 4)), rtol=1e-11, atol=1e-11)[-1]


def etat_apoapse(m, orbite):
    """État [r, v, ln m0] à l'apoapse (point le plus éloigné d'Encelade) de l'orbite de Boone, repère du site.

    C'est le point de départ de toute la chaîne (t = 0 du vol complet).

    Entrées :
        m      : modèle de dynamique (EnceladusDescent, config.modele()) ; fournit from_cr3bp (changement de repère)
        orbite : nom de l'orbite dans la table de Boone (config.ORBITE, ex. une NRHO)
    Sortie :
        état (7,) = [r (3, km), v (3, km/s), z = ln m0], repère du site, à l'apoapse
    """
    # orbite de Boone dans le CR3BP (repère synodique, unités adimensionnées)
    cr = config.cr3bp()                                     # valeurs de config.SIM (config de test comprise)
    o = boone_orbits(cr, [orbite], table=config.orbites())[orbite]
    # apoapse = échantillon le plus loin d'Encelade (m2_pos), puis conversion vers le repère du site
    d = np.linalg.norm(o.state_vec[:, :3] - np.asarray(cr.m2_pos), axis=1)
    return m.from_cr3bp(o.state_vec[np.argmax(d), :6])


def temps_periapse(m, x0, tmax=None, n=None):
    """Instant du passage le plus proche du site sur l'arc naturel (échantillonné sur n points de [0, tmax]).

    Donne le tau de départ du ciblage (la solution « ne rien faire » de l'homotopie).

    Entrées :
        m    : modèle de dynamique (EnceladusDescent)
        x0   : état de départ (7,) = [r (km), v (km/s), z = ln m], repère du site, pris à t = 0
        tmax : horizon de recherche (s) ; None -> config.CIBLAGE['horizon_periapse'] (9 h)
        n    : nombre d'échantillons sur [0, tmax] ; None -> config.CIBLAGE['n_points_periapse']
    Sortie :
        instant (s, relatif à x0) de l'échantillon où ||r|| (distance au site) est minimale
    """
    # valeurs par défaut lues dans la config
    tmax = config.CIBLAGE['horizon_periapse'] if tmax is None else tmax
    n = config.CIBLAGE['n_points_periapse'] if n is None else n
    # propagation sans poussée sur la grille, puis minimum de la distance au site (origine du repère)
    t = np.linspace(0.0, tmax, n)
    X = m.propagate(x0, t, np.zeros((n - 1, 4)), rtol=1e-10, atol=1e-12)
    return t[np.argmin(np.linalg.norm(X[:, :3], axis=1))]


def cibler(m, x0, h_p, t_p, n_etapes=None, itmax=None):
    """Renvoie (dv, tau, err_m, rv) : incrément de vitesse, instant du périapse, erreur de position (m), résidu r.v.

    Calcule l'impulsion de désorbitation dv appliquée en x0 pour que l'arc balistique passe à son périapse
    exactement au-dessus du site, à l'altitude h_p. Résout F(y) = 0 (voir docstring du module) par Newton
    à jacobienne en différences finies, amorti et avec recherche linéaire, dans une homotopie sur le point visé.

    Entrées :
        m        : modèle de dynamique (EnceladusDescent, config.modele())
        x0       : état au moment de la désorbitation (7,) = [r (km), v (km/s), z = ln m], repère du site
        h_p      : altitude visée du périapse au-dessus du site (km, unités du modèle ; config.H_P)
        t_p      : instant (s, relatif à x0) du passage naturel le plus proche (temps_periapse) : départ de tau
        n_etapes : nombre d'étapes de l'homotopie ; None -> config.CIBLAGE['n_etapes']
        itmax    : itérations max de Newton par étape ; None -> config.CIBLAGE['itmax']
    Sortie :
        dv    : impulsion (3,) en km/s, repère du site
        tau   : instant du périapse visé (s, relatif à x0)
        err_m : erreur de position au périapse (m)
        rv    : |résidu de la condition de périapse| (r - r_c).v x 1e2, unités du modèle
    Ne lève pas d'erreur si Newton ne converge pas : c'est à l'appelant d'appeler verifier().
    """
    # paramètres numériques (config) et cibles géométriques
    c = config.CIBLAGE
    n_etapes = c['n_etapes'] if n_etapes is None else n_etapes
    itmax = c['itmax'] if itmax is None else itmax
    L = float(m.L)
    Pf = np.r_[0.0, 0.0, h_p] # point visé (repère du site, km)
    rc = np.r_[0.0, 0.0, -m.R / L] # centre d'Encelade vu du site (repère du site, km)

    def F(P, y):
        """Résidu des équations de ciblage pour le point visé P et les inconnues y.

        Entrées :
            P : point visé (3,) en km, repère du site
            y : inconnues (4,) = [dv (3, km/s), tau (s)]
        Sortie :
            (4,) = [r(tau) - P (3, km), (r(tau) - r_c).v(tau) x 1e2 (condition de périapse, unités du modèle)]
        """
        x = x0.copy(); x[3:6] += y[:3] # ajout de dv à l'état initial
        xe = ball(m, x, 0.0, y[3]) # arc balistique jusqu'à l'instant du périapse
        return np.r_[xe[:3] - P, (xe[:3] - rc) @ xe[3:6] * 1e2]

    def newton(P, y):
        """Newton amorti pour F(P, .) = 0, parti de y.

        Entrées :
            P : point visé (3,) en km (étape courante de l'homotopie)
            y : estimation initiale (4,) = [dv (km/s), tau (s)]
        Sortie :
            y (4,) après convergence (tol_position, tol_periapse) ou après itmax itérations (sans erreur)
        """
        h = np.r_[c['pas_dv'], c['pas_dv'], c['pas_dv'], c['pas_tau']]   # pas des différences finies (dv en km/s, tau en s)
        for _ in range(itmax):
            # test d'arrêt sur la position et sur la condition de périapse
            f = F(P, y)
            if np.linalg.norm(f[:3]) < c['tol_position'] and abs(f[3]) < c['tol_periapse']: # convergence : 1 mm et 0.1 mm/s
                break
            # jacobienne 4x4 par différences finies avant, colonne par colonne
            J = np.empty((4, 4))
            for j in range(4):
                yp = y.copy(); yp[j] += h[j]
                J[:, j] = (F(P, yp) - f) / h[j] # jacobienne par différences finies
            # pas de Newton
            dy = np.linalg.solve(J, -f)
            # amortissement : |d tau| <= 600 s et |d dv| <= 5 m/s par pas
            dy *= min(1.0, c['max_pas_tau'] / max(abs(dy[3]), 1e-9), c['max_pas_dv'] / max(np.linalg.norm(dy[:3]), 1e-12)) # limite le pas de tau et de dv
            # recherche linéaire : on divise le pas par 2 tant que ||F|| ne diminue pas
            s = 1.0
            while s > c['s_min'] and np.linalg.norm(F(P, y + s * dy)) >= np.linalg.norm(f):   # recherche linéaire
                s *= 0.5
            y = y + s * dy
        return y

    # homotopie : la cible glisse du passage naturel P0 au point visé Pf, Newton relancé à chaque étape
    y = np.r_[0.0, 0.0, 0.0, t_p]                            # départ : ne rien faire, arriver au passage naturel
    P0 = ball(m, x0, 0.0, t_p)[:3]
    for kappa in np.linspace(1.0 / n_etapes, 1.0, n_etapes): # deroule de l'homotopie : P0 -> Pf
        y = newton((1 - kappa) * P0 + kappa * Pf, y)         # la solution précédente sert de départ
    # bilan final sur la vraie cible Pf
    f = F(Pf, y)
    return y[:3], y[3], float(np.linalg.norm(f[:3]) * L), float(abs(f[3])) # retourne dv (km/s), tau (s), erreur de position (m), résidu r.v


def verifier(err_m, rv=0.0, quoi=''):
    """Lève TargetingError si le ciblage n'a pas convergé (au lieu de construire un nominal faux).

    Entrées :
        err_m : erreur de position au périapse (m), sortie de cibler
        rv    : résidu de la condition de périapse (sortie de cibler) ; 0 par défaut = non testé en pratique
        quoi  : texte ajouté au message d'erreur pour situer le cas (ex. nom de l'orbite, instant de désorbitation)
    Sortie :
        err_m inchangé si err_m <= config.CIBLAGE['tol_m'] et rv <= config.CIBLAGE['tol_rv']
        (lève TargetingError sinon, ou si err_m n'est pas fini)
    """
    if not np.isfinite(err_m) or err_m > config.CIBLAGE['tol_m'] or rv > config.CIBLAGE['tol_rv']:
        raise TargetingError('ciblage non convergé %s : erreur au périapse %.3g m, |r.v| = %.2e' % (quoi, err_m, rv))
    return err_m
