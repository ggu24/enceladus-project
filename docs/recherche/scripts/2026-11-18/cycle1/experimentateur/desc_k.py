"""Descriptifs P6 (REVIEW_PREREG) post-tirage, NON confirmatoires : A = final/FINAL_L2_730_789.jsonl, K = K/K_L2_730_789.jsonl."""
import json, numpy as np
E = '/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/experimentateur/'
A = {json.loads(l)['i']: json.loads(l) for l in open(E + 'final/FINAL_L2_730_789.jsonl')}
K = {json.loads(l)['i']: json.loads(l) for l in open(E + 'K/K_L2_730_789.jsonl')}
def q(x): x = np.array(x, float); return 'med %.2f min %.2f max %.2f q5 %.2f q95 %.2f' % (np.median(x), x.min(), x.max(), *np.percentile(x, [5, 95]))
for n, D in (('A', A), ('K', K)):
    R = [D[i] for i in sorted(D)]
    print('[%s] h_min %s' % (n, q([r['hmin_cont_m'] for r in R])))
    print('[%s] gate_err_m %s ; gate_err_v %s' % (n, q([r['gate_err_m'] for r in R]), q([r['gate_err_v'] for r in R])))
    print('[%s] rh vrai %s ; rh carte %s' % (n, q([r['td']['rh'] for r in R]), q([r['rh_map_m'] for r in R])))
    print('[%s] cpu par tirage (s) %s' % (n, q([r['cpu'] for r in R])))
    print('[%s] fuel_brk %s' % (n, q([r['fuel_brk'] for r in R])))
    print('[%s] site vrai echoue : %s' % (n, [(r['i'], r['td']['rh']) for r in R if r['td']['rh'] >= 100]))
for k in ('t_burn_s', 't_recov_s', 'marge_recov_s', 't_switch_s', 't_gate_s'):
    v = [K[i].get(k) for i in K if K[i].get(k) is not None]
    if v: print('[K] %s %s (n=%d)' % (k, q(v), len(v)))
print('[K] t_ign_s (allumage depuis t0) %s' % q([K[i]['cfg']['t_ign_s'] for i in K]))
print('[K] n_noroot>0 : %d' % sum(1 for i in K if K[i].get('n_noroot', 0) > 0))
ids = sorted(set(A) & set(K))
sA = [A[i]['td']['rh'] < 100 for i in ids]; sK = [K[i]['td']['rh'] < 100 for i in ids]
print('[apparie site vrai, descriptif] A-seul %d, K-seul %d' % (sum(a and not k for a, k in zip(sA, sK)), sum(k and not a for a, k in zip(sA, sK))))
d = np.array([K[i]['fuel_brk'] - A[i]['fuel_brk'] for i in ids]); print('[apparie] fuel_brk K-A moy %.3f med %.3f' % (d.mean(), np.median(d)))
d = np.array([K[i]['fuel'] - A[i]['fuel'] for i in ids]); r = np.corrcoef([A[i]['fuel'] for i in ids], [K[i]['fuel'] for i in ids])[0, 1]
print('[apparie] correlation ergols A/K %.3f ; d en %% de A : %.1f %%' % (r, 100 * d.mean() / np.mean([A[i]['fuel'] for i in ids])))
