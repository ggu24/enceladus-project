"""Ratio maree de Saturne / gravite d'Encelade en fonction de l'altitude.

Trace eps(h) sur l'axe Saturne-Encelade (k=2) et au pole Sud (k=1), le J2 d'Encelade au pole,
les spheres classiques et la plage d'altitude balayee par les 4 orbites de Boone (SEMpy).
Figure : docs/figures/tidal_ratio.png. Lancer : python simulation/scripts/tidal_ratio.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from simulation.boone import boone_orbits
from simulation import perturbations as pt

J2_BOONE = 0.0025       # J2 d'Encelade (Boone, Table 1)
FIG = Path(__file__).resolve().parents[2] / 'docs' / 'figures' / 'tidal_ratio.png'

cr3bp = saturn_enceladus_cr3bp()
p = pt.SystemParams.from_cr3bp(cr3bp)
R = p.R

# ---- chiffres cles ------------------------------------------------------------------------
print(f"g0 = {p.g0 * 1e3:.4f} m/s^2, maree au sol (axe) = {2 * p.n ** 2 * R * 1e6:.3f} mm/s^2")
print(f"eps au sol : axe {100 * pt.tidal_ratio(p, R):.3f} %  (exact cote Saturne "
      f"{100 * pt.tidal_ratio_exact_axis(p, R):.3f} %), pole {100 * pt.tidal_ratio(p, R, 1):.3f} %")
for eps in (0.01, 0.05, 0.10, 1.0):
    print(f"eps = {100 * eps:5.0f} % (axe) a h = {pt.radius_for_ratio(p, eps) - R:7.1f} km")
r_L1, r_L2 = cr3bp.l1.gamma_i * cr3bp.L, cr3bp.l2.gamma_i * cr3bp.L
print(f"Chebotarev {pt.chebotarev_radius(p) - R:7.1f} km | SOI Laplace {pt.laplace_soi(p) - R:6.1f} km"
      f" | Hill {pt.hill_radius(p) - R:6.1f} km (L1 {r_L1 - R:.1f}, L2 {r_L2 - R:.1f} km, SEMpy)")
print(f"L_H = {p.hill_length:.0f} km, R / L_H = {R / p.hill_length:.3f}, "
      f"2 (R/L_H)^3 = {100 * 2 * (R / p.hill_length) ** 3:.3f} %")

orbits = boone_orbits(cr3bp)
h_min = min(o.m2_apsis['periapsis_altitude_dim'] for o in orbits.values())
h_max = max(o.m2_apsis['apoapsis_radius_dim'] - R for o in orbits.values())
for name, o in orbits.items():
    print(f"{name:11s} h_peri = {o.m2_apsis['periapsis_altitude_dim']:6.1f} km, "
          f"h_apo = {o.m2_apsis['apoapsis_radius_dim'] - R:7.1f} km")

# ---- figure -------------------------------------------------------------------------------
INK, MUTED, GRID = '#0b0b0b', '#898781', '#e1e0d9'
C_AXIS, C_POLE = '#2a78d6', '#eb6834'
h = np.logspace(0, np.log10(3000), 400)
fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
ax.axvspan(pt.laplace_soi(p) - R, pt.hill_radius(p) - R, color='#eda100', alpha=0.08, lw=0)
ax.axvspan(pt.hill_radius(p) - R, h[-1], color='#e34948', alpha=0.06, lw=0)
ax.plot(h, pt.tidal_ratio(p, R + h), color=C_AXIS, lw=1.8, label='Marée, axe Saturne–Encelade (2n²r)')
ax.plot(h, pt.tidal_ratio(p, R + h, 1), color=C_POLE, lw=1.8, ls='--', label='Marée, pôle Sud (n²r)')
ax.plot(h, pt.j2_radial_ratio_pole(p, R + h, J2_BOONE), color=MUTED, lw=1.4, ls=':',
        label=f'J2 d\'Encelade au pôle (J2 = {J2_BOONE})')
for r_mark, label in ((pt.laplace_soi(p), 'SOI de Laplace'), (pt.hill_radius(p), 'Hill (L1/L2)')):
    ax.axvline(r_mark - R, color=MUTED, lw=0.8, ls=(0, (4, 4)))
    ax.text(r_mark - R, 12, f' {label}\n {r_mark - R:.0f} km', color=MUTED, fontsize=8, va='top')
ax.annotate('', xy=(h_min, 3e-3), xytext=(h_max, 3e-3),
            arrowprops=dict(arrowstyle='|-|', color=MUTED, lw=0.8, shrinkA=0, shrinkB=0))
ax.text(0.85 * h_min, 3e-3, f'orbites de Boone ({h_min:.0f}–{h_max:.0f} km)',
        color=MUTED, fontsize=8, ha='right', va='center')
ax.set(xscale='log', yscale='log', xlim=(1, 3000), ylim=(2e-3, 20),
       xlabel='Altitude au-dessus d\'Encelade (km)', ylabel='Rapport à la gravité d\'Encelade')
ax.set_yticks([0.01, 0.1, 1, 10], ['1 %', '10 %', '100 %', '1000 %'])
ax.grid(True, which='major', color=GRID, lw=0.8)
for side in ('top', 'right'):
    ax.spines[side].set_visible(False)
for side in ('left', 'bottom'):
    ax.spines[side].set_color(GRID)
ax.tick_params(colors=MUTED, labelsize=9)
ax.xaxis.label.set_color(INK); ax.yaxis.label.set_color(INK)
ax.legend(loc='upper left', frameon=False, fontsize=8.5)
ax.set_title('Marée de Saturne / gravité d\'Encelade', loc='left', fontsize=11, color=INK)
fig.tight_layout()
FIG.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(FIG)
print(f"Figure : {FIG}")
