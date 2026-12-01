"""CCSOC, étape A : pilotage de covariance autour du plan nominal (remplace les gains LQR ; pas de contrainte en
probabilité, pas de biais en états augmentés).

Modèle d'écart : celui du LQR (lqr.modele_ecart), poussée tenue sur l'intervalle, sigma sortie de la commande
(Gamma = ||T||), écart dx = x - X_k (r km, v km/s, z = ln m) :
    dx_{k+1} = A_k dx_k + B_k dT_k + w_k,     w_k ~ N(0, W_k)
Loi de commande (même forme que le LQR) :  T_k = T_plan,k + K_k dx_k   (vol() du Monte Carlo prend -K).

SDP (relaxation convexe ; S_k = covariance de dx_k, U_k = K_k S_k) :
    min  sum_k tr(Y_k)                                     (= E sum ||dT_k||^2 si la relaxation est serrée)
    s.c. [[S_{k+1} - W_k, A_k S_k + B_k U_k], [(.)', S_k]] >= 0     (S_{k+1} >= (A + B K) S_k (A + B K)' + W_k)
         [[Y_k, U_k], [U_k', S_k]] >= 0                              (Y_k >= K_k S_k K_k')
         S_N[:6, :6] <= S_f,   S_0 fixé
    K_k = U_k S_k^-1.

Mise à l'échelle : les covariances en km vont de ~1e-12 à ~1e-3, et la dispersion fond de ~30 m à l'allumage à
~1 mm au point visé (9 ordres de grandeur en variance). Le SDP est donc résolu nœud par nœud sur dx~_k = D_k^-1 dx_k,
avec D_k = écarts-types d'une loi de référence (par défaut le LQR propagé ; sinon sqrt(diag(S_0)) partout) :
    A~_k = D_{k+1}^-1 A_k D_k,   B~_k = D_{k+1}^-1 B_k / L  (dT~ en N),   W~_k = D_{k+1}^-1 W_k D_{k+1}^-1,
et K_k = K~_k D_k^-1 / L. Toutes les S~_k sont alors d'ordre 1.
Paramètres : autonomy/config/autonomy.yaml, section ccsoc.
"""
import time
import numpy as np
import cvxpy as cp
from autonomy import config
from autonomy.guidage.lqr import modele_ecart


def sigma0(m, xi):
    """Covariance de dx à l'allumage (7, 7), unités du modèle, depuis monte_carlo.sigma (position, vitesse, masse)."""
    sg = config.MONTE_CARLO['sigma']
    return np.diag([(sg['position_m'] / 1e3) ** 2] * 3 + [(sg['vitesse_ms'] / 1e3) ** 2] * 3
                   + [(sg['masse_kg'] / np.exp(xi[6])) ** 2])


def bruit_processus(N):
    """W_k (N, 7, 7), unités du modèle : bruit blanc de régularisation (ccsoc.w_sigma, par intervalle)."""
    r, v, z = config.CCSOC['w_sigma']
    return np.tile(np.diag([(r / 1e3) ** 2] * 3 + [(v / 1e3) ** 2] * 3 + [z ** 2]), (N, 1, 1))


def sigma_f(cov_lqr_mc=None, cov_lqr_prop=None):
    """S_f (6, 6), unités du modèle (km, km/s) : covariance max admise au point visé, bloc (r, v), selon
    ccsoc.sigma_f.mode :
      lqr_prop : covariance du LQR propagée dans le MÊME modèle linéaire (même W) x (1 + marge)^2 ; toujours
                 faisable (les gains LQR sont une solution), même dispersion finale à la marge près ;
      lqr_mc   : covariance empirique du Monte Carlo LQR x (1 + marge)^2 ; infaisable si elle est sous le plancher
                 que W impose (Monte Carlo sans bruit, LQR quasi exact au point visé) ;
      manuel   : diagonale du yaml."""
    sf = config.CCSOC['sigma_f']
    if sf['mode'] == 'manuel':
        return np.diag(np.r_[np.asarray(sf['position_m'], float), np.asarray(sf['vitesse_ms'], float)] ** 2) / 1e6
    cov = cov_lqr_prop if sf['mode'] == 'lqr_prop' else cov_lqr_mc
    if cov is None:
        raise ValueError('ccsoc.sigma_f.mode = %s : donner la covariance LQR correspondante' % sf['mode'])
    return (1 + sf['marge']) ** 2 * np.asarray(cov, float)


def solveur():
    s = config.CCSOC['solveur']
    if s == 'auto':
        return 'MOSEK' if 'MOSEK' in cp.installed_solvers() else 'CLARABEL'
    return s


def _sym(M):
    return (M + M.T) / 2                       # les blocs sont exactement transposés : _sym(M) = M, cvxpy le voit


def ccsoc(m, t, X, W, S0, Sf, Wp=None, A=None, B=None, K_ref=None, verbose=True):
    """Résout le SDP. A, B : modèle d'écart (lqr.modele_ecart, recalculé si absent). K_ref : gains d'une loi de
    référence (convention T = T_plan + K dx ; ex. -K_lqr) dont les écarts-types propagés servent d'échelles D_k
    (sinon D = sqrt(diag(S_0)) partout). Renvoie un dict :
      K (N, 3, 7)        gains, unités du modèle, loi T = T_plan + K dx (passer -K à monte_carlo.vol)
      S (N+1, 7, 7)      covariances du SDP (unités du modèle)
      A, B, Wp           modèle d'écart et bruit utilisés
      relaxation (N,)    ||S_{k+1} - W_k - (A + BK) S_k (A + BK)'||_F / ||S_{k+1}||_F  (0 si la relaxation est serrée)
      statut, cout (E sum ||dT||^2 en N^2), solveur, duree_s, residus (dict, selon le solveur)."""
    N, L = len(W), m.L
    if A is None or B is None:
        A, B = modele_ecart(m, t, X, W)
    Wp = bruit_processus(N) if Wp is None else Wp
    if K_ref is None:
        d = np.tile(np.sqrt(np.diag(S0)), (N + 1, 1))
    else:
        d = np.sqrt(np.array([np.diag(S) for S in propage(A, B, K_ref, S0, Wp)]))
    Dm = [np.diag(dk) for dk in d]
    Di = [np.diag(1 / dk) for dk in d]
    At = np.array([Di[k + 1] @ A[k] @ Dm[k] for k in range(N)])
    Bt = np.array([Di[k + 1] @ B[k] / L for k in range(N)])   # dT~ en N
    Wt = np.array([Di[k + 1] @ Wp[k] @ Di[k + 1] for k in range(N)])
    S0t = Di[0] @ S0 @ Di[0]
    Sft = Di[N][:6, :6] @ Sf @ Di[N][:6, :6]

    S = [cp.Variable((7, 7), symmetric=True) for _ in range(N + 1)]
    U = [cp.Variable((3, 7)) for _ in range(N)]
    Y = [cp.Variable((3, 3), symmetric=True) for _ in range(N)]
    cons = [S[0] == S0t, _sym(Sft - S[N][:6, :6]) >> 0]
    for k in range(N):
        M = At[k] @ S[k] + Bt[k] @ U[k]
        cons += [_sym(cp.bmat([[S[k + 1] - Wt[k], M], [M.T, S[k]]])) >> 0,
                 _sym(cp.bmat([[Y[k], U[k]], [U[k].T, S[k]]])) >> 0]
    pb = cp.Problem(cp.Minimize(sum(cp.trace(y) for y in Y)), cons)
    sv = solveur()
    tic = time.time()
    pb.solve(solver=sv)
    duree = time.time() - tic
    if pb.status not in ('optimal', 'optimal_inaccurate'):
        raise RuntimeError('CCSOC : SDP %s (solveur %s). S_f trop petite pour la dispersion initiale ? '
                           '(ccsoc.sigma_f)' % (pb.status, sv))
    res = {}
    ex = getattr(pb.solver_stats, 'extra_stats', None)
    for k in ('r_prim', 'r_dual', 'gap_abs', 'gap_rel', 'iterations'):
        if ex is not None and hasattr(ex, k):
            res[k] = float(getattr(ex, k))
    if pb.solver_stats.num_iters is not None:
        res['iterations'] = pb.solver_stats.num_iters

    St = np.array([s.value for s in S])
    Kt = np.array([U[k].value @ np.linalg.inv(St[k]) for k in range(N)])
    K = np.array([Kt[k] @ Di[k] / L for k in range(N)])        # dT = (1/L) K~ D_k^-1 dx
    relax = np.empty(N)
    for k in range(N):
        F = At[k] + Bt[k] @ Kt[k]
        E = St[k + 1] - Wt[k] - F @ St[k] @ F.T
        relax[k] = np.linalg.norm(E) / np.linalg.norm(St[k + 1])
    # pire violation des contraintes (valeurs propres min), pour juger la précision du solveur
    vp = min(np.linalg.eigvalsh(Sft - St[N][:6, :6]).min(),
             min(np.linalg.eigvalsh(np.block([[St[k + 1] - Wt[k], At[k] @ St[k] + Bt[k] @ U[k].value],
                                              [(At[k] @ St[k] + Bt[k] @ U[k].value).T, St[k]]])).min()
                 for k in range(N)))
    res['viol_lmi_min'] = float(vp)
    out = dict(K=K, S=np.array([Dm[k] @ St[k] @ Dm[k] for k in range(N + 1)]), A=A, B=B, Wp=Wp, relaxation=relax,
               statut=pb.status, cout=float(pb.value), solveur=sv, duree_s=duree, residus=res)
    if verbose:
        print('SDP CCSOC (%s) : %s en %.1f s, coût E sum ||dT||^2 = %.4g N^2 | %s'
              % (sv, pb.status, duree, out['cout'], ', '.join('%s %.2e' % kv for kv in res.items())))
    return out


def propage(A, B, K, S0, Wp):
    """Covariance exacte du modèle linéaire en boucle fermée dT = K dx :  S_{k+1} = (A + BK) S_k (A + BK)' + W_k."""
    S = [S0]
    for k in range(len(A)):
        F = A[k] + B[k] @ K[k]
        S.append(F @ S[-1] @ F.T + Wp[k])
    return np.array(S)
