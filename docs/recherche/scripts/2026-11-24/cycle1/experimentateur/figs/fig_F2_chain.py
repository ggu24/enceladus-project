"""F2 : schema de la chaine de guidage (Experimentateur, 24 nov. 2026, cycle 1). Dessin seul, aucun calcul ni donnee.
Contenu repris du papier v0.3 (abstract, sec. 3, 5, 7) et de PLAN_FIGURES.md l. 10 (2026-11-22/cycle1/experimentateur).
Lisible en noir et blanc (niveaux de gris + styles de trait). Usage : python3 -I fig_F2_chain.py <sortie.png>"""
import sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
out = sys.argv[1] if len(sys.argv) > 1 else 'fig_F2_chain.png'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8})
fig, ax = plt.subplots(figsize=(8.6, 5.0)); ax.set_xlim(0, 100); ax.set_ylim(0, 67); ax.axis('off')
def box(x, y, w, h, title, body, fc='white', ls='-', lw=1.2, bold=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.4,rounding_size=1.2', fc=fc, ec='black', ls=ls, lw=lw))
    ax.text(x + w / 2, y + h - 1.6, title, ha='center', va='top', fontsize=8.2, fontweight='bold' if bold else 'normal')
    ax.text(x + w / 2, y + h - 5.0, body, ha='center', va='top', fontsize=6.3, linespacing=1.25)
def arrow(x0, y0, x1, y1, ls='-', lw=1.3, txt=None, tx=0, ty=0, style='-|>', rad=0.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=10, lw=lw, ls=ls, color='black', connectionstyle='arc3,rad=%g' % rad))
    if txt: ax.text((x0 + x1) / 2 + tx, (y0 + y1) / 2 + ty, txt, ha='center', va='center', fontsize=6.3, style='italic')
# rangee du haut : phases sequentielles (gauche -> droite)
Y, H, W = 44, 17, 17.2
X = [1, 21, 41, 61, 81]
box(X[0], Y, W, H, 'Boone orbit', 'NRHO-L2 or Halo-P3\nSaturn–Enceladus\nCR3BP (SEMpy)\n3 t, 500 N, Isp 370 s', fc='0.93')
box(X[1], Y, W, H, 'De-orbit burn', 'impulsive departure\ntowards the\nsouth polar terrain', fc='white')
box(X[2], Y, W, H, 'Ballistic arc', 'coast in the CR3BP\nEKF propagates;\nTRN from 30 km', fc='white')
box(X[3], Y, W, H, 'Braking (SCvx)', 'SCvx, fixed horizon\nnodes $j=0\\ldots38$\nreplans (1–3 RTI iter.)\nthrust bound\n$\\min(1-\\beta_j,1-\\hat\\delta)T_{\\max}$', fc='0.85', lw=2.0)
box(X[4], Y, W, H, 'Gate → terminal', 'fixed gate\n(terminal set)\nvertical final descent\ntouchdown:\n$|v_z|\\leq 1.5$ m/s\n$v_h\\leq 0.5$ m/s', fc='0.93')
for k in range(4): arrow(X[k] + W + 0.6, Y + H / 2, X[k + 1] - 0.6, Y + H / 2)
# navigation (bas gauche)
box(16, 6, 30, 22, 'Navigation (in the loop)', '12-state EKF:\nposition, velocity, IMU bias,\nmap bias ($b_h$, $b_z$)\n+ terrain-relative navigation\n(TRN, below 30 km) + altimeter\n+ RLS estimate $\\hat\\delta$ of\nthrust deficit (chain A″)', fc='white', ls='--')
# regles de la chaine (bas centre-droit)
box(52, 6, 22, 22, 'Replan rules', 'reserve profile $\\beta^\\star$\n(allocated on L2 nominal)\nrelaxation guard\nA‴: if $\\|\\nu\\|_\\infty>10^{-3}$\nafter SCvx, release $\\beta_j$\n(gate unchanged)', fc='white', ls='--')
# filet (bas droite)
box(79, 6, 20, 22, 'Safety net', 'hand-written,\nnon-convex law;\narmed at node 38\nif $\\|\\nu\\|_\\infty>10^{-3}$\ncap $a_{zc}=0.04$ m/s²\n(fbv: required-\ndeceleration cap)', fc='0.93', ls=':', lw=1.6)
# fleches de boucle
arrow(40, 28.6, 64, Y - 0.6, ls='--', txt='$\\hat x$, $\\hat\\delta$', tx=-4, ty=1.5)
arrow(66, 28.6, 70, Y - 0.6, ls='--', txt='$\\beta_j$', tx=-2.5, ty=0)
arrow(75.5, Y - 0.6, 88, 28.6, ls=':', lw=1.5, txt='node 38:\n$\\nu$ large', tx=5.5, ty=1)
arrow(92, 28.6, 92, Y - 0.6, ls=':', lw=1.5, txt='retarget,\nland', tx=4.2, ty=0)
arrow(22, Y - 0.6, 22, 28.6, ls='--', lw=1.0, txt='IMU, altimeter,\nTRN images', tx=-7, ty=0)
ax.text(1, 3.0, 'Solid: flight phases and commands.  Dashed: estimation and replanning loop (every replan).  Dotted: safety-net branch.\n'
        'Success (primary): touchdown within limits, propellant ≤ 274 kg, $h_{\\min}>10$ m, < 100 m from the mapped site.', fontsize=6.3, va='top')
ax.text(50, 66.5, 'Orbit-to-ground guidance chain (Enceladus south pole)', ha='center', va='top', fontsize=9.5, fontweight='bold')
fig.savefig(out, dpi=150, bbox_inches='tight'); print('ecrit', out)
