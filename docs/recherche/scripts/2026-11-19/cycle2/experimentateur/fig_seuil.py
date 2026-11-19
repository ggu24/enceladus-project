"""Figure seuil de deficit de poussee (cycle 2, 19 nov. 2026). Deux panneaux (pas de double axe) : reussite principale k/n avec
IC Clopper-Pearson bilateral 90 %, et nu_max median (min-max) vs delta. Points 0/0,5/1/1,5 % : ce cycle, graines 1030..1059 (pleins) ;
2/3 % : cycle 1, graines 1000..1029 / 1000..1024 (creux, AUTRES graines). python fig_seuil.py -> fig_seuil.png"""
import sys, os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from stats_k import load, prim, exc
from scipy.stats import beta as Be
C1 = H + '/../../cycle1/experimentateur/final/'
PTS = [(0.0, H + '/final/SEUIL_S0.jsonl', 1), (0.5, H + '/final/SEUIL_S05.jsonl', 1), (1.0, H + '/final/SEUIL_S10.jsonl', 1),
       (1.5, H + '/final/SEUIL_S15.jsonl', 1), (2.0, C1 + 'VERT_vii.jsonl', 0), (3.0, C1 + 'VERT_vii3.jsonl', 0)]
def cp(k, n, a=0.10):
    lo = Be.ppf(a / 2, k, n - k + 1) if k > 0 else 0.0; hi = Be.ppf(1 - a / 2, k + 1, n - k) if k < n else 1.0; return lo, hi
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), dpi=110); col = '#2a78d6'; ink = '#52514e'
for d, f, cur in PTS:
    if not os.path.exists(f): continue
    Dd, _ = load(f); rs = [Dd[i] for i in sorted(Dd)]; n = len(rs)
    if not n: continue
    k = sum(prim(r) for r in rs); lo, hi = cp(k, n); p = k / n
    nm = np.array([r['nu_max'] for r in rs if not exc(r)])
    kw = dict(color=col, marker='o', ms=8, mfc=col if cur else 'white', mew=2, ls='none')
    ax[0].errorbar(d, 100 * p, yerr=[[100 * (p - lo)], [100 * (hi - p)]], capsize=3, elinewidth=1.5, **kw)
    ax[0].annotate('%d/%d' % (k, n), (d, 100 * p), textcoords='offset points', xytext=(7, 4), fontsize=8, color=ink)
    m = np.median(nm); ax[1].errorbar(d, m, yerr=[[m - nm.min()], [nm.max() - m]], capsize=3, elinewidth=1.5, **kw)
for a in ax:
    a.axvline(0.6, color=ink, lw=1, ls='--'); a.set_xlabel('déficit de poussée δ (%)'); a.grid(alpha=0.25, lw=0.6)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
ax[0].text(0.63, 50, r'borne Théoricien'+'\n'+r'$\delta_{\max}\approx$ 0,6 %', fontsize=8, color=ink)
ax[0].set_ylabel('réussite (critère principal, %)'); ax[0].set_ylim(-5, 108); ax[0].set_title('Réussite, IC Clopper-Pearson 90 %', fontsize=10)
ax[1].set_yscale('log'); ax[1].set_ylabel(r'$\nu_{\max}$ (médiane, barres min–max)'); ax[1].set_title(r'Commande virtuelle SCvx $\nu_{\max}$', fontsize=10)
from matplotlib.lines import Line2D
fig.legend([Line2D([], [], color=col, marker='o', ls='none', ms=8), Line2D([], [], color=col, marker='o', mfc='white', mew=2, ls='none', ms=8)],
           ['cycle 2 : graines 1030–1059', 'cycle 1 : graines 1000–1029 (2 %), 1000–1024 (3 %) : autres graines'], loc='lower center', ncol=2, fontsize=8, frameon=False)
fig.suptitle('Configuration A sans remède, NRHO L2 : seuil de déficit de poussée', fontsize=11)
fig.tight_layout(rect=(0, 0.08, 1, 0.95)); fig.savefig(H + '/fig_seuil.png'); print('ok', os.path.getsize(H + '/fig_seuil.png'))
