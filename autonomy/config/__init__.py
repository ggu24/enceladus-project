"""Paramètres du guidage v2 (formulation v0, 19 nov. 2026).

v0 : déterministe (0 erreur), freinage SCvx de l'allumage jusqu'au sol, cône d'approche à l'atterrissage.
La dynamique vient de simulation/descent.py (déjà validée contre SEMpy) ; le guidage est réécrit ici.

Les valeurs sont dans autonomy/config/autonomy.yaml (guidage) et simulation/config/parametres.yaml (physique,
section `simulation` ici). Un test change ce qu'il veut avec config.charge(__file__), qui applique par-dessus le
.yaml du même nom à côté du test (autonomy/tests/test_auto_<nom>/test_auto_<nom>.yaml), y compris une section `simulation:` (même
structure que parametres.yaml). Ces changements valent pour tout ce que le test construit via config (modele(), cr3bp(), SIM),
sans toucher aux fichiers ni aux autres scripts.
"""
import copy
import glob
import os

import numpy as np
import yaml

import simulation.descent as descent
from simulation.config import P as P_SIM, nombres_en_texte, verifie as verifie_simulation
from simulation.descent import EnceladusDescent, Lander, LandingSite
from simulation.saturn_enceladus import saturn_enceladus_cr3bp

ICI = os.path.dirname(__file__)
DEFAUT = os.path.join(ICI, 'autonomy.yaml')
TESTS = os.path.normpath(os.path.join(ICI, '..', 'tests'))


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
    if not 0 <= sc['marge_poussee'] < 1:
        err.append('scvx.marge_poussee = %g doit être entre 0 et 1 (part de T_max réservée au suivi)' % sc['marge_poussee'])
    for k in ('su', 'lambda', 'poids_ergols'):
        if not sc[k] > 0:
            err.append('scvx.%s = %g doit être > 0' % (k, sc[k]))
    if not (isinstance(bo['itmax'], int) and bo['itmax'] >= 1):
        err.append('boucle.itmax = %r doit être un entier >= 1' % bo['itmax'])
    for k in ('delta_0', 'delta_min', 'delta_max', 'tol_defaut_r', 'tol_defaut_v', 'tol_dx', 'tol_defaut_m'):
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
    for k in ('n_tirages', 'n_par_erreur', 'graine', 'processus'):
        if not (isinstance(mc[k], int) and mc[k] >= 0):
            err.append('monte_carlo.%s = %r doit être un entier >= 0' % (k, mc[k]))
    for k, v in mc['sigma'].items():
        if not v >= 0:
            err.append('monte_carlo.sigma.%s = %g doit être >= 0' % (k, v))
    for k, v in mc['succes'].items():
        if not v > 0:
            err.append('monte_carlo.succes.%s = %g doit être > 0' % (k, v))
    lq = P['lqr']
    if lq['mode'] not in ('diag', 'complet'):
        err.append('lqr.mode = %r doit être diag ou complet' % lq['mode'])
    elif lq['mode'] == 'diag':
        for k, n in (('q', 7), ('qn', 7), ('r', 3)):
            if len(lq[k]) != n or min(lq[k]) < 0:
                err.append('lqr.%s doit avoir %d valeurs >= 0, reçu %s' % (k, n, lq[k]))
        if min(lq['r']) <= 0:
            err.append('lqr.r doit être > 0 (sinon la poussée est gratuite), reçu %s' % lq['r'])
        if not lq['rho'] > 0:
            err.append('lqr.rho = %g doit être > 0' % lq['rho'])
    else:
        for k, n, defpos in (('Q', 7, False), ('QN', 7, False), ('R', 3, True)):
            M = lq[k]
            if M is None or np.shape(M) != (n, n):
                err.append('lqr.%s doit être une matrice %dx%d en mode complet' % (k, n, n))
                continue
            M = np.asarray(M, float)
            v = np.linalg.eigvalsh(0.5 * (M + M.T))
            if not np.allclose(M, M.T) or v.min() < (1e-12 if defpos else -1e-12):
                err.append('lqr.%s doit être symétrique %s (valeurs propres %s)'
                           % (k, 'définie positive' if defpos else 'positive', np.round(v, 6)))
    wp = P['design']['waypoint']
    if not isinstance(wp['actif'], bool):
        err.append('design.waypoint.actif = %r doit être true ou false' % wp['actif'])
    if not wp['v_d_ms'] > 0:
        err.append('design.waypoint.v_d_ms = %g doit être > 0' % wp['v_d_ms'])
    if not 0 <= wp['h_c_m'] < wp['h_w_m']:
        err.append('il faut 0 <= design.waypoint.h_c_m < h_w_m (reçu %g, %g)' % (wp['h_c_m'], wp['h_w_m']))
    wc = wp['cone']
    if not isinstance(wc['actif'], bool):
        err.append('design.waypoint.cone.actif = %r doit être true ou false' % wc['actif'])
    if not 0 < wc['angle_deg'] < 90:
        err.append('design.waypoint.cone.angle_deg = %g doit être entre 0 et 90' % wc['angle_deg'])
    if not (isinstance(wc['noeuds'], int) and 1 <= wc['noeuds'] <= mi['n']):
        err.append('design.waypoint.cone.noeuds = %r doit être un entier entre 1 et mission.n = %r'
                   % (wc['noeuds'], mi['n']))
    if not wc['tol_m'] > 0:
        err.append('design.waypoint.cone.tol_m = %g doit être > 0' % wc['tol_m'])
    cs = P['ccsoc']
    if len(cs['w_sigma']) != 3 or min(cs['w_sigma']) <= 0:
        err.append('ccsoc.w_sigma doit avoir 3 valeurs > 0 (position m, vitesse m/s, ln m), reçu %s' % cs['w_sigma'])
    sf = cs['sigma_f']
    if sf['mode'] not in ('lqr_prop', 'lqr_mc', 'manuel'):
        err.append('ccsoc.sigma_f.mode = %r doit être lqr_prop, lqr_mc ou manuel' % sf['mode'])
    if not sf['marge'] >= 0:
        err.append('ccsoc.sigma_f.marge = %g doit être >= 0' % sf['marge'])
    for k in ('position_m', 'vitesse_ms'):
        if len(sf[k]) != 3 or min(sf[k]) <= 0:
            err.append('ccsoc.sigma_f.%s doit avoir 3 valeurs > 0, reçu %s' % (k, sf[k]))
    if not cs['poids_trace_sigma'] >= 0:
        err.append('ccsoc.poids_trace_sigma = %g doit être >= 0' % cs['poids_trace_sigma'])
    g = cs['gates']
    if not isinstance(g['actif'], bool):
        err.append('ccsoc.gates.actif = %r doit être true ou false' % g['actif'])
    for k in ('sigma_a', 'sigma_p_deg'):
        if not g[k] >= 0:
            err.append('ccsoc.gates.%s = %g doit être >= 0' % (k, g[k]))
    for k in ('eps_cone_total', 'eps_poussee'):
        if not 0 < cs[k] < 0.5:
            err.append('ccsoc.%s = %g doit être entre 0 et 0,5' % (k, cs[k]))
    if not 0 <= cs['seuil_direction'] < 1:
        err.append('ccsoc.seuil_direction = %g doit être entre 0 et 1' % cs['seuil_direction'])
    mg = cs['marges']
    if not (isinstance(mg['itmax'], int) and mg['itmax'] >= 1):
        err.append('ccsoc.marges.itmax = %r doit être un entier >= 1' % mg['itmax'])
    for k in ('facteur', 'facteur_infaisable'):
        if not mg[k] >= 1:
            err.append('ccsoc.marges.%s = %g doit être >= 1' % (k, mg[k]))
    for k in ('poussee_min_frac', 'tol_cone_m', 'tol_poussee_N'):
        if not mg[k] >= 0:
            err.append('ccsoc.marges.%s = %g doit être >= 0' % (k, mg[k]))
    vc = P['vol_complet']
    if not isinstance(vc['actif'], bool):
        err.append('vol_complet.actif = %r doit être true ou false' % vc['actif'])
    gr = vc['grille']
    for k in ('pas_fenetre_s', 'pas_libre_s', 'approche_s', 'pas_approche_s'):
        if not gr[k] > 0:
            err.append('vol_complet.grille.%s = %g doit être > 0' % (k, gr[k]))
    if not gr['debut_s'] < gr['fenetre_fin_s']:
        err.append('il faut vol_complet.grille.debut_s < fenetre_fin_s (reçu %g, %g)' % (gr['debut_s'], gr['fenetre_fin_s']))
    for tau in vc['references_s']:
        q = (tau - gr['debut_s']) / gr['pas_fenetre_s']
        if not (gr['debut_s'] <= tau < gr['fenetre_fin_s'] and abs(q - round(q)) < 1e-9):
            err.append('vol_complet.references_s : %g n\'est pas un nœud de la fenêtre de désorbitation' % tau)
    if len(vc['sx_libre']) != 7 or min(vc['sx_libre']) <= 0:
        err.append('vol_complet.sx_libre doit avoir 7 valeurs > 0, reçu %s' % vc['sx_libre'])
    for k in ('tol_rejeu_m', 'tol_rejeu_ms'):
        if not vc[k] > 0:
            err.append('vol_complet.%s = %g doit être > 0' % (k, vc[k]))
    if vc['transition'] not in ('progressive', 'saut'):
        err.append('vol_complet.transition = %r doit être progressive ou saut' % vc['transition'])
    if not (isinstance(vc['stagnation_n'], int) and vc['stagnation_n'] >= 1) or not vc['stagnation_seuil'] >= 0:
        err.append('vol_complet.stagnation_n (entier >= 1) et stagnation_seuil (>= 0) : reçu %r, %r'
                   % (vc['stagnation_n'], vc['stagnation_seuil']))
    if not (isinstance(vc['itmax'], int) and vc['itmax'] >= 1):
        err.append('vol_complet.itmax = %r doit être un entier >= 1' % vc['itmax'])
    rp = P['replanification']
    if not isinstance(rp['actif'], bool):
        err.append('replanification.actif = %r doit être true ou false' % rp['actif'])
    for k in ('tous_les', 'noeuds_min', 'itmax'):
        if not (isinstance(rp[k], int) and rp[k] >= 1):
            err.append('replanification.%s = %r doit être un entier >= 1' % (k, rp[k]))
    if not rp['tol_dx'] > 0:
        err.append('replanification.tol_dx = %g doit être > 0' % rp['tol_dx'])
    if rp['irrealisable'] not in ('appliquer', 'garder'):
        err.append('replanification.irrealisable = %r doit être appliquer ou garder' % rp['irrealisable'])
    if rp['suivi'] not in ('lqr', 'aucun'):
        err.append('replanification.suivi = %r doit être lqr ou aucun' % rp['suivi'])
    ar = P['arrivee']
    for k in ('position_m', 'vitesse_ms'):
        if len(ar[k]) != 3:
            err.append('arrivee.%s doit avoir 3 composantes (x sud, y est, z verticale), reçu %s' % (k, ar[k]))
    if len(ar['position_m']) == 3 and ar['position_m'][2] < 0:
        err.append('arrivee.position_m : z = %g m sous le niveau du site' % ar['position_m'][2])
    ergols = la['m0'] - la['m_dry']
    if not 0 <= sc['m_brulee'] <= ergols:
        err.append('scvx.m_brulee = %g kg doit être entre 0 et les ergols du lander, m0 - m_dry = %g kg'
                   % (sc['m_brulee'], ergols))
    if err:
        raise ValueError('%s : %s' % (fichier, ' ; '.join(err)))
    return P


def trouve_config(nom):
    """Chemin du .yaml d'une config de test. nom peut être :
      - le __file__ d'un test (test_cone.py -> test_cone.yaml à côté) ;
      - un chemin vers un .yaml ;
      - un nom court (« test_cone », « mon_essai ») cherché dans tous les dossiers de autonomy/tests/."""
    if nom.endswith('.py'):
        nom = nom[:-3] + '.yaml'
    if os.path.exists(nom):
        return nom
    trouves = glob.glob(os.path.join(TESTS, '**', os.path.basename(nom).removesuffix('.yaml') + '.yaml'),
                        recursive=True)
    if len(trouves) == 1:
        return trouves[0]
    dispo = sorted(os.path.relpath(p, TESTS) for p in glob.glob(os.path.join(TESTS, '**', '*.yaml'), recursive=True))
    raise FileNotFoundError('config de test %s : %s (configs disponibles : %s)'
                            % (nom, 'plusieurs fichiers de ce nom' if trouves else 'introuvable', ', '.join(dispo)))


def resultats(fichier_test):
    """Dossier des résultats d'un test : le dossier de la config de test chargée (png, npz, csv directement dedans).
    autonomy/tests/test_auto_cone/test_auto_cone.py lancé seul -> autonomy/tests/test_auto_cone/ ;
    lancé avec test_auto_stationnaire_50m -> autonomy/tests/test_auto_stationnaire_50m/.
    Sans config de test (autonomy.yaml seul) : le dossier du script."""
    d = os.path.dirname(os.path.abspath(FICHIER if os.path.abspath(FICHIER) != os.path.abspath(DEFAUT) else fichier_test))
    os.makedirs(d, exist_ok=True)
    return d


def ecrit_resume(dossier, grandeurs):
    """Écrit <dossier>/resume.json : les grandeurs clés d'un test (nombres ou texte), lues par les balayages
    (autonomy/analyse/balayage.py). Les nombres numpy sont convertis."""
    import json
    d = {k: (v if isinstance(v, str) else float(v)) for k, v in grandeurs.items()}
    with open(os.path.join(dossier, 'resume.json'), 'w', encoding='utf-8') as fh:
        json.dump(d, fh, ensure_ascii=False, indent=1)


def _applique(P, fichier, vus=()):
    """Fusionne la config de test `fichier` dans P. Si elle contient `herite: <autre config>`, celle-ci est
    appliquée d'abord : une variante ne contient que ce qui change par rapport à la config dont elle hérite."""
    if fichier in vus:
        raise ValueError('héritage circulaire entre configs : %s' % ' -> '.join(vus + (fichier,)))
    c = _lit(fichier)
    parent = c.pop('herite', None)
    if parent:
        _applique(P, trouve_config(parent), vus + (fichier,))
    _fusionne(P, c)


def charge(nom=None):
    """(Re)charge autonomy.yaml + simulation/config/parametres.yaml (section `simulation`), puis la config de test
    `nom` par-dessus si elle est donnée (voir trouve_config)."""
    global P, FICHIER, SIM, ORBITE, H_P, T_LEAD, T_B, N, T_MIN, CIBLAGE, SCVX, BOUCLE, CONE, MONTE_CARLO, LQR, ARRIVEE, REPLANIF, DESIGN, CCSOC, VOL_COMPLET
    P, fichier = _lit(DEFAUT), DEFAUT
    P['simulation'] = copy.deepcopy(P_SIM)              # copie : parametres.yaml n'est jamais modifié
    if nom:
        fichier = trouve_config(nom)
        _applique(P, fichier)
    _verifie(P, fichier)
    FICHIER = fichier
    SIM = P['simulation']
    mi = P['mission']
    ORBITE = mi['orbite']
    H_P = float(mi['h_p'])         # km : périapse visé à la verticale du site
    T_LEAD = float(mi['t_lead'])   # s : allumage avant le périapse visé
    T_B = float(mi['t_b'])         # s : durée du freinage (fixe en v0)
    N = int(mi['n'])               # nombre d'intervalles
    T_MIN = float(SIM['lander']['t_min'])   # N : poussée minimale (simulation.lander.t_min)
    CIBLAGE, SCVX, BOUCLE, CONE = P['ciblage'], P['scvx'], P['boucle'], P['cone']
    MONTE_CARLO, LQR, ARRIVEE, REPLANIF = P['monte_carlo'], P['lqr'], P['arrivee'], P['replanification']
    DESIGN, CCSOC, VOL_COMPLET = P['design'], P['ccsoc'], P['vol_complet']
    descent.G0 = float(SIM['g0'])  # lu à l'appel par Lander.alpha
    return P


charge()


def x_but():
    """État visé à t_N (6 composantes : position km, vitesse km/s, repère du site) : le waypoint (h_w e_z, -v_d e_z)
    si design.waypoint.actif, sinon la section arrivee."""
    wp = DESIGN['waypoint']
    if wp['actif']:
        return np.array([0.0, 0.0, wp['h_w_m'], 0.0, 0.0, -wp['v_d_ms']]) / 1e3
    return np.r_[np.asarray(ARRIVEE['position_m'], float), np.asarray(ARRIVEE['vitesse_ms'], float)] / 1e3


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
