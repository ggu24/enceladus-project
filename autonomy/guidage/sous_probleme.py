"""Bloc 2 : le sous-problème convexe (SOCP) d'une itération du SCvx.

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
"""
import numpy as np
import cvxpy as cp
from autonomy import config
from autonomy.guidage.segment_vertical import z_min_final

# échelles SX, SU, poids LAMBDA et POIDS_ERGOLS, solveur : autonomy/config/autonomy.yaml, section scvx


class SousProblemeError(RuntimeError):
    """Le SOCP n'a pas de solution (le message dit pourquoi, quand on le sait)."""


def noeuds_cone(N):
    """Indices des nœuds soumis au cône d'approche du site (vide si cone.actif est faux)."""
    if not config.CONE['actif']:
        return np.arange(0)
    return np.arange(max(1, N - int(config.CONE['noeuds'])), N)


def cones(N, marges=None):
    """Cônes d'approche actifs, chacun :  tan(angle) ||(r1, r2)|| - (r3 - z_sommet) <= -b_k  sur ses nœuds.
      site     : section cone, sommet au site (z_sommet = 0), b = 0 ;
      waypoint : design.waypoint.cone (si le waypoint est actif), sommet au waypoint (z_sommet = h_w),
                 b_k = marges['b_cone'][k] (km, CCSOC étape B) ou 0.
    Renvoie une liste de dicts : nom, ks (nœuds), tg = tan(angle), angle_deg, z0 (km), b (km, par nœud de ks), tol_m."""
    out = []
    if config.CONE['actif']:
        ks = noeuds_cone(N)
        out.append(dict(nom='site', ks=ks, tg=np.tan(np.radians(config.CONE['angle_deg'])),
                        angle_deg=config.CONE['angle_deg'], z0=0.0, b=np.zeros(len(ks)), tol_m=config.CONE['tol_m']))
    wp = config.DESIGN['waypoint']
    c = wp['cone']
    if wp['actif'] and c['actif']:
        ks = np.arange(max(1, N - int(c['noeuds'])), N)
        b = np.asarray(marges['b_cone'], float)[ks] if marges is not None else np.zeros(len(ks))
        out.append(dict(nom='waypoint', ks=ks, tg=np.tan(np.radians(c['angle_deg'])), angle_deg=c['angle_deg'],
                        z0=wp['h_w_m'] / 1e3, b=b, tol_m=c['tol_m']))
    return out


def violations_cones(X, marges=None):
    """{nom du cône : violation (km, >= 0) à chacun de ses nœuds}
    max(0, tan(a) ||(r1, r2)|| - (r3 - z_sommet) + b)   (b : marge du nominal, 0 hors CCSOC étape B)."""
    return {c['nom']: np.maximum(0.0, c['tg'] * np.linalg.norm(X[c['ks'], :2], axis=1) - (X[c['ks'], 2] - c['z0'])
                                 + c['b'])
            for c in cones(len(X) - 1, marges)}


def violation_cone(X, marges=None):
    """Violations de tous les cônes actifs, mises bout à bout (km, >= 0)."""
    v = list(violations_cones(X, marges).values())
    return np.concatenate(v) if v else np.zeros(0)


def cones_respectes(X, L, marges=None):
    """Chaque cône actif (avec ses marges) est-il violé de moins que sa tolérance tol_m ?"""
    tol = {c['nom']: c['tol_m'] for c in cones(len(X) - 1, marges)}
    return all(v.max(initial=0.0) * L < tol[n] for n, v in violations_cones(X, marges).items())


def altitude_lin(m, rb):
    """Altitude h(rb) (km) et verticale locale n = grad h (repère du site) au point de référence rb."""
    rho = m.r_site / m.L + m.C @ rb                 # position vue du centre d'Encelade, axes synodiques
    n_rho = np.linalg.norm(rho)
    return n_rho - m.R / m.L, m.C.T @ rho / n_rho 


def diagnostic(m, x_init, Xb, Delta, x_but=None, sx=None):
    """Causes évidentes d'infaisabilité, en clair. Les contraintes « dures » (départ, arrivée, masse sèche)
    doivent rester à moins de Delta de la référence : nu ne peut rien contre la région de confiance."""
    SX = np.broadcast_to(np.asarray(config.SCVX['sx'] if sx is None else sx, float), Xb.shape)
    x_but = config.x_but() if x_but is None else np.asarray(x_but, float)
    L, causes = m.L, []
    e = np.abs((x_init - Xb[0]) / SX[0]).max()
    if e > Delta:
        causes.append('départ : la référence ne commence pas en x_init (écart réduit %.2f > Delta = %g)' % (e, Delta))
    e = np.abs((x_but - Xb[-1, :6]) / SX[-1, :6]).max()
    if e > Delta:
        causes.append('arrivée : la référence finit à %.2f km et %.1f m/s du but (écart réduit %.2f > Delta = %g)'
                      % (np.linalg.norm(Xb[-1, :3] - x_but[:3]), np.linalg.norm(Xb[-1, 3:6] - x_but[3:6]) * L, e, Delta))
    z_dry = np.log(m.lander.m_dry)
    k = int(np.argmin(Xb[:, 6]))
    if (z_dry - Xb[k, 6]) / SX[k, 6] > Delta:
        causes.append('masse : la référence descend à %.0f kg (nœud %d), sous la masse sèche %.0f kg, '
                      'écart ln %.2f > Delta = %g. Réduire scvx.m_brulee (ergols disponibles : %.0f kg)'
                      % (np.exp(Xb[k, 6]), k, m.lander.m_dry, z_dry - Xb[k, 6], Delta,
                         np.exp(x_init[6]) - m.lander.m_dry))
    k = len(Xb) - 1
    if (z_min_final(m) - Xb[k, 6]) / SX[k, 6] > Delta:
        causes.append('masse finale : la référence finit à %.1f kg, il faut au moins %.1f kg (masse sèche + segment '
                      'vertical) ; réduire scvx.m_brulee' % (np.exp(Xb[k, 6]), np.exp(z_min_final(m))))
    if not causes:
        causes.append('pas de cause évidente : Delta trop petit pour la référence, T_max trop faible pour freiner '
                      'en t_b, ou pas assez d\'ergols (essayer un Delta plus grand pour voir)')
    return ' ; '.join(causes)


def verifier_solution(r):
    """Renvoie r si le SOCP est résolu, sinon lève SousProblemeError avec le diagnostic."""
    if 'X' not in r:
        raise SousProblemeError('SOCP %s. %s' % (r['statut'], r.get('diagnostic', '')))
    return r


def sous_probleme(m, x_init, Xb, Wb, A, B, c, Delta, h_plancher=0.0, x_but=None, lam=None, marges=None, sx=None):
    """Résout le SOCP. Renvoie un dict : statut, X (N+1, 7), W (N, 4), nu (N, 7, réduit), nu_max, cout_predit.
    En cas d'échec, seulement statut et diagnostic (verifier_solution(r) lève alors une erreur explicite)."""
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
    if marges is None:                              # plafond de poussée par nœud (unités du modèle)
        T_max = np.full(N, (1 - config.SCVX['marge_poussee']) * m.lander.T_max / m.L)
    else:                                           # CCSOC étape B : T_max - b_T,k (remplace marge_poussee)
        T_max = (m.lander.T_max - np.asarray(marges['b_T'], float)) / m.L
    T_min = m.lander.T_min / m.L

    Xs = cp.Variable((N + 1, 7))                    # état réduit
    Us = cp.Variable((N, 3))                        # u réduit
    Ss = cp.Variable(N)                             # sigma réduit
    nu = cp.Variable((N, 7))                        # commande virtuelle (réduite)
    X = cp.multiply(Xs, SX)
    U, S = Us * SU, Ss * SU

    cons = [X[0] == x_init]
    for k in range(N):
        zb = Xb[k, 6]
        cons += [X[k + 1] == A[k] @ X[k] + B[k] @ cp.hstack([U[k], S[k]]) + c[k] + cp.multiply(SX[k + 1], nu[k]),
                 cp.norm(Us[k]) <= Ss[k],
                 S[k] <= T_max[k] * np.exp(-zb) * (1 - (X[k, 6] - zb))]
        if T_min > 0:
            d = X[k, 6] - zb
            cons += [S[k] >= T_min * np.exp(-zb) * (1 - d + cp.square(d) / 2)]
        if k >= 1:
            hb, n = altitude_lin(m, Xb[k, :3])
            if hb >= 0:                             # référence sous la surface : contrainte relâchée à cette itération
                cons += [hb + n @ (X[k, :3] - Xb[k, :3]) >= h_plancher]
    cons += [X[:, 6] >= np.log(m.lander.m_dry),
             X[N, 6] >= z_min_final(m),
             X[N, :6] == x_but,
            cp.max(cp.abs(Xs - Xb / SX)) <= Delta]    # vrai max élément par élément

    cout = -POIDS_ERGOLS * (X[N, 6] - x_init[6]) + lam * cp.sum(cp.abs(nu))
    for cn in cones(N, marges):                     # cônes d'approche, avec marge de violation pénalisée
        if len(cn['ks']):
            s_cone = cp.Variable(len(cn['ks']), nonneg=True)    # km
            cons += [cn['tg'] * cp.norm(X[k, :2]) - (X[k, 2] - cn['z0']) + cn['b'][i] <= s_cone[i]
                     for i, k in enumerate(cn['ks'])]
            cout = cout + lam * cp.sum(s_cone)
    pb = cp.Problem(cp.Minimize(cout), cons)
    try:
        pb.solve(solver=config.SCVX['solveur'])
    except cp.SolverError as e:
        return dict(statut='erreur solveur', diagnostic='%s (solveur %s installé ? voir cvxpy.installed_solvers())'
                    % (e, config.SCVX['solveur']))
    if pb.status not in ('optimal', 'optimal_inaccurate'):
        return dict(statut=pb.status, diagnostic=diagnostic(m, x_init, Xb, Delta, x_but, sx))
    return dict(statut=pb.status, X=X.value, W=np.c_[U.value, S.value], nu=nu.value,
                nu_max=float(np.abs(nu.value).max()), cout_predit=float(pb.value),
                cone_m=float(violation_cone(X.value, marges).max(initial=0.0) * m.L))