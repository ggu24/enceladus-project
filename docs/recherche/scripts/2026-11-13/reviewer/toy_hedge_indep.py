# Variante : sécurités des sites INDÉPENDANTES (pA, pB), pour tester si la bimodalité vient
# de l'hypothèse « exactement un site sûr ». Décision MAP : choisir le site de plus grande
# probabilité a posteriori d'être sûr. Erreur = P(site choisi dangereux), par quadrature 2-D.
import numpy as np, json, toy_hedge as t
t.h0 = 150.0; t.amax = 2.0; t.N = 40; t.h = lambda k: t.h0 * (1 - k / t.N)
from scipy.stats import norm
g = np.linspace(-4, 5, 301)
def p_err_ind(pA, pB, sA, sB):
    YA, YB = np.meshgrid(g, g, indexing='ij'); dA = g[1]-g[0]
    post = lambda y, s, p: p*norm.pdf(y, 1, s) / (p*norm.pdf(y, 1, s) + (1-p)*norm.pdf(y, 0, s))
    qA, qB = post(YA, sA, pA), post(YB, sB, pB)
    chA = qA >= qB
    pe = 0.0; pch = 0.0
    for a in (0, 1):
        for b in (0, 1):
            w = (pA if a else 1-pA) * (pB if b else 1-pB)
            dens = norm.pdf(YA, a, sA) * norm.pdf(YB, b, sB) * dA * dA
            pe += w * np.sum(dens * np.where(chA, 1-a, 1-b))
            pch += w * np.sum(dens * chA)
    return pe, pch
out = []
for c, lam in [(3e-3, 500.0), (5e-3, 3000.0)]:
    for pA, pB in [(0.8, 0.8), (0.85, 0.8), (0.9, 0.8), (0.9, 0.6)]:
        t.p_err = lambda p, sA, sB, pA=pA, pB=pB: p_err_ind(pA, pB, sA, sB)
        r = t.run(0.5, c, lam, kcs=range(3, 36, 2), xhs=np.linspace(-200, 200, 21))
        best, J, loc = t.summarize(r)
        r0 = {k: v for k, v in r.items() if k[1] == 0.0}; b0 = min(r0, key=lambda k: r0[k][0])
        line = dict(pA=pA, pB=pB, c=c, lam=lam, kc=best[0], xh=float(best[1]), J=round(J[0], 3), pe=round(J[1], 4),
                    fuel=round(J[2], 3), nloc=len(loc), loc=[(a, float(b), float(v)) for a, b, v in loc[:4]],
                    mid=dict(kc=b0[0], J=round(r0[b0][0], 3), pe=round(r0[b0][1], 4)))
        print(json.dumps(line)); out.append(line)
json.dump(out, open('toy_hedge_indep_out.json', 'w'), indent=1)
