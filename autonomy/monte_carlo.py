"""Bloc 5 : Monte Carlo en boucle ouverte.

Le plan (X, W) est calculé une fois avec les valeurs nominales (ce que le guidage CROIT). Pour chaque tirage, on tire
une « réalité » (gaussiennes centrées, écarts-types de config.MONTE_CARLO['sigma']) et on y fait voler le même plan :
  état initial   x_i + (dr, dv), masse m_i + dm                          (navigation)
  poussée        T_k réelle = R (1 + biais + bruit_k) T_k du plan        (moteur ; R : petite rotation constante)
  modèle         Isp (1 + e_isp), J2 (1 + e_j2) dans la vraie dynamique   (physique)
Le moteur exécute la POUSSÉE du plan (T_k = m_k u_k, en N), pas l'accélération u_k : une erreur de masse change donc
l'accélération réelle, comme sur un vrai lander.

Mesures à t_N : écart au site, hauteur, vitesse (verticale, horizontale), ergols restants, passage sous le sol aux
nœuds. Succès : écart <= succes.ecart_m, |v| <= succes.vitesse_ms, ergols >= 0, jamais sous le sol.
"""
import numpy as np
from autonomy import config
from autonomy.discretisation import pas_exact
from simulation.descent import EnceladusDescent, Lander

ERREURS = ('position_m', 'vitesse_ms', 'masse_kg', 'poussee_biais', 'poussee_bruit', 'pointage_deg', 'isp', 'j2')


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
                e_j2=sig['j2'] * rng.standard_normal())


def vol(m, cr, t, xi, X, W, e):
    """Fait voler le plan (X, W) dans la réalité e. Renvoie (états aux nœuds (N+1, 7), modèle de vérité)."""
    la = m.lander
    mv = EnceladusDescent(site=m.site, lander=Lander(m0=la.m0, m_dry=la.m_dry, isp=la.isp * (1 + e['e_isp']),
                                                     T_max=la.T_max, T_min=la.T_min),
                          saturn=m.saturn, J2=m.J2 * (1 + e['e_j2']), length_unit=m.L, cr3bp=cr)
    x = np.array(xi, float)
    x[:3] += e['dr']; x[3:6] += e['dv']
    x[6] = np.log(np.exp(x[6]) + e['dm'])
    Rp = rotation(e['pointage'])
    Xv = [x]
    for k in range(len(W)):
        p = np.exp(X[k, 6]) * np.asarray(W[k], float)           # poussée du plan (T_k, Gamma_k)
        p = p * (1 + e['biais'] + e['bruit'][k])
        p[:3] = Rp @ p[:3]
        x = pas_exact(mv, x, p * np.exp(-x[6]), t[k], t[k + 1])  # pas_exact retrouve p = e^z w
        Xv.append(x)
    return np.array(Xv), mv


def mesures(m, Xv, mv):
    """Mesures d'un vol à t_N (dict de scalaires)."""
    L = m.L
    rho = m.r_site / L + Xv[:, :3] @ m.C.T                       # vu du centre d'Encelade (km)
    h_site = (np.linalg.norm(rho, axis=1) - np.linalg.norm(m.r_site / L)) * L    # m, au-dessus du niveau du site
    n = (rho[-1] / np.linalg.norm(rho[-1])) @ m.C                # verticale locale à t_N, repère du site
    v = Xv[-1, 3:6] * L
    v_desc = -v @ n
    return dict(x_m=Xv[-1, 0] * L, y_m=Xv[-1, 1] * L,          # position finale (sud, est), repère du site
                ecart_m=np.linalg.norm(Xv[-1, :3]) * L, hauteur_m=h_site[-1],
                vitesse_ms=np.linalg.norm(v), descente_ms=v_desc, horizontale_ms=np.linalg.norm(v + v_desc * n),
                ergols_restants_kg=np.exp(Xv[-1, 6]) - mv.lander.m_dry, hauteur_min_m=h_site[1:-1].min())


def succes(r):
    c = config.MONTE_CARLO['succes']
    return (r['ecart_m'] <= c['ecart_m'] and r['vitesse_ms'] <= c['vitesse_ms'] and r['ergols_restants_kg'] >= 0
            and r['hauteur_min_m'] >= 0)


def monte_carlo(m, t, xi, X, W, n=None, sigma=None, graine=None):
    """n vols (défaut : monte_carlo.n_tirages). Renvoie dict : mesures (tableaux de n), succes (booléens), tirages."""
    mc = config.MONTE_CARLO
    n = mc['n_tirages'] if n is None else n
    sigma = mc['sigma'] if sigma is None else sigma
    rng = np.random.default_rng(mc['graine'] if graine is None else graine)
    cr = config.cr3bp()
    res, tirages = [], []
    for _ in range(n):
        e = tire(rng, sigma, len(W))
        Xv, mv = vol(m, cr, t, xi, X, W, e)
        r = mesures(m, Xv, mv)
        r['succes'] = succes(r)
        res.append(r); tirages.append(e)
    out = {k: np.array([r[k] for r in res]) for k in res[0]}
    out['tirages'] = tirages
    return out


def une_erreur_a_la_fois(m, t, xi, X, W, n=None):
    """Pour chaque erreur seule (les autres sigma à 0) : n vols. Renvoie {erreur: résultat de monte_carlo}."""
    mc = config.MONTE_CARLO
    n = mc['n_par_erreur'] if n is None else n
    out = {}
    for nom in ERREURS:
        if mc['sigma'][nom] > 0 and n > 0:
            sig = {k: (v if k == nom else 0.0) for k, v in mc['sigma'].items()}
            out[nom] = monte_carlo(m, t, xi, X, W, n=n, sigma=sig)
    return out
