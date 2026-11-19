"""Paramètres du guidage v2 (formulation v0, 19 nov. 2026).

v0 : déterministe (0 erreur), freinage SCvx de l'allumage jusqu'au sol, cône d'approche à l'atterrissage.
La dynamique vient de simulation/descent.py (déjà validée contre SEMpy) ; le guidage est réécrit ici.
"""
from simulation.descent import EnceladusDescent, Lander, J2_BOONE

ORBITE = 'NRHO L2'
H_P = 3.0        # km : périapse visé à la verticale du site
T_LEAD = 960.0   # s : allumage avant le périapse visé
T_B = 1800.0     # s : durée du freinage (fixe en v0)
N = 40           # nombre d'intervalles (45 s chacun)
T_MIN = 0.0      # N : poussée minimale (décision du 9 nov. avec Tomohiro : 0 <= T <= T_max)


def modele():
    """Modèle de vérité ET de guidage en v0 : CR3BP exact + J2, repère du site, longueurs en km."""
    return EnceladusDescent(saturn='exact', J2=J2_BOONE, lander=Lander(T_min=T_MIN), length_unit=1e3)
