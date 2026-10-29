"""Gravite d'Encelade vs Saturne en fonction de la position du vaisseau.

Gauche : accelerations [m/s^2] en fonction de l'altitude (gravite d'Encelade, maree de Saturne
sur l'axe et au pole, attraction brute de Saturne). Droite : carte du rapport exact
maree / gravite dans le plan (xi, zeta) qui contient Saturne et le pole Sud, avec la NRHO L2
de Boone. Figure : docs/figures/gravity_vs_saturn.png.
Lancer : python simulation/scripts/gravity_vs_saturn.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm

from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from simulation.boone import boone_orbits
from simulation import perturbations as pt

FIG = Path(__file__).resolve().parents[2] / 'docs' / 'figures' / 'gravity_vs_saturn.png'
cr3bp = saturn_enceladus_cr3bp()
p = pt.SystemParams.from_cr3bp(cr3bp)
R, KM2M = p.R, 1e3
D_HAT = np.array([-1.0, 0.0, 0.0])          # Saturne en -xi (xi pointe a l'oppose de Saturne)

# ---- accelerations en fonction de l'altitude ----------------------------------------------
h = np.logspace(0, np.log10(3000), 400)
r = R + h
g_enc = p.Gm / r ** 2 * KM2M
tide_axis = 2 * p.n ** 2 * r * KM2M
tide_pole = p.n ** 2 * r * KM2M
pull_saturn = p.GM / p.a ** 2 * KM2M
h_cross = pt.radius_for_ratio(p, 1.0) - R
print(f"Au sol : gravite d'Encelade {p.g0 * KM2M:.4f} m/s^2, maree axe {2 * p.n ** 2 * R * KM2M:.2e} m/s^2,"
      f" attraction brute de Saturne {pull_saturn:.3f} m/s^2 ({pull_saturn / (p.g0 * KM2M):.1f} g0)")
print(f"Maree (axe) = gravite d'Encelade a h = {h_cross:.0f} km")

# ---- carte du rapport exact dans le plan (xi, zeta) ---------------------------------------
L = 1500.0
xs = np.linspace(-L, L, 601)
XI, ZETA = np.meshgrid(xs, xs)
pos = np.stack([XI, np.zeros_like(XI), ZETA], axis=-1)
dist = np.linalg.norm(pos, axis=-1)
ratio = np.linalg.norm(pt.tidal_acc_exact(p, pos, D_HAT), axis=-1) / (p.Gm / np.maximum(dist, 1e-9) ** 2)
ratio = np.ma.masked_where(dist < R, ratio)

nrho = boone_orbits(cr3bp, ['NRHO L2'])['NRHO L2']
traj = (nrho.state_vec[:, :3] - np.asarray(cr3bp.m2_pos)) * p.a     # km, centre Encelade
r_L1, r_L2 = cr3bp.l1.gamma_i * p.a, cr3bp.l2.gamma_i * p.a
ratio_traj = (np.linalg.norm(pt.tidal_acc_exact(p, traj, D_HAT), axis=-1)
              / (p.Gm / np.linalg.norm(traj, axis=1) ** 2))
print(f"Le long de la NRHO L2 : rapport de {100 * ratio_traj.min():.2f} % (periapse) "
      f"a {100 * ratio_traj.max():.0f} % (apoapse)")

# ---- figure -------------------------------------------------------------------------------
INK, MUTED, GRID = '#0b0b0b', '#898781', '#e1e0d9'
C_ENC, C_SAT = '#2a78d6', '#eb6834'
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=150,
                               gridspec_kw={'width_ratios': [1.15, 1]})

ax1.plot(h, g_enc, color=C_ENC, lw=1.8, label='Gravité d\'Encelade  Gm/r²')
ax1.plot(h, tide_axis, color=C_SAT, lw=1.8, label='Marée de Saturne, axe  2n²r')
ax1.plot(h, tide_pole, color=C_SAT, lw=1.8, ls='--', label='Marée de Saturne, pôle Sud  n²r')
ax1.axhline(pull_saturn, color=MUTED, lw=1.2, ls=':')
ax1.text(1.2, pull_saturn * 1.25, 'attraction brute de Saturne GM/a² : sans effet sur le mouvement relatif',
         color=MUTED, fontsize=8)
ax1.axvline(h_cross, color=MUTED, lw=0.8, ls=(0, (4, 4)))
ax1.text(h_cross, 2e-5, f'marée = gravité \n{h_cross:.0f} km ', color=MUTED, fontsize=8, ha='right')
ax1.set(xscale='log', yscale='log', xlim=(1, 3000), ylim=(1e-5, 2),
        xlabel='Altitude au-dessus d\'Encelade (km)', ylabel='Accélération (m/s²)')
ax1.legend(loc='lower left', frameon=False, fontsize=8.5)
ax1.set_title('Accélérations en fonction de l\'altitude', loc='left', fontsize=10.5, color=INK)

im = ax2.pcolormesh(XI, ZETA, ratio, norm=LogNorm(vmin=3e-3, vmax=10), cmap='Blues', shading='auto',
                    rasterized=True)
cs = ax2.contour(XI, ZETA, ratio, levels=[0.01, 0.1, 1.0], colors=[INK], linewidths=0.7)
ax2.clabel(cs, fmt={0.01: '1 %', 0.1: '10 %', 1.0: '100 %'}, fontsize=8)
ax2.add_patch(plt.Circle((0, 0), R, color='#c3c2b7', zorder=3))
ax2.plot(traj[:, 0], traj[:, 2], color=C_SAT, lw=1.6, zorder=4, label='NRHO L2 de Boone (projection)')
for x_lp, name in ((-r_L1, 'L1'), (r_L2, 'L2')):
    ax2.plot(x_lp, 0, marker='o', ms=5, color=INK, zorder=5)
    ax2.text(x_lp, 60, name, color=INK, fontsize=8.5, ha='center', zorder=5)
ax2.annotate('vers Saturne', xy=(-L * 0.97, -L * 0.88), xytext=(-L * 0.45, -L * 0.88), color=INK, fontsize=8.5,
             va='center', arrowprops=dict(arrowstyle='->', color=INK, lw=0.9))
ax2.text(0, -R - 70, 'pôle Sud', color=INK, fontsize=8, ha='center', va='top', zorder=5)
ax2.set(xlim=(-L, L), ylim=(-L, L), aspect='equal', xlabel='ξ (km), opposé à Saturne', ylabel='ζ (km)')
ax2.legend(loc='upper left', frameon=False, fontsize=8.5)
ax2.set_title('Marée / gravité d\'Encelade dans le plan (ξ, ζ)', loc='left', fontsize=10.5, color=INK)
cb = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.03, ticks=[0.01, 0.1, 1, 10])
cb.ax.set_yticklabels(['1 %', '10 %', '100 %', '1000 %'])
cb.ax.tick_params(colors=MUTED, labelsize=8.5)
cb.outline.set_visible(False)

for ax in (ax1, ax2):
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.xaxis.label.set_color(INK); ax.yaxis.label.set_color(INK)
ax1.grid(True, which='major', color=GRID, lw=0.8)
fig.tight_layout()
FIG.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(FIG)
print(f"Figure : {FIG}")
