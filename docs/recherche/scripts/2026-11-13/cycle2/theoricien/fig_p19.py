"""Figure du banc P19 : probabilite d'echec (1 - succes, graine d'evaluation) par regime et par politique.
Usage : python fig_p19.py  (lit table.json produit par analyse.py) -> fig_p19.png"""
import json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
rows = json.load(open('table.json'))
COL = {'R-a': '#2a78d6', 'R-b': '#eb6834', 'R-c': '#1baf7a', 'Opt': '#eda100'}
LAB = {'R-a': 'R-a SPLICE', 'R-b': 'R-b DDTO', 'R-c': 'R-c nadir + bissection', 'Opt': 'Opt (énumération)'}
epss = [0.0, 0.01]
fig, axs = plt.subplots(len(epss), 1, figsize=(14, 8), sharey=True)
plt.rcParams.update({'font.size': 9})
for ax, e in zip(axs, epss):
    R = [r for r in rows if r['eps'] == e]
    regs = [r['regime'].replace('_dc0.15_pf0.001_sig0.5_kmar4.0', ' marge4σ').replace('_i0.0004', ' IFOV4e-4').replace('_i0.0001', ' IFOV1e-4').replace('_d', ' dens').replace('_h', ' h0=').replace('_dc0.15_pf0.001_sig0.5_kmar4.0', ' marge4σ') for r in R]
    x = np.arange(len(R)); w = 0.2; n = max(r['n'] for r in R) if R else 1
    for k, key in enumerate(COL):
        y = np.array([max(1 - r[key], 0.5 / (64 * n)) for r in R])
        ax.bar(x + (k - 1.5) * w, y, w * 0.9, color=COL[key], label=LAB[key], edgecolor='white', linewidth=1)
    ax.set_yscale('log'); ax.set_ylabel("P(échec)")
    ax.set_title("règle « risque minimal atteignable »" if e == 0 else f"contrainte de chance, ε_risk = {e:.0%}", fontsize=10, loc='left')
    ax.set_xticks(x); ax.set_xticklabels(regs, rotation=25, ha='right', fontsize=7.5)
    ax.grid(axis='y', color='#e6e5e0', linewidth=0.6); ax.set_axisbelow(True)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
axs[0].legend(ncol=4, frameon=False, loc='upper left', bbox_to_anchor=(0, 1.25))
fig.suptitle("Banc P19 : probabilité d'échec par politique (évaluation hors échantillon, 50 cartes × 64 tirages de navigation)", fontsize=10, y=0.995)
fig.tight_layout(); fig.savefig('fig_p19.png', dpi=110)
print('fig_p19.png')
