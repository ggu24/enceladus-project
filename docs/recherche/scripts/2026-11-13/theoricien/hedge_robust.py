"""Robustesse du jouet bimodal du Reviewer (toy_hedge_low : h0 = D = 150 m, amax = 2) au modele de bruit de carte.
Modeles sigma_i(h, x) : 'slant' (original c*hypot(h, x-x_i)), 'alt' (c*h : pas de dependance laterale),
'floor' (s0 + c*slant, s0 = 0.3 m), 'slant2' (c*slant^2/150), 'grazing' (c*slant / (0.3+cos(angle d'incidence)) : meilleur en oblique)."""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); import toy_hedge as t
t.h0 = 150.0; t.amax = 2.0; t.N = 40; t.h = lambda k: t.h0 * (1 - k / t.N)
c, lam = 5e-3, 500.0
models = {
 'slant': lambda hh, dx: c * np.hypot(hh, dx),
 'alt': lambda hh, dx: c * max(hh, 1e-3) * 1.0 + 0 * dx,
 'floor': lambda hh, dx: 0.3 + c * np.hypot(hh, dx),
 'slant2': lambda hh, dx: c * np.hypot(hh, dx) ** 2 / 150.0,
 'grazing': lambda hh, dx: c * np.hypot(hh, dx) * 1.3 / (0.3 + np.abs(dx) / max(np.hypot(hh, dx), 1e-9)),
}
orig = np.hypot
out = []
for name, sf in models.items():
    def run(p, c_, lam_, m=800.0, kcs=range(3, 36, 2), xhs=np.linspace(-200, 200, 41)):
        res = {}
        for kc in kcs:
            prob, XH, WA, WB = t.build(kc)
            for x in xhs:
                sA = sf(t.h(kc), x - t.D) + 1e-6; sB = sf(t.h(kc), x + t.D) + 1e-6
                pe, pchA = t.p_err(p, sA, sB)
                XH.value, WA.value, WB.value = x, pchA, 1 - pchA
                prob.solve(solver='CLARABEL')
                if prob.status != 'optimal': res[(kc, x)] = (np.inf, pe, np.nan); continue
                fuel = m * prob.value / (370 * 9.80665); res[(kc, x)] = (fuel + lam_ * pe, pe, fuel)
        return res
    for p in [0.5, 0.7, 0.9]:
        r = run(p, c, lam); best, J, loc = t.summarize(r)
        # meilleur "attendre au milieu" (|x_h| <= 20) vs meilleur global
        mid = min(v[0] for (k, x), v in r.items() if abs(x) <= 20)
        line = dict(model=name, p=p, kc=best[0], xh=round(float(best[1]), 1), J=round(J[0], 3), pe=round(J[1], 4),
                    fuel=round(J[2], 3), J_mid=round(mid, 3), gain_inspect_pct=round(100 * (mid - J[0]) / mid, 1), nloc=len(loc),
                    loc=[(a, float(b), float(v)) for a, b, v in loc[:4]])
        print(json.dumps(line), flush=True); out.append(line)
json.dump(out, open(sys.argv[0].replace('.py', '.json'), 'w'), indent=1)
