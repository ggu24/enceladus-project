"""Compare deux jsonl par graine (champs hors cpu / t_replan / fb38). Usage : python cmp.py A.jsonl B.jsonl [B2.jsonl ...]"""
import json, sys
def load(f): return {json.loads(l)['i']: json.loads(l) for l in open(f)}
A = load(sys.argv[1]); B = {}
for f in sys.argv[2:]: B.update(load(f))
for i in sorted(A):
    if i not in B: continue
    a, b = dict(A[i]), dict(B[i])
    for d in (a, b):
        for k in ('cpu', 't_replan_med_s', 'fb38'): d.pop(k, None)
    print(i, 'IDENTIQUE' if json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True) else 'DIFFERENT ' + str([k for k in a if a.get(k) != b.get(k)]))
