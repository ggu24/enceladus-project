"""Experimentateur 19 nov. 2026 -- figure : ecarts apparies (cas - iv) par graine : ergols, h_min, e_z porte. python fig_vert.py -> fig_vert.png"""
import sys, os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_k import load, contact
H = os.path.dirname(os.path.abspath(__file__)); F = H + '/final/'
CAS = [('vii', 'δ = 2 %'), ('v', 'altimètre 1,01h+5 m'), ('vi', 'altimètre perdu < 2 km'), ('vii3', 'δ = 3 %'), ('viii', 'aberrant +10σ')]
A, _ = load(F + 'VERT_iv.jsonl')
MET = [('fuel', 'Δ ergols (kg)', lambda r: r['fuel']), ('hmin', 'Δ h_min (m)', lambda r: r['hmin_cont_m']), ('ez', 'Δ e_z porte (m)', lambda r: r['gate_ez_m'])]
present = [(c, l, load(F + 'VERT_%s.jsonl' % c)[0]) for c, l in CAS]
present = [p for p in present if p[2]]
fig, ax = plt.subplots(1, 3, figsize=(11, 3.6))
for k, (key, lab, g) in enumerate(MET):
    for x, (c, l, K) in enumerate(present):
        ids = [i for i in sorted(set(A) & set(K)) if contact(A[i]) and contact(K[i])]
        d = np.array([g(K[i]) - g(A[i]) for i in ids])
        ax[k].scatter(x + 0.08 * np.random.default_rng(0).standard_normal(len(d)), d, s=10, color='#3366aa', alpha=0.7)
        ax[k].plot([x - 0.25, x + 0.25], [np.mean(d)] * 2, color='#cc3311', lw=2)
    ax[k].axhline(0, color='0.5', lw=0.8); ax[k].set_title(lab, fontsize=10)
    ax[k].set_xticks(range(len(present))); ax[k].set_xticklabels([p[1] for p in present], rotation=25, ha='right', fontsize=8)
fig.suptitle('Voie verticale, appariés à la référence (iv), graines 1000–1029 (trait rouge = moyenne)', fontsize=10)
fig.tight_layout(); fig.savefig(H + '/fig_vert.png', dpi=110)
