"""Stats cycle 3 (Reviewer) : variantes mission / L4 et cas principal agrege."""
import json, sys, collections, numpy as np
def wil(k, n, z=1.96):
    p = k/n; c = (p + z*z/(2*n))/(1 + z*z/n); h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n))/(1 + z*z/n); return 100*(c-h), 100*(c+h)
for f in sys.argv[1:]:
    R = [json.loads(l) for fn in f.split('+') for l in open(fn)]
    n = len(R); k = sum(r['ok'] for r in R); lo, hi = wil(k, n)
    why = collections.Counter(w for r in R for w in r['why']); T = [r['td'] for r in R if r['td']['landed']]
    pc = lambda a: np.percentile(a, [50, 99]).round(2).tolist()
    print(f"{f}: {k}/{n} = {100*k/n:.1f} % [Wilson {lo:.1f}-{hi:.1f}] causes {dict(why)}")
    print(f"   ergols total p50/p99 {pc([r['fuel'] for r in R])} ; terminal {pc([r['fuel_term'] for r in R])} kg ; duree terminale p50 {np.median([t['t_term'] for t in T]):.0f} s ; max ergols {max(r['fuel'] for r in R):.1f}")
    vz = np.abs([t['vz'] for t in T]); print(f"   |vz| contact p50/p99/max {pc(vz)}/{vz.max():.2f} ; vh max {max(t['vh'] for t in T):.2f} ; part |vz|<=2.0 : {np.mean(vz<=2.0):.2f}, <=2.5 : {np.mean(vz<=2.5):.2f}")
    if 'rdiv' in T[0]: print(f"   divert : ecart absolu au point vise p50/p99 {pc([t['rdiv'] for t in T])} m ; relatif (nav relative parfaite) {pc([t['rdiv_rel'] for t in T])} m")
    if T[0].get('h_cut') is not None: print(f"   h_cut vrai p50/p1/p99 {np.percentile([t['h_cut'] for t in T if t['h_cut'] is not None],[50,1,99]).round(2).tolist()} m")
