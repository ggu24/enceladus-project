"""Experimentateur 19 nov. 2026 cycle 2 -- stats PLAN.txt (seuil de deficit de poussee). Definitions de stats_vert.py / stats_k.py
du cycle 1 importees, inchangees ; ajout : premier noeud j avec nu > 1e-4 (trace). python stats_seuil.py > STATS_SEUIL.txt"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_k import load, exc
from stats_vert import summ, paired
F = os.path.dirname(os.path.abspath(__file__)) + '/final/'
CAS = [('S0', 'delta=0'), ('S05', 'delta=0.005'), ('S10', 'delta=0.010'), ('S15', 'delta=0.015')]


def jfirst(r, thr=1e-4):
    for t in r.get('trace') or []:
        if t.get('nu') is not None and t['nu'] > thr: return t['j']
    return None


if __name__ == '__main__':
    Ds = {}
    for c, name in CAS:
        D, dup = load(F + 'SEUIL_%s.jsonl' % c) if os.path.exists(F + 'SEUIL_%s.jsonl' % c) else ({}, [])
        if dup: print('[%s] DOUBLONS %s' % (c, dup))
        Ds[c] = D; summ(c, name, D)
        js = [jfirst(D[i]) for i in sorted(D) if not exc(D[i])]
        jj = [j for j in js if j is not None]
        if D: print('   premier noeud nu>1e-4 : %d/%d tirages ; j %s' % (len(jj), len(js), ('med %.1f min %d max %d' % (np.median(jj), min(jj), max(jj))) if jj else 'aucun'))
    for c, _ in CAS[1:]:
        if Ds[c]: paired(c, Ds['S0'], Ds[c])
