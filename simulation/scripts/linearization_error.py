"""Erreur de la gravite d'Encelade linearisee au site (ce que fait le LCvx), comparee a la maree.

Repere du site au pole Sud, gravite point-masse (sans J2). Pour une position r = (x, y, z) par
rapport au site (z vers le haut, d = sqrt(x^2 + y^2) a l'horizontale) :
    exact      a(r) = -Gm (R_S + r) / |R_S + r|^3
    linearise  a_lin(r) = a(R_S) + G(R_S) r,   G = (Gm / R^3) (3 e3 e3^T - I)
    ordre 2    |a - a_lin| / g0 ~ 3 / (2 R^2) sqrt(d^4 + 4 z^4)
Les autres termes (Coriolis, centrifuge, maree de Hill) sont lineaires : le LCvx les represente
exactement. Lancer : python simulation/scripts/linearization_error.py
"""
import numpy as np

from simulation.descent import EnceladusDescent

g_only = EnceladusDescent(J2=0.0, saturn='none', rotation=False)
exact = EnceladusDescent(J2=0.0, saturn='exact', rotation=False)
hill = EnceladusDescent(J2=0.0, saturn='hill', rotation=False)
R, g0 = g_only.R, np.linalg.norm(g_only.accel(np.zeros(3), np.zeros(3)))
A, _, c = g_only.linearize(g_only.x_site())

CASES = [(0, 2), (0, 5), (0, 10), (0, 30), (10, 0), (100, 30)]      # (d, z) en km
print(f"R = {R / 1e3:.1f} km, g0 = {g0:.4f} m/s^2\n")
print("| d (km) | z (km) | ordre 2 | exact | maree | ecart Hill - CR3BP |")
print("|---|---|---|---|---|---|")
for d_km, z_km in CASES:
    r = np.array([d_km, 0.0, z_km]) * 1e3
    x = g_only.state(r, np.zeros(3), 3000.0)
    a_true = g_only.f(x, np.zeros(4))[3:6]
    err = np.linalg.norm(a_true - (A @ x + c)[3:6]) / g0
    order2 = 1.5 / R ** 2 * np.sqrt(r[0] ** 4 + 4 * r[2] ** 4)
    t_ex = exact.accel(r, np.zeros(3)) - a_true
    t_hi = hill.accel(r, np.zeros(3)) - a_true
    print(f"| {d_km} | {z_km} | {100 * order2:.3f} % | {100 * err:.3f} % | {100 * np.linalg.norm(t_ex) / g0:.2f} % "
          f"| {100 * np.linalg.norm(t_ex - t_hi) / g0:.4f} % |")


def crossing(direction, level):
    """Distance (km) le long de direction ou l'erreur exacte atteint level (en fraction de g0)."""
    for s in np.linspace(0.01, 100, 100000):
        r = np.asarray(direction, float) * s * 1e3
        x = g_only.state(r, np.zeros(3), 3000.0)
        if np.linalg.norm(g_only.f(x, np.zeros(4))[3:6] - (A @ x + c)[3:6]) / g0 >= level:
            return s
    return None


tide_site = np.linalg.norm(exact.accel(np.zeros(3), np.zeros(3)) - g_only.accel(np.zeros(3), np.zeros(3))) / g0
for lab, level in (("0,1 % de g0", 1e-3), (f"la maree au site ({100 * tide_site:.2f} % de g0)", tide_site)):
    print(f"\nErreur = {lab} : a z = {crossing([0, 0, 1], level):.1f} km a la verticale, "
          f"a d = {crossing([1, 0, 0], level):.1f} km a l'horizontale")
