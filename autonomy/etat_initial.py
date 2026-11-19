"""État d'allumage x_i et grille de temps du freinage.

Apoapse de la NRHO -> désorbitation ciblée par Newton + homotopie (ciblage.py) -> vol balistique ->
allumage T_LEAD secondes avant le périapse visé. Le résultat est mis en cache par jeu de paramètres
(cache/allumage_<orbite>_<empreinte>.npz) : changer la config relance le calcul au lieu de relire un cache faux.
"""
import hashlib
import json
import os
import numpy as np
from autonomy import config
from autonomy.ciblage import etat_apoapse, temps_periapse, cibler, verifier, ball
from simulation.descent import G0

CACHE = os.path.join(os.path.dirname(__file__), 'cache')
CLES = ('xi', 't', 'x0', 'dv', 'T')


def _charge(m, recalcul):
    """Lit le cache, ou recalcule toute la chaîne apoapse -> allumage et la met en cache."""
    cle = dict(mission={k: v for k, v in config.P['mission'].items() if k != 't_min'}, ciblage=config.CIBLAGE,
               m0=m.lander.m0, isp=m.lander.isp)            # tout ce dont dépend l'allumage
    empreinte = hashlib.md5(json.dumps(cle, sort_keys=True).encode()).hexdigest()[:8]
    f = os.path.join(CACHE, 'allumage_%s_%s.npz' % (config.ORBITE.replace(' ', '_'), empreinte))
    if os.path.exists(f) and not recalcul:
        d = np.load(f)
        if all(k in d for k in CLES):
            return {k: d[k] for k in d}
    x0 = etat_apoapse(m, config.ORBITE)                          # apoapse de la NRHO, repère du site
    tp = temps_periapse(m, x0)                                   # passage naturel le plus proche du site
    dv, T, err_m, rv = cibler(m, x0, config.H_P, tp)             # Newton + homotopie
    verifier(err_m, rv, quoi=config.ORBITE)
    dvn = np.linalg.norm(dv) * m.L                               # m/s
    x1 = x0.copy(); x1[3:6] += dv
    x1[6] = np.log(m.lander.m0 * np.exp(-dvn / (m.lander.isp * G0)))   # Tsiolkovski
    ti = T - config.T_LEAD
    xi = ball(m, x1, 0.0, ti)                                    # vol balistique jusqu'à l'allumage
    t = np.linspace(ti, ti + config.T_B, config.N + 1)
    os.makedirs(CACHE, exist_ok=True)
    d = dict(xi=xi, t=t, x0=x0, dv=dv, T=T, dv_ms=dvn)
    np.savez(f, **d)
    return d


def etat_allumage(m=None, recalcul=False):
    """Renvoie (x_i, t) : état d'allumage [r (km), v (km/s), ln m] et grille t_0..t_N (s)."""
    d = _charge(m or config.modele(), recalcul)
    return d['xi'], d['t']


def desorbitation(m=None, recalcul=False):
    """Renvoie (x0, dv, T) : état à l'apoapse, impulsion de désorbitation (km/s), instant du périapse visé (s)."""
    d = _charge(m or config.modele(), recalcul)
    return d['x0'], d['dv'], float(d['T'])