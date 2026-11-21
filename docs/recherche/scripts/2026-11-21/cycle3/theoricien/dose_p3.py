"""Test hors echantillon (P3) de la statistique du cycle 2 (Theoricien), definition INCHANGEE :
e_j = dhat_plan(j) - delta (champ dh_plan [j, dhat, ...], delta = vert.dthr), j in {12, 16, 20} ;
E = max_j |e_j| ; classes [0 ; 0,3) / [0,3 ; 0,5) / >= 0,5 % ; filet = champ fb38 non vide.
Sorties : filets par classe, et signe de e_j (min signe) chez les filets. Prevision (cycle 2) : taux de filet croissant avec la classe ; e < 0 chez les filets.
Usage : python dose_p3.py CONF_P3.jsonl"""
import json, sys, numpy as np
R = [json.loads(l) for l in open(sys.argv[1])]
def es(r):
    d = r['vert']['dthr']; return [p[1] - d for p in (r.get('dh_plan') or []) if p[0] in (12, 16, 20)]
def E(r):
    e = es(r); return max(abs(x) for x in e) if e else 0.0
print('n =', len(R), '; filets =', sum(1 for r in R if r.get('fb38')))
for lo, hi in ((0, 0.003), (0.003, 0.005), (0.005, 1.0)):
    G = [r for r in R if lo <= E(r) < hi]; k = sum(1 for r in G if r.get('fb38'))
    print(f'E in [{100*lo:.1f} ; {100*hi:.1f}) % : n = {len(G)}, filets = {k} ({100*k/max(len(G),1):.1f} %)')
for r in R:
    if r.get('fb38'):
        e = es(r); print(r['i'], f"delta={100*r['vert']['dthr']:+.2f} %", 'e(j12,16,20) % =', [round(100*x, 2) for x in e], 'ok' if r['ok'] else 'ECHEC')
