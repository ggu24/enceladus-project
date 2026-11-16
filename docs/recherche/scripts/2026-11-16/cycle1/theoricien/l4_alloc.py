"""L4 : allocation convexe de la reserve beta(t) (P25). Theoricien, 16 nov. 2026, cycle 1.
1) Covariance du saut de replanification delta_j = x_hat_j - x_bar_j par un KF lineaire 9 etats (pos, vit, biais accelero)
   aux parametres EXACTS de mc_ekf.py pour E_orb (htrn=30 km, ptrn=0.005, strn=20 m, halt=20 km, palt=0.01, QA=2.5e-7, QB=1e-12,
   SB=3e-4, P0 = diag(491.1^2, 0.2291^2, SB^2)), Phi_Q de mc_ekf (gradient de gravite inclus), hauteurs du nominal.
   D_j <- Phi D Phi^T + Qd + K S K^T (blocs 6x6) + terme biais Gb Pbb Gb^T ; termes croises negliges [SUPPOSE].
2) q_j(1-eps) = quantile de g_j(delta) = 4 (|dr|_inf - wt)_+ / T^2 + 3 |dv|_inf / T (lemme P25, forme corrigee), wt = w_r - |e_N^r|.
3) LP : min sum_j beta_j  s.c.  beta_j' - beta_j >= sqrt(3)(1+gamma_T) q_j / rho,  0 <= beta <= bmax, beta_40 = 0.
Usage : python l4_alloc.py eps=0.05 eN=0 [bmax=0.15] [skip38=0]"""
import sys, json, numpy as np
args = dict(a.split('=') for a in sys.argv[1:]); sys.argv = ['x', 'scen=B', 'htrn=30', 'ptrn=0.005']
import cvxpy as cp, pickle
import mc_ekf as E
M = E.M; L = E.L
eps = float(args.get('eps', 0.05)); eN = float(args.get('eN', 0.0)); bmax = float(args.get('bmax', 0.15)); WR = 30.0
nom = pickle.load(open('nominal.pkl', 'rb')); t, X = nom['t'], nom['X']; N = len(t) - 1; dt = 45.0
hk = np.array([M.hgt(X[k]) * L for k in range(N + 1)])            # m
P = np.diag(np.r_[[E.SER0**2]*3, [E.SEV0**2]*3, [E.SB**2]*3]); D = np.zeros((6, 6))
replan = sorted(set(range(4, N - 3, 4)) | {N - 2}); SIG = {}
for k in range(1, N):
    Phi, Qd = E.Phi_Q(X[k - 1], dt); P = Phi @ P @ Phi.T + Qd
    D = Phi[:6, :6] @ D @ Phi[:6, :6].T + Qd[:6, :6] + Phi[:6, 6:] @ P[6:, 6:] @ Phi[:6, 6:].T
    h = hk[k]; Hs, Rs = [], []
    if h < E.HALT * 1e3:
        p = M.model.r_site + E.C @ X[k, :3] * L; u = p / np.linalg.norm(p); Hs.append(np.r_[u, np.zeros(6)]); Rs.append((1 + E.PALT * h)**2)
    if h < E.HTRN * 1e3:
        st = max(E.STRN, E.PTRN * h)
        for a in range(3): hh = np.zeros(9); hh[a] = 1; Hs.append(hh); Rs.append(st**2)
    if Hs:
        H = np.array(Hs); R = np.diag(Rs); S = H @ P @ H.T + R; K = P @ H.T @ np.linalg.inv(S)
        D = D + (K @ S @ K.T)[:6, :6]; I_ = np.eye(9) - K @ H; P = I_ @ P @ I_.T + K @ R @ K.T
    if k in replan: SIG[k] = D.copy(); D = np.zeros((6, 6))
rho = 0.178; om = 9.5e-4; rng = np.random.default_rng(0)
prev = {j: (36 if j == 38 else j - 4) for j in replan}
Q = {}; out = {'eps': eps, 'eN': eN, 'rows': []}; GS = {}
for j in replan:
    Z = rng.multivariate_normal(np.zeros(6), SIG[j] + 1e-12 * np.eye(6), 200000)
    dr = np.abs(Z[:, :3]).max(1); dv = np.abs(Z[:, 3:]).max(1); T = (N - j) * dt; gam = np.exp(om * T) - 1
    g = 4 * np.maximum(dr - max(WR - eN, 0), 0) / T**2 + 3 * dv / T
    GS[j] = np.sort(np.sqrt(3) * (1 + gam) * g / rho)   # liberation requise pour garantir le tirage (echantillon trie)
    Q[j] = np.sqrt(3) * (1 + gam) * np.quantile(g, 1 - eps) / rho
    out['rows'].append(dict(j=j, h_m=round(hk[j], 1), T=T, gam=round(gam, 3), sd_dr_inf=round(float(np.sqrt(np.diag(SIG[j])[:3]).max()), 2),
                            sd_dv=round(float(np.sqrt(np.diag(SIG[j])[3:]).max()), 4), q95_dr=round(float(np.quantile(dr, 0.95)), 2),
                            q95_dv=round(float(np.quantile(dv, 0.95)), 4), r_req=round(float(Q[j]), 5)))
# LP
idx = {j: n for n, j in enumerate([0] + replan)}; b = cp.Variable(len(idx))
cons = [b >= 0, b <= bmax] + [b[idx[prev[j]]] - b[idx[j]] >= Q[j] for j in replan]
if int(args.get('skip38', 0)): cons = [c for c in cons]  # (variante : non utilisee)
pr = cp.Problem(cp.Minimize(cp.sum(b)), cons); pr.solve(solver='CLARABEL')
out['status'] = pr.status
if b.value is not None:
    out['beta'] = {j: round(float(max(b.value[idx[j]], 0)), 5) for j in [0] + replan}
    # dual : prix marginal de chaque contrainte de chance (fonction de perturbation, B&V 5.6.2)
    out['dual'] = {j: round(float(cons[2 + len(idx) * 2 - 2 * len(idx) + n].dual_value), 3) for n, j in enumerate(replan)}
# Variante a budget fixe (meme beta_0 que V1) : max sum_j log F_j(r_j) s.c. sum r_j <= B0, r_j >= 0.
# F_j(r) = P(g_j(delta_j) <= r rho / (sqrt3 (1+gam))) est log-concave en r (Prekopa : {(delta, s): g_j(delta) <= s} convexe, densite gaussienne
# log-concave) -> probleme concave separable ; resolu exactement (a la grille pres) par remplissage glouton par increments dr.
B0 = float(args.get('B0', 0.03)); jmin = int(args.get('jmin', 4)); dr_ = 1e-4; r = {j: 0.0 for j in replan}
F = lambda j, x: np.searchsorted(GS[j], x, side='right') / len(GS[j])
lf = lambda j, x: np.log(max(F(j, x), 1e-7))
grid = np.linspace(0, 0.12, 2401); LF = {j: np.array([lf(j, x) for x in grid]) for j in replan if j >= jmin}
def alloc(lam): return {j: float(grid[np.argmax(LF[j] - lam * grid)]) for j in LF}
lo, hi = 0.0, 1e6
for _ in range(80):   # bisection sur le multiplicateur de la contrainte de budget (dual = prix d'un point de reserve en log-probabilite)
    lam = np.sqrt(lo * hi) if lo > 0 else hi / 1e6
    rr = alloc(lam); (lo, hi) = (lam, hi) if sum(rr.values()) > B0 else (lo, lam)
rr = alloc(hi); r.update(rr); out['lambda'] = hi
bet = {40: 0.0}; acc = 0.0
for j in reversed(replan): acc += r[j]; bet[j] = acc   # beta_j = somme des liberations aux noeuds suivants... (cf. ci-dessous)
# beta_j' - beta_j = r_j  => beta_j = beta_{j suivant} + r_{j suivant}
bet = {}; nxt = {replan[n]: replan[n + 1] for n in range(len(replan) - 1)}; bet[38] = 0.0
for j in reversed(replan[:-1]): bet[j] = bet[nxt[j]] + r[nxt[j]]
bet[0] = bet[4] + r[4]
out['budget'] = dict(B0=B0, jmin=jmin, r={j: round(r[j], 5) for j in replan}, beta={j: round(bet[j], 5) for j in [0] + replan},
                     F={j: round(float(F(j, r[j])), 3) for j in replan},
                     F_V1={j: round(float(F(j, 0.03 * ((j - prev[j]) / 40))), 3) for j in replan}, prodF=float(np.prod([F(j, r[j]) for j in replan if j >= jmin])),
                     prodF_V1=float(np.prod([F(j, 0.03 * ((j - prev[j]) / 40)) for j in replan if j >= jmin])))
json.dump({str(j): bet[j] for j in [0] + replan}, open(f'bstar_B{B0}_j{jmin}.json', 'w'))
print(json.dumps(out['budget'], indent=0))
for r in out['rows']: print(r)
print(out['status'], out.get('beta'))
json.dump(out, open(f"alloc_eps{eps}_eN{int(eN)}_B{B0}_j{jmin}.json", 'w'), indent=1)
