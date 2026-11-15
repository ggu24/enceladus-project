"""Cycle 2 (B) : banc de contre-exemple discret pour P18 avec rho' < 0 (borne de poussee croissante quand la masse diminue).
1-D vertical, masse variable, variables LCvx : u = T/m, sigma = Gamma/m, z = ln m (dynamique lineaire exacte en (h, v, z) a pas ZOH sur u, sigma).
Bornes : T_min <= Gamma <= T_max(m) = T0 + c (m0 - m)   (c > 0 <=> rho'(m) < 0).
 En acceleration : T_min e^{-z} <= sigma <= (T0 + c m0) e^{-z} - c ; e^{-z} linearise autour de z_ref (1er ordre pour la borne haute,
 conservatif ; 2e ordre pour la borne basse, comme Acikmese & Ploen 2007) ; z_ref = profil de masse a poussee max (borne inferieure de masse).
Relaxe : |u_k| <= sigma_k. Non relaxe : sigma_k = |u_k| ; on enumere le signe de u_k (2^N) pour N petit, sinon u_k >= 0 (poussee vers le haut).
Mesures : max_k (sigma_k - |u_k|)/sigma_k (relaxation non serree) et valeur relaxee vs non relaxee ; balayage de la vitesse initiale pour comparer
les bornes de faisabilite. Usage : python p18_bench.py"""
import itertools, json, time, numpy as np, cvxpy as cp
g, Isp, g0 = 0.1135, 370.0, 9.80665; alpha = 1 / (Isp * g0)
m0, T0, Tmin = 3000.0, 500.0, 150.0

def solve(N, tf, h0, v0, c, mode, signs=None):
    dt = tf / N
    zref = np.log(np.maximum(m0 - alpha * (T0 + 0 * c) * dt * np.arange(N + 1) * 1.3, 500.0))  # masse min plausible
    h = cp.Variable(N + 1); v = cp.Variable(N + 1); z = cp.Variable(N + 1); u = cp.Variable(N); s = cp.Variable(N)
    cons = [h[0] == h0, v[0] == v0, z[0] == np.log(m0), h[N] == 0, v[N] == 0, h >= 0]
    for k in range(N):
        cons += [v[k + 1] == v[k] + (u[k] - g) * dt, h[k + 1] == h[k] + v[k] * dt + 0.5 * (u[k] - g) * dt ** 2, z[k + 1] == z[k] - alpha * s[k] * dt]
        e = np.exp(-zref[k]); dz = z[k] - zref[k]
        cons += [s[k] <= (T0 + c * m0) * e * (1 - dz) - c,                       # tangente : <= vraie borne (convexe en z)
                 s[k] >= Tmin * e * (1 - dz + cp.square(dz) / 2)]               # 2e ordre, convexe
        if mode == 'relax': cons += [cp.abs(u[k]) <= s[k]]
        elif signs is None: cons += [s[k] == u[k]]
        else: cons += [s[k] == signs[k] * u[k]]
    p = cp.Problem(cp.Maximize(z[N]), cons)
    try: p.solve(solver='CLARABEL')
    except Exception: return None
    if p.status not in ('optimal', 'optimal_inaccurate'): return None
    fuel = m0 - np.exp(z.value[N]); sl = (s.value - np.abs(u.value)) / np.maximum(s.value, 1e-12)
    return dict(fuel=float(fuel), slack_max=float(sl.max()), n_slack=int((sl > 1e-4).sum()))

out = []
tic = time.time()
for c in (0.0, 0.05, 0.2, 0.5):
    for N in (10, 30, 60):
        for tf in (300.0, 600.0):
            h0 = 10000.0 if tf == 600.0 else 3000.0
            for v0 in np.linspace(-10, -120, 23):
                r = solve(N, tf, h0, v0, c, 'relax'); n = solve(N, tf, h0, v0, c, 'exact')
                row = dict(c=c, N=N, tf=tf, h0=h0, v0=round(float(v0), 1), relax=r, exact=n)
                if N == 10 and r is not None and r['n_slack'] > 0:   # enumeration des signes (2^10) si la relaxation n'est pas serree
                    best = None
                    for sg in itertools.product((1, -1), repeat=N):
                        q = solve(N, tf, h0, v0, c, 'exact', np.array(sg))
                        if q and (best is None or q['fuel'] < best['fuel']): best = q
                    row['exact_enum'] = best
                out.append(row); print(json.dumps(row), flush=True)
print(json.dumps(dict(cpu_s=round(time.time() - tic, 1))))
