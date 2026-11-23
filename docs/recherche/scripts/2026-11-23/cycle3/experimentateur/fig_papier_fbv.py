"""Paper figure (IAC 2027), pilot A'' vs A''+fbv, seeds 5000-5399, 25 triggered nets (Experimentateur, cycle 3, 23 Nov 2026).
(a) |v_z| at touchdown vs stopping margin at net trigger m = h - (v_z^2 - 1.5^2)/(2 a_zc), a_zc = 0.04 m/s^2; pairs joined.
(b) propellant per pair, A'' vs A''+fbv, budget 274 kg. Filled = primary criterion met, hollow = failed.
Input: the pair table written by ana_fbv_pilote.py (hashed, cycle 2). Paths are relative to this script's folder.
Usage: python3 -I fig_papier_fbv.py [--csv ../../cycle2/ANA_paires.csv] [--out fig_papier_fbv.png]"""
import csv, os, argparse
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--csv', default=os.path.join('..', '..', 'cycle2', 'ANA_paires.csv'))
ap.add_argument('--out', default='fig_papier_fbv.png')
a = ap.parse_args()
rel = lambda p: p if os.path.isabs(p) else os.path.join(HERE, p)
R = sorted(csv.DictReader(open(rel(a.csv))), key=lambda r: float(r['marge_azc']))
assert len(R) == 25, len(R)

INK, INK2, GRID = '#0b0b0b', '#52514e', '#d9d8d4'
C_A, C_F = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.size': 8, 'font.family': 'DejaVu Sans', 'axes.edgecolor': INK2, 'axes.labelcolor': INK,
                     'xtick.color': INK2, 'ytick.color': INK2})
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.1), dpi=200, gridspec_kw=dict(width_ratios=[1.15, 1]))
for z in (ax, bx):
    z.grid(True, color=GRID, lw=0.5); z.set_axisbelow(True)
    for s in ('top', 'right'): z.spines[s].set_visible(False)

def mk(z, x, y, ok, c, m):
    # A'' circles drawn larger and below, fbv squares smaller and on top, so identical pairs (13 nets saved by A'') stay visible
    z.scatter(x, y, s=46 if m == 'o' else 14, marker=m, facecolor=c if ok else 'white', edgecolor=c, lw=1.1, zorder=3 if m == 'o' else 4)

# (a)
ax.axhline(1.5, color=INK2, lw=0.9, ls='--'); ax.axvline(0, color=INK2, lw=0.9, ls=':')
for r in R:
    m = float(r['marge_azc']); va, vf = abs(float(r['td_vz_A'])), abs(float(r['td_vz_F']))
    ax.plot([m, m], [va, vf], color=INK2, lw=0.6, alpha=0.5, zorder=1)
    mk(ax, m, va, r['ok_A'] == '1', C_A, 'o'); mk(ax, m, vf, r['ok_F'] == '1', C_F, 's')
    if r['ok_A'] == '0' and va <= 1.5:
        off = {'5131': (22, 22), '5221': (28, -22)}.get(r['i'], (20, 15))
        ax.annotate('%s, A\'\' $v_h$ = %.2f m/s' % (r['i'], float(r['td_vh_A'])), (m, va), xytext=off, textcoords='offset points', fontsize=6, color=INK2,
                    arrowprops=dict(arrowstyle='-', color=INK2, lw=0.5), bbox=dict(fc='white', ec='none', pad=0.5))
ax.text(ax.get_xlim()[1], 1.5, '$|v_z|$ limit 1.5 m/s ', va='bottom', ha='right', fontsize=6.5, color=INK2)
ax.set_xlabel('stopping margin at trigger, $h-(v_z^2-1.5^2)/(2a_{zc})$ [m]')
ax.set_ylabel('$|v_z|$ at touchdown [m/s]')
ax.set_title('(a) vertical outcome vs margin', fontsize=8.5, loc='left', color=INK)

# (b)
x = range(len(R))
bx.axhline(274, color=INK2, lw=0.9, ls='--')
bx.text(len(R) - 0.5, 274, 'budget 274 kg', va='bottom', ha='right', fontsize=6.5, color=INK2)
for k, r in enumerate(R):
    fa, ff = float(r['fuel_A']), float(r['fuel_F'])
    bx.plot([k, k], [fa, ff], color=INK2, lw=0.6, alpha=0.5, zorder=1)
    mk(bx, k, fa, r['ok_A'] == '1', C_A, 'o'); mk(bx, k, ff, r['ok_F'] == '1', C_F, 's')
nneg = sum(float(r['marge_azc']) < 0 for r in R)
bx.axvline(nneg - 0.5, color=INK2, lw=0.9, ls=':')
bx.set_xticks(list(x)); bx.set_xticklabels([r['i'] for r in R], rotation=90, fontsize=5.5)
bx.set_xlabel('seed (sorted by stopping margin)'); bx.set_ylabel('propellant used [kg]')
bx.set_ylim(205, 282)
bx.set_title('(b) propellant per pair', fontsize=8.5, loc='left', color=INK)

leg = [Line2D([], [], marker='o', ls='', mfc=C_A, mec=C_A, label="A'' net, success"), Line2D([], [], marker='o', ls='', mfc='white', mec=C_A, label="A'' net, failure"),
       Line2D([], [], marker='s', ls='', mfc=C_F, mec=C_F, label="A''+fbv, success"), Line2D([], [], marker='s', ls='', mfc='white', mec=C_F, label="A''+fbv, failure")]
fig.legend(handles=leg, loc='lower center', ncol=4, fontsize=6.5, frameon=False, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.06, 1, 1))
out = rel(a.out); fig.savefig(out, facecolor='white')
print('%s : %d pairs, A\'\' ok %d, fbv ok %d, fuel fbv max %.2f kg, %d Ko' % (a.out, len(R), sum(r['ok_A'] == '1' for r in R), sum(r['ok_F'] == '1' for r in R),
      max(float(r['fuel_F']) for r in R), os.path.getsize(out) // 1024))
