"""[Ingenieur 20 nov. c3] Test bframe : biais d'accelerometre FIXE dans le repere de poussee, poussee qui tourne de 60 deg.
Cas jouet lineaire (erreur d'etat [r, v, b], SI, repere du site) avec la VRAIE Phi_Q du code (gravite au nominal NRHO L2, noeud 20, dt = 45 s) :
- verite : biais b_T = 300 ug le long de e3 (axe de poussee), dynamique dv/dt = G r - RB(t) b_T ;
- poussee commandee : direction e3 = (sin th, 0, cos th) dans le site, th = 0 (noeuds 0-9), rampe 0 -> 60 deg (10-29), 60 deg (30-39) ; RB par rb_update (convention du code) ;
- mesure de position (sigma 5 m) a chaque noeud ; filtre de Kalman : bframe=1 (Phi_Q avec F = -RB) ou bframe=0 (F = -I, biais dans le site).
Propriete : erreur de biais dans le site |RB b_T - b_hat_site| / |b_T| max sur les noeuds 30-39 < 0,2 pour bframe=1 (PASSE) ; pour bframe=0 elle est > 0,5 (ECHEC attendu).
Usage : python test_bframe.py <dossier du code> bframe=0|1"""
import sys, os, json, numpy as np
D = sys.argv[1]; bf = int(sys.argv[2].split('=')[1])
sys.argv = ['x', 'scen=B', 'orb=NRHO L2', 'beta=0.02995', 'bprof=' + D + '/bstar.json', 'ebias=0', 'nav=ekf', 'bframe=1']
sys.path.insert(0, D); os.chdir('/home/claude/enceladus-project')
import mc_final_vert2 as F
M = F.M; L = F.L
nom = M.nominal(); x0 = nom['X'][20].copy(); dt = 45.0; NX = F.NX; assert NX == 9
rng = np.random.default_rng(7); bT = np.array([0, 0, 300 * 9.80665e-6]); sr = 5.0
H = np.zeros((3, NX)); H[:, :3] = np.eye(3); R_ = sr ** 2 * np.eye(3)
th = lambda k: 0.0 if k < 10 else (np.radians(60) * min(1.0, (k - 10) / 20.0))
def setRB(k):
    e3 = np.array([np.sin(th(k)), 0.0, np.cos(th(k))]); w = np.r_[np.linalg.solve(F.C, e3) * 0.5 * F.ld.T_max / L * np.exp(-x0[6]), 0]; F.rb_update(w, x0)
z = np.r_[rng.normal(0, 50, 3), rng.normal(0, 0.3, 3), bT]          # verite (biais dans le repere de poussee)
xf = np.zeros(NX); P = np.diag([50.0 ** 2] * 3 + [0.3 ** 2] * 3 + [(300 * 9.80665e-6) ** 2] * 3)
err = []
for k in range(40):
    setRB(k)
    F.BFRAME = 1; Phit, Qd = F.Phi_Q(x0, dt); z = Phit @ z; z[:6] += np.linalg.cholesky(Qd[:6, :6] + 1e-18 * np.eye(6)) @ rng.standard_normal(6)
    F.BFRAME = bf; Phif, Qf = F.Phi_Q(x0, dt); xf = Phif @ xf; P = Phif @ P @ Phif.T + Qf
    y = z[:3] + sr * rng.standard_normal(3); S = H @ P @ H.T + R_; K = P @ H.T @ np.linalg.inv(S); xf = xf + K @ (y - H @ xf); P = (np.eye(NX) - K @ H) @ P
    bsite_true = F.RB[0] @ z[6:9]; bsite_hat = F.RB[0] @ xf[6:9] if bf else xf[6:9]
    err.append(float(np.linalg.norm(bsite_true - bsite_hat) / np.linalg.norm(bT)))
e_end = max(err[30:]); e_pre = max(err[5:10])
print(json.dumps(dict(bframe=bf, err_rel_noeuds_5_9=round(e_pre, 3), err_rel_max_30_39=round(e_end, 3), err_rel_final=round(err[-1], 3))))
ok = e_end < 0.2
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
