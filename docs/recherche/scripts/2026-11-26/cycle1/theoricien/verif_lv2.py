"""Relecture numerique du lemme P25 v2 (LV2, 2026-11-17/cycle1/theoricien/lemme_P25_v2.md).
Theoricien, 26 nov. 2026. Jouet : modele a coefficients constants (gradient de gravite au sol + Coriolis),
masse constante (alpha = 0), N - j = 4 (noeud 36, T_j = 180 s) et N - j = 2 (noeud 38, 90 s), pas de 45 s.
Verifie : (1) L0 et ||L0^-1||* = 7 ; (2) borne de Gronwall (G1) contre la valeur exacte ;
(3) le signe de delta^eff compte (m_j(d+s) != m_j(d-s)) ; (4) Lemme 1 de bout en bout :
certificat vrai => sous-probleme dur faisable (aucun contre-exemple attendu) ; conservatisme.
"""
import numpy as np, cvxpy as cp
from scipy.linalg import expm
rng = np.random.default_rng(26)

# constantes (LV2 l. 37 ; note de dynamique : Gm/R^3 d'Encelade)
g = 0.113; R = 252.1e3
GmR3 = g / R                    # Gm/R^3
n = 1.0 / (5.25 * 3600)          # moyen mouvement (note l. 20)
G = np.diag([-GmR3, -GmR3, 2 * GmR3])          # gradient point-masse, z vertical
G = G + np.diag([3 * n**2, 0, -n**2])          # terme de Hill (marée + centrifuge), norme <= 3 n^2
W = np.array([[0, -n, 0], [n, 0, 0], [0, 0, 0]])  # [omega x], omega = n z (approx. d'orientation)
omG2 = 2 * GmR3 + 3 * n**2
print(f"omega_G = {np.sqrt(omG2):.3e} s^-1 (LV2 : 9,53e-4) ; ||G||_2 = {np.linalg.norm(G, 2):.3e} <= {omG2:.3e}")

Ac = np.block([[np.zeros((3, 3)), np.eye(3)], [G, -2 * W]])
Bc = np.vstack([np.zeros((3, 3)), np.eye(3)])

def zoh(dt):
    M = np.zeros((9, 9)); M[:6, :6] = Ac * dt; M[:6, 6:] = Bc * dt
    E = expm(M); return E[:6, :6], E[:6, 6:]

def star(x):  # norme * : max(||x1||, ||x2||)
    return max(np.linalg.norm(x[:3]), np.linalg.norm(x[3:]))

# (1) double integrateur reduit
L0 = np.block([[3 / 8 * np.eye(3), 1 / 8 * np.eye(3)], [0.5 * np.eye(3), 0.5 * np.eye(3)]])
L0i = np.linalg.inv(L0)
exp_inv = np.block([[4 * np.eye(3), -np.eye(3)], [-4 * np.eye(3), 3 * np.eye(3)]])
print("(1) L0^-1 = [[4,-1],[-4,3]] :", np.allclose(L0i, exp_inv))
e = np.array([1.0, 0, 0]); v = np.concatenate([-e, e])  # p=-e, q=e => alpha2 = 3q-4p = 7e
print("    ||L0^-1 v||* / ||v||* =", star(L0i @ v) / star(v), "(borne 7 atteinte)")

# (2) Gronwall : exact ||Phi(1,0) - Phi0||* (borne sup. echantillonnee) contre 2 gamma_T
for T in (90.0, 180.0, 360.0, 540.0):
    chi = omG2 * T**2 + 2 * n * T; gam = np.exp(2 * chi) - 1
    S = np.diag([1, 1, 1, T, T, T]); Si = np.linalg.inv(S)
    Phi = S @ expm(Ac * T) @ Si   # en coordonnees reduites xi = (dr, T dv)
    Phi0 = np.block([[np.eye(3), np.eye(3)], [np.zeros((3, 3)), np.eye(3)]])
    D = Phi - Phi0
    best = 0
    for _ in range(4000):
        x = rng.normal(size=6); x /= star(x); best = max(best, star(D @ x))
    print(f"(2) T={T:5.0f} s : ||Phi-Phi0||* ~ {best:.2e}  <=  2 gamma_T = {2*gam:.2e}  (rapport {2*gam/best:.0f})")

# Matrices reduites a deux paliers (Phi_j, L_j) depuis la discretisation exacte, N - j pair
def red_maps(nsteps, dt=45.0):
    A, B = zoh(dt); T = nsteps * dt
    S = np.diag([1, 1, 1, T, T, T]); Si = np.linalg.inv(S)
    PhiN = np.linalg.matrix_power(A, nsteps)
    # palier 1 sur les nsteps/2 premiers intervalles, palier 2 ensuite ; alpha_i = T^2 a_i
    h = nsteps // 2
    L1 = sum(np.linalg.matrix_power(A, nsteps - 1 - k) @ B for k in range(h))
    L2 = sum(np.linalg.matrix_power(A, nsteps - 1 - k) @ B for k in range(h, nsteps))
    Phij = S @ PhiN @ Si
    Lj = S @ np.hstack([L1, L2]) / T**2
    return A, B, Phij, Lj, T

def m_j(dr, dv, Phij, Lj, T, wr, wv):
    xi0 = np.concatenate([dr, T * dv])
    a = cp.Variable(6); d = cp.Variable(3); ee = cp.Variable(3); t = cp.Variable()
    cons = [Phij @ xi0 + Lj @ a == cp.hstack([d, T * ee]), cp.norm(d, 'inf') <= wr, cp.norm(ee, 'inf') <= wv,
            cp.norm(a[:3]) <= t, cp.norm(a[3:]) <= t]
    pr = cp.Problem(cp.Minimize(t), cons); pr.solve(solver=cp.CLARABEL)
    return t.value / T**2

# (3) signe de delta^eff
A, B, Phij, Lj, T = red_maps(4)
dr = np.array([40.0, 0, -10]); dv = np.array([0.3, 0, -0.2]); s_r = np.array([25.0, 0, 0]); s_v = np.array([0.2, 0, 0])
mp = m_j(dr + s_r, dv + s_v, Phij, Lj, T, 30, 0.5); mm = m_j(dr - s_r, dv - s_v, Phij, Lj, T, 30, 0.5)
print(f"(3) m_j(d + s) = {mp:.3e}  m_j(d - s) = {mm:.3e}  m/s^2 : le signe de la somme des defauts compte")

# (4) Lemme 1 de bout en bout (masse constante => facteur alpha a_max T = 0)
def hard_feasible(xbar, ubar, x0, abar, f, wr, wv, nsteps, A, B):
    x = cp.Variable((nsteps + 1, 6)); u = cp.Variable((nsteps, 3))
    cons = [x[0] == x0]
    for k in range(nsteps):
        cons += [x[k + 1] == A @ x[k] + B @ u[k], cp.norm(u[k]) <= f * abar]
    cons += [cp.abs(x[nsteps, :3]) <= wr, cp.abs(x[nsteps, 3:]) <= wv]
    pr = cp.Problem(cp.Minimize(0), cons); pr.solve(solver=cp.CLARABEL)
    return pr.status in ("optimal", "optimal_inaccurate")

abar = 500 / 2790.0; wr, wv = 30.0, 0.5
for nsteps, (phi, f) in ((4, (1 - 0.0160, 1 - 0.0081)), (2, (1 - 0.0081, 1.0))):
    A, B, Phij, Lj, T = red_maps(nsteps)
    eta = (f - phi) * abar
    # reference : plan qui finit exactement au centre de la porte (e_N = 0), poussee constante phi * abar
    # (la reference n'a pas besoin d'etre un optimum ; seule (H3) compte)
    ok_cert = ok_cert_feas = feas_nocert = n_nocert = 0
    for it in range(300):
        dirn = rng.normal(size=3); dirn /= np.linalg.norm(dirn)
        ubar = np.tile(phi * abar * dirn, (nsteps, 1))
        # x0bar tel que la reference arrive a 0 : x_N = A^N x0 + sum A^(N-1-k) B u = 0
        forced = sum(np.linalg.matrix_power(A, nsteps - 1 - k) @ B @ ubar[k] for k in range(nsteps))
        x0bar = -np.linalg.solve(np.linalg.matrix_power(A, nsteps), forced)
        scale = rng.choice([0.3, 1.0, 3.0])
        dr = rng.normal(scale=20 * scale, size=3); dv = rng.normal(scale=0.3 * scale, size=3)
        mj = m_j(dr, dv, Phij, Lj, T, wr, wv)
        feas = hard_feasible(None, ubar, x0bar + np.concatenate([dr, dv]), abar, f, wr, wv, nsteps, A, B)
        if mj <= eta:
            ok_cert += 1; ok_cert_feas += feas
        else:
            n_nocert += 1; feas_nocert += feas
    print(f"(4) N-j={nsteps} (T={T:.0f} s), eta = {eta:.2e} m/s^2 : certificat vrai {ok_cert} fois, "
          f"dont faisables {ok_cert_feas} ; certificat faux {n_nocert}, dont faisables quand meme {feas_nocert}")
