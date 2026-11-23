"""Q99 (23 nov.) : profil du filet fb38=5 pour un echec (3214) et un rattrape (3219), code d'origine instrumente, et 3214 avec fbv=1 (POST HOC).
Entree : code/R_instr.jsonl, code/R_fbv.jsonl (rejeux, graines vues). Sortie : fig_q99_filet.png."""
import json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
import os; D = os.path.dirname(os.path.abspath(__file__)) + '/'  # [23 nov.] chemin relatif (etait le scratch de la session)
def load(f):
    out = {}
    for l in open(D + f):
        r = json.loads(l); c = r['fbtrace']['cols']; A = np.array([[float(v) for v in row] for row in r['fbtrace']['rows']]); out[r['i']] = {n: A[:, j] for j, n in enumerate(c)}
    return out
I, V = load('code/R_instr.jsonl'), load('code/R_fbv.jsonl')
cases = [(I[3214], '3214 échec (filet fb38=5)', '#c0392b', '-'), (I[3219], '3219 rattrapé (fb38=5)', '#2471a3', '-'), (V[3214], '3214 avec « arrêt vertical d\'abord » (post hoc)', '#1e8449', '--')]
fig, ax = plt.subplots(1, 3, figsize=(12, 3.8))
for k, lab, col, ls in cases:
    ax[0].plot(k['t'], k['h'], ls, color=col, label=lab); ax[1].plot(k['h'], k['vz'], ls, color=col); ax[2].plot(k['t'], k['uz_cmd'] - k['gz_est'], ls, color=col)
k = I[3214]; ax[2].plot(k['t'], k['umax'] - k['gz_est'], ':', color='0.4', label='plafond net $T_{\\max}/m-g$'); ax[2].axhline(0.04, color='0.6', lw=0.8); ax[2].text(5, 0.042, '$a_{zc}=0{,}04$', fontsize=8)
ax[1].axhline(-1.5, color='0.6', lw=0.8); ax[1].text(250, -1.35, 'critère $|v_z|\\leq1{,}5$', fontsize=8)
ax[0].set(xlabel='t après déclenchement (s)', ylabel='h (m)', xlim=(0, 200)); ax[1].set(xlabel='h (m)', ylabel='$v_z$ vrai (m/s)'); ax[1].invert_xaxis()
ax[2].set(xlabel='t après déclenchement (s)', ylabel='accél. verticale nette commandée (m/s²)', xlim=(0, 200), ylim=(-0.01, 0.075))
ax[0].legend(fontsize=7, loc='upper right'); ax[2].legend(fontsize=7, loc='lower right')
for a in ax: a.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(D + 'fig_q99_filet.png', dpi=110)
