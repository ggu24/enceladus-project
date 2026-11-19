"""Reviewer cycle 2 : recalcul independant. Usage : python -I chk2.py REF.jsonl CAS1.jsonl [CAS2 ...]
Reprend les definitions de cycle1/reviewer/chk_stats.py (copiees dans chk2_lib.py) + nu_max, 1er noeud nu>1e-4 (trace), dh_final."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk2_lib import *
def extra(name, D):
    rs = list(D.values())
    if not rs: return
    nm = [r.get('nu_max') for r in rs if r.get('nu_max') is not None]
    j1 = []
    for r in rs:
        js = [t['j'] for t in r.get('trace', []) if t.get('nu', 0) > 1e-4]; j1.append(min(js) if js else None)
    print('            nu_max %s ; 1er j nu>1e-4 : %s' % (q(nm), [x for x in j1]))
    dh = [r.get('dh_final') for r in rs if r.get('dh_final') is not None]
    if dh: print('            dh_final %s' % q(dh))
    print('            fuel_brk %s' % q([r.get('fuel_brk') for r in rs]))
A = sys.argv[1]; ref = load(A); summ(os.path.basename(A), ref); extra('ref', ref)
for p in sys.argv[2:]:
    D = load(p)
    if D: summ(os.path.basename(p), D); extra(p, D); paired('REF', ref, os.path.basename(p), D)
