"""python cmp3.py A.jsonl [B.jsonl ...] : succes, Wilson, r_h contact (med/p95/max), nu>1e-3 par noeud ; apparie chaque fichier contre le premier."""
import json, sys, numpy as np
from scipy.stats import binomtest
def load(p): return {json.loads(l)['i']: json.loads(l) for l in open(p)}
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f'[{100*(c-h):.1f} ; {100*(c+h):.1f}]'
F = [load(p) for p in sys.argv[1:]]; ids = sorted(set.intersection(*[set(f) for f in F])); n = len(ids)
for p, D in zip(sys.argv[1:], F):
    k = sum(D[i]['ok'] for i in ids); rh = np.array([D[i]['td']['rh'] for i in ids if D[i]['td']['landed']])
    f = np.array([D[i]['fuel'] for i in ids]); vh = np.array([D[i]['td']['vh'] for i in ids if D[i]['td']['landed']]); vz = np.array([abs(D[i]['td']['vz']) for i in ids if D[i]['td']['landed']])
    nn = {}
    for i in ids:
        for t in D[i].get('trace', []):
            if (t['nu'] if t['nu'] is not None else 1) > 1e-3: nn[t['j']] = nn.get(t['j'], 0) + 1
    modes = {}
    for i in ids:
        for w in D[i]['why']: modes[w] = modes.get(w, 0) + 1
    print(f'{p}: {k}/{n} = {100*k/n:.1f} % Wilson {wilson(k,n)} | r_h med {np.median(rh):.1f} p95 {np.percentile(rh,95):.1f} max {rh.max():.1f} m | v_h max {vh.max():.2f} |v_z| max {vz.max():.2f} | ergols med {np.median(f):.1f} p95 {np.percentile(f,95):.1f} max {f.max():.1f} | nu>1e-3 par noeud {dict(sorted(nn.items()))} | modes {modes}')
    if D is not F[0]:
        B = F[0]; b = sum(B[i]['ok'] and not D[i]['ok'] for i in ids); c = sum(D[i]['ok'] and not B[i]['ok'] for i in ids)
        df = [D[i]['fuel'] - B[i]['fuel'] for i in ids if D[i]['ok'] and B[i]['ok']]
        print(f'   apparie contre {sys.argv[1]} : gagne {c}, perd {b}, McNemar p = {binomtest(min(b,c), b+c, .5).pvalue if b+c else 1:.4f} ; ergols med {np.median(df):+.2f} kg')
        for i in ids:
            if not D[i]['ok']: print('     ECHEC', i, D[i]['why'], 'porte', D[i]['gate_err_m'], 'td', {q: D[i]['td'][q] for q in ('vz', 'vh', 'rh')}, 'hmin', D[i]['hmin_cont_m'])
