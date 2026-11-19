"""[Ingenieur 19 nov. c2] faisabilite du freinage a temps fixe sous borne reduite : SCvx (it0=30) depuis l'etat d'allumage NOMINAL,
borne TF = (1-beta)(1-d) pour d in {0 ; 0,01 ; 0,02 ; 0,03} ; nu_max final > 0 = porte inatteignable sur la grille de temps fixe."""
import sys, os, json, numpy as np
D = sys.argv[1]
sys.argv = ['x', 'scen=B', 'orb=NRHO L2', 'beta=0.02995', 'guard=0']
sys.path.insert(0, D); os.chdir('/home/claude/enceladus-project')
import mc_term_TR as M
nom = M.nominal(); t = nom['t']; ld = M.ld; L = M.L
fr = np.linalg.norm(nom['W'][:, :3], axis=1) / (ld.T_max / L * np.exp(-nom['X'][:-1, 6]))
print('nominal ||T||/T_max par noeud :', [round(v, 3) for v in fr])
for d in (0.0, 0.01, 0.02, 0.03):
    M.TF[0] = (1 - 0.02995) * (1 - d)
    X, W, it, nu = M.scvx(t, nom['X'][0], nom['X'], nom['W'], iters=30)
    print(json.dumps(dict(d=d, TF=round(M.TF[0], 5), it=it, nu=nu, fuel=round(float(ld.m0 - np.exp(X[-1, 6])), 3))), flush=True)
