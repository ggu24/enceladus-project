"""[Ingenieur 19 nov. c2] Test A' (exactitude P25 de la poussee executee sous deficit delta).
Cas jouet : replanification au noeud J=32 (beta_J = 1,6 % < delta = 2 %) depuis le nominal NRHO L2, delta_hat = delta = 0,02 (estimation parfaite).
Propriete testee : la poussee REELLE (1-delta) * wcmd(u) egale la poussee PLANIFIEE u a chaque noeud (aucun plafonnement de la commande
compensee), i.e. max_k ||u_k|| / ((1-delta_hat) T_max e^{-z_k}) <= 1.
Avant (dhat=1 : borne (1-beta_J) T_max, compensation seule) : doit ECHOUER ; apres (dhat=2 : borne (1-beta_J)(1-delta_hat) T_max) : doit PASSER.
Usage : python test_aprime.py <dossier des scripts> dhat=1|2"""
import sys, os, json, numpy as np
D = sys.argv[1]; dh = sys.argv[2]
sys.argv = ['x', 'scen=B', 'orb=NRHO L2', 'beta=0.02995', 'bprof=' + D + '/bstar.json', 'ebias=1', 'fb38=5', 'dthr=0.02', dh]
sys.path.insert(0, D); os.chdir('/home/claude/enceladus-project')
import mc_final_vert2 as F
M = F.M; L = F.L; ld = F.ld
nom = M.nominal(); t = nom['t']; J = 32
F.DH[0] = 0.02
TF, DHF, d = F.plan_bound(1.0 - F.BPROF[J]); M.TF[0] = TF; M.DHF[0] = DHF
X, W = nom['X'][J:].copy(), nom['W'][J:].copy()
st, Xn, Wn, nuv, _ = M.sub(t[J:], X[0], X, W, 0.5)
assert Xn is not None, st
ratio = []; loss = []
for k in range(len(Wn)):
    a = ld.T_max / L * np.exp(-Xn[k, 6]); wc = F.wcmd(Wn[k], Xn[k]); real = wc[:3] * (1 - 0.02)
    ratio.append(np.linalg.norm(Wn[k, :3]) / ((1 - 0.02) * a)); loss.append(np.linalg.norm(Wn[k, :3] - real) / a)
print(json.dumps(dict(dhat=F.DHAT, J=J, beta_J=F.BPROF[J], TF=TF, status=st, nu=nuv, max_ratio=max(ratio), max_thrust_loss_frac=max(loss),
                      n_clip=int(sum(r > 1 + 1e-6 for r in ratio)), n=len(ratio))))
ok = max(ratio) <= 1 + 1e-6 and max(loss) <= 1e-6
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
