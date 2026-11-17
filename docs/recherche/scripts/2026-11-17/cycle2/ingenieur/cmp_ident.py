"""Compare deux jsonl (meme i) en ignorant cpu, t_replan_med_s, trace, trace_pkl. Usage : python cmp_ident.py A.jsonl B.jsonl [ref_trace_only]"""
import sys, json
IGN = {'cpu', 't_replan_med_s', 'trace_pkl'}
def load(f): return {r['i']: r for r in map(json.loads, open(f))}
a, b = load(sys.argv[1]), load(sys.argv[2])
for i in sorted(set(a) & set(b)):
    ra, rb = a[i], b[i]
    ta = [{k: v for k, v in d.items() if k in ('j','h_m','innov','Dj','k','nu','err_r_m','err_v','ez_m','evz','sz_m')} for d in ra.get('trace', [])]
    tb = [{k: v for k, v in d.items() if k in ('j','h_m','innov','Dj','k','nu','err_r_m','err_v','ez_m','evz','sz_m')} for d in rb.get('trace', [])]
    da = {k: v for k, v in ra.items() if k not in IGN | {'trace'}}; db = {k: v for k, v in rb.items() if k not in IGN | {'trace'}}
    diff = [k for k in set(da) | set(db) if da.get(k) != db.get(k)]
    print(i, 'champs differents :', diff, '| trace (champs trace=1) identique :', ta == tb, len(ta), len(tb))
