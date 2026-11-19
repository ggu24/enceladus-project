"""Theoricien c3 (19 nov.) : cout nominal de la proposition C (reserve B0 -> B0 + delta_prior). Meme protocole que chk_feas.py (Ingenieur c2) :
SCvx depuis l'etat d'allumage NOMINAL (NRHO L2), beta0 = 0.02995 constant sur le plan (comme le plan initial de A).
(i) statique : borne (1-beta0)(1-dp) sur tout le vol ;
(ii) liberation au noeud 4 : plan 0 avec (1-beta0)(1-dp), noeuds 0-3 executes = plan, puis SCvx depuis X[4] avec (1-beta0)(1-dres),
     dres = residu garde apres convergence (0 ou kappa*sigma_eps = 0.0024)."""
import sys, os, json, numpy as np
D = sys.argv[1]
sys.argv = ['x', 'scen=B', 'orb=NRHO L2', 'beta=0.02995', 'guard=0']
sys.path.insert(0, D); os.chdir('/home/claude/enceladus-project')
import mc_term_TR as M
nom = M.nominal(); t = nom['t']; ld = M.ld; b0 = 0.02995
def fuel(X): return round(float(ld.m0 - np.exp(X[-1, 6])), 3)
M.TF[0] = 1 - b0; X0, W0, it, nu = M.scvx(t, nom['X'][0], nom['X'], nom['W'], iters=30); f0 = fuel(X0)
print(json.dumps(dict(cas='ref', fuel=f0, nu=nu, it=it)), flush=True)
for dp in [float(a) for a in sys.argv[1:]] if False else (0.0024, 0.008, 0.02):
    M.TF[0] = (1 - b0) * (1 - dp); X, W, it, nu = M.scvx(t, nom["X"][0], nom["X"], nom["W"], iters=30)
    print(json.dumps(dict(cas='statique', dp=dp, fuel=fuel(X), dfuel=round(fuel(X) - f0, 3), nu=nu, it=it)), flush=True)
    for dres in (0.0, 0.0024):
        if dres >= dp: continue
        M.TF[0] = (1 - b0) * (1 - dres); X2, W2, it2, nu2 = M.scvx(t[4:], X[4], X[4:], W[4:], iters=30)
        print(json.dumps(dict(cas='libere_noeud4', dp=dp, dres=dres, fuel=fuel(X2), dfuel=round(fuel(X2) - f0, 3), nu=nu2, it=it2)), flush=True)
