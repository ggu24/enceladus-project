"""F6 (version noir et blanc, avec le panneau h_min demande par PLAN_FIGURES.md l. 14) : H2 confirmatoire, A contre A'' (C1, L2, 1100-1199).
Experimentateur, 24 nov. 2026, cycle 1. Lecture seule de CONF_L2.jsonl, CONF_A.jsonl, DELTAS_v2.csv (2026-11-21/confirmatoire/).
(a) delta des 100 paires par issue (les deux, A'' seul, A seul, aucun) ; (b) h_min continu contre delta, A et A'' ; runs a filet : h_min releve au declenchement.
Usage : python3 -I fig_F6_H2_bw.py <sortie.png> > sortie.txt"""
import json, os, sys, csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats
R0 = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/confirmatoire'
out = sys.argv[1] if len(sys.argv) > 1 else 'fig_F6_H2_bw.png'
L = lambda f: {r['i']: r for r in (json.loads(l) for l in open(os.path.join(R0, f)))}
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(R0, 'DELTAS_v2.csv')))}
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
filet = lambda r: bool(r.get('fb38'))
A2, A = L('res_L2A/CONF_L2.jsonl'), L('res_L2A/CONF_A.jsonl'); ks = sorted(A)
cat = {k: (prim(A2[k]), prim(A[k])) for k in ks}
G = [('both succeed', (True, True), 'o', 'none'), ('A$^{\\prime\\prime}$ only', (True, False), '^', 'black'), ('A only', (False, True), 'v', 'none'), ('both fail', (False, False), 'x', 'black')]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8})
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.6, 3.6), gridspec_kw={'width_ratios': [1, 1.15]})
rng = np.random.default_rng(0)
for y, (lab, c, mk, fc) in enumerate(G[::-1]):
    xs = [100 * DT[k] for k in ks if cat[k] == c]
    a1.scatter(xs, y + rng.uniform(-0.18, 0.18, len(xs)), marker=mk, s=18, c='black' if mk == 'x' else None, facecolors=None if mk == 'x' else fc, edgecolors=None if mk == 'x' else 'black', lw=0.7)
    print('%-14s n=%d delta (%%) %s' % (lab, len(xs), ['%+.2f' % x for x in sorted(xs)] if len(xs) < 5 else 'min %+.2f max %+.2f' % (min(xs), max(xs))))
b = sum(c == (True, False) for c in cat.values()); c_ = sum(c == (False, True) for c in cat.values()); p = stats.binom.cdf(c_, b + c_, 0.5)
a1.set_yticks(range(4)); a1.set_yticklabels(['%s (%d)' % (g[0], sum(cat[k] == g[1] for k in ks)) for g in G[::-1]])
a1.axvline(0, color='0.5', lw=0.6, ls=':'); a1.set_xlabel(r'unmodelled thrust deficit $\delta$ (%)')
a1.set_title('(a) 100 paired seeds: %d vs %d discordant\n(exact one-sided McNemar $p$ = %.1e)' % (b, c_, p), fontsize=8.5)
for nm, B, mk, fc in (('A', A, 'o', 'none'), ('A$^{\\prime\\prime}$', A2, '^', 'black')):
    for net, alpha in ((False, 1.0), (True, 1.0)):
        rs = [B[k] for k in ks if filet(B[k]) == net]
        a2.scatter([100 * DT[r['i']] for r in rs], [r['hmin_cont_m'] for r in rs], marker=mk if not net else ('s' if nm == 'A' else 'D'), s=14 if not net else 16,
                   facecolors=fc if not net else 'none' if nm == 'A' else '0.6', edgecolors='black', lw=0.6, label='%s, %s (n=%d)' % (nm, 'net: $h$ at trigger' if net else 'no net', len(rs)))
    fl = [B[k] for k in ks if not prim(B[k])]
    print('%s : echecs %d, hmin min sans filet %.1f' % (nm, len(fl), min(B[k]['hmin_cont_m'] for k in ks if not filet(B[k]))))
a2.axhline(10, color='black', lw=0.8, ls='--'); a2.text(-2.0, 11.5, 'criterion $h_{\\min}$ > 10 m', fontsize=6.3)
a2.set_yscale('log'); a2.set_xlabel(r'unmodelled thrust deficit $\delta$ (%)'); a2.set_ylabel(r'$h_{\min}$ (m)')
a2.set_title('(b) Lowest altitude before the site, same seeds', fontsize=8.5); a2.legend(fontsize=6, loc='center', bbox_to_anchor=(0.5, 0.64), frameon=True, framealpha=1, edgecolor='0.6', ncol=2)
fig.suptitle('Pre-registered test of H2, campaign C1 (NRHO-L2, seeds 1100–1199, same dispersions for both chains)', fontsize=9)
fig.tight_layout(); fig.savefig(out, dpi=140); print('ecrit', out, os.path.getsize(out), 'octets')
