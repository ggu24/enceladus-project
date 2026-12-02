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
from scipy.stats import norm, chi2
from autonomy import config
from autonomy.guidage.lqr import modele_ecart


class SDPInfaisable(RuntimeError):
    """Le SDP du CCSOC n'a pas de solution."""


def sigma0(m, xi):
    """Covariance de dx à l'allumage (7, 7), unités du modèle, depuis monte_carlo.sigma (position, vitesse, masse)."""
    sg = config.MONTE_CARLO['sigma']
    return np.diag([(sg['position_m'] / 1e3) ** 2] * 3 + [(sg['vitesse_ms'] / 1e3) ** 2] * 3
                   + [(sg['masse_kg'] / np.exp(xi[6])) ** 2])


def bruit_processus(N):
    """W_k (N, 7, 7), unités du modèle : bruit blanc de régularisation (ccsoc.w_sigma, par intervalle)."""
    r, v, z = config.CCSOC['w_sigma']
    return np.tile(np.diag([(r / 1e3) ** 2] * 3 + [(v / 1e3) ** 2] * 3 + [z ** 2]), (N, 1, 1))


def bruit_gates(m, X, W, B):
    """Part de W_k due à l'erreur d'exécution de Gates (N, 7, 7), unités du modèle (0 si ccsoc.gates.actif est faux) :
    Q_T,k = sigma_a^2 ||T_k||^2 t t' + sigma_p^2 ||T_k||^2 (I - t t')  (N^2, T_k = poussée du plan),  W_k = B Q_T B' / L^2."""
    g, N, L = config.CCSOC['gates'], len(W), m.L
    Wg = np.zeros((N, 7, 7))
    if not g['actif']:
        return Wg
    sa, sp = g['sigma_a'], np.radians(g['sigma_p_deg'])
    T = np.exp(X[:-1, 6])[:, None] * W[:, :3] * L
    for k in range(N):
        nT = np.linalg.norm(T[k])
        if nT < 1e-12:
            continue
        th = T[k] / nT
        Q = nT ** 2 * (sa ** 2 * np.outer(th, th) + sp ** 2 * (np.eye(3) - np.outer(th, th)))
        Wg[k] = B[k] @ Q @ B[k].T / L ** 2
    return Wg


def bruit_total(m, X, W, B):
    """W_k = régularisation (ccsoc.w_sigma) + Gates (si actif)."""
    return bruit_processus(len(W)) + bruit_gates(m, X, W, B)


def donnees_proba(m, X, W):
    """Données des contraintes en probabilité autour du nominal (X, W), unités du modèle sauf mention :
      cône au waypoint (fenêtre ks) : g(r) = tan(a) ||r_h|| - (r_3 - h_w) <= 0, a_k = grad g(r_k) (7), marge
          m_k = -g(r_k) (km), q_c = Phi^-1(1 - eps_cone_total / len(ks)) (Boole) ;
      poussée (tous les nœuds) : t_k, ||T_k|| (N), T_lim,k = T_max - ||T_k|| (N), direction[k] (contrainte
          directionnelle, sinon en norme), q_u = Phi^-1(1 - eps_poussee), chi = sqrt(chi2_3(1 - eps_poussee))."""
    from autonomy.guidage.sous_probleme import cones
    cs, N, L = config.CCSOC, len(W), m.L
    out = dict(ks=np.arange(0, dtype=int))
    cw = next((c for c in cones(N) if c['nom'] == 'waypoint'), None)
    if cw is not None:
        ks = cw['ks']
        rh = X[ks, :2]
        nh = np.linalg.norm(rh, axis=1)
        a = np.zeros((len(ks), 7))
        a[:, :2] = cw['tg'] * rh / np.maximum(nh, 1e-12)[:, None]
        a[:, 2] = -1.0
        out.update(ks=ks, a=a, marge=-(cw['tg'] * nh - (X[ks, 2] - cw['z0'])), tg=cw['tg'], z0=cw['z0'],
                   eps_c=cs['eps_cone_total'] / len(ks), q_c=norm.ppf(1 - cs['eps_cone_total'] / len(ks)))
    T = np.exp(X[:-1, 6])[:, None] * W[:, :3] * L
    nT = np.linalg.norm(T, axis=1)
    out.update(t=T / np.maximum(nT, 1e-12)[:, None], nT=nT, T_lim=m.lander.T_max - nT,
               direction=nT >= cs['seuil_direction'] * m.lander.T_max, eps_u=cs['eps_poussee'],
               q_u=norm.ppf(1 - cs['eps_poussee']), chi=np.sqrt(chi2.ppf(1 - cs['eps_poussee'], 3)))
    return out


def ecarts_types(pr, S, K, L):
    """Écarts-types prédits par des covariances S (N+1, 7, 7) et des gains K (loi T = T_plan + K dx) :
    sigma_c (fenêtre du cône, km) de a' dx, et sigma_T (N,) de la correction de poussée (N) le long de t_k
    (directionnel) ou sqrt(lambda_max) (norme). Renvoie aussi les marges nécessaires q_c sigma_c (km) et
    q_u sigma_T ou chi sqrt(lambda_max) (N)."""
    sc = np.array([np.sqrt(a @ S[k] @ a) for a, k in zip(pr.get('a', []), pr['ks'])])
    sT, bT = np.empty(len(K)), np.empty(len(K))
    for k in range(len(K)):
        C = L ** 2 * K[k] @ S[k] @ K[k].T                       # covariance de dT (N^2)
        if pr['direction'][k]:
            sT[k] = np.sqrt(max(pr['t'][k] @ C @ pr['t'][k], 0.0)); bT[k] = pr['q_u'] * sT[k]
        else:
            sT[k] = np.sqrt(max(np.linalg.eigvalsh(C).max(), 0.0)); bT[k] = pr['chi'] * sT[k]
    return dict(sigma_c=sc, sigma_T=sT, besoin_c=pr.get('q_c', 0.0) * sc, besoin_T=bT)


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


def ccsoc(m, t, X, W, S0, Sf, Wp=None, A=None, B=None, K_ref=None, proba=None, verbose=True):
    """Résout le SDP. A, B : modèle d'écart (lqr.modele_ecart, recalculé si absent). K_ref : gains d'une loi de
    référence (convention T = T_plan + K dx ; ex. -K_lqr) dont les écarts-types propagés servent d'échelles D_k
    (sinon D = sqrt(diag(S_0)) partout). proba : donnees_proba(...) pour ajouter les contraintes en probabilité
    (étape B), linéaires en S_k et Y_k :
        cône      q_c^2 a_k' S_k a_k <= m_k^2
        poussée   q_u^2 t_k' Y_k t_k <= T_lim,k^2   (directionnel)   ou   Y_k <= (T_lim,k / chi)^2 I   (norme)
    (Y_k est la covariance de dT en N^2 dans l'espace normalisé : dT~ en N.) Lève SDPInfaisable. Renvoie un dict :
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
    if proba is not None:
        for a, k, mk in zip(proba.get('a', []), proba['ks'], proba.get('marge', [])):
            at = Dm[k] @ a                                    # a' S a = a~' S~ a~  (km^2)
            cons += [proba['q_c'] ** 2 * (at @ S[k] @ at) <= max(mk, 0.0) ** 2]
        for k in range(N):
            tl = max(proba['T_lim'][k], 0.0)
            if proba['direction'][k]:
                th = proba['t'][k]
                cons += [proba['q_u'] ** 2 * (th @ Y[k] @ th) <= tl ** 2]
            else:
                cons += [_sym((tl / proba['chi']) ** 2 * np.eye(3) - Y[k]) >> 0]
    cout = sum(cp.trace(y) for y in Y)
    pt = float(config.CCSOC['poids_trace_sigma'])
    if pt > 0:                                         # rend la relaxation serrée (S_k minimale pour des gains donnés)
        cout = cout + pt * sum(cp.trace(sk) for sk in S[1:])
    pb = cp.Problem(cp.Minimize(cout), cons)
    sv = solveur()
    tic = time.time()
    pb.solve(solver=sv)
    duree = time.time() - tic
    if pb.status not in ('optimal', 'optimal_inaccurate'):
        raise SDPInfaisable('CCSOC : SDP %s (solveur %s)%s' % (pb.status, sv, '' if proba is not None else
                            '. S_f trop petite pour la dispersion initiale ? (ccsoc.sigma_f)'))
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
    out = dict(K=K, S=np.array([Dm[k] @ St[k] @ Dm[k] for k in range(N + 1)]), Y=np.array([y.value for y in Y]),
               A=A, B=B, Wp=Wp, relaxation=relax,
               statut=pb.status, cout=float(sum(np.trace(y.value) for y in Y)), solveur=sv, duree_s=duree, residus=res)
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


def besoins_sdp(pr, r):
    """Marges nécessaires d'après le SDP (S_k et Y_k, conservatifs si la relaxation n'est pas serrée) :
    cône q_c sqrt(a' S a) (km, fenêtre), poussée q_u sqrt(t' Y t) ou chi sqrt(lambda_max(Y)) (N)."""
    bc = np.array([pr['q_c'] * np.sqrt(max(a @ r['S'][k] @ a, 0.0)) for a, k in zip(pr.get('a', []), pr['ks'])])
    bT = np.array([pr['q_u'] * np.sqrt(max(pr['t'][k] @ Y @ pr['t'][k], 0.0)) if pr['direction'][k] else
                   pr['chi'] * np.sqrt(max(np.linalg.eigvalsh(Y).max(), 0.0)) for k, Y in enumerate(r['Y'])])
    return bc, bT


def boucle_marges(m, xi, t, S0, Sf, b_c, b_T, verbose=True):
    """Boucle sur les marges du nominal (étape B) : SCvx(b) -> modèle d'écart, W_k (Gates) -> SDP avec contraintes en
    probabilité -> b <- facteur x besoin du SDP, jusqu'à max|db_c| < tol_cone_m et max|db_T| < tol_poussee_N, ou
    ccsoc.marges.itmax itérations. SDP infaisable : relancé sans les contraintes en probabilité ; s'il passe, ce sont
    les marges qui manquent (b x facteur_infaisable, signalé), sinon S_f est inatteignable (arrêt).
    b_c (N+1,) m, b_T (N,) N : marges initiales. Renvoie dict : s (SCvx), r (SDP), pr, b_c, b_T (celles du nominal s),
    historique (une ligne par itération), converge."""
    from autonomy.guidage.scvx import scvx
    from autonomy.guidage.lqr import gains
    mg, N, L = config.CCSOC['marges'], len(t) - 1, m.L
    b_c, b_T = np.array(b_c, float), np.array(b_T, float)
    hist, conv, fin = [], False, None
    if verbose:
        print(' it   max b_c   max b_T   masse finale   SCvx        SDP        coût (N^2)   max|db_c|  max|db_T|  note')
        print('        m         N          kg')
    for it in range(int(mg['itmax'])):
        # SCvx repart de la référence initiale à chaque itération : depuis le nominal précédent, il s'arrête sur
        # boucle.tol_dx avant d'avoir repris la poussée libérée par une marge plus petite (marge réelle > b_T)
        s = scvx(m, xi, t, verbose=False, marges=dict(b_cone=b_c / 1e3, b_T=b_T))
        X, W = s['X'], s['W']
        A, B = modele_ecart(m, t, X, W)
        Wp = bruit_total(m, X, W, B)
        K_ref = -gains(m, t, X, W)[0]
        pr = donnees_proba(m, X, W)
        ligne = dict(it=it, b_c_max=b_c.max(), b_T_max=b_T.max(), masse_finale=np.exp(X[-1, 6]), scvx=s['statut'])
        try:
            r = ccsoc(m, t, X, W, S0, Sf, Wp=Wp, A=A, B=B, K_ref=K_ref, proba=pr, verbose=False)
        except SDPInfaisable:
            try:
                ccsoc(m, t, X, W, S0, Sf, Wp=Wp, A=A, B=B, K_ref=K_ref, verbose=False)
            except SDPInfaisable:
                raise SDPInfaisable('boucle sur les marges, itération %d : SDP infaisable même sans les contraintes '
                                    'en probabilité : S_f inatteignable sur ce nominal (ccsoc.sigma_f)' % it)
            ligne.update(sdp='infaisable', cout=np.nan, db_c=np.nan, db_T=np.nan,
                         note='contraintes en proba infaisables : b x %g' % mg['facteur_infaisable'])
            hist.append(ligne)
            if verbose:
                print('%3d %9.3f %9.3f %12.3f   %-10s  %-10s %10s %10s %10s  %s' % (it, ligne['b_c_max'], ligne['b_T_max'],
                      ligne['masse_finale'], s['statut'][:10], 'infaisable', '-', '-', '-', ligne['note']))
            b_c, b_T = b_c * mg['facteur_infaisable'], b_T * mg['facteur_infaisable']
            continue
        bc, bT = besoins_sdp(pr, r)
        nb_c = np.zeros(N + 1)
        nb_c[pr['ks']] = mg['facteur'] * bc * 1e3                   # km -> m
        nb_T = mg['facteur'] * bT
        db_c, db_T = np.abs(nb_c - b_c).max(), np.abs(nb_T - b_T).max()
        ligne.update(sdp=r['statut'], cout=r['cout'], db_c=db_c, db_T=db_T, note='')
        hist.append(ligne)
        fin = dict(s=s, r=r, pr=pr, b_c=b_c.copy(), b_T=b_T.copy(), Wp=Wp, K_ref=K_ref)
        if verbose:
            print('%3d %9.3f %9.3f %12.3f   %-10s  %-10s %10.4g %10.3g %10.3g' % (it, ligne['b_c_max'], ligne['b_T_max'],
                  ligne['masse_finale'], s['statut'][:10], r['statut'][:10], r['cout'], db_c, db_T))
        if db_c < mg['tol_cone_m'] and db_T < mg['tol_poussee_N']:
            conv = True
            break
        b_c, b_T = nb_c, nb_T
    if fin is None:
        raise SDPInfaisable('boucle sur les marges : aucun SDP faisable en %d itérations' % mg['itmax'])
    if verbose:
        print('boucle sur les marges : %s en %d itérations' % ('convergée' if conv else 'NON convergée', len(hist)))
    fin.update(historique=hist, converge=conv)
    return fin

