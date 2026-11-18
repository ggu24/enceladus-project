"""Q64 : Q64.jsonl (mc_final.py) vs C_L2.jsonl du 17 (mc_final_v2.py), champ par champ, hors cpu/temps."""
import json
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-17/cycle3/experimentateur/C_L2.jsonl'
X = '/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/experimentateur/q64/Q64.jsonl'
C = {json.loads(l)['i']: json.loads(l) for l in open(R) if l.strip()}
SKIP = {'cpu', 't_replan_med_s', 'trace_pkl'}
def flat(d, p=''):
    if isinstance(d, dict):
        for k, v in d.items():
            if k in SKIP: continue
            yield from flat(v, p + '.' + str(k))
    elif isinstance(d, list):
        for j, v in enumerate(d): yield from flat(v, p + '[%d]' % j)
    else: yield p, d
for l in open(X):
    q = json.loads(l); c = C[q['i']]; a, b = dict(flat(q)), dict(flat(c))
    diff = [(k, a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k) and not any(s in k for s in ('cpu', 't_replan', 'dt_'))]
    print('graine %d : %d champs compares, %d differents %s ; ergols %s / %s ; rh_map %s / %s' % (q['i'], len(a), len(diff), diff[:6], q['fuel'], c['fuel'], q['rh_map_m'], c['rh_map_m']))
