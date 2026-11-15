"""Cycle 1 (15 nov.), Theoricien : banc P18 PROPRE (corrige le banc du 14).
1-D vertical, h vers le haut, u = acceleration de poussee VERS LE HAUT avec u >= 0 (cone de pointage degenere en 1-D : poussee jamais vers le bas),
sigma = Gamma/m, z = ln m. Dynamique ZOH exacte : v+ = v + (u-g)dt ; h+ = h + v dt + (u-g)dt^2/2 ; z+ = z - alpha sigma dt.  n_x = 3 (h, v, z).
Bornes : T_min e^{-z} <= sigma <= rho(z) = T_max(m)/m, T_max(m) = T0 + c (m0 - m)  =>  rho' = dT_max/dm = -c
 (c > 0 : rho' < 0 ; c = 0 : constante ; c < 0 : rho' > 0, blow-down).
 sigma <= (T0 + c m0) e^{-z} - c : convexe exacte si T0 + c m0 <= 0 ; sinon tangente en z_ref (sous-approximation, conservative) avec
 mise a jour z_ref <- z* (SCP, 6 iterations) pour que la linearisation soit au point solution.  Borne basse : 2e ordre (Acikmese & Ploen 2007).
RELAXE : 0 <= u <= sigma.  EXACT : u = sigma (convexe en 1-D avec u >= 0 : le probleme exact est un SOCP, donc l'ecart est calcule sans enumeration).
Noeud lache : (sigma - u)/sigma > 1e-4.  t_f fixe (plusieurs valeurs) et t_f libre (balayage, min ergols).
Usage : python p18_clean.py > p18_clean.jsonl"""
import json, numpy as np, cvxpy as cp
g, Isp, g0 = 0.1135, 370.0, 9.80665; alpha = 1 / (Isp * g0)
m0, T0, Tmin = 3000.0, 500.0, 150.0

def solve(N, tf, h0, v0, c, mode, its=6):
    dt = tf / N; zref = np.log(m0 - alpha * T0 * dt * np.arange(N + 1) * 0.7); res = None
    for it in range(its):
        h = cp.Variable(N + 1); v = cp.Variable(N + 1); z = cp.Variable(N + 1); u = cp.Variable(N); s = cp.Variable(N)
        cons = [h[0] == h0, v[0] == v0, z[0] == np.log(m0), h[N] == 0, v[N] == 0, h >= 0, u >= 0, z >= np.log(2000.0)]
        for k in range(N):
            cons += [v[k + 1] == v[k] + (u[k] - g) * dt, h[k + 1] == h[k] + v[k] * dt + 0.5 * (u[k] - g) * dt ** 2, z[k + 1] == z[k] - alpha * s[k] * dt]
            e = np.exp(-zref[k]); dz = z[k] - zref[k]; a_ = T0 + c * m0
            cons += [s[k] <= (a_ * cp.exp(-z[k]) if a_ <= 0 else a_ * e * (1 - dz)) - c,
                     s[k] >= Tmin * e * (1 - dz + cp.square(dz) / 2)]
            cons += [u[k] <= s[k]] if mode == 'relax' else [u[k] == s[k]]
        p = cp.Problem(cp.Maximize(z[N]), cons)
        try: p.solve(solver='CLARABEL')
        except Exception: return None
        if p.status not in ('optimal', 'optimal_inaccurate'): return None
        dzmax = float(np.abs(z.value[:-1] - zref[:-1]).max()); zref = z.value.copy()
        sl = (s.value - u.value) / np.maximum(s.value, 1e-12)
        # verification a posteriori de la vraie borne haute (non linearisee)
        viol = float(np.max(s.value - ((T0 + c * m0) * np.exp(-z.value[:-1]) - c)))
        res = dict(fuel=round(float(m0 - np.exp(z.value[N])), 4), n_slack=int((sl > 1e-4).sum()), slack_nodes=[int(q) for q in np.where(sl > 1e-4)[0]],
                   slack_max=round(float(sl.max()), 4), n_slack_1e3=int((sl > 1e-3).sum()), nodes_1e3=[int(q) for q in np.where(sl > 1e-3)[0]], upper_viol=viol, dz_last=dzmax, it=it + 1)
        if dzmax < 1e-9: break
    return res

out = []
h0, v0 = 10000.0, -20.0
for c in (1.0, 0.0, -1.0):
    for N in (10, 20, 40, 80, 160):
        rows = []
        for tf in (800.0, 900.0, 1000.0, 1200.0, 1500.0):
            r = solve(N, tf, h0, v0, c, 'relax'); e = solve(N, tf, h0, v0, c, 'exact')
            row = dict(c=c, rho_p=-c, N=N, tf=tf, relax=r, exact_feas=e is not None, exact_fuel=None if e is None else e['fuel'],
                       gap_kg=None if (r is None or e is None) else round(e['fuel'] - r['fuel'], 4))
            print(json.dumps(row), flush=True); rows.append(row)
        # t_f libre : balayage fin, min ergols pour chaque probleme
        tg = np.arange(700.0, 1501.0, 50.0); R = [(tf, solve(N, tf, h0, v0, c, 'relax')) for tf in tg]; E = [(tf, solve(N, tf, h0, v0, c, 'exact')) for tf in tg]
        R = [q for q in R if q[1]]; E = [q for q in E if q[1]]
        if R:
            tr, br = min(R, key=lambda q: q[1]['fuel']); te, be = min(E, key=lambda q: q[1]['fuel']) if E else (None, None)
            print(json.dumps(dict(c=c, rho_p=-c, N=N, tf='libre', tf_relax=tr, relax=br, tf_exact=te, exact_fuel=None if be is None else be['fuel'],
                                  gap_kg=None if be is None else round(be['fuel'] - br['fuel'], 4))), flush=True)
