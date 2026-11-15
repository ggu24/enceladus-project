"""Stats cycle 2 : succes par case (Wilson), criteres carte / 1 km pour T2, causes d'echec. Usage : python stats_c2.py"""
import json, numpy as np
from math import sqrt
R = [json.loads(l) for l in open('c2.jsonl')]
def W(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f"[{100*(c-h):.1f} ; {100*(c+h):.1f}]"
C = {}
for r in R: C.setdefault((r['htrn'], r['mapsig_m']), []).append(r)
I = set.intersection(*[set(r['i'] for r in v) for v in C.values()])
print('graines communes :', len(I))
for k in sorted(C, key=lambda k: (k[1], -k[0])):
    v = [r for r in C[k] if r['i'] in I]; n = len(v); s = sum(r['ok'] for r in v); sm = sum(r['ok_map'] for r in v); s1 = sum(r['ok_1km'] for r in v)
    from collections import Counter
    cz = Counter(w for r in v if not r['ok'] for w in r['why'])
    print(f"h_TRN={k[0]} km carte={k[1]:.0f} m : succes {s}/{n} {W(s,n)} | crit. carte {sm}/{n} {W(sm,n)} | crit. 1 km {s1}/{n} {W(s1,n)} | causes {dict(cz)} | porte med {np.median([r['gate_err_m'] for r in v]):.1f} m | nu_max med {np.median([r['nu_max'] for r in v]):.1e} | eN med {np.median([r['eN_r_m'] for r in v]):.1f} m")
