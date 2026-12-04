"""État d'allumage x_i et grille de temps du freinage.

Apoapse de la NRHO -> désorbitation ciblée par Newton + homotopie (ciblage.py) -> vol balistique ->
allumage T_LEAD secondes avant le périapse visé. Le résultat est mis en cache par jeu de paramètres
(cache/allumage_<orbite>_<empreinte>.npz) : changer la config relance le calcul au lieu de relire un cache faux.

NRHO : orbite de halo quasi rectiligne. Fonctions publiques : etat_allumage (point de départ du SCvx du freinage)
et desorbitation (utilisée par vol_complet) ; toutes deux passent par _charge.
"""
import hashlib
import json
import os
import numpy as np
from autonomy import config
from autonomy.guidage.ciblage import etat_apoapse, temps_periapse, cibler, verifier, ball

# dossier du cache et clés obligatoires d'un fichier de cache valide
CACHE = os.path.join(os.path.dirname(__file__), '..', 'cache')      # autonomy/cache/
CLES = ('xi', 't', 'x0', 'dv', 'T')


def _charge(m, recalcul):
    """Lit le cache, ou recalcule toute la chaîne apoapse -> allumage et la met en cache.

    Entrées :
        m        : modèle de dynamique (EnceladusDescent, config.modele())
        recalcul : True force le recalcul même si un cache valide existe
    Sortie :
        dict (tableaux numpy) :
            xi    : état d'allumage (7,) = [r (km), v (km/s), z = ln m], repère du site
            t     : grille du freinage (N+1,) en s, t[0] = t_i (temps relatif à l'apoapse)
            x0    : état à l'apoapse (7,)
            dv    : impulsion de désorbitation (3,) en km/s
            T     : instant du périapse visé (s, relatif à l'apoapse)
            dv_ms : ||dv|| en m/s (pas toujours présent si le cache est ancien : ne fait pas partie de CLES)
    Lève TargetingError si le ciblage échoue, ValueError si t_lead >= T (allumage avant la désorbitation).
    """
    # empreinte de tous les paramètres dont dépend le résultat -> nom du fichier de cache
    sim = {k: v for k, v in config.SIM.items() if k != 'lander'}
    cle = dict(mission=config.P['mission'], ciblage=config.CIBLAGE, simulation=sim,
               m0=m.lander.m0, isp=m.lander.isp)            # tout ce dont dépend l'allumage
    empreinte = hashlib.md5(json.dumps(cle, sort_keys=True).encode()).hexdigest()[:8]
    f = os.path.join(CACHE, 'allumage_%s_%s.npz' % (config.ORBITE.replace(' ', '_'), empreinte))
    # cache présent et complet : on le relit
    if os.path.exists(f) and not recalcul:
        d = np.load(f)
        if all(k in d for k in CLES):
            return {k: d[k] for k in d}
    # sinon : apoapse, passage naturel, ciblage de la désorbitation (impulsion à t = 0, à l'apoapse)
    x0 = etat_apoapse(m, config.ORBITE)                          # apoapse de la NRHO, repère du site
    tp = temps_periapse(m, x0)                                   # passage naturel le plus proche du site
    dv, T, err_m, rv = cibler(m, x0, config.H_P, tp)             # Newton + homotopie
    verifier(err_m, rv, quoi=config.ORBITE)
    # application de l'impulsion : vitesse + masse consommée (fusée de Tsiolkovski)
    dvn = np.linalg.norm(dv) * m.L                               # m/s
    x1 = x0.copy(); x1[3:6] += dv
    x1[6] = np.log(m.lander.m0 * np.exp(-dvn * m.lander.alpha))       # Tsiolkovski, alpha = 1 / (Isp g0)
    # instant d'allumage du freinage : t_lead secondes avant le périapse visé
    ti = T - config.T_LEAD
    if ti <= 0:
        raise ValueError('mission.t_lead = %.0f s trop grand : le périapse visé est %.0f s après la désorbitation, '
                         'l\'allumage tomberait avant elle' % (config.T_LEAD, T))
    # vol balistique jusqu'à l'allumage, puis grille uniforme du freinage [t_i, t_i + t_b] en N intervalles
    xi = ball(m, x1, 0.0, ti)                                    # vol balistique jusqu'à l'allumage
    t = np.linspace(ti, ti + config.T_B, config.N + 1)
    # écriture du cache
    os.makedirs(CACHE, exist_ok=True)
    d = dict(xi=xi, t=t, x0=x0, dv=dv, T=T, dv_ms=dvn)
    tmp = '%s.%d.tmp' % (f, os.getpid())                        # écrit puis renomme : sûr si plusieurs runs en parallèle
    with open(tmp, 'wb') as fh:
        np.savez(fh, **d)
    os.replace(tmp, f)
    return d


def etat_allumage(m=None, recalcul=False):
    """Renvoie (x_i, t) : état d'allumage [r (km), v (km/s), ln m] et grille t_0..t_N (s).

    Point de départ du SCvx du freinage.

    Entrées :
        m        : modèle de dynamique ; None -> config.modele()
        recalcul : True force le recalcul de la chaîne (ignore le cache) ; False relit le cache s'il existe
    Sortie :
        x_i : état (7,) = [r (3, km), v (3, km/s), z = ln m] à l'allumage, repère du site
        t   : grille du freinage (N+1,) en s, temps relatif à l'apoapse (t[0] = t_i, t[-1] = t_i + t_b)
    """
    d = _charge(m or config.modele(), recalcul)
    return d['xi'], d['t']


def desorbitation(m=None, recalcul=False):
    """Renvoie (x0, dv, T) : état à l'apoapse, impulsion de désorbitation (km/s), instant du périapse visé (s).

    Entrées :
        m        : modèle de dynamique ; None -> config.modele()
        recalcul : True force le recalcul de la chaîne (ignore le cache)
    Sortie :
        x0 : état (7,) = [r (km), v (km/s), z = ln m0] à l'apoapse, repère du site
        dv : impulsion (3,) en km/s appliquée à l'apoapse
        T  : instant du périapse visé (s, relatif à l'apoapse), float
    """
    d = _charge(m or config.modele(), recalcul)
    return d['x0'], d['dv'], float(d['T'])
