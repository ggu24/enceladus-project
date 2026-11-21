"""Constantes de la simulation, lues dans simulation/config/parametres.yaml.

Usage : `from simulation.config import P`, puis ex. P['lander']['isp'].
"""
import os

import yaml

FICHIER = os.path.join(os.path.dirname(__file__), 'parametres.yaml')


def nombres_en_texte(d, fichier, ou=''):
    """PyYAML lit `1e-4` (sans point) comme du texte : on le signale au lieu d'avoir une TypeError plus loin."""
    for k, v in (d.items() if isinstance(d, dict) else enumerate(d)):
        if isinstance(v, (dict, list)):
            nombres_en_texte(v, fichier, '%s%s.' % (ou, k))
        elif isinstance(v, str):
            try:
                float(v)
            except ValueError:
                continue
            raise ValueError('%s : %s%s = "%s" est lu comme du texte. Écrire le nombre avec un point, ex. 1.0e-4'
                             % (fichier, ou, k, v))


def erreurs_lander(la):
    """Liste des valeurs impossibles du lander (vide si tout va bien)."""
    err = []
    if not la['m0'] > 0:
        err.append('lander.m0 = %g doit être > 0' % la['m0'])
    if not 0 < la['m_dry'] < la['m0']:
        err.append('lander.m_dry = %g doit être entre 0 et m0 = %g' % (la['m_dry'], la['m0']))
    if not la['isp'] > 0:
        err.append('lander.isp = %g doit être > 0' % la['isp'])
    if not la['t_max'] > 0:
        err.append('lander.t_max = %g doit être > 0' % la['t_max'])
    if not 0 <= la['t_min'] <= la['t_max']:
        err.append('lander.t_min = %g doit être entre 0 et t_max = %g' % (la['t_min'], la['t_max']))
    return err


def verifie(P, fichier=FICHIER, ou=''):
    """Valeurs physiquement impossibles : erreur tout de suite, avec la clé fautive."""
    nombres_en_texte(P, fichier, ou)
    err = erreurs_lander(P['lander'])
    if not -90 <= P['site']['lat_deg'] <= 90:
        err.append('site.lat_deg = %g doit être entre -90 et 90' % P['site']['lat_deg'])
    for k in ('mu', 'lu', 'tu', 'r_saturne', 'r_encelade'):
        if not P['cr3bp'][k] > 0:
            err.append('cr3bp.%s = %g doit être > 0' % (k, P['cr3bp'][k]))
    if not P['g0'] > 0:
        err.append('g0 = %g doit être > 0' % P['g0'])
    if err:
        raise ValueError('%s : %s' % (fichier, ' ; '.join(ou + e for e in err)))
    return P


with open(FICHIER, encoding='utf-8') as f:
    P = verifie(yaml.safe_load(f))
