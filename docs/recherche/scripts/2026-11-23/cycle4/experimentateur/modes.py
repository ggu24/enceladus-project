"""Compte, par configuration, les contacts pendant la phase stationnaire (td.h_desc = None) et les h_desc < 20 m / < 10 m."""
import json, sys, glob
W = sys.argv[1]
for nm, pat in (('pilote', 'FBV_V_q*.jsonl'), ('k1.0', 'S_K10.jsonl'), ('k2.0', 'S_K20.jsonl'), ('h40', 'S_H40.jsonl')):
    R = [json.loads(l) for f in sorted(glob.glob(W + '/' + pat)) for l in open(f)]
    R = [r for r in R if r.get('fb38') is not None]
    none = [r['i'] for r in R if r['td']['h_desc'] is None]
    lo20 = [(r['i'], r['td']['h_desc']) for r in R if r['td']['h_desc'] is not None and r['td']['h_desc'] < 20]
    print('%-7s n=%d contact en stationnaire %s ; h_desc<20 m %s ; t_hover med %.0f' % (nm, len(R), none, lo20, sorted(r['td']['t_hover'] for r in R)[len(R)//2]))
