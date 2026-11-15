"""L3 : P(faisable au noeud j) selon le lemme P25, avec la covariance du saut de replanification d'un KF lineaire a 45 s.
delta_j = x_hat_j - x_bar_j = sum_{k in (prev, j]} Phi(j,k) K_k nu_k  (x_bar = estime precedent propage avec la commande),
Cov(delta_j) = sum Phi K S K^T Phi^T. Capteurs 'E_orb' du Reviewer : mesures aux noeuds (45 s), TRN des 30 km sigma = max(20 m, 0,5 % h),
altimetre sous 20 km sigma = 1 m + 1 % h ; P0 = RF tau = 0 sans coupure (P0_tau0_cut0.npy) ; qa = 5e-7 km/s^2/sqrt(Hz) [SUPPOSE].
Hauteurs : nominal.pkl. P estimee par 2e5 tirages gaussiens de delta_j. Usage : python l3_prob.py"""
import sys, pickle, numpy as np
sys.argv = ['x']; sys.path.insert(0, '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-13/cycle4/theoricien')
import seq; model, L = seq.model, seq.L
d = pickle.load(open('nominal.pkl', 'rb')); t, X = d['t'], d['X']; N = len(t) - 1
hk = np.array([float(np.linalg.norm(model.r_site / L + model.C @ X[k, :3]) - model.R / L) for k in range(N + 1)])   # km
UH = model.r_site / np.linalg.norm(model.r_site); Hal = np.r_[model.C.T @ UH, np.zeros(3)][None, :]
P = np.load('P0_tau0_cut0.npy'); dt = 45.0; qa = 5e-7
F = np.eye(6); F[:3, 3:] = dt * np.eye(3)
Q = np.zeros((6, 6)); Q[:3, :3] = qa**2 * dt**3 / 3 * np.eye(3); Q[:3, 3:] = Q[3:, :3] = qa**2 * dt**2 / 2 * np.eye(3); Q[3:, 3:] = qa**2 * dt * np.eye(3)
replan = sorted(set(range(4, N - 3, 4)) | {N - 2}); D = np.zeros((6, 6)); SIG = {}
for k in range(1, N):
    P = F @ P @ F.T + Q; D = F @ D @ F.T; h = hk[k]; Hs, Rs = [], []
    if h < 20: Hs.append(Hal); Rs.append((1e-3 + 1e-2 * h) ** 2)
    if h < 30: Hs.append(np.c_[np.eye(3), np.zeros((3, 3))]); Rs += [max(0.02, 0.005 * h) ** 2] * 3
    if Hs:
        H = np.vstack(Hs); R = np.diag(Rs); Sm = H @ P @ H.T + R; K = P @ H.T @ np.linalg.inv(Sm)
        D = D + K @ Sm @ K.T; I_ = np.eye(6) - K @ H; P = I_ @ P @ I_.T + K @ R @ K.T
    if k in replan: SIG[k] = D.copy(); D = np.zeros((6, 6))
rho = 0.178; rng = np.random.default_rng(0)
prof = {'decroissant': lambda j: 0.03 * (1 - j / 40), 'constant': lambda j: 0.03, 'libere_32': lambda j: 0.03 if j <= 32 else 0.0}
prev = lambda j: 36 if j == 38 else j - 4
print('j   h[km]  sig_dr_inf[m] sig_dv[m/s] | P(faisable) porte dure : decr / const / lib32 | boite 30 m (forme corrigee) : decr / const / lib32')
for j in replan:
    if j < 8: continue
    Z = rng.multivariate_normal(np.zeros(6), SIG[j] + 1e-18 * np.eye(6), 200000)
    dr = np.abs(Z[:, :3]).max(1) * 1e3; dv = np.abs(Z[:, 3:]).max(1) * 1e3; T = (40 - j) * dt; out = []
    for wr, wv in ((0, 0), (30, 0.0)):   # boite : forme corrigee (pas de (.)_+ sur dv)
        g = 4 * np.maximum(dr - wr, 0) / T**2 + 3 * np.maximum(dv - wv, 0) / T
        for b in prof.values():
            out.append((g <= max(b(prev(j)) - b(j), 0) * rho / np.sqrt(3)).mean())
    print(f'{j:2d} {hk[j]:6.2f} {np.sqrt(np.diag(SIG[j])[:3]).max()*1e3:9.1f} {np.sqrt(np.diag(SIG[j])[3:]).max()*1e3:9.3f} | ' + ' / '.join(f'{p:.3f}' for p in out[:3]) + ' | ' + ' / '.join(f'{p:.3f}' for p in out[3:]))
# Allocation convexe des liberations r_j = beta_prev - beta_j >= 0 : contrainte de chance par noeud <=> r_j >= sqrt(3) q_j(1-eps) / rho (lineaire)
print('\nLiberation de reserve requise r_j (porte dure) pour P(faisable) >= 1 - eps au noeud j :')
for eps in (0.05, 0.01):
    tot = 0; row = []
    for j in replan:
        if j < 8: continue
        Z = rng.multivariate_normal(np.zeros(6), SIG[j] + 1e-18 * np.eye(6), 100000)
        dr = np.abs(Z[:, :3]).max(1) * 1e3; dv = np.abs(Z[:, 3:]).max(1) * 1e3; T = (40 - j) * dt
        g = 4 * dr / T**2 + 3 * dv / T; r = np.sqrt(3) * np.quantile(g, 1 - eps) / rho; tot += r; row.append(f'{j}:{100*r:.2f}%')
    print(f'  eps = {eps} : ' + ', '.join(row) + f'  | somme (= beta_0 requis si beta_40 = 0) = {100*tot:.1f} %')
