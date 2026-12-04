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


def _fenetre(N, n):
    """Nœuds N - n .. N - 1 (jamais le nœud 0) : la fenêtre où un cône s'applique."""
    return np.arange(max(1, N - int(n)), N)


def cones(N, marges=None):
    """Cônes actifs. Chacun impose, sur ses nœuds ks :
        g_k = tan(angle) ||(r1, r2)_k|| - (r3_k - z0) + b_k <= 0     (km)
    site     : section cone, sommet au site (z0 = 0), b = 0 ;
    waypoint : design.waypoint.cone, sommet au waypoint (z0 = h_w), b = marges['b_cone'] (CCSOC étape B) ou 0."""
    out = []
    cs = config.CONE
    if cs['actif']:
        ks = _fenetre(N, cs['noeuds'])
        out.append(dict(nom='site', ks=ks, tg=np.tan(np.radians(cs['angle_deg'])), angle_deg=cs['angle_deg'],
                        z0=0.0, b=np.zeros(len(ks)), tol_m=cs['tol_m']))
    wp = config.DESIGN['waypoint']
    cw = wp['cone']
    if wp['actif'] and cw['actif']:
        ks = _fenetre(N, cw['noeuds'])

        if marges is None:
            b = np.zeros(len(ks))          # pas de CCSOC : cône sans marge
        else:
            b = marges['b_cone'][ks]       # b_cone a N+1 valeurs (une par nœud) ; on garde celles de la fenêtre

        out.append({
            'nom': 'waypoint',
            'ks': ks,                                     # nœuds concernés
            'tg': np.tan(np.radians(cw['angle_deg'])),    # pente du cône
            'angle_deg': cw['angle_deg'],                 # pour les figures
            'z0': wp['h_w_m'] / 1e3,                      # sommet = waypoint (km)
            'b': b,                                       # marges, b[i] <-> nœud ks[i] (km)
            'tol_m': cw['tol_m'],                         # tolérance de convergence (m)
        })
    return out


def violation(cone, X):
    """max(0, g_k) aux nœuds du cône (km), un élément par nœud de cone['ks'].
    g_k = tg ||(r1, r2)_k|| - (r3_k - z0) + b_k"""
    # on verifie que l'expression est bien inférieure à 0 pour la référence (Xb) : sinon le cône est violé dès le départ
    r = X[cone['ks'], :3]                              # positions aux nœuds du cône (km)
    distance_axe = np.linalg.norm(r[:, :2], axis=1)    # ||(r1, r2)|| : distance à l'axe vertical
    hauteur = r[:, 2] - cone['z0']                     # hauteur au-dessus du sommet
    g = cone['tg'] * distance_axe - hauteur + cone['b']
    return np.maximum(g, 0.0)                          # 0 si le cône est respecté


def violations_concatenees(X, marges=None):
    """Les violations de tous les cônes actifs, mises bout à bout (km) : ce que J pénalise."""
    N = len(X) - 1
    morceaux = [violation(cone, X) for cone in cones(N, marges)]
    if len(morceaux) == 0:                             # aucun cône actif
        return np.zeros(0)
    return np.concatenate(morceaux)


def cones_respectes(X, L, marges=None):
    """True si chaque cône actif est violé de moins que sa tolérance tol_m (m)."""
    N = len(X) - 1
    for cone in cones(N, marges):
        pire_m = violation(cone, X).max(initial=0.0) * L     # pire violation du cône (km -> m)
        if pire_m >= cone['tol_m']:
            return False
    return True


def altitude_et_verticale(m, r):
    """Altitude au-dessus de la sphère de rayon R (PAS au-dessus du site, qui est à +10 m) et verticale locale,
    au point r (repère du site, km).
        rho = r_site + C r              position depuis le centre d'Encelade (axes synodiques)
        h   = ||rho|| - R
        verticale = grad_r h = C^T rho / ||rho||      (unitaire, repère du site)"""
    rho = m.r_site / m.L + m.C @ r
    distance_centre = np.linalg.norm(rho)
    h = distance_centre - m.R / m.L
    verticale = m.C.T @ (rho / distance_centre)
    return h, verticale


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
    """(ta docstring de b656ccc, inchangée)"""
    # 1. tailles
    N = len(Wb)                                         # nombre d'intervalles
    if not (len(Xb) == N + 1 and len(A) == len(B) == len(c) == N):
        raise ValueError('tailles incohérentes : Xb %d, Wb %d, A %d, B %d, c %d (il faut N+1, N, N, N, N)'
                         % (len(Xb), N, len(A), len(B), len(c)))
    if Delta <= 0:
        raise ValueError('Delta doit être > 0 (reçu %g)' % Delta)

    

    # 2. paramètres (config si non fournis)
    echelle_x = np.broadcast_to(np.asarray(config.SCVX['sx'] if sx is None else sx, float), (N + 1, 7))  # par nœud
    echelle_w = float(config.SCVX['su'])                # km/s^2, pour (u, sigma)
    poids_ergols = float(config.SCVX['poids_ergols'])
    if lam is None:
        lam = float(config.SCVX['lambda'])              # pénalité exacte, sur nu ET sur les écarts aux cônes
    x_but = config.x_but() if x_but is None else np.asarray(x_but, float)
    # plafond de poussée du NOMINAL, par nœud, en unités du modèle (N / L)
    if marges is None:
        T_plafond = np.full(N, (1 - config.SCVX['marge_poussee']) * m.lander.T_max / m.L)  # beta réservé au retour d'état
    else:
        T_plafond = (m.lander.T_max - marges['b_T']) / m.L                                 # CCSOC étape B (remplace beta)
    T_min = m.lander.T_min / m.L



    # 3. variables réduites (ce que voit le solveur) -> grandeurs physiques (pour écrire les contraintes)
    Xr = cp.Variable((N + 1, 7))        # x / echelle_x
    Ur = cp.Variable((N, 3))            # u / echelle_w
    Sr = cp.Variable(N)                 # sigma / echelle_w
    nu = cp.Variable((N, 7))            # défaut de dynamique, réduit par echelle_x du nœud d'ARRIVÉE (k+1)
    X = cp.multiply(Xr, echelle_x)
    U = Ur * echelle_w
    S = Sr * echelle_w
    zb = Xb[:N, 6]                      # z de référence aux nœuds 0..N-1 (là où la poussée s'applique)
    dz = X[:N, 6] - zb                  # écart de z à la référence

    cons = []


    # 4. départ et dynamique linéarisée : x_{k+1} = A_k x_k + B_k w_k + c_k + echelle_x[k+1] * nu_k
    cons.append(X[0] == x_init)
    for k in range(N):
        w_k = cp.hstack([U[k], S[k]])
        cons.append(X[k + 1] == A[k] @ X[k] + B[k] @ w_k + c[k] + cp.multiply(echelle_x[k + 1], nu[k]))



    # 5. poussée, tous les nœuds d'un coup
    cons.append(cp.norm(Ur, 2, axis=1) <= Sr)                        # ||u_k|| <= sigma_k (relaxation sans perte)

    # sigma <= T_plafond / m = T_plafond e^{-z}, avec e^{-z} remplacé par sa tangente en zb (en dessous : conservatif)
    cons.append(S <= cp.multiply(T_plafond * np.exp(-zb), 1 - dz))

    # sigma >= T_min e^{-z}, ordre 2 en zb (convexe), ordre 2 puisque ca reste convexe 
    if T_min > 0:                                                     
        cons.append(S >= cp.multiply(T_min * np.exp(-zb), 1 - dz + cp.square(dz) / 2))



    # 6. sol linéarisé, nœuds 1..N-1 (0 et N sont fixés)
    for k in range(1, N):
        h_ref, verticale = altitude_et_verticale(m, Xb[k, :3])
        if h_ref >= 0:      # référence sous le sol : relâchée (le plan pourrait sortir de la région de confiance)
            cons.append(h_ref + verticale @ (X[k, :3] - Xb[k, :3]) >= h_plancher)



    # 7. masse et arrivée
    cons.append(X[:, 6] >= np.log(m.lander.m_dry))     # jamais sous la masse sèche
    cons.append(X[N, 6] >= z_min_final(m))              # + ergols du segment vertical si le waypoint est actif
    cons.append(X[N, :6] == x_but)                      # position et vitesse finales imposées



    # 8. région de confiance : max_{k,i} |x_{k,i} - xb_{k,i}| / echelle_x{k,i} <= Delta
    #    cp.max(cp.abs(.)) et PAS cp.norm(., 'inf') : sur une matrice, c'est le max des sommes de lignes
    cons.append(cp.max(cp.abs(Xr - Xb / echelle_x)) <= Delta)



    # 9. coût : ergols, -(z_N - z_0) = ln(m_0 / m_N), + pénalité exacte sur nu
    cout = -poids_ergols * (X[N, 6] - x_init[6]) + lam * cp.sum(cp.abs(nu))



    # 10. cônes souples : g_k <= ecart_k, ecart_k >= 0, lam * somme des écarts dans le coût
    for cone in cones(N, marges):
        ks = cone['ks']
        if len(ks) == 0:
            continue
        ecart = cp.Variable(len(ks), nonneg=True) # km
        g = cone['tg'] * cp.norm(X[ks, :2], 2, axis=1) - (X[ks, 2] - cone['z0']) + cone['b']
        cons.append(g <= ecart)
        cout = cout + lam * cp.sum(ecart)



    # 11. résolution ; en cas d'échec, statut + diagnostic au lieu de lever une erreur
    pb = cp.Problem(cp.Minimize(cout), cons)
    try:
        pb.solve(solver=config.SCVX['solveur'])
    except cp.SolverError as e:
        return dict(statut='erreur solveur', diagnostic='%s (solveur %s installé ? voir cvxpy.installed_solvers())'
                    % (e, config.SCVX['solveur']))
    if pb.status not in ('optimal', 'optimal_inaccurate'):
        return dict(statut=pb.status, diagnostic=diagnostic(m, x_init, Xb, Delta, x_but, sx))
    
    

    # 12. solution, en unités du modèle
    return dict(statut=pb.status, X=X.value, W=np.c_[U.value, S.value], nu=nu.value,
                nu_max=float(np.abs(nu.value).max()), cout_predit=float(pb.value),
                cone_m=float(violations_concatenees(X.value, marges).max(initial=0.0) * m.L))