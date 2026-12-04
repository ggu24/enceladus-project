"""Bloc 1 : pas exact à poussée tenue, rejeu, et sa linéarisation exacte au 1er ordre.

Notations (repère du site, longueurs en km) :
  x = (r, v, z) avec z = ln m        w = (u, sigma) avec u = T/m et sigma >= ||u||
Sur [t_k, t_k+1] on tient constants  T_k = m_k u_k  et  Gamma_k = m_k sigma_k  (m_k = e^{z_k}),
donc u(t) = T_k / m(t) et sigma(t) = Gamma_k / m(t) : c'est ce que fait un vrai moteur.

Fonctions : pas_exact / pas_dense (un intervalle), rejeu (toute la grille ; utilisé par scvx et vol_complet),
discretise (matrices A, B, c du sous-problème convexe du SCvx, appelée par scvx).
"""
import numpy as np
from scipy.integrate import solve_ivp

# tailles de l'état (r, v, z) et de la commande (u, sigma)
NX, NW = 7, 4

def pas_exact(m, x, w, t0, t1, rtol=1e-11, atol=1e-11, method='DOP853'):
    """Un pas non linéaire à poussée tenue : x(t1) à partir de x(t0) = x et de la commande w = (u, sigma).

    Entrées :
        m      : modèle de dynamique (EnceladusDescent, config.modele())
        x      : état (7,) = [r (3, km), v (3, km/s), z = ln m] à t0, repère du site
        w      : commande (4,) = [u (3, km/s², = T/m), sigma (km/s², borne de ||u||)] au début du pas ;
                 c'est p = m(t0) w = (T, Gamma) qui est tenu, pas w ; np.zeros(4) = vol sans poussée
        t0, t1 : bornes du pas (s) ; t1 < t0 intègre en arrière
        rtol, atol, method : réglages de solve_ivp (défaut DOP853, 1e-11)
    Sortie :
        état (7,) à t1
    Lève RuntimeError si l'intégration échoue.
    """
    p = np.exp(x[6]) * np.asarray(w, float)            # p = (T_k, Gamma_k), tenus sur l'intervalle
    # second membre : on repasse de p à w(t) = p / m(t) à chaque instant
    rhs = lambda s, y: m.f(y, p * np.exp(-y[6]))       # w(t) = p / m(t)
    sol = solve_ivp(rhs, (t0, t1), np.asarray(x, float), method=method, rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError('pas_exact : intégration ratée sur [%.0f, %.0f] s : %s' % (t0, t1, sol.message))
    return sol.y[:, -1]


def pas_dense(m, x, w, t0, t1, t_eval, rtol=1e-11, atol=1e-13):
    """Comme pas_exact, mais renvoie les états aux instants t_eval de [t0, t1] (len(t_eval), 7).

    Sert à tracer ou contrôler la trajectoire entre deux nœuds.

    Entrées :
        m, x, w, t0, t1 : comme pas_exact
        t_eval          : instants (s) où l'on veut l'état, dans [t0, t1]
        rtol, atol      : tolérances de solve_ivp (DOP853)
    Sortie :
        états (len(t_eval), 7) aux instants t_eval
    Lève RuntimeError si l'intégration échoue.
    """
    p = np.exp(x[6]) * np.asarray(w, float)
    # même second membre que pas_exact : p = (T, Gamma) tenu, w(t) = p / m(t)
    rhs = lambda s, y: m.f(y, p * np.exp(-y[6]))
    sol = solve_ivp(rhs, (t0, t1), np.asarray(x, float), method='DOP853', rtol=rtol, atol=atol, t_eval=t_eval)
    if not sol.success:
        raise RuntimeError('pas_dense : intégration ratée sur [%.0f, %.0f] s : %s' % (t0, t1, sol.message))
    return sol.y.T


def rejeu(m, t, x0, W, rtol=1e-11, atol=1e-11, method='DOP853'):
    """Applique les commandes W (N, 4) depuis x0 dans la vraie dynamique ; renvoie les états aux nœuds (N+1, 7).
    rtol, atol, method : intégrateur du rejeu seul (solve_ivp ; défaut = celui de pas_exact).

    Entrées :
        m  : modèle de dynamique (EnceladusDescent)
        t  : grille des nœuds (N+1,) en s
        x0 : état initial (7,) = [r (km), v (km/s), z = ln m] à t[0]
        W  : commandes (N, 4) = [u (3, km/s²), sigma], la poussée T_k = m_k u_k étant tenue sur [t_k, t_k+1]
        rtol, atol, method : voir ci-dessus
    Sortie :
        X : états (N+1, 7) aux nœuds, X[0] = x0
    Lève RuntimeError (via pas_exact) si une intégration échoue.
    """
    # enchaîne les pas exacts : chaque pas repart de l'état réellement atteint (pas de la référence)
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

    Ce sont les contraintes de dynamique du sous-problème convexe résolu à chaque itération du SCvx
    (programmation convexe successive).

    Entrées :
        m      : modèle de dynamique (EnceladusDescent) ; fournit f, jac_x, B, lander.alpha, L
        t      : grille des nœuds (N+1,) en s
        Xb     : états de référence (N+1, 7) = [r (km), v (km/s), z = ln m]
        Wb     : commandes de référence (N, 4) = [u (km/s²), sigma]
        rtol, atol : tolérances de solve_ivp (DOP853) pour l'intégration état + sensibilités
    Sortie :
        A : (N, 7, 7), B : (N, 7, 4), c : (N, 7) tels que x_{k+1} ≈ A[k] x_k + B[k] w_k + c[k]
    Lève RuntimeError si l'intégration d'un intervalle échoue.
    """
    N = len(t) - 1
    Bc = m.B()                          # df/dw (constante) : u entre dans v', sigma dans z'
    a = m.lander.alpha * m.L            # z' = -a sigma
    A, B, c = np.empty((N, NX, NX)), np.empty((N, NX, NW)), np.empty((N, NX))
    for k in range(N):
        # poussée tenue sur l'intervalle k : p = (T_k, Gamma_k) = m_k w_k
        p = np.exp(Xb[k, 6]) * np.asarray(Wb[k], float)

        def rhs(s, y):
            """Second membre du système augmenté (état + sensibilités) sur l'intervalle k.

            Entrées :
                s : temps (s), inutilisé (dynamique autonome à p fixé)
                y : vecteur (7 + 49 + 28,) = [x (7,), Phi (7x7) aplatie, Psi (7x4) aplatie]
            Sortie :
                dy/dt, même forme : [f(x, p/m), J Phi, J Psi + Bc / m]
            """
            # dépaquetage de y
            x = y[:NX]
            Phi = y[NX:NX + NX * NX].reshape(NX, NX)
            Psi = y[NX + NX * NX:].reshape(NX, NW)
            # jacobienne en x à p fixé : celle à w fixé + effet de m(t) sur w = p / m
            em = np.exp(-x[6])                          # 1 / m(t)
            J = m.jac_x(x).copy()                       # df/dx à commande w fixée
            J[3:6, 6] -= p[:3] * em                     # + dépendance de u = T e^{-z} en z
            J[6, 6] += a * p[3] * em                    # + dépendance de sigma = Gamma e^{-z} en z
            # dérivées de l'état, de Phi (Phi' = J Phi) et de Psi (Psi' = J Psi + df/dp)
            return np.concatenate([m.f(x, p * em), (J @ Phi).ravel(), (J @ Psi + Bc * em).ravel()])

        # intégrer état + sensibilités sur [t_k, t_k+1], avec Phi(t_k) = I et Psi(t_k) = 0
        y0 = np.concatenate([Xb[k], np.eye(NX).ravel(), np.zeros(NX * NW)])
        sol = solve_ivp(rhs, (t[k], t[k + 1]), y0, method='DOP853', rtol=rtol, atol=atol)
        if not sol.success:
            raise RuntimeError('discretise : intégration ratée sur l\'intervalle %d [%.0f, %.0f] s : %s'
                               % (k, t[k], t[k + 1], sol.message))
        y1 = sol.y[:, -1]
        Phi = y1[NX:NX + NX * NX].reshape(NX, NX)
        Psi = y1[NX + NX * NX:].reshape(NX, NW)
        # repasser de p = (T, Gamma) à (x_k, w_k) : p dépend de z_k (colonne 6 de A) et de w_k
        A[k] = Phi
        A[k][:, 6] += Psi @ p                           # dp/dz_k = p
        B[k] = Psi * np.exp(Xb[k, 6])                   # dp/dw_k = m_k I
        # terme constant : rend la linéarisation exacte en la référence
        c[k] = y1[:NX] - A[k] @ Xb[k] - B[k] @ Wb[k]
    return A, B, c
