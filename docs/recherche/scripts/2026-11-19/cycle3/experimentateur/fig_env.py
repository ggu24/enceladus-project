"""Fig. enveloppe bilaterale : reussite au critere principal vs delta (configuration A sans remede).
Points c3 (graines 2060..2089) lus dans vert/ENV_*.jsonl ; anciens points recopies de cycle2/experimentateur/RAPPORT.md (1030..1059, aff. 3-6)
et du CONTEXTE.md (cycle 1, 2 % 0/30 graines 1000..1029, 3 % 0/25). python -I fig_env.py -> fig_env.png"""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from stats_k import prim, exc
from scipy.stats import beta as B
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def ci(k, n): return (0 if k == 0 else B.ppf(.05, k, n-k+1), 1 if k == n else B.ppf(.95, k+1, n-k))
old = [(0, 30, 30), (0.5, 26, 30), (1.0, 9, 30), (1.5, 0, 30), (2.0, 0, 30), (3.0, 0, 25)]
new = []
for c, d in [('R0', 0.0), ('M10', -1.0), ('P08', 0.8)]:
    p = D + '/vert/ENV_%s.jsonl' % c
    if not os.path.exists(p): continue
    R = {}
    for l in open(p): r = json.loads(l); R[r['i']] = r
    rs = [r for r in R.values() if not exc(r)]
    if rs: new.append((d, sum(prim(r) for r in rs), len(rs)))
fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=110); fg = '#fcfcfb'; fig.patch.set_facecolor(fg); ax.set_facecolor(fg)
for pts, lab, fill in [(old, 'graines 1000–1059 (cycles 1–2)', False), (new, 'graines 2060–2089 (ce cycle)', True)]:
    if not pts: continue
    x = np.array([p[0] for p in pts]); y = np.array([p[1] / p[2] for p in pts]); lo, hi = zip(*[ci(p[1], p[2]) for p in pts])
    ax.errorbar(x, y, yerr=[y - np.array(lo), np.array(hi) - y], fmt='o', ms=8, color='#2a78d6', mfc='#2a78d6' if fill else fg, mew=2, lw=1.5, capsize=3, label=lab)
    for xi, p in zip(x, pts): ax.annotate('%d/%d' % (p[1], p[2]), (xi, p[1] / p[2]), textcoords='offset points', xytext=(-36 if fill else 6, 6), fontsize=8, color='#52514e')
ax.axvline(0.8, color='#52514e', lw=0.8, ls=':'); ax.text(0.82, 0.05, 'écart de vol\nApollo 14 (|0,8 %|)', fontsize=7.5, color='#52514e')
ax.set_xlabel('déficit de poussée δ (%)   [δ < 0 : sur-poussée]', color='#0b0b0b'); ax.set_ylabel('réussite au critère principal', color='#0b0b0b')
ax.set_title('Configuration A sans remède : enveloppe en δ (IC 90 % Clopper-Pearson)', fontsize=10, color='#0b0b0b', loc='left')
ax.grid(alpha=0.25, lw=0.6); [s.set_visible(False) for s in (ax.spines['top'], ax.spines['right'])]; ax.set_ylim(-0.05, 1.08); ax.legend(fontsize=8, frameon=False, loc='center right')
fig.tight_layout(); fig.savefig(D + '/fig_env.png', facecolor=fg)
