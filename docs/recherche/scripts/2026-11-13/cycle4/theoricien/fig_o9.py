"""Figure O9 : ergols totaux (desorbitation + freinage), NRHO L2 / L1. python fig_o9.py -> o9.png
Lit o9_{L2,L1}_res.jsonl, scan_{L2,L1}.jsonl, robust_seq_L2.jsonl (si present)."""
import json, os, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
JOINT = {'L2': 219.622, 'L1': 219.505}   # apoapsis_scvx iters=200 tb=1800 t_lead=900 (joint_*.log)
rd = lambda f: [json.loads(l) for l in open(f)] if os.path.exists(f) else []
fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, o in zip(axs, ('L2', 'L1')):
    R, S, Rb = rd(f'o9_{o}_res.jsonl'), rd(f'scan_{o}.jsonl'), rd(f'robust_seq_{o}.jsonl')
    g = lambda lab: next(r for r in R if r['label'] == lab)
    ja = [r for r in S if r['label'] == 'jointarc' and r['feas']]; jb = min(ja, key=lambda r: r['fuel_total'])
    sq = [r for r in S if r['label'] == 'seq' and r['feas']]; sb = min(sq, key=lambda r: r['fuel_total'])
    rows = [('SCvx joint\n(t_lead=900)', JOINT[o], None),
            ('arc du joint\n+ freinage seul', g('joint_arc_brake_only')['fuel_total'],
             (g('joint_arc_brake_only_dt-60')['fuel_total'], g('joint_arc_brake_only_dt+60')['fuel_total'])),
            (f"arc du joint, allumage\n{jb['dl']:+.0f} s", jb['fuel_total'], None)]
    for r in sorted([r for r in R if r['label'] == 'S1'], key=lambda r: r['hp']):
        rows.append((f"S1 h_p={r['hp']:.0f} km\nt_lead=900", r['fuel_total'], None))
    rb = {r['label']: r['fuel_total'] for r in Rb}
    rows.append((f"S2 h_p={sb['hp']:.0f} km\nt_lead={sb['t_lead']:.0f}", sb['fuel_total'],
                 (rb['seq_dt-60'], rb['seq_dt+60']) if 'seq_dt-60' in rb else None))
    x = np.arange(len(rows))
    ax.bar(x, [r[1] for r in rows], width=0.6, color=['#C44E52'] * 3 + ['#4C72B0'] * (len(rows) - 3))
    for i, r in enumerate(rows):
        if r[2]:
            ax.plot([i - 0.15, i + 0.15], np.minimum(r[2], 224.6), 'o', color='#222222', ms=5)
            for dx, v in zip((-0.15, 0.15), r[2]):
                if v > 224.6: ax.annotate(f'{v:.1f} (hors echelle)', (i + dx, 224.6), (i - 1.6, 224.0), fontsize=7, arrowprops=dict(arrowstyle='->', lw=0.6))
        ax.text(i, r[1] + 0.1, f"{r[1]:.2f}", ha='center', va='bottom', fontsize=7, color='#333333')
    ax.set_xticks(x); ax.set_xticklabels([r[0] for r in rows], fontsize=7, rotation=35, ha='right')
    ax.set_ylim(212, 225); ax.set_title(f'NRHO {o} (rouge : arc du joint ; bleu : sequentiel)', fontsize=9); ax.grid(axis='y', alpha=0.3)
axs[0].set_ylabel('ergols totaux [kg]')
fig.text(0.5, 0.005, 'points noirs : allumage decale de -60 s (gauche) / +60 s (droite), freinage re-optimise', ha='center', fontsize=7)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig('o9.png', dpi=100)
