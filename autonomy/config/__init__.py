"""Paramètres du guidage v2 (formulation v0, 19 nov. 2026).

v0 : déterministe (0 erreur), freinage SCvx de l'allumage jusqu'au sol, cône d'approche à l'atterrissage.
La dynamique vient de simulation/descent.py (déjà validée contre SEMpy) ; le guidage est réécrit ici.

Les valeurs sont dans autonomy/config/autonomy.yaml. Un test en change une partie avec
config.charge('<nom>'), qui applique autonomy/tests/configs/<nom>.yaml par-dessus.
"""
import os

import yaml

from simulation.descent import EnceladusDescent, Lander, J2_BOONE

ICI = os.path.dirname(__file__)
DEFAUT = os.path.join(ICI, 'autonomy.yaml')
CONFIGS_TESTS = os.path.join(ICI, '..', 'tests', 'configs')


def _lit(f):
    with open(f, encoding='utf-8') as fh:
        return yaml.safe_load(fh) or {}


def _fusionne(base, modif, ou=''):
    """Écrase dans base les clés de modif (récursif). Une clé inconnue est une faute de frappe : erreur."""
    for k, v in modif.items():
        if k not in base:
            raise KeyError('clé inconnue dans la config : %s%s' % (ou, k))
        base[k] = _fusionne(base[k], v, ou + k + '.') if isinstance(v, dict) else v
    return base


def charge(nom=None):
    """(Re)charge autonomy.yaml, puis autonomy/tests/configs/<nom>.yaml par-dessus si nom est donné."""
    global P, ORBITE, H_P, T_LEAD, T_B, N, T_MIN, CIBLAGE, SCVX
    P = _lit(DEFAUT)
    if nom:
        _fusionne(P, _lit(nom if nom.endswith('.yaml') else os.path.join(CONFIGS_TESTS, nom + '.yaml')))
    mi = P['mission']
    ORBITE = mi['orbite']
    H_P = float(mi['h_p'])         # km : périapse visé à la verticale du site
    T_LEAD = float(mi['t_lead'])   # s : allumage avant le périapse visé
    T_B = float(mi['t_b'])         # s : durée du freinage (fixe en v0)
    N = int(mi['n'])               # nombre d'intervalles
    T_MIN = float(mi['t_min'])     # N : poussée minimale
    CIBLAGE, SCVX = P['ciblage'], P['scvx']
    return P


charge()


def modele():
    """Modèle de vérité ET de guidage en v0 : CR3BP exact + J2, repère du site, longueurs en km."""
    return EnceladusDescent(saturn='exact', J2=J2_BOONE, lander=Lander(T_min=T_MIN), length_unit=1e3)
