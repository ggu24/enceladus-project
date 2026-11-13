"""Cas jouet 3-DoF : divert terminal du lander L4 vers un site sur carte de danger, contrainte de chance.
Hypotheses [SUPPOSE] : m=800 kg, T=500 N, Isp=320 s, g=0.113, masse fixe dans le divert (ergols << m),
descente verticale a 5 m/s de h0=1500 m jusqu'a h_d, puis divert LCvx (double integrateur) vers (p, h_c, v=-0.5 m/s),
coupure a h_c puis chute libre. Navigation : sigma(h_d) = 2 m + 0.02*h_d (40 m a 1900 m, 10 m a 400 m), figee apres
le debut du divert (capteur hors nadir pendant le divert). Carte : disques de danger aleatoires (graine fixe).
Usage : python cc_terminal.py [eps=0.01] [seed=3]"""
import sys, json, time, numpy as np, cvxpy as cp
from scipy.stats import norm
kw = dict(a.split('=') for a in sys.argv[1:])
eps = float(kw.get('eps', 0.01)); seed = int(kw.get('seed', 3))
m, T, Isp, g0, g = 800., 500., 320., 9.80665, 0.113
amax = T / m; h0, vd, hc, vc = 1500., 5.0, 4.0, 0.5
rng = np.random.default_rng(seed)
# carte : 60 disques dans un carre de 600 m, rayons 8-30 m, + un danger sur le point nominal
C = rng.uniform(-300, 300, (60, 2)); R = rng.uniform(8, 30, 60)
C = np.vstack([C, [0, 0]]); R = np.r_[R, 25.]
sig = lambda h: 2.0 + 0.02 * h

def divert_fuel(hd, d, N=30):
    """Ergols min. du divert (LCvx, masse fixe) de (0,0,hd,0,0,-vd) a (d,0,hc,0,0,-vc), t_f optimise sur grille."""
    best = (np.inf, None)
    for tf in np.linspace(max(8, (hd - hc) / 20), max(30, 3 * (hd - hc) / vd), 8):
        dt = tf / N
        r = cp.Variable((N + 1, 3)); v = cp.Variable((N + 1, 3)); a = cp.Variable((N, 3)); s = cp.Variable(N)
        cons = [r[0] == [0, 0, hd], v[0] == [0, 0, -vd], r[N] == [d, 0, hc], v[N] == [0, 0, -vc]]
        G = np.array([0, 0, -g])
        for k in range(N):
            cons += [v[k + 1] == v[k] + dt * (a[k] + G), r[k + 1] == r[k] + dt * v[k] + dt**2 / 2 * (a[k] + G),
                     cp.norm(a[k]) <= s[k], s[k] <= amax, r[k, 2] >= hc - 1e-6]
        p = cp.Problem(cp.Minimize(cp.sum(s) * dt), cons)
        try:
            p.solve(solver='CLARABEL')
        except Exception:
            continue
        if p.status == 'optimal' and p.value < best[0]:
            best = (p.value, tf)
    dv = best[0]
    return (m * (1 - np.exp(-dv / (Isp * g0))) if np.isfinite(dv) else np.inf), best[1]

def boole(P, s):   # borne de Boole + demi-plan tangent par danger : sum_i Phi(-(|p-c_i|-rho_i)/s)
    d = np.linalg.norm(P[:, None, :] - C[None], axis=2) - R[None]
    return np.where(d < 0, 1.0, norm.sf(d / s)).sum(1)

def exact(P, s, n=20000):  # MC exact : P(p+e dans un disque), e ~ N(0, s^2 I)
    E = rng.standard_normal((n, 2)) * s
    out = np.empty(len(P))
    for j, p in enumerate(P):
        Q = p + E
        hit = (np.linalg.norm(Q[:, None, :] - C[None], axis=2) < R[None]).any(1)
        out[j] = hit.mean()
    return out

# grille de sites
xs = np.arange(-200, 201, 4.0)
P = np.array([[x, y] for x in xs for y in xs]); dist = np.linalg.norm(P, axis=1)
order = np.argsort(dist)
res = []
# table d'ergols de divert f(hd, d)
dgrid = np.array([0, 10, 20, 35, 50, 75, 100, 140, 200, 283])
t0 = time.time()
for hd in [100, 200, 300, 500, 750, 1000, 1400]:
    s = sig(hd)
    fd = np.array([divert_fuel(hd, d)[0] for d in dgrid])
    pre = m * (1 - np.exp(-(g * (h0 - hd) / vd) / (Isp * g0)))   # descente verticale a vitesse constante
    fuel_of = lambda dd: np.interp(dd, dgrid, fd) + pre
    B = boole(P, s)
    okB = B <= eps
    # site min ergols sous Boole (le plus proche faisable, f croissant en d)
    iB = order[okB[order]][0] if okB.any() else None
    # exact MC : tester les sites par distance croissante jusqu'au premier faisable
    iE = None
    cand = order[(B[order] <= 20 * eps)][:400]
    pe = exact(P[cand], s, 4000)
    ok = cand[pe <= eps]
    if len(ok):
        # reverif fine sur les 5 premiers
        pe2 = exact(P[ok[:5]], s, 40000); ok2 = ok[:5][pe2 <= eps]
        iE = ok2[0] if len(ok2) else ok[0]
    # composantes connexes de la region faisable (Boole) : non-convexite
    from scipy.ndimage import label
    lab, ncomp = label(okB.reshape(len(xs), len(xs)))
    pB = exact(P[[iB]], s, 40000)[0] if iB is not None else np.nan
    row = dict(hd=hd, sigma=s, pre_fuel=round(pre, 3),
               boole_site=None if iB is None else P[iB].tolist(), boole_d=None if iB is None else float(dist[iB]),
               boole_fuel=None if iB is None else float(fuel_of(dist[iB])), boole_sum=None if iB is None else float(B[iB]),
               boole_true_risk=float(pB),
               exact_site=None if iE is None else P[iE].tolist(), exact_d=None if iE is None else float(dist[iE]),
               exact_fuel=None if iE is None else float(fuel_of(dist[iE])),
               n_components=int(ncomp), frac_feasible=float(okB.mean()),
               divert_fuel_table=dict(zip(dgrid.tolist(), np.round(fd, 3).tolist())))
    res.append(row); print(json.dumps(row), flush=True)
print('cpu', time.time() - t0)
json.dump(res, open(__file__.replace('.py', f'_eps{eps}_s{seed}.json'), 'w'), indent=1)
