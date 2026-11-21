"""Paramètres du guidage v2 (formulation v0, 19 nov. 2026).

v0 : déterministe (0 erreur), freinage SCvx de l'allumage jusqu'au sol, cône d'approche à l'atterrissage.
La dynamique vient de simulation/descent.py (déjà validée contre SEMpy) ; le guidage est réécrit ici.

Les valeurs sont dans autonomy/config/autonomy.yaml (guidage) et simulation/config/parametres.yaml (physique,
section `simulation` ici). Un test change ce qu'il veut avec config.charge('<nom>'), qui applique
autonomy/tests/configs/<nom>.yaml par-dessus, y compris une section `simulation:` (même structure que
parametres.yaml). Ces changements valent pour tout ce que le test construit via config (modele(), cr3bp(), SIM),
sans toucher aux fichiers ni aux autres scripts.
"""
import copy
import os

import yaml

import simulation.descent as descent
from simulation.config import P as P_SIM, nombres_en_texte, verifie as verifie_simulation
from simulation.descent import EnceladusDescent, Lander, LandingSite
from simulation.saturn_enceladus import saturn_enceladus_cr3bp

ICI = os.path.dirname(__file__)
DEFAUT = os.path.join(ICI, 'autonomy.yaml')
CONFIGS_TESTS = os.path.join(ICI, '..', 'tests', 'configs')


def _lit(f):
    with open(f, encoding='utf-8') as fh:
        return yaml.safe_load(fh) or {}


def _fusionne(base, modif, ou=''):
    """Écrase dans base les clés de modif (récursif). Une clé inconnue est une faute de frappe : erreur."""
    for k, v in modif.items():
        if v is None:                       # clé laissée vide (ex. « lander: » tout commenté) : rien à changer
            continue
        if k not in base:
            aide = ' (paramètre de simulation : le mettre sous « simulation: »)' if not ou and k in P_SIM else ''
            raise KeyError('clé inconnue dans la config : %s%s%s' % (ou, k, aide))
        base[k] = _fusionne(base[k], v, ou + k + '.') if isinstance(v, dict) else v
    return base


def _verifie(P, fichier):
    """Valeurs impossibles ou incohérentes : erreur tout de suite, avec la clé fautive."""
    verifie_simulation(P['simulation'], fichier, 'simulation.')
    nombres_en_texte(P, fichier)
    mi, ci, sc, bo, co, la = (P['mission'], P['ciblage'], P['scvx'], P['boucle'], P['cone'],
                              P['simulation']['lander'])
    err = []
    if mi['orbite'] not in P['simulation']['orbites_boone']:
        err.append('mission.orbite = "%s" inconnue (choix : %s)'
                   % (mi['orbite'], ', '.join(P['simulation']['orbites_boone'])))
    for k in ('h_p', 't_lead', 't_b'):
        if not mi[k] > 0:
            err.append('mission.%s = %g doit être > 0' % (k, mi[k]))
    if not (isinstance(mi['n'], int) and mi['n'] >= 1):
        err.append('mission.n = %r doit être un entier >= 1' % mi['n'])
    for k in ('n_etapes', 'itmax', 'n_points_periapse'):
        if not (isinstance(ci[k], int) and ci[k] >= 1):
            err.append('ciblage.%s = %r doit être un entier >= 1' % (k, ci[k]))
    if len(sc['sx']) != 7 or min(sc['sx']) <= 0:
        err.append('scvx.sx doit avoir 7 valeurs > 0 (r, v, z), reçu %s' % sc['sx'])
    for k in ('su', 'lambda', 'poids_ergols'):
        if not sc[k] > 0:
            err.append('scvx.%s = %g doit être > 0' % (k, sc[k]))
    if not (isinstance(bo['itmax'], int) and bo['itmax'] >= 1):
        err.append('boucle.itmax = %r doit être un entier >= 1' % bo['itmax'])
    for k in ('delta_0', 'delta_min', 'delta_max', 'tol_defaut_r', 'tol_defaut_v', 'tol_dx'):
        if not bo[k] > 0:
            err.append('boucle.%s = %g doit être > 0' % (k, bo[k]))
    if not bo['delta_min'] <= bo['delta_0'] <= bo['delta_max']:
        err.append('il faut boucle.delta_min <= delta_0 <= delta_max (reçu %g, %g, %g)'
                   % (bo['delta_min'], bo['delta_0'], bo['delta_max']))
    if not 0 <= bo['rho_rejet'] < bo['rho_bon'] <= 1:
        err.append('il faut 0 <= boucle.rho_rejet < rho_bon <= 1 (reçu %g, %g)' % (bo['rho_rejet'], bo['rho_bon']))
    if not bo['facteur_delta'] > 1:
        err.append('boucle.facteur_delta = %g doit être > 1' % bo['facteur_delta'])
    if not isinstance(co['actif'], bool):
        err.append('cone.actif = %r doit être true ou false' % co['actif'])
    if not 0 < co['angle_deg'] < 90:
        err.append('cone.angle_deg = %g doit être entre 0 et 90' % co['angle_deg'])
    if not (isinstance(co['noeuds'], int) and 1 <= co['noeuds'] <= mi['n']):
        err.append('cone.noeuds = %r doit être un entier entre 1 et mission.n = %r' % (co['noeuds'], mi['n']))
    if not co['tol_m'] > 0:
        err.append('cone.tol_m = %g doit être > 0' % co['tol_m'])
    mc = P['monte_carlo']
    for k in ('n_tirages', 'n_par_erreur', 'graine'):
        if not (isinstance(mc[k], int) and mc[k] >= 0):
            err.append('monte_carlo.%s = %r doit être un entier >= 0' % (k, mc[k]))
    for k, v in mc['sigma'].items():
        if not v >= 0:
            err.append('monte_carlo.sigma.%s = %g doit être >= 0' % (k, v))
    for k, v in mc['succes'].items():
        if not v > 0:
            err.append('monte_carlo.succes.%s = %g doit être > 0' % (k, v))
    ergols = la['m0'] - la['m_dry']
    if not 0 <= sc['m_brulee'] <= ergols:
        err.append('scvx.m_brulee = %g kg doit être entre 0 et les ergols du lander, m0 - m_dry = %g kg'
                   % (sc['m_brulee'], ergols))
    if err:
        raise ValueError('%s : %s' % (fichier, ' ; '.join(err)))
    return P


def charge(nom=None):
    """(Re)charge autonomy.yaml + simulation/config/parametres.yaml (section `simulation`), puis
    autonomy/tests/configs/<nom>.yaml par-dessus si nom est donné."""
    global P, SIM, ORBITE, H_P, T_LEAD, T_B, N, T_MIN, CIBLAGE, SCVX, BOUCLE, CONE, MONTE_CARLO
    P, fichier = _lit(DEFAUT), DEFAUT
    P['simulation'] = copy.deepcopy(P_SIM)              # copie : parametres.yaml n'est jamais modifié
    if nom:
        fichier = nom if nom.endswith('.yaml') else os.path.join(CONFIGS_TESTS, nom + '.yaml')
        if not os.path.exists(fichier):
            raise FileNotFoundError('config de test introuvable : %s (fichiers disponibles : %s)'
                                    % (fichier, ', '.join(sorted(os.listdir(CONFIGS_TESTS)))))
        _fusionne(P, _lit(fichier))
    _verifie(P, fichier)
    SIM = P['simulation']
    mi = P['mission']
    ORBITE = mi['orbite']
    H_P = float(mi['h_p'])         # km : périapse visé à la verticale du site
    T_LEAD = float(mi['t_lead'])   # s : allumage avant le périapse visé
    T_B = float(mi['t_b'])         # s : durée du freinage (fixe en v0)
    N = int(mi['n'])               # nombre d'intervalles
    T_MIN = float(SIM['lander']['t_min'])   # N : poussée minimale (simulation.lander.t_min)
    CIBLAGE, SCVX, BOUCLE, CONE = P['ciblage'], P['scvx'], P['boucle'], P['cone']
    MONTE_CARLO = P['monte_carlo']
    descent.G0 = float(SIM['g0'])  # lu à l'appel par Lander.alpha
    return P


charge()


def cr3bp():
    """CR3BP Saturne-Encelade construit avec SIM['cr3bp'] (et non les valeurs figées à l'import de SEMpy)."""
    c = SIM['cr3bp']
    return saturn_enceladus_cr3bp(mu=c['mu'], lu=c['lu'], tu=c['tu'], r1=c['r_saturne'], r2=c['r_encelade'])


def orbites():
    """Table des orbites de Boone de SIM, au format de simulation.boone.BOONE_TABLE5."""
    return {nom: tuple(v) for nom, v in SIM['orbites_boone'].items()}


def modele():
    """Modèle de vérité ET de guidage en v0 : CR3BP exact + J2, repère du site, longueurs en km.
    Toutes les valeurs physiques viennent de SIM (parametres.yaml + section simulation de la config de test)."""
    la, si = SIM['lander'], SIM['site']
    lander = Lander(m0=float(la['m0']), m_dry=float(la['m_dry']), isp=float(la['isp']), T_max=float(la['t_max']),
                    T_min=T_MIN)
    site = LandingSite(lat_deg=float(si['lat_deg']), lon_deg=float(si['lon_deg']), altitude=float(si['altitude']))
    return EnceladusDescent(site=site, lander=lander, saturn='exact', J2=float(SIM['j2']), length_unit=1e3,
                            cr3bp=cr3bp())
