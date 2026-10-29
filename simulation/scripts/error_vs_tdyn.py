"""Erreur du modele 2 corps (vs CR3BP) en fonction de la duree en temps dynamiques t / t_dyn.

Pour un arc court, Delta r / r0 = 1/2 eps (t / t_dyn)^2 avec eps = k n^2 r0^3 / Gm :
en divisant par eps et en prenant t / t_dyn en abscisse, tous les cas tombent sur la meme
courbe 1/2 (t / t_dyn)^2 (k = 2) ou 1/4 (t / t_dyn)^2 (k = 1), tant que t < t_dyn.
Figure : docs/figures/error_vs_tdyn.png. Lancer : python simulation/scripts/error_vs_tdyn.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from simulation.boone import boone_orbits, periapsis_state
from simulation import perturbations as pt

FIG = Path(__file__).resolve().parents[2] / 'docs' / 'figures' / 'error_vs_tdyn.png'
N_TDYN = 30.0                                   # duree max en temps dynamiques
cr3bp = saturn_enceladus_cr3bp()
p = pt.SystemParams.from_cr3bp(cr3bp)
mu, LU, TU = p.mu, p.a, 1.0 / p.n
R_adim = p.R / LU


def polar_circular(h):
    """Orbite circulaire polaire d'altitude h [km], plan (xi, zeta) contenant Saturne."""
    r_c = (p.R + h) / LU
    return np.array([r_c, 0.0, 0.0, 0.0, -r_c, np.sqrt(mu / r_c)])


CASES = [(f'Orbite polaire, {h:.0f} km', polar_circular(h)) for h in (30.0, 100.0, 250.0)]
CASES += [('Chute libre, 30 km au-dessus du pôle Sud',
           np.array([0.0, 0.0, -(p.R + 30.0) / LU, 0.0, 0.0, 0.0])),
          ('NRHO L2 de Boone, depuis le périapse',
           pt.barycentric_to_enceladus(periapsis_state(boone_orbits(cr3bp, ['NRHO L2'])['NRHO L2']), mu))]

results = []
for name, s0 in CASES:
    r0 = np.linalg.norm(s0[:3]) * LU
    td = pt.t_dyn(p, r0)
    eps2 = pt.tidal_ratio(p, r0, k=2)
    t_grid = np.concatenate([[0.0], np.logspace(np.log10(0.01), np.log10(N_TDYN), 300) * td]) / TU
    t, err = pt.model_error(s0, t_grid, mu, R_adim, models=('2body',))
    tau = t * TU / td                                    # t / t_dyn
    rel = err['2body'] * LU / r0                         # Delta r / r0
    results.append((name, r0, td, eps2, tau, rel))
    i1 = np.argmin(np.abs(tau - 0.1))
    print(f"{name:42s} h0 = {r0 - p.R:6.1f} km  t_dyn = {td / 60:5.1f} min  eps(k=2) = {100 * eps2:5.2f} %"
          f"  fin a {tau[-1]:5.1f} t_dyn | a 0,1 t_dyn : (Delta r/r0)/eps = {rel[i1] / eps2:.4f}"
          f" (1/2 x 0,01 = 0,005 ; 1/4 x 0,01 = 0,0025)")

# ---- figure -------------------------------------------------------------------------------
INK, MUTED, GRID = '#0b0b0b', '#898781', '#e1e0d9'
COLORS = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4']
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), dpi=150)
tt = np.logspace(-2, np.log10(N_TDYN), 200)
for (name, r0, td, eps2, tau, rel), c in zip(results, COLORS):
    style = dict(color=c, lw=1.6, label=name)
    if name.startswith('Chute'):                  # meme debut que la NRHO : pointilles par-dessus
        style.update(ls='--', lw=2.0, zorder=5)
    ax1.plot(tau[1:], rel[1:] * r0 * 1e3, **style)
    ax2.plot(tau[1:], rel[1:] / eps2, **style)
ax2.fill_between(tt, 0.25 * tt ** 2, 0.5 * tt ** 2, color=MUTED, alpha=0.2, lw=0,
                 label='¼ à ½ (t/t_dyn)²  (k = 1 à 2)')
for ax in (ax1, ax2):
    ax.axvline(1.0, color=MUTED, lw=0.8, ls=(0, (4, 4)))
    ax.set(xscale='log', yscale='log', xlim=(0.01, N_TDYN))
    ax.set_xlabel('Durée de l\'arc en temps dynamiques  t / t_dyn', color=INK)
    ax.grid(True, which='major', color=GRID, lw=0.8)
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=9)
ax1.text(1.0, 2e-3, ' t = t_dyn', color=MUTED, fontsize=8)
ax1.set(ylim=(1e-3, 1e7))
ax1.set_yticks([1e-3, 1, 1e3, 1e6], ['1 mm', '1 m', '1 km', '1000 km'])
ax1.set_ylabel('Écart de position 2 corps vs CR3BP', color=INK)
ax1.set_title('Erreur brute', loc='left', fontsize=10.5, color=INK)
ax1.legend(loc='upper left', frameon=False, fontsize=8, title='mêmes couleurs à droite',
           title_fontsize=8)
ax2.set(ylim=(1e-5, 1e3))
ax2.set_ylabel('(Δr / r₀) / ε   avec ε = 2n²r₀³/Gm', color=INK)
ax2.set_title('Erreur normalisée : tous les cas se superposent tant que t < t_dyn',
              loc='left', fontsize=10.5, color=INK)
ax2.legend(handles=ax2.get_legend_handles_labels()[0][-1:], loc='upper left', frameon=False, fontsize=8.5)
fig.tight_layout()
FIG.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(FIG)
print(f"Figure : {FIG}")
