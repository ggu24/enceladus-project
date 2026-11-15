"""Cycle 1 (15 nov.), Theoricien : banc P18 en 2-D (le 1-D vertical est DEGENERE : ergols = alpha(g t_f + |v0|) fixes par t_f quand u = sigma,
donc seule la faisabilite compte). Etat (x, h, vx, vz, z), n_x = 5 (4 sans la masse). Commande u = (ux, uz) acceleration de poussee,
cone de pointage uz >= cos(theta) ||u|| (theta = 60 deg) : poussee jamais vers le bas. Relaxe : ||u|| <= sigma ; noeud lache : ||u|| < (1 - 1e-3) sigma.
Bornes : T_min e^{-z} <= sigma <= rho(z) = (T0 + c m0) e^{-z} - c, tangente en z_ref ; z_ref = point fixe SCP (8 iter.) du relaxe.
Le probleme exact ||u|| = sigma est non convexe : on compte les noeuds laches du relaxe (borne n_x - 1 de Luo et al.) et l'on note si la
borne haute rho(z) est active. h0 = 2 km, x0 = 600 m, v0 = (-10, -12) m/s ; cible (0, 0), v = 0. Usage : python p18_2d.py > p18_2d_edge.jsonl"""
import json, numpy as np, cvxpy as cp
g, Isp, g0 = 0.1135, 370.0, 9.80665; alpha = 1 / (Isp * g0); m0, T0 = 3000.0, 500.0; CT = np.cos(np.radians(60))
def sub(N, tf, c, Tmin, zref):
    dt = tf / N; X = cp.Variable((N + 1, 4)); z = cp.Variable(N + 1); u = cp.Variable((N, 2)); s = cp.Variable(N)
    cons = [X[0] == np.array([600.0, 2000.0, -10.0, -12.0]), z[0] == np.log(m0), X[N] == 0, X[:, 1] >= 0]
    for k in range(N):
        a = u[k] - np.array([0, g])
        cons += [X[k + 1, 2:] == X[k, 2:] + a * dt, X[k + 1, :2] == X[k, :2] + X[k, 2:] * dt + 0.5 * a * dt ** 2, z[k + 1] == z[k] - alpha * s[k] * dt,
                 cp.norm(u[k]) <= s[k], u[k, 1] >= CT * s[k]]
        e = np.exp(-zref[k]); dz = z[k] - zref[k]
        cons += [s[k] <= (T0 + c * m0) * e * (1 - dz) - c, s[k] >= Tmin * e * (1 - dz + cp.square(dz) / 2)]
    p = cp.Problem(cp.Maximize(z[N]), cons)
    try: p.solve(solver='CLARABEL')
    except Exception: return None
    if p.status not in ('optimal', 'optimal_inaccurate'): return None
    nu = np.linalg.norm(u.value, axis=1); sv = s.value; ub = (T0 + c * m0) * np.exp(-zref[:-1]) * (1 - (z.value[:-1] - zref[:-1])) - c
    loose = np.where(nu < (1 - 1e-3) * sv)[0]
    return dict(fuel=round(float(m0 - np.exp(z.value[N])), 4), n_loose=len(loose), loose=[int(q) for q in loose], n_upper=int((ub - sv < 1e-4 * ub).sum()), z=z.value)
for Tmin in (150.0,):
    for c in (2.0, 0.0, -1.0):
        for N in (20, 40, 80):
            for tf in (225.0, 230.0, 235.0, 240.0, 250.0, 260.0, 270.0):
                dt = tf / N; zref = np.log(m0 - alpha * T0 * dt * np.arange(N + 1) * 0.7); r = None
                for _ in range(8):
                    r = sub(N, tf, c, Tmin, zref)
                    if r is None: break
                    d = np.abs(r['z'] - zref).max(); zref = r['z']
                    if d < 1e-10: break
                if r is not None: r.pop('z')
                print(json.dumps(dict(Tmin=Tmin, c=c, rho_p=-c, N=N, tf=tf, res=r)), flush=True)
