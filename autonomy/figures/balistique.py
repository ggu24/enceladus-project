"""Figure de l'arc balistique : apoapse de la NRHO -> désorbitation -> allumage (-> périapse visé si on ne freinait pas).

Lancer depuis la racine du repo :  python -m autonomy.figures.balistique  [sortie.png]
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from autonomy import config
from autonomy.guidage.etat_initial import desorbitation
from simulation.boone import boone_orbits

BLEU, ORANGE = '#2a78d6', '#eb6834'          # palette de référence, slots 1-2 (validés CVD)
ENCRE, GRIS, GRILLE = '#0b0b0b', '#8a8984', '#e6e5e0'

m = config.modele()
L, R = m.L, m.R / m.L


def synodique(X):
    """États du repère du site -> positions vues du centre d'Encelade, axes synodiques (km)."""
    return (m.r_site / L + (m.C @ X[:, :3].T).T)


# NRHO de Boone (SEMpy), convertie point par point
cr = config.cr3bp()
orb = boone_orbits(cr, [config.ORBITE], table=config.orbites())[config.ORBITE]
P_nrho = synodique(np.array([m.from_cr3bp(s[:6]) for s in orb.state_vec]))

# arc balistique depuis l'apoapse, après désorbitation
x0, dv, T = desorbitation(m)
dvn = np.linalg.norm(dv) * L
x1 = x0.copy(); x1[3:6] += dv
x1[6] = np.log(m.lander.m0 * np.exp(-dvn * m.lander.alpha))
ti = T - config.T_LEAD
t = np.unique(np.r_[np.linspace(0, T, 3000), ti])
X = m.propagate(x1, t, np.zeros((len(t) - 1, 4)), rtol=1e-11, atol=1e-11)
P = synodique(X)
h = np.linalg.norm(P, axis=1) - R
avant = t <= ti
i_ign = np.argmin(abs(t - ti))
v_ign = np.linalg.norm(X[i_ign, 3:6]) * L

plt.rcParams.update({'font.size': 10, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE,
                     'xtick.color': GRIS, 'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 2, figsize=(12.5, 5.6), gridspec_kw=dict(width_ratios=[1, 1.15]))

# (a) vue depuis Saturne : eta (sens du mouvement orbital) - zeta (nord). C'est la vue où la boucle de la NRHO
#     se voit et où l'arc ne passe jamais devant le disque d'Encelade (en xi-zeta, la projection est trompeuse).
a = ax[0]
a.add_patch(plt.Circle((0, 0), R, color=GRILLE, zorder=0))
a.text(0, 0, 'Encelade', ha='center', va='center', color=GRIS, fontsize=9)
a.plot(P_nrho[:, 1], P_nrho[:, 2], '--', color=GRIS, lw=1, label='NRHO L2 (SEMpy)')
a.plot(P[avant, 1], P[avant, 2], color=BLEU, lw=2, label='arc balistique')
a.plot(P[~avant, 1], P[~avant, 2], ':', color=BLEU, lw=2, label='suite sans freinage')
a.plot(P[0, 1], P[0, 2], '*', color=ENCRE, ms=13, zorder=5)
a.annotate('apoapse : désorbitation, Δv = %.1f m/s' % dvn, (P[0, 1], P[0, 2]), xytext=(60, 1260),
           fontsize=9, color=ENCRE, va='center')
a.plot(P[i_ign, 1], P[i_ign, 2], 'o', color=ORANGE, ms=9, mec='white', mew=1.5, zorder=5, label='allumage')
a.plot(0, -R, '^', color=ENCRE, ms=8, zorder=5)
a.annotate('site (pôle Sud)', (0, -R), xytext=(60, -330), fontsize=9, color=ENCRE, va='center')
a.set_aspect('equal'); a.set_xlabel('η, sens du mouvement orbital (km)'); a.set_ylabel('ζ, nord (km)')
a.set_xlim(-750, 750); a.set_ylim(-400, 1350); a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
a.legend(loc='center', bbox_to_anchor=(0.55, 0.62), frameon=False, fontsize=9)
a.set_title('(a) Vue depuis Saturne (axes synodiques, origine Encelade)', fontsize=10, loc='left', color=ENCRE)

# (b) altitude en fonction du temps, échelle log
b = ax[1]
th = t / 3600
b.semilogy(th[avant], h[avant], color=BLEU, lw=2, label='arc balistique')
b.semilogy(th[~avant], h[~avant], ':', color=BLEU, lw=2, label='suite sans freinage')
b.plot(th[i_ign], h[i_ign], 'o', color=ORANGE, ms=9, mec='white', mew=1.5, zorder=5)
b.annotate('allumage : t = %d h %02d\n%.1f km d\'altitude, %.0f m/s' % (ti // 3600, (ti % 3600) // 60, h[i_ign], v_ign),
           (th[i_ign], h[i_ign]), xytext=(2.4, 12), fontsize=9, color=ENCRE,
           arrowprops=dict(arrowstyle='-', color=GRIS, lw=0.8))
b.annotate('périapse visé : %.0f km au-dessus du site\n(t = %d h %02d, jamais atteint : on freine avant)'
           % (h[-1], T // 3600, (T % 3600) // 60), (th[-1], h[-1]), xytext=(1.2, 2.6), fontsize=9, color=ENCRE,
           arrowprops=dict(arrowstyle='-', color=GRIS, lw=0.8))
b.set_xlabel('temps depuis la désorbitation (h)'); b.set_ylabel('altitude (km, échelle log)')
b.set_ylim(1, 3000); b.grid(color=GRILLE, lw=0.6, which='both'); b.set_axisbelow(True)
b.legend(loc='upper right', frameon=False, fontsize=9)
b.set_title('(b) Altitude le long de l\'arc', fontsize=10, loc='left', color=ENCRE)

fig.tight_layout()
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'sorties', 'arc_balistique.png')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
fig.savefig(out, dpi=150)
print('ok', out, '| Δv %.2f m/s, T %.0f s, allumage %.1f km / %.1f m/s, altitude apoapse %.0f km'
      % (dvn, T, h[i_ign], v_ign, h[0]))