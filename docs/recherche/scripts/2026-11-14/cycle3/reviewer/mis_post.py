"""Reevaluation a posteriori de la variante mission (le critere 'divert relatif' du script avait une erreur de repere : biais non tourne par C).
Succes = pose, h > 0 en continu, |vz| <= 2, vh <= 0,5 m/s (Orbilander Exh. 3-10), ergols <= 274 ; precision du divert rapportee a part (absolue = erreur TRN)."""
import json, sys, numpy as np
def wil(k, n, z=1.96):
    p = k/n; c = (p + z*z/(2*n))/(1 + z*z/n); h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n))/(1 + z*z/n); return 100*(c-h), 100*(c+h)
R = [json.loads(l) for l in open(sys.argv[1])]; n = len(R)
ok = [r['td']['landed'] and r['hmin_cont_m'] > 0 and abs(r['td']['vz']) <= 2 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274 for r in R]
k = sum(ok); lo, hi = wil(k, n); bad = [(r['i'], r['why'], r['gate_err_m'], round(r['nu_max'], 3)) for r, o in zip(R, ok) if not o]
print(f"mission : {k}/{n} = {100*k/n:.1f} % [Wilson {lo:.1f}-{hi:.1f}] ; echecs {bad}")
print("divert absolu p50/p90/p99", np.percentile([r['td']['rdiv'] for r in R if r['td']['landed']], [50, 90, 99]).round(1).tolist(), "m")
print("ergols total p50/p99", np.percentile([r['fuel'] for r in R], [50, 99]).round(2).tolist(), "terminal p50/p99", np.percentile([r['fuel_term'] for r in R], [50, 99]).round(2).tolist(), "duree p50", np.median([r['td']['t_term'] for r in R]))
