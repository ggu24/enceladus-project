"""Compare deux jsonl champ par champ (recursif) pour les graines communes ; ignore les temps de calcul (cpu, t_replan_med_s, t_cpu)."""
import json, sys, math
IGN = {'cpu', 't_replan_med_s'}
def flat(d, p=''):
    if isinstance(d, dict):
        for k, v in d.items():
            if k not in IGN: yield from flat(v, p + '.' + k)
    elif isinstance(d, list):
        for k, v in enumerate(d): yield from flat(v, p + '[%d]' % k)
    else: yield p, d
ref = {json.loads(l)['i']: json.loads(l) for l in open(sys.argv[1])}
new = [json.loads(l) for l in open(sys.argv[2])]
for d in new:
    r = ref[d['i']]; a, b = dict(flat(r)), dict(flat(d)); diff = []
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k, '<absent>'), b.get(k, '<absent>')
        if isinstance(x, float) and isinstance(y, float) and (x == y or (math.isnan(x) and math.isnan(y))): continue
        if x != y: diff.append((k, x, y))
    import re
    keys = sorted({re.sub(r'\[\d+\]', '[]', k) for k, _, _ in diff})
    rel = max([abs(x - y) / max(abs(x), abs(y), 1e-300) for k, x, y in diff if isinstance(x, (int, float)) and isinstance(y, (int, float))] or [0])
    nonnum = [k for k, x, y in diff if not (isinstance(x, (int, float)) and isinstance(y, (int, float)))]
    print('graine %d : ok %s/%s fuel %s/%s rh_map %s/%s hmin %s/%s : %s' % (d['i'], r['ok'], d['ok'], r['fuel'], d['fuel'], r['rh_map_m'], d['rh_map_m'], r['hmin_cont_m'], d['hmin_cont_m'],
          'IDENTIQUE (%d champs)' % len(a) if not diff else '%d/%d champs differents (cles : %s ; ecart relatif max %.1e ; non numeriques : %s)' % (len(diff), len(a), keys, rel, nonnum or 'aucun')))
