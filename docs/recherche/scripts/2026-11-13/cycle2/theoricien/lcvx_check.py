"""Validation du modele de portee du banc (d_max = a_lat T^2/4, dv bang-croisiere-bang) contre un LCvx 3-DoF (CVXPY).
Masse constante (justifiee < 1 % sur la phase), poussee rho1 <= Gamma <= rho2 (relaxation LCvx ||T|| <= Gamma),
etat initial : altitude h, vz = -2.5 m/s, lateral au repos ; final : (d, 0, 0), vitesse nulle, au temps T = 1,25 h / 2,5 (marge pour le freinage vertical).
Usage : python lcvx_check.py"""
import numpy as np, cvxpy as cp, json
G = 0.1135
def lcvx(h, d, m, Fmax, thr_min=0.1, N=40):
    T = 1.25 * h / 2.5; dt = T / N
    r = cp.Variable((N + 1, 3)); v = cp.Variable((N + 1, 3)); u = cp.Variable((N, 3)); s = cp.Variable(N)
    g = np.array([0, 0, -G]); amax = Fmax / m; amin = thr_min * amax
    c = [r[0] == [0, 0, h], v[0] == [0, 0, -2.5], r[N] == [d, 0, 0], v[N] == 0]
    for k in range(N):
        c += [v[k + 1] == v[k] + dt * (u[k] + g), r[k + 1] == r[k] + dt * (v[k] + v[k + 1]) / 2,
              cp.norm(u[k]) <= s[k], s[k] <= amax, s[k] >= amin, r[k, 2] >= 0]
    p = cp.Problem(cp.Minimize(cp.sum(s) * dt), c); p.solve(solver=cp.CLARABEL)
    if p.status not in ('optimal', 'optimal_inaccurate'): return None
    slack = float(np.max(s.value - np.linalg.norm(u.value, axis=1)))   # LCvx exacte si ~0
    return float(p.value), slack
out = []
for name, m, F in [('L4', 700., 500.), ('ENCORE', 3000., 500.)]:
    alat = np.sqrt((F / m) ** 2 - G ** 2)
    for h in (60., 100., 175., 350.):
        T = 1.25 * h / 2.5
        base = lcvx(h, 0.0, m, F)
        if base is None:
            print(json.dumps(dict(lander=name, h=h, infeasible_vertical=True))); continue
        lo, hi = 0.0, 3 * alat * T * T / 4
        for _ in range(18):
            mid = (lo + hi) / 2
            if lcvx(h, mid, m, F) is None: hi = mid
            else: lo = mid
        d20 = min(20.0, 0.5 * lo); r20 = lcvx(h, d20, m, F)
        t1 = (T - np.sqrt(T * T - 4 * d20 / alat)) / 2
        rec = dict(lander=name, h=h, T=T, a_lat=round(alat, 4), dmax_lcvx=round(lo, 2), dmax_formula=round(alat * T * T / 4, 2),
                   d=d20, dv_lcvx_extra=round(r20[0] - base[0], 4), dv_formula=round(2 * alat * t1, 4), lcvx_slack=r20[1])
        out.append(rec); print(json.dumps(rec), flush=True)
json.dump(out, open('lcvx_check.json', 'w'), indent=1)
