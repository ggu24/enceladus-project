"""Bloc 2 : le sous-problème convexe (SOCP) d'une itération du SCvx.

SOCP = « Second-Order Cone Program » (problème d'optimisation convexe avec contraintes de normes, résolu par cvxpy) ;
SCvx = « Successive Convexification » (boucle qui résout un SOCP par itération, voir scvx.py).

Autour d'une référence (Xb, Wb) et de sa linéarisation (A, B, c) [discretisation.py], on cherche (X, W, nu) :

    min   -100 (z_N - z_0) + lambda * sum_k ||nu_k||_1
    s.c.  x_0 = x_i
          x_{k+1} = A_k x_k + B_k w_k + c_k + S_x nu_k               (dynamique linéarisée + commande virtuelle)
          ||u_k|| <= sigma_k                                          (relaxation sans perte)
          sigma_k <= T_max e^{-zb_k} (1 - (z_k - zb_k))               (poussée max, linéarisée : conservative)
          sigma_k >= T_min e^{-zb_k} (1 - d + d^2 / 2), d = z_k - zb_k (poussée min, si T_min > 0 : convexe)
          z_k >= ln m_dry
          z_N >= ln m_dry + dv / (Isp g0)          (si design.waypoint.actif : ergols du segment vertical)
          h(rb_k) + n_k . (r_k - rb_k) >= h_plancher   (k >= 1)       (altitude linéarisée : conservative)
          x_N[:6] = x_but                                    (config.x_but() : waypoint, ou section arrivee)
          ||(x_k - xb_k) / S_x||_inf <= Delta                         (région de confiance)
          tan(a) ||(r1, r2)_k|| - r3_k <= s_k, s_k >= 0   (k >= N - n_c) (cône d'approche, si cone.actif ;
                                                                      + lambda * sum s_k dans le coût)
          tan(a') ||(r1, r2)_k|| - (r3_k - h_w) + b_c,k <= s'_k  (k >= N - n_c') (cône au waypoint, si
                                                    design.waypoint.cone.actif ; b_c : marges CCSOC, sinon 0)
          (marges données : sigma_k <= (T_max - b_T,k) ... au lieu de (1 - marge_poussee) T_max)

Mise à l'échelle : on résout sur des variables réduites (x / S_x, u / S_U) pour que le solveur voie des nombres d'ordre 1.
S_x peut varier d'un nœud à l'autre (argument sx (N+1, 7), vol complet) ; nu_k est réduit par S_x du nœud k+1.
CCSOC = « Chance-Constrained Successive Convexification » (ccsoc.py) : son étape B fournit les marges b_cone, b_T.

Fonctions principales : sous_probleme (+ verifier_solution), appelées à chaque itération par scvx.scvx ;
cones / violation_cone / cones_respectes servent aussi à scvx.py, aux tests et à analyse/monte_carlo.py.
"""
import numpy as np
import cvxpy as cp
from autonomy import config
from autonomy.guidage.segment_vertical import z_min_final

# échelles SX, SU, poids LAMBDA et POIDS_ERGOLS, solveur : autonomy/config/autonomy.yaml, section scvx


class SousProblemeError(RuntimeError):
    """Le SOCP n'a pas de solution (le message dit pourquoi, quand on le sait).

    Levée par verifier_solution quand sous_probleme renvoie un statut d'échec ; le message contient le statut du
    solveur et le texte de diagnostic().
    """


def noeuds_cone(N):
    """Indices des nœuds soumis au cône d'approche du site (vide si cone.actif est faux).

    Ce sont les config.CONE['noeuds'] derniers nœuds avant N (jamais le nœud 0, jamais le nœud N lui-même).

    Entrées :
        N : nombre d'intervalles de la grille (la grille a N+1 nœuds)
    Sortie :
        tableau d'entiers (n_c,) des indices k concernés ; tableau vide si le cône du site est désactivé
    """
    if not config.CONE['actif']:
        return np.arange(0)
    return np.arange(max(1, N - int(config.CONE['noeuds'])), N)


def cones(N, marges=None):
    """Liste les cônes d'approche actifs et leurs paramètres, pour les mettre en contrainte ou mesurer leur violation.

    Chaque cône :  tan(angle) ||(r1, r2)|| - (r3 - z_sommet) <= -b_k  sur ses nœuds.
      site     : section cone, sommet au site (z_sommet = 0), b = 0 ;
      waypoint : design.waypoint.cone (si le waypoint est actif), sommet au waypoint (z_sommet = h_w),
                 b_k = marges['b_cone'][k] (km, CCSOC étape B) ou 0.

    Entrées :
        N      : nombre d'intervalles de la grille (N+1 nœuds)
        marges : dict(b_cone (N+1,) km, b_T (N,) N) du CCSOC étape B, ou None (marges de cône nulles)
    Sortie :
        liste (0, 1 ou 2 éléments) de dicts : nom ('site' ou 'waypoint'), ks (nœuds), tg = tan(angle), angle_deg,
        z0 (altitude du sommet, km), b (marge, km, une valeur par nœud de ks), tol_m (tolérance de violation, m)
    """
    out = []
    # cône du site : sommet au site d'atterrissage, sans marge
    if config.CONE['actif']:
        ks = noeuds_cone(N)
        out.append(dict(nom='site', ks=ks, tg=np.tan(np.radians(config.CONE['angle_deg'])),
                        angle_deg=config.CONE['angle_deg'], z0=0.0, b=np.zeros(len(ks)), tol_m=config.CONE['tol_m']))
    # cône du waypoint : sommet à h_w au-dessus du site, éventuellement resserré par les marges CCSOC
    wp = config.DESIGN['waypoint']
    c = wp['cone']
    if wp['actif'] and c['actif']:
        ks = np.arange(max(1, N - int(c['noeuds'])), N)
        b = np.asarray(marges['b_cone'], float)[ks] if marges is not None else np.zeros(len(ks))
        out.append(dict(nom='waypoint', ks=ks, tg=np.tan(np.radians(c['angle_deg'])), angle_deg=c['angle_deg'],
                        z0=wp['h_w_m'] / 1e3, b=b, tol_m=c['tol_m']))
    return out


def violations_cones(X, marges=None):
    """Mesure, cône par cône, de combien la trajectoire X sort de chaque cône d'approche actif.

    violation = max(0, tan(a) ||(r1, r2)|| - (r3 - z_sommet) + b)   (b : marge du nominal, 0 hors CCSOC étape B).

    Entrées :
        X      : états aux nœuds (N+1, 7) (positions en km, repère du site)
        marges : dict(b_cone (N+1,) km, b_T (N,) N) du CCSOC étape B, ou None (b = 0)
    Sortie :
        dict {nom du cône : violation (km, >= 0) à chacun de ses nœuds, tableau (len(ks),)} ; vide si aucun cône actif
    """
    return {c['nom']: np.maximum(0.0, c['tg'] * np.linalg.norm(X[c['ks'], :2], axis=1) - (X[c['ks'], 2] - c['z0'])
                                 + c['b'])
            for c in cones(len(X) - 1, marges)}


def violation_cone(X, marges=None):
    """Violations de tous les cônes actifs, mises bout à bout (km, >= 0).

    Entrées :
        X      : états aux nœuds (N+1, 7)
        marges : dict(b_cone, b_T) du CCSOC étape B, ou None
    Sortie :
        tableau 1D (km, >= 0) concaténant les violations de chaque cône ; tableau vide si aucun cône actif
        (d'où les .max(initial=0.0) chez les appelants)
    """
    v = list(violations_cones(X, marges).values())
    return np.concatenate(v) if v else np.zeros(0)


def cones_respectes(X, L, marges=None):
    """Chaque cône actif (avec ses marges) est-il violé de moins que sa tolérance tol_m ?

    Sert de critère d'arrêt dans scvx (et de vérification dans les tests / le Monte Carlo).

    Entrées :
        X      : états aux nœuds (N+1, 7)
        L      : m par unité de longueur du modèle (m.L = 1000) : convertit la violation km -> m
        marges : dict(b_cone, b_T) du CCSOC étape B, ou None
    Sortie :
        bool : True si toutes les violations sont < tol_m (m) de leur cône (True aussi s'il n'y a aucun cône actif)
    """
    tol = {c['nom']: c['tol_m'] for c in cones(len(X) - 1, marges)}
    return all(v.max(initial=0.0) * L < tol[n] for n, v in violations_cones(X, marges).items())


def altitude_lin(m, rb):
    """Altitude h(rb) (km) et verticale locale n = grad h (repère du site) au point de référence rb.

    Sert à linéariser la contrainte d'altitude minimale : h(r) ~ h(rb) + n . (r - rb) (Encelade supposée sphérique
    de rayon m.R).

    Entrées :
        m  : modèle de dynamique (EnceladusDescent, config.modele()) : fournit r_site, C (rotation site -> synodique),
             R (rayon d'Encelade) et L
        rb : position de référence (3,), km, repère du site
    Sortie :
        (h, n) : h altitude au-dessus de la sphère (km, float) ; n vecteur unitaire (3,) = gradient de h, repère du site
    """
    rho = m.r_site / m.L + m.C @ rb                 # position vue du centre d'Encelade, axes synodiques
    n_rho = np.linalg.norm(rho)
    return n_rho - m.R / m.L, m.C.T @ rho / n_rho


def diagnostic(m, x_init, Xb, Delta, x_but=None, sx=None):
    """Cherche pourquoi le SOCP est infaisable et l'explique en clair (texte joint au message d'erreur).

    Causes évidentes d'infaisabilité, en clair. Les contraintes « dures » (départ, arrivée, masse sèche)
    doivent rester à moins de Delta de la référence : nu ne peut rien contre la région de confiance.

    Entrées :
        m      : modèle de dynamique (EnceladusDescent, config.modele())
        x_init : état initial imposé (7,) = [r (km), v (km/s), z = ln m]
        Xb     : référence (N+1, 7)
        Delta  : rayon de la région de confiance (en unités réduites par sx)
        x_but  : état visé (6,) au dernier nœud ; None : prend config.x_but()
        sx     : échelles d'état (7,) ou (N+1, 7) ; None : prend config.SCVX['sx']
    Sortie :
        str : les causes trouvées séparées par « ; » (ou un message « pas de cause évidente » avec des pistes)
    """
    SX = np.broadcast_to(np.asarray(config.SCVX['sx'] if sx is None else sx, float), Xb.shape)
    x_but = config.x_but() if x_but is None else np.asarray(x_but, float)
    L, causes = m.L, []
    # départ : x_0 = x_init doit être dans la région de confiance autour de Xb[0]
    e = np.abs((x_init - Xb[0]) / SX[0]).max()
    if e > Delta:
        causes.append('départ : la référence ne commence pas en x_init (écart réduit %.2f > Delta = %g)' % (e, Delta))
    # arrivée : x_N = x_but doit être dans la région de confiance autour de Xb[-1]
    e = np.abs((x_but - Xb[-1, :6]) / SX[-1, :6]).max()
    if e > Delta:
        causes.append('arrivée : la référence finit à %.2f km et %.1f m/s du but (écart réduit %.2f > Delta = %g)'
                      % (np.linalg.norm(Xb[-1, :3] - x_but[:3]), np.linalg.norm(Xb[-1, 3:6] - x_but[3:6]) * L, e, Delta))
    # masse sèche : au nœud où la référence est la plus légère, remonter à ln m_dry doit tenir dans Delta
    z_dry = np.log(m.lander.m_dry)
    k = int(np.argmin(Xb[:, 6]))
    if (z_dry - Xb[k, 6]) / SX[k, 6] > Delta:
        causes.append('masse : la référence descend à %.0f kg (nœud %d), sous la masse sèche %.0f kg, '
                      'écart ln %.2f > Delta = %g. Réduire scvx.m_brulee (ergols disponibles : %.0f kg)'
                      % (np.exp(Xb[k, 6]), k, m.lander.m_dry, z_dry - Xb[k, 6], Delta,
                         np.exp(x_init[6]) - m.lander.m_dry))
    # masse finale : idem avec la borne z_min_final (masse sèche + ergols du segment vertical)
    k = len(Xb) - 1
    if (z_min_final(m) - Xb[k, 6]) / SX[k, 6] > Delta:
        causes.append('masse finale : la référence finit à %.1f kg, il faut au moins %.1f kg (masse sèche + segment '
                      'vertical) ; réduire scvx.m_brulee' % (np.exp(Xb[k, 6]), np.exp(z_min_final(m))))
    # rien d'évident : proposer des pistes
    if not causes:
        causes.append('pas de cause évidente : Delta trop petit pour la référence, T_max trop faible pour freiner '
                      'en t_b, ou pas assez d\'ergols (essayer un Delta plus grand pour voir)')
    return ' ; '.join(causes)


def verifier_solution(r):
    """Renvoie r si le SOCP est résolu, sinon lève SousProblemeError avec le diagnostic.

    Entrées :
        r : dict renvoyé par sous_probleme
    Sortie :
        le même dict r s'il contient la solution (clé 'X')
    Lève SousProblemeError (statut + diagnostic) si le solveur n'a pas trouvé de solution.
    """
    if 'X' not in r:
        raise SousProblemeError('SOCP %s. %s' % (r['statut'], r.get('diagnostic', '')))
    return r


def sous_probleme(m, x_init, Xb, Wb, A, B, c, Delta, h_plancher=0.0, x_but=None, lam=None, marges=None, sx=None):
    """Construit et résout le SOCP d'une itération SCvx : le meilleur plan proche de la référence (Xb, Wb).

    Le problème résolu est celui décrit en tête de module (coût ergols + pénalités, dynamique linéarisée,
    poussée, masse, altitude, arrivée, région de confiance, cônes).

    Entrées :
        m          : modèle de dynamique (EnceladusDescent, config.modele())
        x_init     : état initial imposé (7,) = [r (3, km), v (3, km/s), z = ln m], repère du site
        Xb         : états de référence (N+1, 7)
        Wb         : commandes de référence (N, 4) = [u (3, km/s²), sigma]
        A, B, c    : dynamique linéarisée autour de (Xb, Wb), x_{k+1} = A_k x_k + B_k w_k + c_k ;
                     A (N, 7, 7), B (N, 7, 4), c (N, 7) (sortie de discretisation.discretise)
        Delta      : rayon de la région de confiance (unités réduites par sx), > 0
        h_plancher : altitude minimale imposée aux nœuds k >= 1 (km) ; 0 par défaut (ne pas passer sous la surface)
        x_but      : état visé (6,) au dernier nœud ; None : prend config.x_but() (waypoint ou section arrivee)
        lam        : poids lambda des pénalités (nu et violation des cônes) ; None : prend config.SCVX['lambda']
        marges     : dict(b_cone (N+1,) km, b_T (N,) N) du CCSOC étape B ; None : plafond de poussée
                     (1 - scvx.marge_poussee) T_max et marges de cône nulles
        sx         : échelles d'état (7,) ou (N+1, 7) ; None : prend config.SCVX['sx']
    Sortie :
        dict, si le solveur réussit : statut ('optimal' ou 'optimal_inaccurate'), X (N+1, 7), W (N, 4),
        nu (N, 7, commande virtuelle réduite par sx), nu_max (max |nu|), cout_predit (valeur optimale du SOCP,
        notée L dans scvx.py), cone_m (violation max des cônes, m).
        En cas d'échec, seulement statut et diagnostic (verifier_solution(r) lève alors une erreur explicite).
    Lève ValueError si les tailles de Xb, Wb, A, B, c sont incohérentes ou si Delta <= 0.
    """
    # 1. paramètres (échelles, poids) et vérification des entrées
    SU = float(config.SCVX['su'])
    SX = np.broadcast_to(np.asarray(config.SCVX['sx'] if sx is None else sx, float), (len(Xb), 7))  # par nœud
    POIDS_ERGOLS = float(config.SCVX['poids_ergols'])
    lam = float(config.SCVX['lambda']) if lam is None else lam
    N = len(Wb)
    if not (len(Xb) == N + 1 and len(A) == len(B) == len(c) == N):
        raise ValueError('tailles incohérentes : Xb %d, Wb %d, A %d, B %d, c %d (il faut N+1, N, N, N, N)'
                         % (len(Xb), N, len(A), len(B), len(c)))
    if Delta <= 0:
        raise ValueError('Delta doit être > 0 (reçu %g)' % Delta)
    x_but = config.x_but() if x_but is None else np.asarray(x_but, float)
    # 2. bornes de poussée par nœud, converties en unités du modèle (N -> N / L)
    if marges is None:                              # plafond de poussée par nœud (unités du modèle)
        T_max = np.full(N, (1 - config.SCVX['marge_poussee']) * m.lander.T_max / m.L)
    else:                                           # CCSOC étape B : T_max - b_T,k (remplace marge_poussee)
        T_max = (m.lander.T_max - np.asarray(marges['b_T'], float)) / m.L
    T_min = m.lander.T_min / m.L

    # 3. variables d'optimisation, en unités réduites (ordre 1 pour le solveur), et leurs versions physiques X, U, S
    Xs = cp.Variable((N + 1, 7))                    # état réduit
    Us = cp.Variable((N, 3))                        # u réduit
    Ss = cp.Variable(N)                             # sigma réduit
    nu = cp.Variable((N, 7))                        # commande virtuelle (réduite)
    X = cp.multiply(Xs, SX)
    U, S = Us * SU, Ss * SU

    # 4. contraintes nœud par nœud : départ, dynamique linéarisée + nu, ||u|| <= sigma, poussée max/min, altitude
    cons = [X[0] == x_init]
    for k in range(N):
        zb = Xb[k, 6]
        # dynamique linéarisée + nu ; ||u|| <= sigma (relaxation) ; poussée max sigma <= T_max / m,
        # avec 1/m = e^{-z} remplacé par sa tangente en zb (toujours en dessous : conservatif)
        cons += [X[k + 1] == A[k] @ X[k] + B[k] @ cp.hstack([U[k], S[k]]) + c[k] + cp.multiply(SX[k + 1], nu[k]),
                 cp.norm(Us[k]) <= Ss[k],
                 S[k] <= T_max[k] * np.exp(-zb) * (1 - (X[k, 6] - zb))]
        # poussée min : développement de e^{-z} à l'ordre 2 (convexe, donc contrainte >= admissible en SOCP)
        if T_min > 0:
            d = X[k, 6] - zb
            cons += [S[k] >= T_min * np.exp(-zb) * (1 - d + cp.square(d) / 2)]
        # altitude minimale linéarisée (pas au nœud 0, fixé par x_init)
        if k >= 1:
            hb, n = altitude_lin(m, Xb[k, :3])
            if hb >= 0:                             # référence sous la surface : contrainte relâchée à cette itération
                cons += [hb + n @ (X[k, :3] - Xb[k, :3]) >= h_plancher]
    # 5. contraintes globales : masse sèche, masse finale (segment vertical), arrivée au but, région de confiance
    cons += [X[:, 6] >= np.log(m.lander.m_dry),
             X[N, 6] >= z_min_final(m),
             X[N, :6] == x_but,
            cp.max(cp.abs(Xs - Xb / SX)) <= Delta]    # vrai max élément par élément

    # 6. coût : maximiser la masse finale (moins d'ergols) + pénalité lambda sur la commande virtuelle
    cout = -POIDS_ERGOLS * (X[N, 6] - x_init[6]) + lam * cp.sum(cp.abs(nu))
    # 7. cônes d'approche en contrainte « molle » : variable d'écart s_cone >= 0 pénalisée dans le coût
    for cn in cones(N, marges):                     # cônes d'approche, avec marge de violation pénalisée
        if len(cn['ks']):
            s_cone = cp.Variable(len(cn['ks']), nonneg=True)    # km
            cons += [cn['tg'] * cp.norm(X[k, :2]) - (X[k, 2] - cn['z0']) + cn['b'][i] <= s_cone[i]
                     for i, k in enumerate(cn['ks'])]
            cout = cout + lam * cp.sum(s_cone)
    # 8. résolution ; en cas d'échec, on renvoie le statut et un diagnostic au lieu de lever tout de suite
    pb = cp.Problem(cp.Minimize(cout), cons)
    try:
        pb.solve(solver=config.SCVX['solveur'])
    except cp.SolverError as e:
        return dict(statut='erreur solveur', diagnostic='%s (solveur %s installé ? voir cvxpy.installed_solvers())'
                    % (e, config.SCVX['solveur']))
    if pb.status not in ('optimal', 'optimal_inaccurate'):
        return dict(statut=pb.status, diagnostic=diagnostic(m, x_init, Xb, Delta, x_but, sx))
    # 9. solution : états et commandes en unités physiques du modèle
    return dict(statut=pb.status, X=X.value, W=np.c_[U.value, S.value], nu=nu.value,
                nu_max=float(np.abs(nu.value).max()), cout_predit=float(pb.value),
                cone_m=float(violation_cone(X.value, marges).max(initial=0.0) * m.L))
