"""Suivi du plan nominal par LQR à temps variable (équation de Riccati discrète, rétrograde).

LQR = régulateur linéaire quadratique : retour d'état linéaire dT = -K dx dont les gains minimisent un coût quadratique
sum dx' Q dx + dT' R dT. L'équation de Riccati est la récurrence (ici remontée du dernier nœud vers le premier) qui
donne ces gains.

Le plan (X, W) du SCvx est figé. En vol, à chaque nœud k, on mesure l'état, on calcule l'écart au plan
dx_k = x_mesuré - X_k, et on corrige la poussée tenue sur [t_k, t_k+1] :
    T_k = T_k,plan - K_k dx_k                 T_k,plan = m_k u_k (poussée du plan, ce que le moteur exécute)

Modèle de l'écart (linéaire, autour du plan) : dx_{k+1} = A_k dx_k + B_k dT_k, avec la POUSSÉE tenue sur l'intervalle
(comme le moteur, et comme pas_exact). On le tire de discretise (bloc 1), écrit pour u = T/m tenu par morceaux :
    A_k (poussée tenue) = A_k (u tenu) - (B_k w_k) e_z'      (retire la dépendance de T = m u en z)
    B_k (poussée)       = B_k / m_k,  puis  Gamma = ||T||   ->  B_T = B_u + B_Gamma T_hat'   (débit massique)

Gains : P_N = QN ;  K_k = (R + B' P_{k+1} B)^{-1} B' P_{k+1} A ;  P_k = Q + A' P_{k+1} (A - B K_k).
Q, QN, R sont donnés en unités SI (m, m/s, ln m ; N) dans config.LQR et convertis ici en unités du modèle (km).

Fonctions :
    poids()        : matrices de pondération Q, QN, R (SI) lues dans config.LQR ;
    modele_ecart() : modèle linéaire de l'écart (A, B), réutilisé par ccsoc.py (CCSOC) ;
    gains()        : gains K_k par Riccati. Appelée par analyse/monte_carlo (boucle fermée, replanification),
                     ccsoc.boucle_marges, tests/test_auto_lqr, test_auto_ccsoc et test_auto_ccsoc_b.
"""
import numpy as np
from autonomy import config
from autonomy.guidage.discretisation import discretise


def poids():
    """Lit les pondérations du LQR (Q, QN, R) dans la configuration, en unités SI.

    Deux modes (config.LQR['mode']) :
      'diag'  : Q = rho diag(q), QN = rho diag(qn), R = diag(r)  (q, qn : 7 valeurs ; r : 3 valeurs) ;
      sinon   : matrices pleines Q, QN, R données telles quelles dans le yaml.

    Entrées :
        aucune (lit config.LQR, section lqr de autonomy/config/autonomy.yaml)
    Sortie :
        tuple (Q, QN, R) de tableaux numpy, unités SI :
          Q  (7, 7) : poids sur l'écart d'état à chaque nœud, état en (m, m/s, ln m) ;
          QN (7, 7) : poids sur l'écart d'état au dernier nœud (point visé) ;
          R  (3, 3) : poids sur la correction de poussée dT, en N.
    """
    lq = config.LQR
    # mode diagonal : rho règle le compromis précision (Q, QN) / effort de poussée (R)
    if lq['mode'] == 'diag':
        rho = float(lq['rho'])
        return rho * np.diag(lq['q']), rho * np.diag(lq['qn']), np.diag(np.asarray(lq['r'], float))
    # mode matrices pleines
    return tuple(np.asarray(lq[k], float) for k in ('Q', 'QN', 'R'))


def modele_ecart(m, t, X, W):
    """Construit le modèle linéaire de l'écart au plan, avec la poussée T tenue constante sur chaque intervalle.

    discretise() linéarise la dynamique pour une commande w = (u, sigma) tenue par morceaux (u = T/m en km/s^2).
    Ici on change de variable de commande pour que la correction porte sur la POUSSÉE T (ce que le moteur exécute) :
      - A : on retire la dépendance en z introduite par u = T/m (à T fixé, changer la masse change u) ;
      - B : on dérive par rapport à p = m_k w_k = (T, Gamma), puis on impose Gamma = ||T|| (débit lié à la poussée).

    Entrées :
        m : modèle de dynamique (EnceladusDescent, config.modele())
        t : nœuds de temps (N+1,), en s
        X : états nominaux (N+1, 7) = [r km, v km/s, z = ln(masse kg)]
        W : commandes nominales (N, 4) = [u (km/s^2), sigma]
    Sortie :
        tuple (A, B), unités du modèle, tels que dx_{k+1} = A_k dx_k + B_k dT_k :
          A (N, 7, 7) : transition de l'écart d'état ;
          B (N, 7, 3) : effet de la correction de poussée dT_k, exprimée en kg km/s^2 (= 1000 N).
    """
    # linéarisation exacte autour du plan, pour u tenu (c, terme affine, inutile pour un écart)
    A, B, _ = discretise(m, t, X, W)
    N = len(W)
    At, Bt = np.empty((N, 7, 7)), np.empty((N, 7, 3))
    # passage nœud par nœud de « u tenu » à « poussée tenue »
    for k in range(N):
        mk = np.exp(X[k, 6])
        At[k] = A[k].copy()
        At[k][:, 6] -= B[k] @ W[k]                       # discretise tient u = T/m : on retire dT/dz = T
        Bp = B[k] / mk                                   # dérivées par rapport à p = (T, Gamma) = m_k w_k
        T = mk * W[k, :3]
        nT = np.linalg.norm(T)
        # colonne Gamma rabattue sur T : dGamma = T_hat' dT (ignorée si la poussée du plan est nulle)
        Bt[k] = Bp[:, :3] + (np.outer(Bp[:, 3], T / nT) if nT > 1e-15 else 0.0)   # Gamma = ||T||
    return At, Bt


def gains(m, t, X, W):
    """Calcule les gains du LQR à temps variable par la récurrence de Riccati rétrograde.

    Gains K (N, 3, 7), unités du modèle : dT = -K dx (dx en km, km/s, ln m ; dT en kg km/s^2 = 1000 N).
    Renvoie aussi P_0 (7, 7), le coût-à-venir initial.

    Entrées :
        m : modèle de dynamique (EnceladusDescent, config.modele()) ; m.L = 1000 sert à la conversion km <-> m
        t : nœuds de temps (N+1,), en s
        X : états nominaux (N+1, 7) = [r km, v km/s, z = ln(masse kg)]
        W : commandes nominales (N, 4) = [u (km/s^2), sigma]
    Sortie :
        tuple (K, P) :
          K (N, 3, 7) : gains, unités du modèle, loi T_k = T_plan,k - K_k dx_k (dT en kg km/s^2) ;
          P (7, 7)    : matrice de coût-à-venir au nœud 0 (coût = dx_0' P dx_0, dx en unités du modèle,
                        coût dans les unités de Q_SI / R_SI).
    """
    # 1. pondérations SI converties en unités du modèle (positions/vitesses en km : facteur L ; poussée : facteur L)
    L = m.L
    Q_si, QN_si, R_si = poids()
    S = np.diag([L] * 6 + [1.0])                          # dx_SI = S dx_modèle
    Q, QN, R = S @ Q_si @ S, S @ QN_si @ S, L ** 2 * R_si  # dT_N = L dT_modèle
    # 2. modèle linéaire de l'écart autour du plan
    A, B = modele_ecart(m, t, X, W)
    N = len(W)
    K = np.empty((N, 3, 7))
    # 3. Riccati rétrograde : on part de P_N = QN au point visé et on remonte jusqu'au nœud 0
    P = QN
    for k in range(N - 1, -1, -1):
        BtP = B[k].T @ P
        K[k] = np.linalg.solve(R + BtP @ B[k], BtP @ A[k])
        P = Q + A[k].T @ P @ (A[k] - B[k] @ K[k])
        P = 0.5 * (P + P.T)                                # resymétrise (erreurs d'arrondi)
    return K, P
