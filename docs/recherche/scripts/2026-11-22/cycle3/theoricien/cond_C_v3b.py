"""Complement : taux de declenchement tardif (>= 28) avec / sans declenchement precoce (<= 24), Fisher ; graines a filet et leurs motifs."""
import json, sys
from scipy.stats import fisher_exact
R = sys.argv[1]
for blk in ('L2', 'P3'):
    seen = {}
    for l in open(f'{R}/CONF3_{blk}.jsonl'):
        d = json.loads(l); seen.setdefault(d['i'], d)
    D = list(seen.values())
    rel = {d['i']: [r[0] for r in (d.get('nurel') or {}).get('rel', [])] for d in D}
    early = [i for i, r in rel.items() if any(x <= 24 for x in r)]; noe = [i for i in rel if i not in early]
    a = sum(any(x >= 28 for x in rel[i]) for i in early); b = sum(any(x >= 28 for x in rel[i]) for i in noe)
    p = fisher_exact([[a, len(early) - a], [b, len(noe) - b]], alternative='greater')[1]
    print(f'{blk}: tardif (>=28) | precoce : {a}/{len(early)} ; | sans precoce : {b}/{len(noe)} ; Fisher unilateral p = {p:.3f}')
    print(f'  filets : {[(d["i"], rel[d["i"]], d.get("fb38"), d.get("hmin_cont_m")) for d in D if d.get("fb38")]}')
