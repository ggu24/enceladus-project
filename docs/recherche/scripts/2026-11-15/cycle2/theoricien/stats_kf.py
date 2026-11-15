"""Stats de kf_grid.jsonl : succes par case (Wilson 95 %), McNemar exact apparie (memes graines i), diagnostics. Usage : python stats_kf.py"""
import json, os, numpy as np
from math import comb, sqrt
H = os.path.dirname(os.path.abspath(__file__))
R = [json.loads(l) for l in open(H + '/kf_grid.jsonl')]
def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(100 * (c - h), 1), round(100 * (c + h), 1)
C = {}
for r in R: C.setdefault((r['tau'], r['htrn']), {})[r['i']] = r
for k in sorted(C):
    v = list(C[k].values()); n = len(v); s = sum(r['ok'] for r in v)
    f = [r['fuel'] for r in v]; ge = [r['gate_err_m'] for r in v]; e0 = [r['e0_r_m'] for r in v]; eN = [r['eN_r_m'] for r in v]
    e5 = [max([q[1] for q in r['e_hist'] if q[0] > k[1]] or [np.nan]) for r in v]
    print(f"tau={k[0]} h_TRN={k[1]:>4} : {s}/{n} = {100*s/max(n,1):.1f} % Wilson {wilson(s,n)} | e0 med {np.median(e0):.0f} m max {max(e0):.0f} | e avant TRN max {np.nanmax(e5):.0f} m | eN med {np.median(eN):.1f} max {max(eN):.1f} m | porte med {np.median(ge):.2f} max {max(ge):.2f} m | ergols med {np.median(f):.2f} max {max(f):.2f} kg | innov_max max {max(r['innov_max'] for r in v):.2f} | nu_max max {max(r['nu_max'] for r in v):.1e} | rti_fail {sum(r['n_rti_fail'] for r in v)} | echecs {[ (r['i'], r['why']) for r in v if not r['ok']]}")
ks = sorted(C)
for a in range(len(ks)):
    for b in range(a + 1, len(ks)):
        I = sorted(set(C[ks[a]]) & set(C[ks[b]])); n10 = sum(C[ks[a]][i]['ok'] and not C[ks[b]][i]['ok'] for i in I); n01 = sum((not C[ks[a]][i]['ok']) and C[ks[b]][i]['ok'] for i in I)
        m = n10 + n01; p = min(1.0, 2 * sum(comb(m, j) for j in range(min(n10, n01) + 1)) / 2 ** m) if m else 1.0
        dfu = [C[ks[b]][i]['fuel'] - C[ks[a]][i]['fuel'] for i in I]
        print(f"{ks[a]} vs {ks[b]} : n apparie {len(I)}, discordants {n10}/{n01}, McNemar exact p = {p:.3f} ; delta ergols (b-a) med {np.median(dfu):+.3f} kg, [{min(dfu):+.3f}, {max(dfu):+.3f}]")
