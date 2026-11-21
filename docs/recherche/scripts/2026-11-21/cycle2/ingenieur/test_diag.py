"""[Ingenieur 21 nov. nuit c2] Test leger du patch diag (< 30 s CPU, aucun tirage MC).
Importe mc_term_TR PATCHE (soft=1, comme le confirmatoire), construit une reference synthetique de 10 intervalles de 45 s (3 km au-dessus du site,
poussee constante 60 % T_max vers le haut, trust region 20 pour que le probleme soit faisable), resout M.sub deux fois : DIAG=0 puis DIAG=1. Verifie : sorties de sub IDENTIQUES (status, X, W, nu, cout) ;
LASTSUB rempli seulement avec DIAG=1 ; coherence des champs (nu == nu renvoye, 0 <= tr <= 1 + 1e-6, sat_max <= 1 + 1e-6, porte du plan dans la boite si nu ~ 0).
Usage (depuis /home/claude/enceladus-project) : nice -n 19 python3 test_diag.py <dossier du code patche>"""
import sys, json, numpy as np
D = sys.argv[1]
sys.argv = ['x', 'scen=B', 'orb=NRHO L2', 'soft=1', 'br=0.030', 'bv=0.0005', 'wg=0.1', 'beta=0.02995']
sys.path.insert(0, D)
import mc_term_TR as M
from scipy.integrate import solve_ivp
model, ld, L = M.model, M.ld, M.L
C = model.C; UH = M.UH
x0 = np.r_[np.linalg.solve(C, 3.0 * UH), np.linalg.solve(C, -0.030 * UH + 0.010 * np.cross(UH, [1.0, 0, 0]) / np.linalg.norm(np.cross(UH, [1.0, 0, 0]))), np.log(2800.0)]
t = np.linspace(0.0, 450.0, 11); N = 10
X = [x0]; W = []
for k in range(N):
    x = X[-1]; u = 0.6 * ld.T_max / L * np.exp(-x[6]) * np.linalg.solve(C, UH); w = np.r_[u, np.linalg.norm(u)]; W.append(w)
    p = np.exp(x[6]) * w
    X.append(solve_ivp(lambda s, y: model.f(y, p / np.exp(y[6])), (t[k], t[k + 1]), x, method='DOP853', rtol=1e-10, atol=1e-12).y[:, -1])
X = np.array(X); W = np.array(W); M.TF[0] = 0.97; DEL = 20.0   # trust region large : la reference synthetique est loin de la porte
M.DIAG = 0; M.LASTSUB[0] = None
r0 = M.sub(t, x0, X, W, DEL); ls0 = M.LASTSUB[0]
M.DIAG = 1
r1 = M.sub(t, x0, X, W, DEL); ls1 = M.LASTSUB[0]
same = r0[0] == r1[0] and (r0[1] is None and r1[1] is None or (np.array_equal(r0[1], r1[1]) and np.array_equal(r0[2], r1[2]))) and (r0[3] == r1[3] or (r0[3] != r0[3] and r1[3] != r1[3])) and r0[4] == r1[4]
res = dict(status=r0[0], nu=r0[3], identiques_diag0_diag1=bool(same), lastsub_vide_si_diag0=ls0 is None, lastsub=ls1)
ok = same and ls0 is None and ls1 is not None
if ls1 and 'nu' in ls1:
    ok = ok and abs(ls1['nu'] - r1[3]) < 1e-15 and ls1['tr'] <= 1 + 1e-6 and ls1['sat_max'] <= 1 + 1e-6 and ls1['nu_n'] >= 0
    res['porte_dans_boite'] = bool(max(map(abs, ls1['gate_dr_m'])) <= ls1['br_m'] + 1e-3 and max(map(abs, ls1['gate_dv_ms'])) <= ls1['bv_ms'] + 1e-6)
    ok = ok and res['porte_dans_boite']
json.dump(res, sys.stdout, indent=1, default=float); print()
print('TEST_DIAG', 'PASS' if ok else 'FAIL')
