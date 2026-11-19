"""Reviewer c3 : rejeu varsigma 730-789 (Experimentateur) recalcule ; compare le critere principal a l'original. Usage : python -I chk_rejeu.py REJEU.jsonl ORIG.jsonl"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk2_lib import load, prim
R = load(sys.argv[1]); O = load(sys.argv[2])
n = 0; same = 0; nexe = 0; ngp = 0; ngtr = 0; burn = []; mx = []
for i in sorted(R):
    r = R[i]; n += 1; same += (prim(r) == prim(O[i])) if i in O else 0
    exe = r.get('exe', []); g = [x[1] for x in exe]; mx.append((max(g), i))
    nexe += sum(x > 1e-4 for x in g); ngp += sum(1 for p in r.get('gplan', []) if p.get('g') and p['g'] > 1e-4)
    ngtr += any(x[2] > 1e-4 for x in r.get('gtr', []))
    ms = [x[2] for x in exe] + [r.get('m_end_kg')]
    b = 0.0
    for k, x in enumerate(exe[:-1]):
        if x[0] + x[1] > 0: b += (ms[k] - ms[k + 1]) * x[1] / (x[0] + x[1])
    burn.append(b)
print('graines %d (%d-%d) ; principal identique a l original %d/%d ; principal %d/%d ; commandes executees varsigma>1e-4 : %d ; plans executes (gplan.g>1e-4) : %d ; tirages avec >=1 sous-probleme >1e-4 : %d/%d' % (
    n, min(R), max(R), same, n, sum(prim(r) for r in R.values()), n, nexe, ngp, ngtr, n))
print('max varsigma execute : %.3g (graine %d) ; ergols "brules sans poussee" (1er ordre, freinage) : med %.3g max %.3g kg' % (max(mx)[0], max(mx)[1], sorted(burn)[len(burn) // 2], max(burn)))
