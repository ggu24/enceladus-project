"""T3 (P25) : marge d'autorite du plan nominal et saut d'estime absorbable GARANTI (condition suffisante a 2 paliers, cf. RAPPORT.md T3).
mu_j = min_{k>=j} (rho_max,k - ||u_nom,k||) ; T = t_N - t_j ; |dr| <= mu T^2/(4 sqrt3) (dv=0), |dv| <= mu T/(3 sqrt3) (dr=0). Usage : python t3_marge.py"""
import sys, pickle, numpy as np
sys.argv = ['x']; sys.path.insert(0, '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-13/cycle4/theoricien')
import seq; ld, L = seq.ld, seq.L
d = pickle.load(open('nominal.pkl', 'rb')); t, X, W = d['t'], d['X'], d['W']; N = len(t) - 1
rho = ld.T_max / L * np.exp(-X[:-1, 6]) * 1e3; un = np.linalg.norm(W[:, :3], axis=1) * 1e3   # m/s^2
m = rho - un
print('k  t_rest[s]  rho[m/s2]  |u_nom|/rho  mu_j[m/s2]  dr_max(dv=0)[m]  dv_max(dr=0)[m/s]  (reserve beta seule : dr_max)')
for j in list(range(4, N - 3, 4)) + [N - 2]:
    T = t[N] - t[j]; mu = m[j:].min(); mub = 0.03 * (1 - j / N) * rho[j:].min()
    print(f'{j:2d} {T:7.0f} {rho[j]:.4f} {un[j]/rho[j]:.3f} {mu:.2e} {mu*T*T/(4*np.sqrt(3)):9.1f} {mu*T/(3*np.sqrt(3)):7.3f}   {mub*T*T/(4*np.sqrt(3)):9.1f}')
