"""Couverture du lemme generalise (ensemble terminal plus large, tolerance en vitesse) sur les traces exactes.
Option Z (aucune correction) : (1+g)(|dr|+T|dv|) <= wr - |eN| et |dv| <= wv. Option L : lemme P25 (forme corrigee).
Usage : python cover.py fichier.jsonl beta0"""
import sys, json, numpy as np
f, B0 = sys.argv[1], float(sys.argv[2]); rho, om = 0.178, 9.5e-4
for wr, wv in ((30, 0.0), (30, 0.5), (70, 0.5), (100, 0.5)):
    c = dict(PF_OF=0, PF_OI=0, NG_OF=0, NG_OI=0); share = []
    for d in map(json.loads, open(f)):
        bp = B0
        for r in d['trace']:
            j = r['j']; T = (40 - j) * 45.0; g = np.exp(om * T) - 1
            dr = np.abs(r['dr']).max(); dv = np.abs(r['dv']).max(); wt = wr - np.abs(r['eNr']).max(); mu = max(bp - r['beta'], 0) * rho
            Z = (1 + g) * (dr + T * dv) <= wt and dv <= wv
            Lm = 4 * max(dr - wt, 0) / T**2 + 3 * dv / T <= mu / (np.sqrt(3) * (1 + g))
            pf = Z or Lm; inf = r['nu'] is None or r['nu'] > 1e-3
            c[('PF' if pf else 'NG') + '_' + ('OI' if inf else 'OF')] += 1
            if j == 36: share.append((3 * dv / T) / (4 * max(dr - wt, 0) / T**2 + 3 * dv / T + 1e-30))
            bp = r['beta']
    print(f'{f} wr={wr} m wv={wv} m/s : {c} ; couverture {c["PF_OF"]}/{c["PF_OF"]+c["NG_OF"]} ; part mediane du terme vitesse au noeud 36 : {np.median(share):.2f}')
