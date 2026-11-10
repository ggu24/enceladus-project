"""Vitesse balistique au pole Sud fixee par la constante de Jacobi, pour les 4 orbites de Boone.

En CR3BP, sur un arc sans poussee, $C = 2\\Omega - v^2$ est conserve (repere synodique), donc un
vaisseau qui arrive au sol au pole Sud sans avoir pousse a la vitesse synodique
$v_{sol} = \\sqrt{2\\Omega(pole) - C}$, quel que soit l'endroit de l'orbite d'ou il part.
Une poussee change C selon $dC/dt = -2\\, v \\cdot a_T$ : une desorbitation de ~2 m/s a ~69 m/s
(apoapse) la deplace peu. C'est une estimation de ce qu'il faut freiner, pas une borne stricte.
Journal : docs/recherche/journal/2026-11-10.md.
Lancer : python simulation/scripts/jacobi_ground_speed.py
"""
import numpy as np

from simulation.boone import boone_orbits
from simulation.descent import EnceladusDescent
from simulation.saturn_enceladus import saturn_enceladus_cr3bp

model = EnceladusDescent()
mu, V_unit = model.mu, model.a * model.n          # unite de vitesse CR3BP [m/s]


def Omega(p):
    """Potentiel effectif adimensionne du CR3BP (SEMpy : Saturne en -mu, Encelade en 1 - mu)."""
    x, y, z = p
    r1 = np.sqrt((x + mu) ** 2 + y ** 2 + z ** 2)
    r2 = np.sqrt((x - 1 + mu) ** 2 + y ** 2 + z ** 2)
    return 0.5 * (x * x + y * y) + (1 - mu) / r1 + mu / r2


pole = np.array([1 - mu, 0.0, -model.R / model.a])
v_esc = np.sqrt(2 * model.Gm / model.R)
print(f"Vitesse de liberation au sol (2 corps) : {v_esc:.1f} m/s")
print("| Orbite | C | derive de C le long de l'orbite | v_sol au pole (synodique) |")
print("|---|---|---|---|")
for name, orbit in boone_orbits(saturn_enceladus_cr3bp()).items():
    S = orbit.state_vec[:, :6]
    C = 2 * np.array([Omega(s[:3]) for s in S]) - np.sum(S[:, 3:] ** 2, axis=1)
    v_sol = np.sqrt(2 * Omega(pole) - C.mean()) * V_unit
    print(f"| {name} | {C.mean():.10f} | {np.ptp(C):.1e} | {v_sol:.1f} m/s |")
