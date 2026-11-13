"""Compte les noeuds 'laches' (||u|| < sigma) du SCvx convergé, pour situer le lemme LCvx discret (candidat 3).
Ne modifie pas le repo. Usage : python loose_nodes.py "NRHO L2" """
import sys, numpy as np
from autonomy import apoapsis_scvx as A
name = sys.argv[1] if len(sys.argv) > 1 else "NRHO L2"
r = A.solve(name, "apo", t_lead=900.0, tb=1800.0, iters=200, verbose=False)
W, X = r["W"], r["X"]; m = np.exp(X[:-1, 6]); L = A.L if hasattr(A, "L") else 1.0
G = W[:, 3]; U = np.linalg.norm(W[:, :3], axis=1)
Tn = G * m * L
thr = Tn > 1e-3
gap = np.zeros_like(G); gap[thr] = (G[thr] - U[thr]) / G[thr]
print(f"{name}: fuel={r['fuel']:.3f} kg iters={r['iters']} nu={r['nu']:.1e} lossless(max)={r['lossless']:.2e}")
print("noeuds avec poussee:", int(thr.sum()), "sur", len(G))
Tmax = Tn.max()
for k in range(len(G)):
    print(f"k={k:2d} Gamma*m={Tn[k]:9.3f} N gap={gap[k]:.2e} sat={Tn[k]/Tmax:.4f}")
for tol in (1e-2, 1e-3, 1e-4):
    print(f"noeuds laches (gap>{tol:g}):", int((gap > tol).sum()))
