"""[Experimentateur 20 nov. c1] Enveloppe de reussite (critere principal) et h_min vs delta, A (sans remede) et A'' (dhat=3 dhf=rls gb=1 hsub=1).
Sources : A : cycle1 VERT_vii (2 %, 1000-1029), cycle3 ENV_M10/ENV_R0/ENV_P08 (2060-2089) ; A'' : cycle3 A2P_P3/P5/P1 (2000-2029), aujourd'hui E2/E1 (2060-2089, dmf=1).
Usage : python fig_env.py -> fig_env.png"""
import json, sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/experimentateur')
from stats_e import load, prin, cpl, E, Y
Y1 = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-19/cycle1/experimentateur/final'
PTS = {'A': [(-1, f'{Y}/experimentateur/vert/ENV_M10.jsonl', 'dmf=0'), (0, f'{Y}/experimentateur/vert/ENV_R0.jsonl', ''),
             (0.8, f'{Y}/experimentateur/vert/ENV_P08.jsonl', ''), (2, f'{Y1}/VERT_vii.jsonl', '')],
       "A''": [(-2, f'{E}/E1.jsonl', 'dmf=1'), (-1, f'{E}/E2.jsonl', 'dmf=1'), (0, f'{Y}/ingenieur/work/A2P_P3.jsonl', ''),
               (0.8, f'{Y}/ingenieur/work/A2P_P5.jsonl', ''), (2, f'{Y}/ingenieur/work/A2P_P1.jsonl', '')]}
COL = {'A': '#eb6834', "A''": '#2a78d6'}; MK = {'A': 's', "A''": 'o'}; OFF = {'A': -0.07, "A''": 0.07}
fig, ax = plt.subplots(1, 2, figsize=(10, 4.2), dpi=110)
for c, L in PTS.items():
    xs, ps, lo, hm, hmin, labs = [], [], [], [], [], []
    for d, f, note in L:
        S = load(f)
        if not S: continue
        v = list(S.values()); n = len(v); k = sum(prin(r) for r in v); h = [r['hmin_cont_m'] for r in v]
        xs.append(d + OFF[c]); ps.append(k / n); lo.append(cpl(k, n)); hm.append(np.median(h)); hmin.append(min(h))
        labs.append(f"{k}/{n}\n{min(S)}-{max(S)}" + (f"\n{note}" if note else ''))
    xs = np.array(xs)
    ax[0].plot(xs, ps, '-', color=COL[c], lw=2, marker=MK[c], ms=8, label=c, zorder=3)
    ax[0].vlines(xs, lo, ps, color=COL[c], lw=1.2, alpha=0.6)
    for x, p, l in zip(xs, ps, labs): ax[0].annotate(l, (x, p), xytext=(4 if c == "A''" else -4, -26 if c == 'A' else 6), textcoords='offset points',
                                                    fontsize=6.5, color='#52514e', ha='left' if c == "A''" else 'right')
    ax[1].plot(xs, hm, '-', color=COL[c], lw=2, marker=MK[c], ms=8, label=f'{c} : mediane')
    ax[1].plot(xs, hmin, ':', color=COL[c], lw=1.5, marker=MK[c], ms=6, mfc='none', label=f'{c} : minimum')
ax[0].set_ylabel('taux de reussite (critere principal)\ntrait vertical : borne inf. CP unilaterale 90 %'); ax[0].set_ylim(-0.05, 1.12)
ax[1].set_ylabel('h_min continu (m)'); ax[1].set_yscale('log'); ax[1].axhline(10, color='#52514e', lw=0.8, ls='--'); ax[1].text(-2.3, 11, 'seuil 10 m', fontsize=7, color='#52514e')
for a in ax:
    a.set_xlabel('deficit de poussee non modelise delta (%)  [< 0 : sur-poussee]'); a.set_xticks([-2, -1, 0, 0.8, 2]); a.grid(alpha=0.25, lw=0.6)
    a.spines[['top', 'right']].set_visible(False); a.legend(fontsize=7, frameon=False)
ax[0].set_title('Enveloppe de reussite', fontsize=10); ax[1].set_title('Altitude minimale pendant le freinage', fontsize=10)
fig.text(0.5, 0.005, "Etiquettes : k/n et graines. A a 2 % : cycle 1 du 19 nov. (1000-1029). A'' a -1/-2 % : debit massique = poussee reelle (dmf=1) ; A a -1 % : dmf=0.", ha='center', fontsize=7, color='#52514e')
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'fig_env.png')
