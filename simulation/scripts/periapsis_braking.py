"""Ou est le vaisseau au periapse des orbites de Boone, et ou finit un freinage brut depuis la ?

Pour chaque orbite (Table 5 de Boone, recorrigee avec SEMpy) : position au periapse dans le repere
du pole Sud (distance horizontale d, altitude h, vitesse), puis freinage pleine poussee a l'oppose
de la vitesse (loi brute, pas optimale) jusqu'a v < 5 m/s ou le sol, dans la dynamique complete
(maree exacte, J2, rotation). Lander ENCORE (simulation/descent.py).
Lancer : python simulation/scripts/periapsis_braking.py
"""
import numpy as np

from simulation.boone import boone_orbits, periapsis_state
from simulation.descent import EnceladusDescent
from simulation.saturn_enceladus import saturn_enceladus_cr3bp

model = EnceladusDescent()                      # site = pole Sud
R = model.R


def geometry(x):
    """(distance horizontale au site, altitude) en km."""
    r = x[:3]
    return np.hypot(r[0], r[1]) / 1e3, (np.linalg.norm(model.r_site + model.C @ r) - R) / 1e3


print("| Orbite | Periapse : d du pole | h | v | Freinage : duree | Fin : d du pole | Fin : h | Ergols |")
print("|---|---|---|---|---|---|---|---|")
for name, orbit in boone_orbits(saturn_enceladus_cr3bp()).items():
    x0 = model.from_cr3bp(periapsis_state(orbit))
    x, t, dt = x0.copy(), 0.0, 5.0
    while True:
        a_T = model.lander.T_max / np.exp(x[6])
        w = np.r_[-a_T * x[3:6] / np.linalg.norm(x[3:6]), a_T]
        x_next = model.propagate(x, np.array([0.0, dt]), [w])[-1]
        if geometry(x_next)[1] <= 0 or np.linalg.norm(x_next[3:6]) < 5.0:
            break
        x, t = x_next, t + dt
    d0, h0 = geometry(x0)
    d1, h1 = geometry(x)
    print(f"| {name} | {d0:.1f} km | {h0:.1f} km | {np.linalg.norm(x0[3:6]):.1f} m/s | {t / 60:.1f} min "
          f"| {d1:.0f} km | {h1:.1f} km | {np.exp(x0[6]) - np.exp(x[6]):.0f} kg |")
