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

def derivee_poussee_tenue(t, x, m, poussee):
    """dx/dt quand la poussée est tenue sur l'intervalle.
    poussee (4,) = (T (3,), Gamma), unités du modèle (kg km/s², soit kN) : T = m u, Gamma = m sigma.
    Le modèle attend w = (u, sigma) : on divise par la masse courante, w(t) = poussee / m(t).
    t n'est pas utilisé : la dynamique est autonome dans le repère du site."""
    return m.f(x, poussee / np.exp(x[6])) # le modele veut la poussee en u = T/m, sigma = Gamma/m, pour que ce soit bien une acceleration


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
    poussee = np.exp(x[6]) * np.asarray(w, float)     # (T, Gamma) = m(t0) (u, sigma), tenus sur [t0, t1]
    sol = solve_ivp(derivee_poussee_tenue, (t0, t1), np.asarray(x, float), args=(m, poussee),
                    method=method, rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError('pas_exact : intégration ratée sur [%.0f, %.0f] s : %s' % (t0, t1, sol.message))
    return sol.y[:, -1]


def pas_dense(m, x, w, t0, t1, t_eval, rtol=1e-11, atol=1e-13):
    """Comme pas_exact, mais renvoie les états aux instants t_eval de [t0, t1] (len(t_eval), 7).

    Sert à tracer ou contrôler la trajectoire entre deux nœuds (jamais dans l'optimisation).

    Entrées :
        m, x, w, t0, t1 : comme pas_exact
        t_eval          : instants (s) où l'on veut l'état, dans [t0, t1]
        rtol, atol      : tolérances de solve_ivp (DOP853)
    Sortie :
        états (len(t_eval), 7) aux instants t_eval
    Lève RuntimeError si l'intégration échoue.
    """
    poussee = np.exp(x[6]) * np.asarray(w, float)     # (T, Gamma) = m(t0) (u, sigma), tenus sur [t0, t1]
    sol = solve_ivp(derivee_poussee_tenue, (t0, t1), np.asarray(x, float), args=(m, poussee),
                    method='DOP853', rtol=rtol, atol=atol, t_eval=t_eval)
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


def derivee_sensibilites(t, y, m, poussee, df_dw):
    """Second membre du système augmenté y = [x (7), Phi (7x7), Psi (7x4)] à poussée tenue.
    x' = f(x, poussee / m) ;  Phi' = J Phi ;  Psi' = J Psi + df/dpoussee,
    avec J = d/dx de f(x, poussee / m(x)) : à poussée fixée, la masse agit aussi via w = poussee / m."""
    x = y[:NX]
    Phi = y[NX:NX + NX * NX].reshape(NX, NX)        # dx(t)/dx(t_k)
    Psi = y[NX + NX * NX:].reshape(NX, NW)          # dx(t)/dpoussee
    inv_m = np.exp(-x[6])
    w = poussee * inv_m                             # commande vue par le modèle à cet instant
    J = m.jac_x(x)                                  # df/dx à w fixé
    J[:, 6] -= df_dw @ w                            # + df/dw . dw/dz, avec dw/dz = -w
    df_dpoussee = df_dw * inv_m                     # df/dw . dw/dpoussee
    return np.concatenate([derivee_poussee_tenue(t, x, m, poussee),
                           (J @ Phi).ravel(), (J @ Psi + df_dpoussee).ravel()])


def discretise(m, t, Xb, Wb, rtol=1e-10, atol=1e-12):
    """…(ton docstring)…"""
    N = len(t) - 1
    df_dw = m.B()                                   # (7, 4), constante : u -> v', sigma -> z'
    A, B, c = np.empty((N, NX, NX)), np.empty((N, NX, NW)), np.empty((N, NX))
    for k in range(N):
        m_k = np.exp(Xb[k, 6])
        poussee = m_k * np.asarray(Wb[k], float)    # (T_k, Gamma_k) tenus sur l'intervalle
        y0 = np.concatenate([Xb[k], np.eye(NX).ravel(), np.zeros(NX * NW)])   # Phi(t_k) = I, Psi(t_k) = 0
        sol = solve_ivp(derivee_sensibilites, (t[k], t[k + 1]), y0, args=(m, poussee, df_dw),
                        method='DOP853', rtol=rtol, atol=atol)
        if not sol.success:
            raise RuntimeError('discretise : intégration ratée sur l\'intervalle %d [%.0f, %.0f] s : %s'
                               % (k, t[k], t[k + 1], sol.message))
        y1 = sol.y[:, -1]
        x_fin = y1[:NX]                             # référence propagée (pas forcément Xb[k+1])
        Phi = y1[NX:NX + NX * NX].reshape(NX, NX)
        Psi = y1[NX + NX * NX:].reshape(NX, NW)
        # règle de la chaîne : poussee = e^{z_k} w_k dépend de z_k et de w_k
        A[k] = Phi
        A[k][:, 6] += Psi @ poussee                 # d poussee / d z_k = poussee
        B[k] = Psi * m_k                            # d poussee / d w_k = m_k I
        c[k] = x_fin - A[k] @ Xb[k] - B[k] @ Wb[k]  # exacte en la référence
    return A, B, c
