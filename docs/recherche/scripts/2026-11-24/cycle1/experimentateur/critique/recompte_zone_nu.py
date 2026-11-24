"""Recompte de la zone muette (T5) sur CONF3_L2, independant de zone_nu.py. Verifie aussi l'echantillonnage du champ trace."""
import json, collections
import numpy as np
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/confirmatoire/res/'
for f in ('CONF3_L2.jsonl', 'CONF3_P3.jsonl'):
    rs = [json.loads(l) for l in open(R + f)]
    js = collections.Counter(tuple(t['j'] for t in r['trace']) for r in rs)
    nrti = np.array([r['n_rti'] for r in rs]); ntr = np.array([len(r['trace']) for r in rs])
    z = zr = hi = tot = 0; seeds = set()
    for r in rs:
        rel = {e[0] for e in ((r.get('nurel') or {}).get('rel') or [])}
        for t in r['trace']:
            tot += 1; nu = t['nu']
            if 1e-6 <= nu <= 1e-3:
                z += 1; seeds.add(r['i']); zr += t['j'] in rel
            elif nu > 1e-3: hi += 1
    print('%s : noeuds traces %s ; n_rti par tirage median %d (min %d max %d) contre %d entrees trace ; ' % (f, dict(js), np.median(nrti), nrti.min(), nrti.max(), ntr[0]))
    print('   zone 1e-6..1e-3 : %d/%d entrees trace = %.2f %% (%d graines), dont %d a un noeud ou nurel a libere ; nu>1e-3 apres replan : %d' % (z, tot, 100 * z / tot, len(seeds), zr, hi))
    # proportion rapportee au nombre reel de replanifications (borne inferieure : les noeuds non traces sont inconnus)
    print('   rapporte aux replanifications reelles (somme n_rti = %d) : >= %.2f %% (borne basse, noeuds non traces inconnus)' % (nrti.sum(), 100 * z / nrti.sum()))
