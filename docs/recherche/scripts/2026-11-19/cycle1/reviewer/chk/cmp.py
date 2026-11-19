"""Reviewer 19 nov. c1 : comparaison champ par champ de deux jsonl (meme graine), recursive, hors champs de temps de calcul."""
import json, sys, math
SKIP = {'cpu', 't_replan_med_s', 'cpu_s', 'tcpu'}
def flat(d, p=''):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            if k in SKIP or 'cpu' in k or k.startswith('t_replan'): continue
            out.update(flat(v, p + '.' + k if p else k))
    elif isinstance(d, list):
        for i, v in enumerate(d): out.update(flat(v, f'{p}[{i}]'))
    else: out[p] = d
    return out
a = [json.loads(l) for l in open(sys.argv[1])]; b = [json.loads(l) for l in open(sys.argv[2])]
for x, y in zip(a, b):
    fa, fb = flat(x), flat(y)
    common = set(fa) & set(fb); diff = []
    for k in sorted(common):
        u, v = fa[k], fb[k]
        same = (u == v) or (isinstance(u, float) and isinstance(v, float) and math.isnan(u) and math.isnan(v))
        if not same: diff.append((k, u, v))
    print(f"graine {x.get('i')} : feuilles communes {len(common)} ; seulement A {sorted(set(fa)-set(fb))[:10]} ; seulement B {sorted(set(fb)-set(fa))[:10]} ; differences {len(diff)}")
    for d in diff[:20]: print('  ', d)
