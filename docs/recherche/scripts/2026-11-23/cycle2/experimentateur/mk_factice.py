"""Donnees FACTICES pour tester ana_fbv_pilote.py : CONF3_A2.jsonl (3100-3299) renumerote en 5000-5399 (deux copies), bras fbv simule.
Anomalies injectees (attendues dans la sortie) : 1 depassement d'ergols, 1 echec vh, 1 paire 'A'' seul', 1 controle modifie, 1 filet non rejoue."""
import json, csv, sys, copy
S = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/confirmatoire/'; O = sys.argv[1]
R = [json.loads(l) for l in open(S + 'res/CONF3_A2.jsonl')]; DT = {int(r['graine']): r['delta'] for r in csv.DictReader(open(S + 'DELTAS_v3.csv'))}
A = []; dl = []
for off in (0, 200):
    for r in R:
        x = copy.deepcopy(r); x['i'] = 5000 + off + r['i'] - 3100; A.append(x); dl.append((x['i'], 'P', DT[r['i']]))
CTRL = [5007, 5049, 5091, 5133, 5175, 5217, 5259, 5301, 5343, 5385]
ft = dict(cols=['t', 'h', 'umax', 'gz_est'], rows=[[0, 400, 0.1792, 0.1131]])
F = []; fil = [x for x in A if x.get('fb38')]
for k, x in enumerate(fil):
    if k == 3: continue                                   # filet non rejoue (doit etre signale MANQUANT)
    y = copy.deepcopy(x); y['fbv'] = dict(k=1.5, v0=1.0, h=20.0); y['fbtrace'] = ft; y['cpu'] = 99.0
    y['td'].update(vz=-1.0, vh=0.05, rh=20.0); y['rh_map_m'] = 20.0; y['fuel'] = 240.0 + k
    if k == 5: y['fuel'] = 275.2                          # depassement d'ergols
    if k == 7: y['td']['vh'] = 0.71                       # echec vh
    if k == 9 and x['ok']: y['td']['vz'] = -1.8           # paire 'A'' seul' si x etait rattrape
    F.append(y)
for g in CTRL:
    x = copy.deepcopy(next(a for a in A if a['i'] == g)); x['fbv'] = dict(k=1.5, v0=1.0, h=20.0); x['cpu'] = 1.0; x['t_replan_med_s'] = 9.9
    if g == 5217: x['fuel'] += 1e-3                       # controle modifie : doit etre detecte
    F.append(x)
F.sort(key=lambda r: r['i'])
open(O + '/A_fact.jsonl', 'w').write(''.join(json.dumps(r) + '\n' for r in A)); open(O + '/F_fact.jsonl', 'w').write(''.join(json.dumps(r) + '\n' for r in F))
with open(O + '/DELTAS_fact.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['graine', 'bloc', 'delta']); w.writerows(dl)
print('A', len(A), 'filets', len(fil), 'F', len(F), 'k=9 rattrape en A2 :', fil[9]['ok'], fil[9]['i'])
