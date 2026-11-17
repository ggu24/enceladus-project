"""Theoricien cycle 3 (17 nov.) : verification de la Prop. 6 corrigee avec les VRAIES matrices ZOH (A.zoh_holdT) le long du nominal NRHO L2.
Pour chaque intervalle k (nu_k ajoute a x_{k+1}, normalise par S_x), sensibilite du cout de porte w_G*lambda*(|d_r|_1/S_xr + |d_v|_1/S_xv)
au 1er ordre, commande fixe : rho_{k,c} = w_G * (|C Phi_r e_c|_1 S_x[c]/S_xr + |C Phi_v e_c|_1 S_x[c]/S_xv), Phi = Phi(t_N, t_{k+1}).
Canal 'poussee' pour nu_z<0 (masse fictive perdue -> borne sigma <= tf abar (1-(z-zr)) relachee sur m>k, si saturee) : rho_bound.
On compare a lambda_k/lambda = max(1, c w_G (tau_k S_xv/S_xr + 1)), c = 1,5 (Ingenieur cycle 3, mc_term_TR.py nu_weights)."""
import sys, os, pickle, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv += ['orb=NRHO L2']
import mc_term_TR as M
A, model, ld, L, Sx = M.A, M.model, M.ld, M.L, M.Sx
nom = pickle.load(open(HERE + '/nominal_NRHO_L2.pkl', 'rb')); t, X, W = nom['t'], nom['X'], nom['W']; N = len(t) - 1
Ad, Bd, cd = A.zoh_holdT(t, X, W)
WG = 0.1; c = 1.5; C = model.C
print('N=%d dt=%.1f s ; Sx=%s ; tf du nominal ? sat = max sigma/abar = %.4f' % (N, t[1] - t[0], Sx, np.max(W[:, 3] / (ld.T_max / L * np.exp(-X[:N, 6])))))
print(' k  tau_k   lam_k/lam  rho_rx   rho_vmax  rho_v(DI)  rho_z(+)  rho_bound(z-)  ratio=rho_vmax/lam_k  hmin?')
rows = []
for k in range(N):
    Phi = np.eye(7)
    for m in range(k + 1, N): Phi = Ad[m] @ Phi
    tau = t[N] - t[k + 1]
    lamk = max(1.0, c * WG * (tau * Sx[3] / Sx[0] + 1))
    rho = np.zeros(7)
    for cc in range(7):
        e = np.zeros(7); e[cc] = Sx[cc]; d = Phi @ e
        rho[cc] = WG * (np.abs(C @ d[:3]).sum() / Sx[0] + np.abs(C @ d[3:6]).sum() / Sx[3])
    # canal borne de poussee : dz_m = -eps (m>k) -> dsigma_m = tf*abar_m*eps*AS-units ; direction u/sigma du nominal
    dxN = np.zeros(7)
    for m in range(k + 1, N):
        Pm = np.eye(7)
        for q in range(m + 1, N): Pm = Ad[q] @ Pm
        ab = ld.T_max / L * np.exp(-X[m, 6]); ud = W[m, :3] / max(W[m, 3], 1e-30)
        dxN += Pm @ (Bd[m] @ np.r_[ud, 1.0]) * ab
    rb = WG * (np.abs(C @ dxN[:3]).sum() / Sx[0] + np.abs(C @ dxN[3:6]).sum() / Sx[3]) - 0.1   # -0.1 : perte de masse finale payee 100/lambda
    rdi = WG * (tau * Sx[3] / Sx[0] + 1)
    rows.append((k, tau, lamk, rho[:3].max(), rho[3:6].max(), rdi, rho[6], rb))
    print('%2d %6.0f %9.2f %8.3f %9.2f %9.2f %8.3f %10.2f %8.2f' % (k, tau, lamk, rho[:3].max(), rho[3:6].max(), rdi, rho[6], rb, rho[3:6].max() / lamk))
r = np.array(rows)
print('max rho_v/lam_k = %.3f a k=%d ; max rho_v/(DI) = %.3f ; nb k ou rho_v > lam_k : %d' % ((r[:, 4] / r[:, 2]).max(), int(r[np.argmax(r[:, 4] / r[:, 2]), 0]), (r[:, 4] / r[:, 5]).max(), int((r[:, 4] > r[:, 2]).sum())))
print('canal borne : nb k ou rho_bound > lam_k : %d (max ratio %.2f)' % (int((r[:, 7] > r[:, 2]).sum()), (r[:, 7] / r[:, 2]).max()))
