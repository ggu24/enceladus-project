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
  Si replanification.actif : à chaque replanification, le SCvx est relancé depuis l'état mesuré sur t_k..t_N (modèle
  nominal, départ à chaud sur le plan courant) ; le nouveau plan (et ses gains LQR, si replanification.suivi = lqr)
  remplace le plan suivi.

Les vols sont répartis sur monte_carlo.processus processus (fork) ; les tirages sont faits avant, dans l'ordre : les
résultats ne dépendent pas du nombre de processus.

Mesures à t_N : écart au site, hauteur, vitesse (verticale, horizontale), ergols restants, passage sous le sol aux
nœuds. L'écart et l'erreur de vitesse sont mesurés par rapport à l'état visé (config.x_but(), section arrivee ;
le site au repos par défaut). Succès : écart <= succes.ecart_m, erreur de vitesse <= succes.vitesse_ms,
ergols >= 0, jamais sous le sol.
"""
import multiprocessing
import os
import time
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
    """Fait voler le plan (X, W) dans la réalité e, en boucle ouverte (K = None) ou fermée : suivi par LQR (gains K),
    et replanification si replanification.actif. Renvoie (états aux nœuds (N+1, 7), modèle de vérité, infos)."""
    la = m.lander
    mv = EnceladusDescent(site=m.site, lander=Lander(m0=la.m0, m_dry=la.m_dry, isp=la.isp * (1 + e['e_isp']),
                                                     T_max=la.T_max, T_min=la.T_min),
                          saturn=m.saturn, J2=m.J2 * (1 + e['e_j2']), length_unit=m.L, cr3bp=cr)
    x = np.array(xi, float)
    x[:3] += e['dr']; x[3:6] += e['dv']
    x[6] = np.log(np.exp(x[6]) + e['dm'])
    Rp = rotation(e['pointage'])
    N = len(W)
    Xv, dT, sat, dv = [x], [], 0, 0.0
    sat_k = np.zeros(N)                                         # 1 si la poussée commandée est saturée au nœud k
    Tmax, Tmin = la.T_max / m.L, la.T_min / m.L                   # unités du modèle (kg km/s^2)
    rp = config.REPLANIF if (K is not None and config.REPLANIF['actif']) else None
    Xc, Wc, Kc, k0 = X, W, K, 0                                 # plan suivi (commence au nœud k0) et ses gains
    n_rep, n_nc, t_rep = 0, 0, 0.0
    for k in range(N):
        if K is not None:                                       # boucle fermée : état mesuré
            xm = x + np.r_[e['mes_r'][k], e['mes_v'][k], 0.0]
            xm[6] = np.log(np.exp(x[6]) + e['mes_m'][k])
            if rp and k % rp['tous_les'] == 0 and N - k >= rp['noeuds_min']:
                Xc, Wc, Kc, k0, nc, dt = replanifie(m, t, k, xm, Xc, Wc, Kc, k0, rp)
                n_rep += 1; n_nc += nc; t_rep += dt
        j = k - k0
        p = np.exp(Xc[j, 6]) * np.asarray(Wc[j], float)         # poussée du plan suivi (T_k, Gamma_k)
        if K is not None:
            T = p[:3] - (Kc[j] @ (xm - Xc[j]) if Kc is not None else 0.0)
            nT = np.linalg.norm(T)
            if nT > Tmax or (0 < nT < Tmin):
                T *= min(max(nT, Tmin), Tmax) / nT
                sat += 1
                sat_k[k] = 1
            dT.append(np.linalg.norm(T - p[:3]) * m.L)
            dv += dT[-1] * (t[k + 1] - t[k]) / np.exp(x[6])          # m/s : Delta v de la correction
            p = np.r_[T, np.linalg.norm(T)]
        if 'gates_a' in e:                                      # Gates : erreur d'exécution APRÈS saturation,
            p = gates(p, e['gates_a'][k], e['gates_p'][k])      # indépendante d'un intervalle à l'autre
        p = p * (1 + e['biais'] + e['bruit'][k])
        p[:3] = Rp @ p[:3]
        x = pas_exact(mv, x, p * np.exp(-x[6]), t[k], t[k + 1])  # pas_exact retrouve p = e^z w
        if 'w' in e:                                            # bruit de processus additif (CCSOC : W_k)
            x = x + e['w'][k]
        Xv.append(x)
    return np.array(Xv), mv, dict(correction_max_N=max(dT, default=0.0), saturation=sat / N,
                                  correction_somme_N=float(np.sum(dT)), correction_somme2_N2=float(np.sum(np.square(dT))),
                                  correction_dv_ms=dv,
                                  replanifications=n_rep, replan_irrealisables=n_nc,
                                  replan_duree_moy_s=t_rep / n_rep if n_rep else 0.0, sat_noeuds=sat_k)


def gates(p, ea, ep):
    """Erreur d'exécution de poussée (modèle de Gates) sur p = (T, Gamma) : amplitude relative ea le long de T,
    pointage ep (2 composantes, rad) perpendiculaire : T' = T + ||T|| (ea t + ep_1 e_1 + ep_2 e_2), Gamma' = ||T'||."""
    T = p[:3]
    nT = np.linalg.norm(T)
    if nT < 1e-15:
        return p
    th = T / nT
    a = np.array([1.0, 0, 0]) if abs(th[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = np.cross(th, a); e1 /= np.linalg.norm(e1)
    e2 = np.cross(th, e1)
    T2 = T + nT * (ea * th + ep[0] * e1 + ep[1] * e2)
    return np.r_[T2, np.linalg.norm(T2)]


def realisable(m, s):
    """Le plan final du SCvx respecte-t-il la vraie dynamique (défauts sous boucle.tol_defaut_*) et le cône ?
    (Ce que « convergé » demande, sans exiger que le plan ait cessé de bouger.)"""
    from autonomy.guidage.sous_probleme import cones_respectes
    bo, D, X = config.BOUCLE, s['D'], s['X']
    return (np.linalg.norm(D[:, :3], axis=1).max() * m.L < bo['tol_defaut_r']
            and np.linalg.norm(D[:, 3:6], axis=1).max() * m.L < bo['tol_defaut_v']
            and np.abs(D[:, 6] * np.exp(X[1:, 6])).max() < bo['tol_defaut_m']
            and cones_respectes(X, m.L))


def replanifie(m, t, k, xm, Xc, Wc, Kc, k0, rp):
    """SCvx depuis l'état mesuré xm au nœud k, sur t_k..t_N, départ à chaud sur la fin du plan courant (qui commence
    au nœud k0). Renvoie le plan suivi ensuite (Xc, Wc, Kc, k0), 1 si le plan est irréalisable, et la durée (s)."""
    from autonomy.guidage.scvx import scvx
    from autonomy.guidage.lqr import gains
    tic = time.time()
    Xb = np.array(Xc[k - k0:], float)
    Xb[0] = xm
    s = scvx(m, xm, t[k:], Xb=Xb, Wb=Wc[k - k0:], verbose=False, itmax=rp['itmax'], tol_dx=rp['tol_dx'])
    nc = int(not realisable(m, s))
    if not nc or rp['irrealisable'] == 'appliquer':
        Xc, Wc, k0 = s['X'], s['W'], k
        Kc = gains(m, t[k:], Xc, Wc)[0] if rp['suivi'] == 'lqr' else None
    return Xc, Wc, Kc, k0, nc, time.time() - tic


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


def processus():
    """Nombre de vols en parallèle : monte_carlo.processus, sinon (0) la part laissée par un balayage
    (variable AUTONOMY_PROCESSUS), sinon cœurs - 1."""
    n = int(config.MONTE_CARLO['processus'])
    if n <= 0:
        n = int(os.environ.get('AUTONOMY_PROCESSUS', 0)) or max(1, (os.cpu_count() or 2) - 1)
    return n


_CTX = None                                       # (m, cr, t, xi, X, W, K, etat_final) : hérité par les processus (fork)


def _un_vol(e):
    m, cr, t, xi, X, W, K, etat_final = _CTX
    Xv, mv, info = vol(m, cr, t, xi, X, W, e, K)
    r = mesures(m, Xv, mv)
    r.update(info)
    r['succes'] = succes(r)
    sat_k = r.pop('sat_noeuds')
    if etat_final:
        r['x_final'] = Xv[-1]
        r['X_vol'] = Xv
        r['sat_noeuds'] = sat_k
    return r


def monte_carlo(m, t, xi, X, W, n=None, sigma=None, graine=None, K=None, etat_final=False, bruit_etat=None,
                gates_sigma=None):
    """n vols (défaut : monte_carlo.n_tirages), boucle ouverte ou fermée (gains K : T = T_plan - K dx). Même graine =
    mêmes réalités, donc les lois de commande sont comparées sur les mêmes tirages. Renvoie dict : mesures (tableaux
    de n), succes, tirages ; et, si etat_final, x_final (n, 7) l'état vrai à t_N, X_vol (n, N+1, 7) aux nœuds et
    sat_noeuds (n, N) (1 si la poussée commandée est saturée).
    gates_sigma : (sigma_a, sigma_p en rad) : erreur d'exécution de Gates tirée à chaque intervalle et appliquée à la
    poussée commandée après saturation (graine + 20011, les autres tirages ne changent pas).
    bruit_etat : covariances W_k (N, 7, 7, diagonales) d'un bruit blanc additif sur l'état après chaque pas, tiré
    avec une graine à part (graine + 10007) : les autres tirages ne changent pas."""
    global _CTX
    mc = config.MONTE_CARLO
    n = mc['n_tirages'] if n is None else n
    sigma = mc['sigma'] if sigma is None else sigma
    rng = np.random.default_rng(mc['graine'] if graine is None else graine)
    tirages = [tire(rng, sigma, len(W)) for _ in range(n)]
    if gates_sigma is not None:
        rg = np.random.default_rng((mc['graine'] if graine is None else graine) + 20011)
        for e in tirages:
            e['gates_a'] = gates_sigma[0] * rg.standard_normal(len(W))
            e['gates_p'] = gates_sigma[1] * rg.standard_normal((len(W), 2))
    if bruit_etat is not None:
        rw = np.random.default_rng((mc['graine'] if graine is None else graine) + 10007)
        sw = np.sqrt(np.array([np.diag(Wk) for Wk in bruit_etat]))          # (N, 7)
        for e in tirages:
            e['w'] = sw * rw.standard_normal(sw.shape)
    _CTX = (m, config.cr3bp(), t, xi, X, W, K, etat_final)
    npr = min(processus(), n)
    if npr > 1:
        with multiprocessing.get_context('fork').Pool(npr) as pool:
            res = pool.map(_un_vol, tirages, chunksize=max(1, n // (4 * npr)))
    else:
        res = [_un_vol(e) for e in tirages]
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


def resume(r, suffixe=''):
    """Grandeurs clés d'un Monte Carlo (pour resume.json et les balayages) ; suffixe '_bo' pour la boucle ouverte
    à côté du LQR."""
    d = dict(succes_pct=100 * r['succes'].mean(), ecart_median_m=np.median(r['ecart_m']),
             ecart_p99_m=np.percentile(r['ecart_m'], 99), erreur_vitesse_p99_ms=np.percentile(r['erreur_vitesse_ms'], 99),
             ergols_restants_min_kg=r['ergols_restants_kg'].min(), hauteur_min_m=r['hauteur_min_m'].min())
    if 'correction_max_N' in r:
        d.update(correction_max_p99_N=np.percentile(r['correction_max_N'], 99), saturation_moy=np.mean(r['saturation']))
    if np.any(r.get('replanifications', 0)):
        d.update(replan_irrealisables_pct=100 * r['replan_irrealisables'].sum() / r['replanifications'].sum(),
                 replan_duree_moy_s=np.mean(r['replan_duree_moy_s']))
    return {k + suffixe: v for k, v in d.items()}
