"""Figure : ergols totaux vs decalage de l'instant d'arrivee (allumage fixe t_lead = 1110 s). python fig_arrivee.py -> arrivee.png"""
import json, glob, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ser = {'NRHO L2, $h_p$=2 km': ['arr_L2.jsonl', 'arr_L2b.jsonl'], 'NRHO L1, $h_p$=2 km': ['arr_L1.jsonl'],
       'NRHO L2, $h_p$=5 km': ['arr_L2_hp5.jsonl'], 'NRHO L2, $J_2$ Cassini': ['arr_L2_J2.jsonl']}
fig, ax = plt.subplots(figsize=(6.4, 4))
for lab, fs in ser.items():
    pts = []
    for f in fs:
        for l in open(f):
            if l.startswith('{'):
                d = json.loads(l); pts.append((d['darr'], d['fuel_total']))
    if lab.startswith('NRHO L1'): pts.append((0.0, 215.336))   # cycle 5 joint_init_L1.log (SEQ, meme arrivee)
    pts.sort()
    if pts: ax.plot(*zip(*pts), 'o-', label=lab)
ax.set_xlabel("decalage de l'arrivee $t_f - t_{f,0}$ [s]  ($t_{f,0}$ = $T_{peri}$ - 990 + 1800)")
ax.set_ylabel('ergols totaux [kg]'); ax.grid(alpha=.3); ax.legend(fontsize=8)
ax.set_title("Chaine sequentielle : la falaise est en instant d'arrivee", fontsize=10)
fig.tight_layout(); fig.savefig('arrivee.png', dpi=100)
