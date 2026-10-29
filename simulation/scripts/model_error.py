"""Erreur de modele en fonction de la duree : 2 corps et Hill compares au CR3BP.

Meme etat initial, trois modeles (cf. simulation/perturbations.py), ecart de position
||r_modele - r_CR3BP|| en fonction du temps, compare a la formule 1/2 k n^2 r0 t^2.
Trois cas : chute libre au-dessus du pole Sud, NRHO L2 de Boone depuis son periapse,
orbite circulaire polaire basse. Figure : docs/figures/model_error.png.
Lancer : python simulation/scripts/model_error.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from simulation.boone import boone_orbits, periapsis_state
from simulation import perturbations as pt

FIG = Path(__file__).resolve().parents[2] / 'docs' / 'figures' / 'model_error.png'
cr3bp = saturn_enceladus_cr3bp()
p = pt.SystemParams.from_cr3bp(cr3bp)
mu, LU, TU = p.mu, p.a, 1.0 / p.n
R_adim = p.R / LU
HOUR, DAY = 3600.0, 86400.0

# ---- etats initiaux (unites CR3BP, centres sur Encelade) ----------------------------------
h_drop = 30.0
drop = np.array([0.0, 0.0, -(p.R + h_drop) / LU, 0.0, 0.0, 0.0])      # repos dans le repere lie

nrho = pt.barycentric_to_enceladus(periapsis_state(boone_orbits(cr3bp, ['NRHO L2'])['NRHO L2']), mu)

h_circ = 50.0
r_c = (p.R + h_circ) / LU
v_c = np.sqrt(mu / r_c)                    # vitesse circulaire inertielle (adim)
# plan orbital (xi, zeta), contenant la direction de Saturne ; v_synodique = v_inertielle - n x r
polar = np.array([r_c, 0.0, 0.0, 0.0, -r_c, v_c])

CASES = [
    (f'Chute libre, {h_drop:.0f} km au-dessus du pôle Sud', drop, 1 * HOUR),
    ('NRHO L2 de Boone, depuis le périapse', nrho, 6 * HOUR),
    (f'Orbite circulaire polaire à {h_circ:.0f} km', polar, 3 * DAY),
]


def impact_time(model, s0, t_end):
    t, _, t_ev, _ = pt.EnceladusCenteredPropagator(model, mu).propagate(
        [0.0, t_end / TU], s0, pt.impact_event(R_adim))
    return t_ev[0][0] * TU if len(t_ev[0]) else None


# ---- calcul -------------------------------------------------------------------------------
results = []
for name, s0, t_end in CASES:
    r0 = np.linalg.norm(s0[:3]) * LU
    t_query = [tq for tq in (60, 600, HOUR, 6 * HOUR, DAY) if tq <= t_end]
    t_grid = np.unique(np.concatenate([[0.0], np.logspace(0, np.log10(t_end), 300), t_query])) / TU
    t, err = pt.model_error(s0, t_grid, mu, R_adim)
    t_s, err_m = t * TU, {m: e * LU * 1e3 for m, e in err.items()}
    impacts = {model: impact_time(model, s0, t_end) for model in ('cr3bp', '2body', 'hill')}
    results.append((name, r0, t_s, err_m, impacts['cr3bp']))
    print(f"\n{name}  (r0 = {r0:.1f} km, h0 = {r0 - p.R:.1f} km, t_dyn = {pt.t_dyn(p, r0) / 60:.1f} min)")
    for model, ti in impacts.items():
        print(f"   impact {model:5s} : " + ('aucun' if ti is None else f"{ti:9.1f} s = {ti / 60:7.2f} min = {ti / HOUR:5.2f} h"))
    for tq in (60, 600, HOUR, 6 * HOUR, DAY):
        if tq <= t_s[-1]:
            i = np.argmin(np.abs(t_s - tq))
            print(f"   t = {tq / 60:6.0f} min : 2 corps {err_m['2body'][i]:11.4g} m | Hill {err_m['hill'][i]:9.3g} m"
                  f" | 1/2 n^2 r0 t^2 x k=1..2 : {pt.drift_position(p, r0, tq, 1) * 1e3:.4g}"
                  f"..{pt.drift_position(p, r0, tq, 2) * 1e3:.4g} m")

# ---- figure -------------------------------------------------------------------------------
INK, MUTED, GRID = '#0b0b0b', '#898781', '#e1e0d9'
C_2B, C_HILL = '#2a78d6', '#eb6834'
fig, axes = plt.subplots(1, 3, figsize=(13, 4.4), dpi=150, sharey=True)
ticks = [(60, '1 min'), (600, '10 min'), (HOUR, '1 h'), (6 * HOUR, '6 h'), (DAY, '1 j')]
for ax, (name, r0, t_s, err_m, t_impact) in zip(axes, results):
    tt = t_s[1:]
    ax.fill_between(tt, pt.drift_position(p, r0, tt, 1) * 1e3, pt.drift_position(p, r0, tt, 2) * 1e3,
                    color=MUTED, alpha=0.18, lw=0, label='½ k n² r₀ t², k = 1–2')
    ax.plot(tt, err_m['2body'][1:], color=C_2B, lw=1.8, label='2 corps vs CR3BP')
    ax.plot(tt, err_m['hill'][1:], color=C_HILL, lw=1.8, ls='--', label='Hill vs CR3BP')
    if pt.t_dyn(p, r0) < t_s[-1]:
        ax.axvline(pt.t_dyn(p, r0), color=MUTED, lw=0.8, ls=(0, (4, 4)))
        ax.text(pt.t_dyn(p, r0), 2e-4, ' t_dyn', color=MUTED, fontsize=8)
    if t_impact is not None:
        ax.text(t_s[-1], 2e-4, f'impact CR3BP\n{t_impact / 60:.1f} min ' if t_impact < HOUR
                else f'impact CR3BP\n{t_impact / HOUR:.0f} h ', color=MUTED, fontsize=8, ha='right')
    ax.axhline(10.0, color=MUTED, lw=0.6, ls=':')
    ax.set(xscale='log', yscale='log', xlim=(10, t_s[-1]), ylim=(1e-4, 1e7))
    ax.set_xticks([v for v, _ in ticks if 10 <= v <= t_s[-1]],
                  [lab for v, lab in ticks if 10 <= v <= t_s[-1]])
    ax.set_title(name, loc='left', fontsize=9.5, color=INK)
    ax.grid(True, which='major', color=GRID, lw=0.8)
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.set_xlabel('Durée de l\'arc', color=INK)
axes[0].set_ylabel('Écart de position au CR3BP (m)', color=INK)
axes[0].set_yticks([1e-3, 1, 1e3, 1e6], ['1 mm', '1 m', '1 km', '1000 km'])
axes[0].text(12, 13, 'tolérance 10 m', color=MUTED, fontsize=8)
axes[0].legend(loc='upper left', frameon=False, fontsize=8.5)
fig.tight_layout()
FIG.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(FIG)
print(f"\nFigure : {FIG}")
