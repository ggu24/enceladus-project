"""Monte Carlo : boucle ouverte (plan rejoué tel quel) ou boucle fermée par LQR (gains K, autonomy/guidage/lqr.py).

Le plan (X, W) est calculé une fois avec les valeurs nominales (ce que le guidage CROIT). Pour chaque tirage, on tire
une « réalité » (gaussiennes centrées, écarts-types de config.MONTE_CARLO['sigma']) et on y fait voler le même plan :
  état initial   x_i + (dr, dv), masse m_i + dm                          (navigation)
  poussée        T_k réelle = R (1 + biais + bruit_k) T_k du plan        (moteur ; R : petite rotation constante)
  modèle         Isp (1 + e_isp), J2 (1 + e_j2) dans la vraie dynamique   (physique)
Le moteur exécute la POUSSÉE du plan (T_k = m_k u_k, en N), pas l'accélération u_k : une erreur de masse change donc
l'accélération réelle, comme sur un vrai lander.

Boucle fermée (K donné) : à chaque nœud, état MESURÉ = état vrai + bruit de mesure (sigma mesure_*), puis
  T_k commandée = T_k,plan - K_k (x_mesuré - X_k), saturée à [T_min, T_max] ; les erreurs moteur s'appliquent ensuite.

Mesures à t_N : écart au site, hauteur, vitesse (verticale, horizontale), ergols restants, passage sous le sol aux
nœuds. L'écart et l'erreur de vitesse sont mesurés par rapport à l'état visé (config.x_but(), section arrivee ;
le site au repos par défaut). Succès : écart <= succes.ecart_m, erreur de vitesse <= succes.vitesse_ms,
ergols >= 0, jamais sous le sol.
"""
import numpy as np
from autonomy import config
from autonomy.guidage.discretisation import pas_exact
from simulation.descent import EnceladusDescent, Lander

ERREURS = ('position_m', 'vitesse_ms', 'masse_kg', 'poussee_biais', 'poussee_bruit', 'pointage_deg', 'isp', 'j2')
ERREURS_MESURE = ('mesure_position_m', 'mesure_vitesse_ms', 'mesure_masse_kg')   # boucle fermée seulement


def rotation(a):
    """Matrice de rotation de vecteur rotation a (rad), formule de Rodrigues."""
    th = np.linalg.norm(a)
    if th < 1e-15:
        return np.eye(3)
    k = a / th
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K


def tire(rng, sig, N):
    """Une « réalité » : dict des erreurs d'un vol (unités : km, km/s, kg, relatif, rad)."""
    return dict(dr=sig['position_m'] * 1e-3 * rng.standard_normal(3),
                dv=sig['vitesse_ms'] * 1e-3 * rng.standard_normal(3),
                dm=sig['masse_kg'] * rng.standard_normal(),
                biais=sig['poussee_biais'] * rng.standard_normal(),
                bruit=sig['poussee_bruit'] * rng.standard_normal(N),
                pointage=np.radians(sig['pointage_deg']) * rng.standard_normal(3),
                e_isp=sig['isp'] * rng.standard_normal(),
                e_j2=sig['j2'] * rng.standard_normal(),
                # tirés en dernier : les tirages ci-dessus restent les mêmes qu'avant pour une même graine
                mes_r=sig['mesure_position_m'] * 1e-3 * rng.standard_normal((N + 1, 3)),
                mes_v=sig['mesure_vitesse_ms'] * 1e-3 * rng.standard_normal((N + 1, 3)),
                mes_m=sig['mesure_masse_kg'] * rng.standard_normal(N + 1))


def vol(m, cr, t, xi, X, W, e, K=None):
    """Fait voler le plan (X, W) dans la réalité e, en boucle ouverte (K = None) ou suivi par LQR (gains K).
    Renvoie (états aux nœuds (N+1, 7), modèle de vérité, infos de commande)."""
    la = m.lander
    mv = EnceladusDescent(site=m.site, lander=Lander(m0=la.m0, m_dry=la.m_dry, isp=la.isp * (1 + e['e_isp']),
                                                     T_max=la.T_max, T_min=la.T_min),
                          saturn=m.saturn, J2=m.J2 * (1 + e['e_j2']), length_unit=m.L, cr3bp=cr)
    x = np.array(xi, float)
    x[:3] += e['dr']; x[3:6] += e['dv']
    x[6] = np.log(np.exp(x[6]) + e['dm'])
    Rp = rotation(e['pointage'])
    Xv, dT, sat = [x], [], 0
    Tmax, Tmin = la.T_max / m.L, la.T_min / m.L                   # unités du modèle (kg km/s^2)
    for k in range(len(W)):
        p = np.exp(X[k, 6]) * np.asarray(W[k], float)           # poussée du plan (T_k, Gamma_k)
        if K is not None:                                       # boucle fermée : correction sur l'état mesuré
            xm = x + np.r_[e['mes_r'][k], e['mes_v'][k], 0.0]
            xm[6] = np.log(np.exp(x[6]) + e['mes_m'][k])
            T = p[:3] - K[k] @ (xm - X[k])
            nT = np.linalg.norm(T)
            if nT > Tmax or (0 < nT < Tmin):
                T *= min(max(nT, Tmin), Tmax) / nT
                sat += 1
            dT.append(np.linalg.norm(T - p[:3]) * m.L)
            p = np.r_[T, np.linalg.norm(T)]
        p = p * (1 + e['biais'] + e['bruit'][k])
        p[:3] = Rp @ p[:3]
        x = pas_exact(mv, x, p * np.exp(-x[6]), t[k], t[k + 1])  # pas_exact retrouve p = e^z w
        Xv.append(x)
    return np.array(Xv), mv, dict(correction_max_N=max(dT, default=0.0), saturation=sat / len(W))


def mesures(m, Xv, mv):
    """Mesures d'un vol à t_N (dict de scalaires)."""
    L = m.L
    rho = m.r_site / L + Xv[:, :3] @ m.C.T                       # vu du centre d'Encelade (km)
    h_site = (np.linalg.norm(rho, axis=1) - np.linalg.norm(m.r_site / L)) * L    # m, au-dessus du niveau du site
    n = (rho[-1] / np.linalg.norm(rho[-1])) @ m.C                # verticale locale à t_N, repère du site
    v = Xv[-1, 3:6] * L
    v_desc = -v @ n
    return dict(x_m=Xv[-1, 0] * L, y_m=Xv[-1, 1] * L,          # position finale (sud, est), repère du site
                ecart_m=np.linalg.norm(Xv[-1, :3] - config.x_but()[:3]) * L, hauteur_m=h_site[-1],
                erreur_vitesse_ms=np.linalg.norm(Xv[-1, 3:6] - config.x_but()[3:]) * L,
                vitesse_ms=np.linalg.norm(v), descente_ms=v_desc, horizontale_ms=np.linalg.norm(v + v_desc * n),
                ergols_restants_kg=np.exp(Xv[-1, 6]) - mv.lander.m_dry, hauteur_min_m=h_site[1:-1].min())


def succes(r):
    c = config.MONTE_CARLO['succes']
    return (r['ecart_m'] <= c['ecart_m'] and r['erreur_vitesse_ms'] <= c['vitesse_ms'] and r['ergols_restants_kg'] >= 0
            and r['hauteur_min_m'] >= 0)


def monte_carlo(m, t, xi, X, W, n=None, sigma=None, graine=None, K=None):
    """n vols (défaut : monte_carlo.n_tirages), boucle ouverte ou LQR (K). Même graine = mêmes réalités, donc
    boucle ouverte et LQR sont comparés sur les mêmes tirages. Renvoie dict : mesures (tableaux de n), succes, tirages."""
    mc = config.MONTE_CARLO
    n = mc['n_tirages'] if n is None else n
    sigma = mc['sigma'] if sigma is None else sigma
    rng = np.random.default_rng(mc['graine'] if graine is None else graine)
    cr = config.cr3bp()
    res, tirages = [], []
    for _ in range(n):
        e = tire(rng, sigma, len(W))
        Xv, mv, info = vol(m, cr, t, xi, X, W, e, K)
        r = mesures(m, Xv, mv)
        r.update(info)
        r['succes'] = succes(r)
        res.append(r); tirages.append(e)
    out = {k: np.array([r[k] for r in res]) for k in res[0]}
    out['tirages'] = tirages
    return out


def une_erreur_a_la_fois(m, t, xi, X, W, n=None, K=None):
    """Pour chaque erreur seule (les autres sigma à 0) : n vols. Renvoie {erreur: résultat de monte_carlo}.
    Les bruits de mesure ne sont analysés qu'en boucle fermée (en boucle ouverte, personne ne lit la mesure)."""
    mc = config.MONTE_CARLO
    n = mc['n_par_erreur'] if n is None else n
    out = {}
    for nom in ERREURS + (ERREURS_MESURE if K is not None else ()):
        if mc['sigma'][nom] > 0 and n > 0:
            sig = {k: (v if k == nom else 0.0) for k, v in mc['sigma'].items()}
            out[nom] = monte_carlo(m, t, xi, X, W, n=n, sigma=sig, K=K)
    return out
