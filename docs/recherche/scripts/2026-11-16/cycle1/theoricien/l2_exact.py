"""L2 exact : test du lemme P25 sur les traces avec delta = (dr, dv) EXACTS (repere du site) et e_N^r de la reference.
Usage : python l2_exact.py fichier.jsonl [beta0=0.03] [alloc=alloc_....json]"""
import sys, json, numpy as np, collections
f = sys.argv[1]; kw = dict(a.split('=') for a in sys.argv[2:]); B0 = float(kw.get('beta0', 0.03))
rho, om, WR, dt, N = 0.178, 9.5e-4, 30.0, 45.0, 40
q95 = {r['j']: r for r in json.load(open(kw['alloc']))['rows']} if 'alloc' in kw else {}
M = collections.Counter(); byj = collections.defaultdict(list); CE = []
for d in map(json.loads, open(f)):
    bprev = B0
    for r in d['trace']:
        j = r['j']; T = (N - j) * dt; gam = np.exp(om * T) - 1
        dr = np.abs(r['dr']).max(); dv = np.abs(r['dv']).max(); eN = np.abs(r['eNr']).max(); wt = max(WR - eN, 0)
        mu = max(bprev - r['beta'], 0) * rho; lhs = 4 * max(dr - wt, 0) / T**2 + 3 * dv / T
        inf = r['nu'] is None or r['nu'] > 1e-3
        for tag, rhs in (('avec(1+g)', mu / (np.sqrt(3) * (1 + gam))), ('sans(1+g)', mu / np.sqrt(3))):
            pf = lhs <= rhs; M[(tag, pf, inf)] += 1
            if pf and inf: CE.append((tag, d['i'], j, round(dr, 1), round(dv, 4), round(eN, 1), r['nu']))
        byj[j].append((dr, dv, eN, inf, lhs, mu, r['nu'] if r['nu'] is not None else np.inf))
        bprev = r['beta']
print(f'{f} : matrice (predit faisable, observe infaisable nu>1e-3)')
for tag in ('avec(1+g)', 'sans(1+g)'):
    print(f'  {tag:10s} PF&OF={M[(tag,True,False)]:4d}  PF&OINF={M[(tag,True,True)]:3d}  NG&OF={M[(tag,False,False)]:4d}  NG&OINF={M[(tag,False,True)]:3d}')
print('  contre-exemples (tag, graine, j, |dr|inf m, |dv|inf m/s, |eN|inf m, nu):', CE)
print(' j   n  n(nu>1e-3)  med|dr|inf  q95|dr|inf [KF]  med|dv|inf  q95|dv|inf [KF]  med|eN|inf  max|eN|inf  med(lhs/rhs avec 1+g)')
for j in sorted(byj):
    a = np.array([x[:3] for x in byj[j]]); inf = sum(x[3] for x in byj[j]); T = (N - j) * dt; gam = np.exp(om * T) - 1
    rat = [x[4] / (x[5] / (np.sqrt(3) * (1 + gam))) if x[5] > 0 else np.inf for x in byj[j]]
    k = q95.get(j, {})
    print(f'{j:2d} {len(a):3d} {inf:5d}   {np.median(a[:,0]):9.1f}  {np.quantile(a[:,0],.95):7.1f} [{k.get("q95_dr",np.nan):6.1f}]  {np.median(a[:,1]):8.4f}  {np.quantile(a[:,1],.95):7.4f} [{k.get("q95_dv",np.nan):6.4f}]  {np.median(a[:,2]):7.1f}  {a[:,2].max():7.1f}  {np.median(rat):8.1f}')
