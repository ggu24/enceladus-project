"""Stats du MC avec phase terminale verticale (Reviewer, cycle 2, 14 nov.) ; comparaison appariee aux runs sans porte."""
import json, sys, collections, numpy as np
def wil(k, n, z=1.96):
    p = k/n; c = (p + z*z/(2*n))/(1 + z*z/n); h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n))/(1 + z*z/n); return 100*(c-h), 100*(c+h)
L = lambda f: {r['i']: r for r in map(json.loads, open(f))}
for f, ref in zip(sys.argv[1::2], sys.argv[2::2]):
    d = L(f); R = list(d.values()); n = len(R); k = sum(r['ok'] for r in R); lo, hi = wil(k, n)
    why = collections.Counter(w for r in R for w in r['why'])
    q = lambda key: np.percentile([r[key] for r in R], [50, 99]).round(2).tolist()
    vz = [r['td']['vz'] for r in R if r['td']['landed']]; vh = [r['td']['vh'] for r in R if r['td']['landed']]; rh = [r['td']['rh'] for r in R if r['td']['landed']]
    print(f"{f}: succes {k}/{n} = {100*k/n:.1f} % [Wilson {lo:.0f}-{hi:.0f}] ; causes {dict(why)}")
    print(f"  ergols total p50/p99 {q('fuel')} ; freinage {q('fuel_brk')} ; phase verticale {q('fuel_term')} kg ; duree verticale p50 {np.median([r['td']['t_term'] for r in R]):.1f} s")
    print(f"  ecart a la porte p50/p99 : {q('gate_err_m')} m, {q('gate_err_v')} m/s ; hmin continu freinage p1/p50 : {np.percentile([r['hmin_cont_m'] for r in R],[1,50]).round(1).tolist()} m")
    print(f"  contact : |vz| p50/max {np.median(np.abs(vz)):.3f}/{np.max(np.abs(vz)):.3f} m/s ; vh p50/max {np.median(vh):.3f}/{np.max(vh):.3f} ; rh p50/max {np.median(rh):.1f}/{np.max(rh):.1f} m ; cpu {np.mean([r['cpu'] for r in R]):.1f} s")
    if ref != '-':
        e = L(ref); ids = sorted(set(d) & set(e))
        print(f"  apparie ({len(ids)}) : sans porte {sum(e[i]['ok'] for i in ids)}/{len(ids)} ; avec porte {sum(d[i]['ok'] for i in ids)}/{len(ids)} ; ergols totaux sans porte p50 {np.median([e[i]['fuel'] for i in ids]):.2f} kg, avec {np.median([d[i]['fuel'] for i in ids]):.2f} kg, delta p50 {np.median([d[i]['fuel']-e[i]['fuel'] for i in ids]):+.2f} kg")
