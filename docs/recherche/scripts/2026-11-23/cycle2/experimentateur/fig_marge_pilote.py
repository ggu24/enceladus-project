"""Figure du papier (pilote fbv, 23 nov. 2026, cycle 2, Experimentateur) : marge d'arret au declenchement du filet,
m = h - (vz^2 - 1,5^2) / (2 a_zc), a_zc = 0,04 m/s^2 (marge_azc.py du cycle 1), contre l'issue : |vz| au contact, symbole plein = critere principal
tenu, creux = echec (definitions de stats_conf3.py). Bras A'' (ronds) et A''+fbv (carres), paires reliees.
Les fichiers --a sont lus dans l'ordre ; les rejeux --f sont apparies aux --apair PREMIERS fichiers --a (defaut : tous ; pilote : --a p1,p2 ;
test sur les 43 filets : --apair 1, car une meme graine existe dans plusieurs blocs des 21-22).
Usage : python3 -I fig_marge_pilote.py --a A1.jsonl[,A2...] [--f F1.jsonl[,F2...]] [--apair K] --out fig.png [--titre '...']"""
import json, argparse, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

AZC, VTD = 0.04, 1.5
INK, INK2, GRID = '#0b0b0b', '#52514e', '#d9d8d4'
C_A, C_F = '#2a78d6', '#eb6834'                      # palette de reference du skill dataviz, slots 1 et 2
ap = argparse.ArgumentParser(); ap.add_argument('--a', required=True); ap.add_argument('--f', default=''); ap.add_argument('--out', required=True); ap.add_argument('--titre', default=''); ap.add_argument('--apair', type=int, default=0)
A_ = ap.parse_args()
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
marge = lambda b: b['h_m'] - (b['vz'] ** 2 - VTD ** 2) / (2 * AZC)
def rd(ps): return [json.loads(l) for p in ps.split(',') if p for l in open(p)]
fa = A_.a.split(','); A0 = {}; pts = []
for k, p in enumerate(fa):
    for r in rd(p):
        if r.get('fb38') and not exc(r):
            pts.append((marge(r['fb38']), abs(r['td']['vz']), prim(r), r['i'], r['td']['vh']))
            if A_.apair == 0 or k < A_.apair: A0.setdefault(r['i'], r)
F = {r['i']: r for r in rd(A_.f)}
pairs = [(marge(A0[i]['fb38']), abs(A0[i]['td']['vz']), abs(F[i]['td']['vz']), prim(F[i]), i, F[i]['td']['vh']) for i in sorted(F) if i in A0 and not exc(F[i])]

plt.rcParams.update({'font.size': 8, 'font.family': 'DejaVu Sans', 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(figsize=(6.3, 3.6), dpi=200)
ax.grid(True, color=GRID, lw=0.5); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.axhline(VTD, color=INK2, lw=1, ls='--'); ax.axvline(0, color=INK2, lw=1, ls=':')
for m, va, vf, okf, i, vh in pairs: ax.plot([m, m], [va, vf], color=INK2, lw=0.7, alpha=0.6, zorder=1)
for m, v, ok, i, vh in pts:
    ax.scatter(m, v, s=26, marker='o', facecolor=C_A if ok else 'white', edgecolor=C_A, lw=1.2, zorder=3)
for m, va, vf, okf, i, vh in pairs:
    ax.scatter(m, vf, s=24, marker='s', facecolor=C_F if okf else 'white', edgecolor=C_F, lw=1.2, zorder=4)
# echecs sous la ligne |vz| = 1,5 : vh > 0,5 (annotation selective)
for m, v, ok, i, vh in pts:
    if not ok and v <= VTD: ax.annotate(('%d : $v_h$ = %.2f m/s' % (i, vh)).replace('.', ','), (m, v), xytext=(6, 6), textcoords='offset points', fontsize=6.5, color=INK2)
ax.text(ax.get_xlim()[1], VTD, ' seuil $|v_z|$ = 1,5 m/s', va='bottom', ha='right', fontsize=6.5, color=INK2)
ax.set_xlabel("marge d'arrêt au déclenchement $h-(v_z^2-1{,}5^2)/(2a_{zc})$, $a_{zc}$ = 0,04 m/s² [m]")
ax.set_ylabel('$|v_z|$ au contact [m/s]')
leg = [Line2D([], [], marker='o', ls='', mfc=C_A, mec=C_A, label="A″ (filet d'origine), succès"), Line2D([], [], marker='o', ls='', mfc='white', mec=C_A, label='A″, échec'),
       Line2D([], [], marker='s', ls='', mfc=C_F, mec=C_F, label='A″ + fbv, succès'), Line2D([], [], marker='s', ls='', mfc='white', mec=C_F, label='A″ + fbv, échec')]
ax.legend(handles=leg, loc='upper right', fontsize=6.5, frameon=False)
na = len(pts); nf = len(pairs)
ax.set_title(A_.titre or 'Filet : marge d\'arrêt contre issue (%d filets A″, %d rejeux fbv)' % (na, nf), fontsize=8.5, color=INK, loc='left')
fig.tight_layout(); fig.savefig(A_.out, facecolor='white')
sz = os.path.getsize(A_.out)
print('%s : %d filets A\'\' (%d succes), %d paires fbv (%d succes) ; %d Ko %s' % (A_.out, na, sum(p[2] for p in pts), nf, sum(p[3] for p in pairs), sz // 1024, 'OK < 500 Ko' if sz < 500 * 1024 else 'TROP GROS'))
for m, va, vf, okf, i, vh in pairs: print('  paire %d : marge %+.1f m, |vz| A\'\' %.2f -> fbv %.2f (%s)' % (i, m, va, vf, 'OK' if okf else 'ECHEC'))
