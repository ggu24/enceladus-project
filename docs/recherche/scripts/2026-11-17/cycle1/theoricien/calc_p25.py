"""Calculs courts P25 v2 (Theoricien, 17 nov. cycle 1). nice -n 19, < 1 min.
(a) constantes de Gronwall chi_T, gamma_T, 14 gamma_T par noeud ;
(b) facteur exact d'un modele lineaire a coefficients constants (gradient + Coriolis) vs borne ;
(c) cas jouet 1-D vertical : allocation a budget fixe, lemme P25 vs marge de valeur Leung & Kolmanovsky (Th. 15).
"""
import numpy as np
from scipy.linalg import expm, solve_discrete_are
rng = np.random.default_rng(0)
GM, R = 7.211e9, 252100.0          # mc_ekf.py:24 ; R SEMpy (rapport 16 c1 A5)
n = 1.0 / (5.25 * 3600)            # note maree : 1/n = 5,25 h
om2 = 2 * GM / R**3 + 3 * n**2     # borne ||G|| : gradient point masse + maree (Hill)
dt, Nb = 45.0, 40                  # TB = 1800 s, Nb = 40 (mc_term_TR.py:31)
abar, gE = 0.178, GM / R**2
print(f"omega_G = {np.sqrt(om2):.3e} 1/s ; 2n = {2*n:.3e} 1/s ; abar/gE = {abar/gE:.3f}")

print("\n(a) noeud T[s] chi_T gamma_T 14gamma_T  (gamma_T = exp(2chi)-1, chi = om2 T^2 + 2nT)")
for j in [4, 12, 28, 32, 36, 38]:
    T = (Nb - j) * dt; chi = om2 * T**2 + 2 * n * T; g = np.expm1(2 * chi)
    print(f"  {j:2d} {T:6.0f} {chi:.4f} {g:.4f} {14*g:.3f}{'' if 14*g < 1 else '  (>=1 : corollaire inapplicable)'}")

# (b) modele a coefficients constants au pole Sud (z vertical local) : A = [[0,I],[G,-2[w x]]]
Gm = GM / R**3 * np.diag([-1, -1, 2.0]) + np.diag([3 * n**2 + n**2, n**2, 0.0])  # ordre de grandeur
W = np.array([[0, -n, 0], [n, 0, 0], [0, 0, 0.0]])  # [w x], w selon un axe horizontal ~ (pole : w // z en realite)
Wz = np.array([[0, -n, 0], [n, 0, 0], [0, 0, 0.0]])
def maps(T, Gm, Wx):
    A = np.block([[np.zeros((3, 3)), np.eye(3)], [Gm, -2 * Wx]])
    B = np.vstack([np.zeros((3, 3)), np.eye(3)])
    M = np.zeros((9, 9)); M[:6, :6] = A; M[:6, 6:] = B
    E = expm(M * T / 2); Ph, Gh = E[:6, :6], E[:6, 6:]
    Phi = Ph @ Ph; L = np.hstack([Ph @ Gh, Gh])
    return Phi, L
print("\n(b) noeud T  ||L^-1 Phi - L0^-1 Phi0|| / ||L0^-1 Phi0|| (exact, coeff. constants)  vs  borne 14g/(1-14g)")
for j in [4, 12, 28, 32, 36, 38]:
    T = (Nb - j) * dt
    Phi, L = maps(T, Gm, Wz); Phi0, L0 = maps(T, np.zeros((3, 3)), np.zeros((3, 3)))
    S = np.diag([1, 1, 1, T, T, T]); Sa = np.eye(6) * T**2       # coordonnees reduites xi=(dr,T dv), alpha=T^2 a
    K = Sa @ np.linalg.solve(L, Phi) @ np.linalg.inv(S); K0 = Sa @ np.linalg.solve(L0, Phi0) @ np.linalg.inv(S)
    rel = np.linalg.norm(K - K0, 2) / np.linalg.norm(K0, 2)
    chi = om2 * T**2 + 2 * n * T; g = np.expm1(2 * chi); b = 14 * g / (1 - 14 * g) if 14 * g < 1 else np.inf
    print(f"  {j:2d} {T:6.0f}  exact {rel:.4f}   borne {b:.4f}")

# (c) cas jouet 1-D vertical (gravite uniforme connue => pas de gradient), sauts gaussiens
# sigma deduits des q95 KF (rapport 16 c1, A2) : q95(||.||inf, 3 axes) ~ 2,39 sigma ; noeud 32 interpole [SUPPOSE]
nodes = [28, 32, 36, 38]
sh = np.array([57, 48.9, 40.9, 22.0]) / 2.39
sv = np.array([0.18, 0.15, 0.121, 0.07]) / 2.39
wr, wv = 30.0, 0.5
NS = 200000
dh = rng.standard_normal((4, NS)) * sh[:, None]; dv = rng.standard_normal((4, NS)) * sv[:, None]
def soft(x, w): return np.sign(x) * np.maximum(np.abs(x) - w, 0)
def g_centre(dh, dv, T, wr, wv):
    dvp = soft(dv, wv); s = np.maximum(np.abs(dh + T * (dv - dvp / 2)) - wr, 0)
    return (T * np.abs(dvp) + 4 * s) / T**2
def g_esq(dh, dv, T, wr):
    return (4 * np.maximum(np.abs(dh) - wr, 0) + 3 * T * np.abs(dv)) / T**2
def alloc(req, B, grid=4000):
    """max sum log F_j(r_j) s.t. sum r_j <= B ; F_j(r)=P(req_j <= r) ; bissection sur lambda_B."""
    J = len(req); srt = [np.sort(x) for x in req]
    rg = np.linspace(0, B, grid + 1)
    logF = [np.log(np.maximum(np.searchsorted(s, rg, side='right') / len(s), 1e-7)) for s in srt]
    lo, hi = 0.0, 1e6
    for _ in range(200):
        lam = np.sqrt(lo * hi) if lo > 0 else hi / 1e6
        r = np.array([rg[np.argmax(lf - lam * rg)] for lf in logF])
        if r.sum() > B: lo = lam
        else: hi = lam
        if hi / max(lo, 1e-300) < 1 + 1e-9: break
    lam = hi; r = np.array([rg[np.argmax(lf - lam * rg)] for lf in logF])
    F = [np.interp(ri, rg, np.exp(lf)) for ri, lf in zip(r, logF)]
    return r, np.array(F), logF, rg
def logconc(lf, rg):
    m = lf > np.log(1e-6) + 1e-9; d2 = np.diff(lf[m], 2)
    return d2.max() if d2.size else np.nan
print("\n(c) cas jouet 1-D : medianes et q95 des exigences, allocation a budget fixe")
Ts = np.array([(Nb - j) * dt for j in nodes])
req_c = [g_centre(dh[i], dv[i], Ts[i], wr, wv) / abar for i in range(4)]
req_e = [g_esq(dh[i], dv[i], Ts[i], wr) / abar for i in range(4)]
for nm, req in [("lemme v2 (centre, w_v)", req_c), ("lemme du 15 (w_v=0)", req_e)]:
    r, F, logF, rg = alloc(req, 0.03)
    print(f"  {nm}: med %={np.round([100*np.median(x) for x in req],3)} q95 %={np.round([100*np.quantile(x,.95) for x in req],3)}")
    print(f"     r* %={np.round(100*r,3)} parts={np.round(r/r.sum(),3)} F={np.round(F,3)} max d2logF={max(logconc(l,rg) for l in logF):.2e}")
# 1-D Leung & Kolmanovsky : W (bloc d'etat du cout condense, Lemme 5), V-bar ~ (N-k)gamma + lambda alpha
A = np.array([[1, dt], [0, 1.0]]); Bm = np.array([[dt**2 / 2], [dt]])
print("  Leung&Kolmanovsky (marge de valeur), parts du budget sur noeuds 28/32/36/38 :")
for (qh, qv, Rw, lam) in [(1/30**2, 1/0.5**2, 1/abar**2, 10.0), (1/30**2, 1/0.5**2, 1/abar**2, 1e3),
                          (1e-3/30**2, 1e-3/0.5**2, 1/abar**2, 10.0), (1/30**2, 1e-3/0.5**2, 1/abar**2, 10.0)]:
    Q = np.diag([qh, qv]); Rr = np.array([[Rw]]); P = solve_discrete_are(A, Bm, Q, Rr)
    Pi = np.linalg.inv(P); alpha = min(wr**2 / Pi[0, 0], wv**2 / Pi[1, 1])   # ellipse {x'Px<=alpha} dans la boite
    gam = alpha * np.linalg.eigvalsh(np.linalg.solve(np.linalg.cholesky(P), np.linalg.solve(np.linalg.cholesky(P), Q).T)).min()
    req = []; Vb = []
    for i, j in enumerate(nodes):
        Nk = Nb - j; Wk = sum(np.linalg.matrix_power(A, p).T @ Q @ np.linalg.matrix_power(A, p) for p in range(Nk))
        Wk = Wk + lam * np.linalg.matrix_power(A, Nk).T @ P @ np.linalg.matrix_power(A, Nk)
        x = np.vstack([dh[i], dv[i]]); wn = np.sqrt(np.einsum('in,ij,jn->n', x, Wk, x))
        V = Nk * gam + lam * alpha; Vb.append(V)
        # ||w||_W <= sqrt(V) - sqrt(V - db)  <=>  db >= V - (sqrt(V)-||w||_W)^2  (si ||w||_W < sqrt V)
        dbreq = np.where(wn < np.sqrt(V), V - (np.sqrt(V) - wn)**2, np.inf)
        req.append(dbreq)
    med = np.array([np.median(x) for x in req]); B = med.sum()
    r, F, logF, rg = alloc([np.minimum(x, 10 * B) for x in req], B)
    print(f"    Q=diag({qh:.2e},{qv:.2e}) lam={lam:g} gamma={gam:.3g} lam*alpha={lam*alpha:.3g} : med req={np.round(med,4)} "
          f"parts med={np.round(med/B,3)} parts r*={np.round(r/max(r.sum(),1e-30),3)} F={np.round(F,3)}")

print("\n(c') L&K : probabilite maximale de certification par noeud, toute la marge admissible liberee au noeud")
print("     (Th. 15 impose beta_k <= (N-k) gamma, donc Delta beta_j <= (N-j) gamma ; tolerance ||w||_W <= sqrt(V) - sqrt(V - Delta beta))")
for (qh, qv, Rw, lam) in [(1/30**2, 1/0.5**2, 1/abar**2, 10.0), (1/30**2, 1/0.5**2, 1/abar**2, 1e3),
                          (1e-3/30**2, 1e-3/0.5**2, 1/abar**2, 10.0), (1e-3/30**2, 1e-3/0.5**2, 1e-3/abar**2, 10.0)]:
    Q = np.diag([qh, qv]); Rr = np.array([[Rw]]); P = solve_discrete_are(A, Bm, Q, Rr)
    Pi = np.linalg.inv(P); alpha = min(wr**2 / Pi[0, 0], wv**2 / Pi[1, 1])
    Lc = np.linalg.cholesky(P); gam = alpha * np.linalg.eigvalsh(np.linalg.solve(Lc, np.linalg.solve(Lc, Q).T)).min()
    out = []
    for i, j in enumerate(nodes):
        Nk = Nb - j; Wk = sum(np.linalg.matrix_power(A, p).T @ Q @ np.linalg.matrix_power(A, p) for p in range(Nk))
        Wk = Wk + lam * np.linalg.matrix_power(A, Nk).T @ P @ np.linalg.matrix_power(A, Nk)
        x = np.vstack([dh[i], dv[i]]); wn = np.sqrt(np.einsum('in,ij,jn->n', x, Wk, x))
        V = Nk * gam + lam * alpha; db = Nk * gam
        tol = np.sqrt(V) - np.sqrt(V - db); out.append((np.mean(wn <= tol), np.median(wn), tol))
    print(f"   Q=diag({qh:.1e},{qv:.1e}) R={Rw:.1e} lam={lam:g}: " + " ; ".join(f"n{j}: Pmax={p:.3f} med||w||_W={m:.3g} tol={t:.3g}" for j, (p, m, t) in zip(nodes, out)))
