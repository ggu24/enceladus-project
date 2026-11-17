"""Apparie NUW2.jsonl (nuw=2 nutau=90, trace=2) a FINAL_L2.jsonl. Usage : python ana_nuw.py NUW2.jsonl FINAL_L2.jsonl"""
import sys, json, numpy as np
nw = {r['i']: r for r in map(json.loads, open(sys.argv[1]))}; F = {r['i']: r for r in map(json.loads, open(sys.argv[2]))}
G36 = [216, 238, 242, 243, 249, 279, 326, 355, 362, 399]
def carte(r):
    if 'exc' in r: return False
    td = r['td']; return bool(td['landed'] and r['hmin_cont_m'] > 0 and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['rh_map_m'] < 100 and r['fuel'] <= 274)
def nuj(r, j):
    for t in r['trace']:
        if t['j'] == j: return t['nu'] if t['nu'] is not None else np.nan
    return np.nan
def dv38(r):
    for t in r['trace']:
        if t['j'] == 38 and 'dv' in t: return float(np.linalg.norm(t['dv']))
    return np.nan
for name, grp in (('nu36>1e-3', G36), ('temoins 190-199', list(range(190, 200)))):
    ids = [i for i in grp if i in nw]
    print('== %s : %d graines' % (name, len(ids)))
    print(' i  | nu36 F -> N | nu38 F -> N | hmin F -> N | ergols F -> N | rh_map F -> N | carte N | fb38 N | nu_max N | |dv38| N')
    D = {k: [] for k in ('fuel', 'rh', 'hmin')}
    for i in ids:
        a, b = F[i], nw[i]
        if 'exc' in b: print(i, 'EXC', b['exc']); continue
        print('%4d | %.2e -> %.2e | %.1e -> %.1e | %6.2f -> %6.2f | %7.3f -> %7.3f | %5.2f -> %5.2f | %s | %s | %.1e | %.3f' % (
            i, nuj(a, 36), nuj(b, 36), nuj(a, 38), nuj(b, 38), a['hmin_cont_m'], b['hmin_cont_m'], a['fuel'], b['fuel'], a['rh_map_m'], b['rh_map_m'],
            carte(b), b.get('fb38'), b['nu_max'], dv38(b)))
        D['fuel'].append(b['fuel'] - a['fuel']); D['rh'].append(b['rh_map_m'] - a['rh_map_m']); D['hmin'].append(b['hmin_cont_m'] - a['hmin_cont_m'])
    for k, v in D.items():
        v = np.array(v); print('  d%s (N - F) : mediane %+.3f, moy %+.3f, min %+.3f, max %+.3f, |.|med %.3f' % (k, np.median(v), v.mean(), v.min(), v.max(), np.median(np.abs(v))))
    n36 = [nuj(nw[i], 36) for i in ids]
    print('  nu36 <= 1e-3 : %d/%d ; <= 1e-6 : %d/%d ; nu38 <= 1e-3 : %d/%d ; carte %d/%d ; fb38 declenche %d ; site vrai ok %d (F : %d)' % (
        sum(x <= 1e-3 for x in n36), len(ids), sum(x <= 1e-6 for x in n36), len(ids), sum(nuj(nw[i], 38) <= 1e-3 for i in ids), len(ids),
        sum(carte(nw[i]) for i in ids), len(ids), sum(nw[i].get('fb38') is not None for i in ids), sum(nw[i]['ok'] for i in ids), sum(F[i]['ok'] for i in ids)))
    print('  |dv38| mediane N : %.3f m/s' % np.nanmedian([dv38(nw[i]) for i in ids]))
