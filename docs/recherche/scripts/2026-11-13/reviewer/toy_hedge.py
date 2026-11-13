"""Jouet du Reviewer (cycle 1, 13 nov.) : divert terminal 1-D latéral vers deux sites
candidats A (x=+D) et B (x=-D), dont un seul est sûr (a priori P(A sûr)=p).
Décisions : instant d'engagement k_c et point d'attente x_h (préfixe commun).
À k_c, la carte de danger observe les deux sites avec un bruit sigma_i = c * distance oblique
(lander -> site i) : être près d'un site informe mieux sur lui (couplage guidage-perception, P5).
Coût : E[ergols] (L1 de l'accélération latérale, prefix + 2 branches pondérées) + lam * P(erreur de site).
Question : l'optimum (k_c, x_h) est-il un réglage scalaire monotone, ou un vrai problème 2-D
non convexe / non monotone (bifurcation en p) ?
"""
import numpy as np, cvxpy as cp, itertools, json, sys
from scipy.stats import norm

N, dt = 50, 1.0          # 50 s de phase terminale
h0 = 500.0               # altitude initiale (m)
D = 150.0                # demi-écart des sites (m)
amax = 1.0               # accélération latérale max (m/s^2)
h = lambda k: h0 * (1 - k / N)

def p_err(p, sA, sB):
    # deux mesures y_i = s_i + n_i ; LLR gaussien ; test MAP
    d2 = 1 / sA**2 + 1 / sB**2
    mu, sd = 0.5 * d2, np.sqrt(d2)
    t = np.log((1 - p) / p)           # choisir A si LLR > t
    eA = norm.cdf((t - mu) / sd)      # A sûr mais on choisit B
    eB = 1 - norm.cdf((t + mu) / sd)  # B sûr mais on choisit A
    pe = p * eA + (1 - p) * eB
    pchA = p * (1 - eA) + (1 - p) * eB
    return pe, pchA

# programme convexe paramétré (DPP) : préfixe jusqu'à kc fixé, x_h paramètre
def build(kc):
    xh = cp.Parameter(); wA = cp.Parameter(nonneg=True); wB = cp.Parameter(nonneg=True)
    a0 = cp.Variable(kc); aA = cp.Variable(N - kc); aB = cp.Variable(N - kc)
    def roll(x, v, a):
        xs, vs = [x], [v]
        for j in range(a.shape[0]):
            xs.append(xs[-1] + vs[-1] * dt + 0.5 * a[j] * dt**2); vs.append(vs[-1] + a[j] * dt)
        return xs[-1], vs[-1]
    xk, vk = roll(0.0, 0.0, a0)
    xa, va = roll(xk, vk, aA); xb, vb = roll(xk, vk, aB)
    cons = [xk == xh, cp.abs(a0) <= amax, cp.abs(aA) <= amax, cp.abs(aB) <= amax,
            xa == D, va == 0, xb == -D, vb == 0]
    obj = cp.sum(cp.abs(a0)) * dt + wA * cp.sum(cp.abs(aA)) * dt + wB * cp.sum(cp.abs(aB)) * dt
    return cp.Problem(cp.Minimize(obj), cons), xh, wA, wB

def run(p, c, lam, m=800.0, kcs=range(5, 46, 2), xhs=np.linspace(-200, 200, 41)):
    res = {}
    for kc in kcs:
        prob, XH, WA, WB = build(kc)
        for x in xhs:
            sA = c * np.hypot(h(kc), x - D); sB = c * np.hypot(h(kc), x + D)
            pe, pchA = p_err(p, sA, sB)
            XH.value, WA.value, WB.value = x, pchA, 1 - pchA
            try:
                prob.solve(solver=cp.CLARABEL)
                ok = prob.status == "optimal"
            except Exception:
                ok = False
            if not ok:
                res[(kc, x)] = (np.inf, pe, np.nan); continue
            dv = prob.value                       # m/s de Delta v latéral espéré
            fuel = m * dv / (370 * 9.80665)       # kg (Isp 370 s)
            res[(kc, x)] = (fuel + lam * pe, pe, fuel)
    return res

def summarize(res):
    best = min(res, key=lambda k: res[k][0])
    J = res[best]
    # minima locaux sur la grille (voisinage 8)
    kcs = sorted({k for k, _ in res}); xs = sorted({x for _, x in res})
    loc = []
    for i, kc in enumerate(kcs):
        for j, x in enumerate(xs):
            v = res[(kc, x)][0]
            if not np.isfinite(v): continue
            nb = [res[(kcs[a], xs[b])][0] for a in range(max(0, i-1), min(len(kcs), i+2))
                  for b in range(max(0, j-1), min(len(xs), j+2)) if (a, b) != (i, j)]
            if all(v < w - 1e-9 for w in nb): loc.append((kc, round(x, 1), round(v, 4)))
    return best, J, loc

if __name__ == "__main__":
    out = {}
    for c, lam in [(1e-3, 50.0), (1e-3, 500.0), (2e-3, 500.0)]:
        for p in [0.5, 0.6, 0.7, 0.8, 0.9]:
            res = run(p, c, lam)
            best, J, loc = summarize(res)
            line = dict(p=p, c=c, lam=lam, kc=best[0], xh=round(float(best[1]), 1), J=round(J[0], 4),
                        pe=round(J[1], 5), fuel=round(J[2], 4), n_local_min=len(loc), local_min=loc[:6])
            print(json.dumps(line)); sys.stdout.flush()
            out[f"{p}_{c}_{lam}"] = line
    json.dump(out, open(__file__.replace(".py", "_out.json"), "w"), indent=1)
