"""[Ingenieur 20 nov. c1] Test hsub : plancher HFLOOR aux sous-noeuds quand la REFERENCE passe sous la surface.
Cas jouet : sous-probleme convexe M.sub au noeud J=32 du nominal NRHO L2, reference abaissee d'une bosse DZ sin(pi k/N) (positions translatees le long de la
verticale locale ; extremites inchangees), rayon de confiance DEL, de sorte que les sous-noeuds de la fin ont une altitude de reference < 0.
Propriete testee : sur tous les sous-noeuds (s = 1/4, 1/2, 3/4) des intervalles 'bas' (reference < HSUBH) dont la reference est SOUS la surface,
l'altitude linearisee de la solution (h_ref + G.(r - r_ref)) est >= HFLOOR - 1e-6 (contrainte imposee).
Avant (hsub=1, code du 19 nov.) : ces sous-noeuds sont sautes -> doit ECHOUER ; apres (hsub=2) : doit PASSER.
Usage : python test_hsub.py <dossier des scripts> hsub=1|2"""
import sys, os, json, numpy as np
D = sys.argv[1]; hs = sys.argv[2]
sys.argv = ['x', 'scen=B', 'orb=NRHO L2', 'beta=0.02995', 'bprof=' + D + '/bstar.json', 'ebias=1', 'fb38=5', 'soft=1', hs]
sys.path.insert(0, D); os.chdir('/home/claude/enceladus-project')
import mc_final_vert2 as F
M = F.M; L = F.L; model = M.model
nom = M.nominal(); t = nom["t"]; J = 32; DZ = float(os.environ.get("DZ", "0.10")); DEL = float(os.environ.get("DEL", "0.06"))
X, W = nom['X'][J:].copy(), nom['W'][J:].copy()
for k in range(len(X)):
    p = model.r_site / L + model.C @ X[k, :3]; X[k, :3] -= np.linalg.solve(model.C, p / np.linalg.norm(p)) * DZ * np.sin(np.pi * k / (len(X) - 1))   # bosse : extremites inchangees
M.TF[0] = 1.0 - F.BPROF[J]
st, Xn, Wn, nuv, _ = M.sub(t[J:], X[0], X, W, DEL)
assert Xn is not None, st
tt = np.asarray(t[J:], float); N = len(tt) - 1; dts = np.diff(tt)
low = np.array([min(M.hgt(X[k]), M.hgt(X[k + 1])) < M.HSUBH for k in range(N)])
worst = []; nneg = 0; hnl = []
for s_ in (0.25, 0.5, 0.75):
    c0, c2 = 2 * s_ ** 3 - 3 * s_ ** 2 + 1, -2 * s_ ** 3 + 3 * s_ ** 2; c1, c3 = (s_ ** 3 - 2 * s_ ** 2 + s_) * dts, (s_ ** 3 - s_ ** 2) * dts
    H = lambda Y: c0 * Y[:N, :3] + c1[:, None] * Y[:N, 3:6] + c2 * Y[1:N + 1, :3] + c3[:, None] * Y[1:N + 1, 3:6]
    RR, RX = H(X), H(Xn)
    Pp = model.r_site / L + RR @ model.C.T; nr = np.linalg.norm(Pp, axis=1); hh = nr - model.R / L; G = (Pp / nr[:, None]) @ model.C
    m_ = low & (hh < 0); nneg += int(m_.sum())
    if m_.any():
        lin = hh + np.sum(G * (RX - RR), axis=1); worst.append(float(lin[m_].min()))
        Pn = model.r_site / L + RX @ model.C.T; hnl.append(float((np.linalg.norm(Pn, axis=1) - model.R / L)[m_].min()))
assert nneg > 0, 'cas jouet mal construit : aucun sous-noeud de reference sous la surface'
res = dict(hsub=M.HSUB, J=J, dz_m=DZ * L, status=st, nu=float(nuv), n_subnodes_ref_below=nneg, min_h_lin_m=min(worst) * L, min_h_true_m=min(hnl) * L, hfloor_m=M.HFLOOR * L)
print(json.dumps(res)); ok = min(worst) >= M.HFLOOR - 1e-6
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
