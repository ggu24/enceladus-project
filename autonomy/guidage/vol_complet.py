"""Vol complet : un seul SCvx depuis la NRHO jusqu'au waypoint ; l'optimiseur choisit quand pousser (désorbitation,
vols libres, freinage). Paramètres : autonomy/config/autonomy.yaml, section vol_complet (désactivée par défaut).

NRHO : orbite de halo quasi rectiligne ; SCvx : programmation convexe successive (on linéarise autour d'une
référence, on résout un problème convexe, on recommence).

Temps absolu : t = 0 à l'apoapse de la NRHO. Le vol part de t_0 = grille.debut_s (ex. -3600 s : 1 h avant l'apoapse),
état sur la NRHO obtenu en propageant l'apoapse en arrière sans poussée. Allumage du freinage à t_i et fin à
t_i + t_b, les mêmes que la chaîne actuelle (t_i = T - t_lead, T : périapse visé depuis l'apoapse). Grille :
  fenêtre de désorbitation [debut_s, fenetre_fin_s], pas pas_fenetre_s ;
  vol libre jusqu'à t_i - approche_s, pas ~pas_libre_s ; approche jusqu'à t_i, pas ~pas_approche_s ;
  freinage [t_i, t_N] : la grille actuelle (mission.n intervalles).
Échelles par nœud : sx_libre (10 km, 1 m/s) au vol libre, scvx.sx (1 km, 100 m/s) au freinage, transition géométrique
sur la zone d'approche (vol_complet.transition). Delta est commun à tous les nœuds.

Références initiales (le SCvx est local) : pour chaque instant tau de vol_complet.references_s, la « chaîne partant de
tau » : état de la NRHO à tau, impulsion de désorbitation reciblée par ciblage.cibler (Newton + homotopie) vers le
même périapse h_p, vol balistique jusqu'à t_i, SCvx du freinage sur la grille actuelle. Elle est convertie en poussée
finie tenue sur l'intervalle [tau, tau + pas_fenetre_s] (même Delta v, même direction) et rejouée depuis t_0 ; sur le
freinage, le plan SCvx de cette chaîne. Le saut à l'allumage (poussée finie au lieu de l'impulsion) est absorbé aux
premières itérations. La chaîne partant de tau est une solution faisable du problème (à la poussée finie près) : le
SCvx parti de cette référence doit consommer au plus autant (+ quelques grammes).

Enchaînement : vol_complet() appelle grille -> echelles -> chaine -> reference -> scvx.
"""
import numpy as np
from autonomy import config
from autonomy.guidage.etat_initial import desorbitation, etat_allumage
from autonomy.guidage.discretisation import rejeu, pas_exact
from autonomy.guidage.ciblage import cibler, verifier, temps_periapse


def sur_nrho(m, tau):
    """État sur la NRHO à t = tau (s) par rapport à l'apoapse, sans poussée (tau < 0 : propagé en arrière).

    Entrées :
        m   : modèle de dynamique (EnceladusDescent, config.modele())
        tau : instant (s) relatif à l'apoapse de la NRHO
    Sortie :
        état (7,) = [r (3, km), v (3, km/s), z = ln m0], repère du site
    """
    # apoapse (depuis le cache d'etat_initial), puis vol libre jusqu'à tau
    x0 = desorbitation(m)[0]
    return x0.copy() if tau == 0 else pas_exact(m, x0, np.zeros(4), 0.0, float(tau))


def grille(m):
    """Renvoie (t (N+1,) absolu, t = 0 à l'apoapse ; i_allumage ; phase (N+1,) 0 = vol libre, 1 = freinage).

    Construit la grille de temps du vol complet en quatre morceaux : fenêtre de désorbitation, vol libre,
    approche (pas plus fins avant l'allumage), freinage (grille d'etat_initial inchangée).

    Entrées :
        m : modèle de dynamique (pour etat_allumage) ; pas config : lu dans config.VOL_COMPLET['grille']
    Sortie :
        t     : instants des nœuds (N+1,) en s, t = 0 à l'apoapse
        i_all : indice du nœud d'allumage du freinage (t[i_all] = t_i)
        phase : (N+1,) entiers, 0 avant l'allumage (vol libre), 1 à partir de l'allumage (freinage)
    """
    g = config.VOL_COMPLET['grille']
    _, tb = etat_allumage(m)                       # grille actuelle du freinage, mêmes instants absolus
    ti = tb[0]
    # fenêtre de désorbitation [debut_s, fenetre_fin_s] à pas régulier
    n_f = max(1, int(round((g['fenetre_fin_s'] - g['debut_s']) / g['pas_fenetre_s'])))
    tf = np.linspace(g['debut_s'], g['fenetre_fin_s'], n_f + 1)
    # vol libre jusqu'au début de l'approche, puis approche jusqu'à t_i (au moins 1 intervalle chacun)
    ta = ti - g['approche_s']
    n_l = max(1, int(round((ta - tf[-1]) / g['pas_libre_s'])))
    n_a = max(1, int(round(g['approche_s'] / g['pas_approche_s'])))
    # assemblage sans doublon aux raccords ([1:]), le freinage reprend la grille actuelle
    t = np.r_[tf, np.linspace(tf[-1], ta, n_l + 1)[1:], np.linspace(ta, ti, n_a + 1)[1:], tb[1:]]
    i_all = n_f + n_l + n_a
    phase = (np.arange(len(t)) >= i_all).astype(int)
    return t, i_all, phase


def echelles(phase, t=None, i_all=None):
    """sx par nœud (N+1, 7) : vol_complet.sx_libre avant la zone d'approche, scvx.sx à partir de l'allumage ; sur la
    zone d'approche [t_i - approche_s, t_i], interpolation géométrique (vol_complet.transition = progressive) ou
    sx_libre jusqu'à t_i exclu (saut).

    Les échelles normalisent l'état dans le SCvx : en vol libre les écarts utiles sont grands (km, m/s), au freinage
    ils sont plus fins ; une seule échelle pour tout le vol conditionnerait mal le problème.

    Entrées :
        phase : (N+1,) 0 = vol libre, 1 = freinage (sortie de grille)
        t     : instants des nœuds (N+1,) en s ; None -> pas de transition progressive (saut à l'allumage)
        i_all : indice du nœud d'allumage (sortie de grille) ; utilisé seulement si t est donné
    Sortie :
        sx : (N+1, 7) échelle de chaque composante de l'état à chaque nœud, unités du modèle (km, km/s, -)
    """
    # par défaut : saut net de sx_libre à scvx.sx à l'allumage
    vc = config.VOL_COMPLET
    sl, sf = np.asarray(vc['sx_libre'], float), np.asarray(config.SCVX['sx'], float)
    sx = np.where(phase[:, None] == 0, sl, sf)
    # transition progressive : moyenne géométrique pondérée sur la zone d'approche
    if vc['transition'] == 'progressive' and t is not None:
        ti, ta = t[i_all], t[i_all] - vc['grille']['approche_s']
        f = np.clip((t - ta) / (ti - ta), 0.0, 1.0)[:, None]            # 0 avant l'approche, 1 à l'allumage
        sx = np.where(phase[:, None] == 0, sl * (sf / sl) ** f, sf)
    return sx


def chaine(m, tau=0.0, verbose=False):
    """La chaîne partant de tau : impulsion de désorbitation à t = tau (reciblée par cibler vers le périapse h_p),
    vol balistique jusqu'à t_i, SCvx du freinage sur la grille actuelle. Renvoie dict : tau, x_tau, dv (km/s),
    periapse (instant absolu du périapse visé), xi, tb, s (SCvx du freinage), ergols (kg, m0 - masse finale).

    Sert de solution de référence (faisable) pour le SCvx du vol complet, et de point de comparaison des ergols.

    Entrées :
        m       : modèle de dynamique (EnceladusDescent)
        tau     : instant de la désorbitation (s, relatif à l'apoapse) ; 0 = désorbitation à l'apoapse
        verbose : True affiche les itérations du SCvx du freinage
    Sortie :
        dict :
            tau      : instant de désorbitation (s)
            x_tau    : état (7,) sur la NRHO à tau, avant l'impulsion
            dv       : impulsion (3,) en km/s
            periapse : instant absolu du périapse visé (s)
            xi       : état (7,) à l'allumage t_i
            tb       : grille du freinage (N_f+1,) en s
            s        : dict de sortie de scvx (X, W, statut, ...)
            ergols   : ergols totaux (kg) = m0 - masse finale (désorbitation + freinage)
    Lève TargetingError si le reciblage échoue.
    """
    from autonomy.guidage.scvx import scvx
    la = m.lander
    # reciblage de la désorbitation depuis l'état de la NRHO à tau
    x_tau = sur_nrho(m, tau)
    tp = temps_periapse(m, x_tau)
    dv, T, err_m, rv = cibler(m, x_tau, config.H_P, tp)
    verifier(err_m, rv, quoi='(désorbitation à t = %+.0f s)' % tau)
    # impulsion : vitesse + masse (Tsiolkovski), puis vol balistique de tau à l'allumage t_i
    _, tb = etat_allumage(m)
    x1 = x_tau.copy()
    x1[3:6] += dv
    x1[6] = np.log(la.m0 * np.exp(-np.linalg.norm(dv) * m.L * la.alpha))
    xi = pas_exact(m, x1, np.zeros(4), tau, tb[0])
    # SCvx du freinage seul, sur la grille actuelle
    s = scvx(m, xi, tb, verbose=verbose)
    return dict(tau=tau, x_tau=x_tau, dv=dv, periapse=tau + T, xi=xi, tb=tb, s=s, ergols=la.m0 - np.exp(s['X'][-1, 6]))


def reference(m, t, i_all, ch):
    """(Xb, Wb, Gamma) : la chaîne partant de tau, désorbitation en poussée finie tenue sur l'intervalle qui commence
    à tau, rejouée depuis t_0 sur la NRHO ; sur le freinage, le plan SCvx de la chaîne.

    Entrées :
        m     : modèle de dynamique (EnceladusDescent)
        t     : grille du vol complet (N+1,) en s (sortie de grille)
        i_all : indice du nœud d'allumage
        ch    : dict de sortie de chaine (utilise tau, dv, s['X'], s['W'])
    Sortie :
        Xb  : états de référence (N+1, 7) ; avant l'allumage rejoués depuis sur_nrho(t_0), ensuite ch['s']['X']
        Wb  : commandes de référence (N, 4) = [u (km/s²), sigma] ; nulles sauf l'intervalle de désorbitation et le
              freinage
        Gam : poussée de désorbitation tenue (N)
    Lève ValueError si tau n'est pas un nœud de la grille avant l'allumage.
    """
    L, la = m.L, m.lander
    N = len(t) - 1
    # tau doit être un nœud de la fenêtre de désorbitation
    k = int(np.argmin(np.abs(t - ch['tau'])))
    if abs(t[k] - ch['tau']) > 1e-6 or k >= i_all:
        raise ValueError('désorbitation à t = %.0f s : pas un nœud de la fenêtre de désorbitation' % ch['tau'])
    # impulsion -> poussée finie qui brûle la même masse sur [t_k, t_k+1]
    dv = ch['dv']
    dvn = np.linalg.norm(dv) * L                                    # m/s
    dm = la.m0 * (1 - np.exp(-dvn * la.alpha))                      # kg brûlés (Tsiolkovski)
    Gam = dm / (la.alpha * (t[k + 1] - t[k]))                       # N : poussée tenue qui brûle dm sur l'intervalle
    # commandes : seule la désorbitation est non nulle avant l'allumage, dans la direction de dv
    Wb = np.zeros((N, 4))
    Wb[k, :3] = Gam * dv / np.linalg.norm(dv) / L / la.m0           # w = p / m (pas de poussée avant : m = m0)
    Wb[k, 3] = Gam / L / la.m0
    # états : rejeu exact jusqu'à l'allumage, puis plan SCvx de la chaîne au freinage
    Xb = np.empty((N + 1, 7))
    Xb[:i_all + 1] = rejeu(m, t[:i_all + 1], sur_nrho(m, t[0]), Wb[:i_all])   # poussée tenue, comme pas_exact
    Xb[i_all:] = ch['s']['X']                                       # freinage : plan de la chaîne
    Wb[i_all:] = ch['s']['W']
    return Xb, Wb, Gam


def vol_complet(m, tau=0.0, verbose=True):
    """Le SCvx de t_0 (sur la NRHO) au point visé, parti de la référence « chaîne partant de tau ». Renvoie dict :
    s (sortie de scvx), t, i_all, phase, sx, x_depart, ch (la chaîne partant de tau), Gam_desorb (N).

    Entrées :
        m       : modèle de dynamique (EnceladusDescent)
        tau     : instant de désorbitation (s, relatif à l'apoapse) de la référence initiale ; doit être un nœud de
                  la fenêtre de désorbitation ; 0 = à l'apoapse
        verbose : True affiche les itérations du SCvx du vol complet
    Sortie :
        dict :
            s          : dict de sortie de scvx (X (N+1, 7), W (N, 4), statut, ...)
            t          : grille (N+1,) en s ; i_all : indice d'allumage ; phase : (N+1,) 0/1
            sx         : échelles (N+1, 7)
            x_depart   : état (7,) sur la NRHO à t_0
            ch         : dict de la chaîne partant de tau (voir chaine)
            Gam_desorb : poussée de désorbitation de la référence (N)
    """
    from autonomy.guidage.scvx import scvx
    vc = config.VOL_COMPLET
    # grille et échelles du vol complet
    t, i_all, phase = grille(m)
    sx = echelles(phase, t, i_all)
    # référence initiale : chaîne partant de tau, convertie en poussée finie
    ch = chaine(m, tau)
    Xb, Wb, Gam = reference(m, t, i_all, ch)
    # SCvx unique depuis l'état sur la NRHO à t_0
    x_dep = sur_nrho(m, t[0])
    s = scvx(m, x_dep, t, Xb=Xb, Wb=Wb, verbose=verbose, itmax=vc['itmax'], sx=sx,
             tol_rejeu=(vc['tol_rejeu_m'], vc['tol_rejeu_ms']),
             stagnation=(vc['stagnation_n'], vc['stagnation_seuil']) if vc['stagnation_seuil'] > 0 else None)
    return dict(s=s, t=t, i_all=i_all, phase=phase, sx=sx, x_depart=x_dep, ch=ch, Gam_desorb=Gam)
