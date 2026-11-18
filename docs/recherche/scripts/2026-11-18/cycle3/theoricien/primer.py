"""[Theoricien 18 nov. c3] Primer discret du sous-probleme convexe au nominal L2 converge (T_min = 0, beta = 0, t_f = 1800 s).
Resout UNE fois le sous-probleme de seq.brake lineairise au nominal (trust region large), lit les multiplicateurs y_k des
contraintes de dynamique et calcule, par noeud, ||B_u^T y_k|| (critere d'exactitude de Luo et al. 2025, Th. 10) et le
rapport r_k = ||B_u^T y_k|| / |B_sigma^T y_k| (analogue discret de ||p_v||/alpha : r>1 pleine poussee, r<1 poussee minimale).
Sensibilite au 1er ordre de la masse finale a une poussee minimale f T_max : dM/df ~ sum_k a_k (|g_s|-||g_u||)^+ (unites du cout -> kg).
Usage (depuis la racine du repo) : nice -n 19 python primer.py ; ecrit PRIMER.json"""
import sys, os, json, pickle, numpy as np, cvxpy as cp
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import seq_orig as S
A, model, ld, L, AS, Sx = S.A, S.model, S.ld, S.L, S.AS, S.Sx
nom = pickle.load(open(H + '/nominal_NRHO_L2.pkl', 'rb'))
t, X, W, xi = nom['t'], nom['X'], nom['W'], nom['xi']
N = len(t) - 1
Ad, Bd, cd = A.zoh_holdT(t, X, W)
xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7))
xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
cons = [xx[0] == xi]; dyn = []; alt = {}
for k in range(N):
    zr = X[k, 6]
    c = xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k])
    dyn.append(c); cons += [c, cp.norm(us[k]) <= ss[k], ss[k] >= 0, sg[k] <= ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
    if k == 0: continue
    p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
    if np.linalg.norm(p_) - model.R / L < 0: continue
    ca = np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= 0; alt[k] = ca; cons.append(ca)
cons += [xx[N, :6] == 0, xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= 50.0]
prob = cp.Problem(cp.Minimize(-(xx[N, 6] - xi[6]) * 100 + 1e3 * cp.sum(cp.abs(nu))), cons)
prob.solve(solver='CLARABEL')
Xn, Wn = xx.value, np.c_[u.value, sg.value]
amax = ld.T_max / L * np.exp(-X[:-1, 6])
rows = []; dMdf = 0.0
for k in range(N):
    y = np.asarray(dyn[k].dual_value).ravel()
    gu = Bd[k][:, :3].T @ y; gs = Bd[k][:, 3] @ y
    r = float(np.linalg.norm(gu) / abs(gs))
    # cout (unites objectif) d'imposer sigma_k = f*a_k a un noeud ou r<1 : f*a_k*(|gs|-||gu||) ; objectif/100 = -dz ; dM = m_N dz
    if r < 1: dMdf += amax[k] * (abs(gs) - np.linalg.norm(gu))
    rows.append(dict(k=k, sig_frac=round(float(Wn[k, 3] / amax[k]), 4), gap=float((Wn[k, 3] - np.linalg.norm(Wn[k, :3])) / amax[k]),
                     gu=float(np.linalg.norm(gu)), gs=float(gs), r=round(r, 4),
                     alt_dual=float(alt[k].dual_value) if k in alt else None))
mN = float(np.exp(Xn[N, 6]))
out = dict(status=prob.status, fuel_brake=float(np.exp(xi[6]) - mN), nu_max=float(np.abs(nu.value).max()),
           dMdf_kg=float(dMdf / 100 * mN), rows=rows)
json.dump(out, open(H + '/PRIMER.json', 'w'), indent=1)
print(out['status'], 'fuel', round(out['fuel_brake'], 3), 'nu', out['nu_max'], 'dM/df (kg, 1er ordre) =', round(out['dMdf_kg'], 2))
for r in rows: print(r['k'], r['sig_frac'], '%.1e' % r['gap'], 'r=%.3f' % r['r'], '|gu|=%.2e' % r['gu'], 'alt' if r['alt_dual'] and r['alt_dual'] > 1e-6 else '')
