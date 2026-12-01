"""Segment vertical après le waypoint (analytique, pas un deuxième SCvx). Paramètres : design.waypoint.

Le SCvx s'arrête au waypoint, h_w au-dessus du site, en descente verticale à v_d (repère du site, e_z = e3) :
    r_N = h_w e_z,   v_N = -v_d e_z                       (config.x_but())
Ensuite, descente à vitesse constante v_d de h_w à h_c, poussée = poids (T = m g_E vers le haut), puis moteur coupé
et chute libre de h_c au sol (h_c = 0 : pas de coupure, le moteur pousse jusqu'au contact).

Ergols du segment (pertes par gravité seulement, la vitesse ne change pas) :
    dv = g_E (h_w - h_c) / v_d,      m_vert = m_N (1 - exp(-dv / (Isp g0)))
La contrainte du SOCP  m_N - m_vert >= m_dry  s'écrit exactement  z_N >= ln m_dry + dv / (Isp g0)  (linéaire en z).
g_E : gravité du modèle de dynamique au waypoint (point masse + J2 + Saturne, repère tournant), le long de -e_z.
"""
import numpy as np
from autonomy import config


def actif():
    return bool(config.DESIGN['waypoint']['actif'])


def g_E(m):
    """Gravité verticale (m/s^2, > 0) du modèle au waypoint, au repos."""
    h_w = config.DESIGN['waypoint']['h_w_m'] / 1e3
    return float(-m.accel(np.array([0.0, 0.0, h_w]), np.zeros(3))[2] * m.L)          # km/s^2 -> m/s^2


def dv_vertical(m):
    """dv (m/s) du segment vertical : pertes par gravité de h_w à h_c à v_d."""
    w = config.DESIGN['waypoint']
    return g_E(m) * (w['h_w_m'] - w['h_c_m']) / w['v_d_ms']


def z_min_final(m):
    """Borne basse de z_N = ln m_N : ln m_dry, plus de quoi faire le segment vertical si le waypoint est actif."""
    z = np.log(m.lander.m_dry)
    return z + dv_vertical(m) * m.lander.alpha if actif() else z


def segment_vertical(m, m_N):
    """Bilan du segment vertical depuis le waypoint avec la masse m_N (kg). Renvoie un dict (unités SI)."""
    w = config.DESIGN['waypoint']
    g, a = g_E(m), m.lander.alpha                                  # a = 1 / (Isp g0), s/m
    h_w, v_d, h_c = w['h_w_m'], w['v_d_ms'], w['h_c_m']
    duree = (h_w - h_c) / v_d
    dv = g * duree
    m_c = m_N * np.exp(-dv * a)                                    # masse à la coupure (= au contact)
    v_contact = np.sqrt(v_d ** 2 + 2 * g * h_c)
    return dict(g_E=g, duree_s=duree, dv_ms=dv, ergols_kg=m_N - m_c, masse_contact_kg=m_c,
                marge_seche_kg=m_c - m.lander.m_dry, T_debut_N=m_N * g, T_fin_N=m_c * g,
                chute_s=(v_contact - v_d) / g, v_contact_ms=v_contact, v_contact_ok=bool(v_contact <= 1.0),
                h_c_max_m=max(0.0, (1.0 - v_d ** 2) / (2 * g)))       # coupure la plus haute avec v_contact <= 1 m/s
