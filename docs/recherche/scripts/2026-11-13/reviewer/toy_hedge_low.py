# Variante basse altitude : h0 = 150 m = D, amax = 2 m/s^2 -> l'information dépend fortement de x_h
import numpy as np, json, toy_hedge as t
t.h0 = 150.0; t.amax = 2.0; t.N = 40
t.h = lambda k: t.h0 * (1 - k / t.N)
out = []
for c, lam in [(3e-3, 500.0), (5e-3, 500.0), (5e-3, 3000.0)]:
    for p in [0.5, 0.55, 0.6, 0.7, 0.8, 0.9]:
        r = t.run(p, c, lam, kcs=range(3, 36, 2), xhs=np.linspace(-200, 200, 41))
        best, J, loc = t.summarize(r)
        # meilleur x_h pour chaque k_c (profil) -> tester la monotonie
        kcs = sorted({k for k, _ in r})
        prof = []
        for kc in kcs:
            xs = [(r[(kc, x)][0], x) for (k, x) in r if k == kc and np.isfinite(r[(kc, x)][0])]
            if xs: prof.append((kc, round(float(min(xs)[1]), 1), round(min(xs)[0], 3)))
        line = dict(p=p, c=c, lam=lam, kc=best[0], xh=round(float(best[1]), 1), J=round(J[0], 3), pe=round(J[1], 5),
                    fuel=round(J[2], 3), nloc=len(loc), loc=[(a, float(b), float(v)) for a, b, v in loc[:5]], prof=prof)
        print(json.dumps({k: v for k, v in line.items() if k != 'prof'})); out.append(line)
json.dump(out, open('toy_hedge_low_out.json', 'w'), indent=1)
