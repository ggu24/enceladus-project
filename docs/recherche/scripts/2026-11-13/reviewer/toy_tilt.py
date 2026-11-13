"""Jouet « inspecter ou attendre » avec valeurs plausibles pour Encelade et pointage = poussée (3-DoF).
- g = 0,113 m/s^2 ; lander L4 T/W ~5,5 -> accélération latérale max 0,5 m/s^2.
- Descente verticale à vitesse constante (poussée verticale = g), h(t) = h0 (1 - t/T).
- Caméra/lidar HDA lié au corps, axe = direction de poussée : à l'instant d'observation t_c,
  l'inclinaison theta impose a_lat(t_c) = g tan(theta) (contrainte dans le programme convexe).
- Site i (x = +-D) vu sous l'angle hors axe phi_i = atan((x_i - x_h)/h) - theta ;
  |phi_i| > FOV -> pas d'information (sigma infinie) ; sinon sigma_i = c * portée_i * (1 + (phi_i/FOV)^2).
- Sécurités indépendantes pA, pB ; choix MAP ; J = ergols espérés (kg) + lam * P(site choisi dangereux).
Grille : (t_c, x_h, theta). On cherche si l'optimum est un réglage scalaire monotone ou un paysage multimodal.
"""
import numpy as np, cvxpy as cp, json, sys
from scipy.stats import norm

g, amax, m, Isp, g0 = 0.113, 0.5, 800.0, 370.0, 9.80665
FOV = np.deg2rad(20.0)
G = np.linspace(-4, 5, 181)

def p_err_ind(pA, pB, sA, sB):
    big = 1e6
    sA, sB = min(sA, big), min(sB, big)
    if sA >= big and sB >= big:   # rien vu : choisir le plus probable
        return (1 - max(pA, pB)), float(pA >= pB)
    YA, YB = np.meshgrid(G, G, indexing='ij'); d = G[1] - G[0]
    def post(y, s, p):
        if s >= big: return np.full_like(y, p)
        la, l0 = norm.pdf(y, 1, s), norm.pdf(y, 0, s)
        return p * la / (p * la + (1 - p) * l0 + 1e-300)
    qA, qB = post(YA, sA, pA), post(YB, sB, pB); chA = qA >= qB
    pe = pch = 0.0
    for a in (0, 1):
        for b in (0, 1):
            w = (pA if a else 1 - pA) * (pB if b else 1 - pB)
            fa = norm.pdf(YA, a, sA) if sA < big else np.ones_like(YA) / (len(G) * d)
            fb = norm.pdf(YB, b, sB) if sB < big else np.ones_like(YB) / (len(G) * d)
            dens = fa * fb * d * d; dens /= dens.sum()
            pe += w * np.sum(dens * np.where(chA, 1 - a, 1 - b)); pch += w * np.sum(dens * chA)
    return pe, pch

def build(K, kc, D, dt):
    xh, wA, wB, ath = cp.Parameter(), cp.Parameter(nonneg=True), cp.Parameter(nonneg=True), cp.Parameter()
    def seg(n):
        return cp.Variable(n + 1), cp.Variable(n + 1), cp.Variable(n)
    x0, v0, a0 = seg(kc); xa, va, aA = seg(K - kc); xb, vb, aB = seg(K - kc)
    cons = [x0[0] == 0, v0[0] == 0, x0[kc] == xh, a0[kc - 1] == ath]
    for x, v, a, n in [(x0, v0, a0, kc), (xa, va, aA, K - kc), (xb, vb, aB, K - kc)]:
        cons += [x[1:] == x[:-1] + v[:-1] * dt + 0.5 * a * dt**2, v[1:] == v[:-1] + a * dt, cp.abs(a) <= amax]
    cons += [xa[0] == x0[kc], va[0] == v0[kc], xb[0] == x0[kc], vb[0] == v0[kc],
             xa[-1] == D, va[-1] == 0, xb[-1] == -D, vb[-1] == 0]
    obj = (cp.sum(cp.abs(a0)) + wA * cp.sum(cp.abs(aA)) + wB * cp.sum(cp.abs(aB))) * dt
    return cp.Problem(cp.Minimize(obj), cons), xh, wA, wB, ath

def run(h0, T, D, pA, pB, c, lam, dt=2.0, nk=9, xhs=None, ths=np.deg2rad(np.arange(-40, 41, 10))):
    K = int(T / dt); xhs = np.linspace(-1.3 * D, 1.3 * D, 27) if xhs is None else xhs
    res = {}
    for kc in np.unique(np.linspace(2, K - 4, nk).astype(int)):
        h = h0 * (1 - kc / K)
        prob, XH, WA, WB, ATH = build(K, kc, D, dt)
        for x in xhs:
            for th in ths:
                sig = []
                for xi in (D, -D):
                    phi = np.arctan2(xi - x, h) - th
                    sig.append(np.inf if abs(phi) > FOV else c * np.hypot(h, xi - x) * (1 + (phi / FOV)**2))
                pe, pch = p_err_ind(pA, pB, *sig)
                XH.value, WA.value, WB.value, ATH.value = x, pch, 1 - pch, g * np.tan(th)
                try:
                    prob.solve(solver=cp.CLARABEL); ok = prob.status == "optimal"
                except Exception:
                    ok = False
                fuel = m * prob.value / (Isp * g0) if ok else np.inf
                res[(int(kc), round(float(x), 1), int(round(np.rad2deg(th))))] = (fuel + lam * pe, pe, fuel, h)
    return res

def analyse(res):
    keys = sorted(res); kcs = sorted({k[0] for k in keys}); xs = sorted({k[1] for k in keys}); ts = sorted({k[2] for k in keys})
    best = min(res, key=lambda k: res[k][0])
    loc = []
    for i, kc in enumerate(kcs):
        for j, x in enumerate(xs):
            for l, t in enumerate(ts):
                v = res[(kc, x, t)][0]
                if not np.isfinite(v): continue
                nb = [res[(kcs[a], xs[b], ts[cc])][0] for a in range(max(0, i-1), min(len(kcs), i+2))
                      for b in range(max(0, j-1), min(len(xs), j+2)) for cc in range(max(0, l-1), min(len(ts), l+2))
                      if (a, b, cc) != (i, j, l)]
                if all(v < w - 1e-9 for w in nb): loc.append((kc, x, t, round(v, 3)))
    # meilleure stratégie « attendre au milieu, nadir »
    mid = {k: v for k, v in res.items() if abs(k[1]) < 1e-6 and k[2] == 0}
    bm = min(mid, key=lambda k: mid[k][0]) if mid else None
    # meilleure au milieu avec theta libre
    midt = {k: v for k, v in res.items() if abs(k[1]) < 1e-6}
    bmt = min(midt, key=lambda k: midt[k][0]) if midt else None
    return best, loc, bm, bmt

if __name__ == "__main__":
    out = []
    cases = [(1000, 250, D) for D in (50, 100, 200)] + [(350, 100, D) for D in (50, 100, 200)]
    for h0, T, D in cases:
        for pA, pB in [(0.8, 0.8), (0.9, 0.7)]:
            for c in (1e-3, 2e-3):
                lam = 3000.0
                r = run(h0, T, D, pA, pB, c, lam)
                best, loc, bm, bmt = analyse(r)
                fmt = lambda k: None if k is None else dict(kc=k[0], xh=k[1], th=k[2], J=round(r[k][0], 3), pe=round(r[k][1], 4),
                                                          fuel=round(r[k][2], 3), h=round(r[k][3], 1))
                line = dict(h0=h0, T=T, D=D, pA=pA, pB=pB, c=c, best=fmt(best), nloc=len(loc),
                            loc=sorted(loc, key=lambda z: z[3])[:4], mid_nadir=fmt(bm), mid_tilt=fmt(bmt))
                print(json.dumps(line), flush=True); out.append(line)
    json.dump(out, open(__file__.replace('.py', '_out.json'), 'w'), indent=1)
