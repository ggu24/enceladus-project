"""Decomposition du temps d'un sous-probleme du replanificateur (N=40, allumage, depuis le nominal NRHO L2 copie) :
discretisation zoh_holdT (STM, solve_ivp) / construction + canonicalisation CVXPY / solveur CLARABEL / propagation non lineaire (Jnl de scvx).
Usage (racine du depot, l'autre coeur au repos) : nice -n 10 python decomp_temps.py <dossier hl de cycle2>"""
import sys, os, time, json
import numpy as np
H = sys.argv[1]
sys.argv = ['x', 'orb=NRHO L2', 'soft=1', 'br=0.030', 'bv=0.0005', 'wg=0.1', 'hsub=1', 'beta=0.02995', 'nomcache=' + H + '/code/nominal_NRHO_L2.pkl']
sys.path.insert(0, H + '/code')
import mc_term_TR as M
nom = M.nominal(); t, X, W = np.asarray(nom['t']), nom['X'], nom['W']; M.TF[0] = 1 - 0.02995
for j in (0, 20, 36):
    tz = []; ts = []; tt = []; tn = []; tc = []
    for rep in range(3):
        a = time.perf_counter(); M.A.zoh_holdT(t[j:], X[j:], W[j:]); tz.append(time.perf_counter() - a)
        a = time.perf_counter(); st, Xn, Wn, nuv, pv = M.sub(t[j:], X[j], X[j:], W[j:], 0.5); tt.append(time.perf_counter() - a)
        p = M.LASTP[0][0]; ts.append(p.solver_stats.solve_time); tc.append(p.compilation_time)
        a = time.perf_counter(); [M.A.one_step_TG(X[k], W[k], t[k], t[k + 1]) for k in range(j, len(t) - 1)]; tn.append(time.perf_counter() - a)
    md = lambda v: float(np.median(v))
    print('j=%2d (N=%2d) : sous-probleme total %.3f s = zoh_holdT %.3f + CVXPY (construction+canonicalisation) %.3f + CLARABEL %.4f ; propagation non lineaire (Jnl, 1 eval) %.3f s'
          % (j, len(t) - 1 - j, md(tt), md(tz), md(tt) - md(tz) - md(ts), md(ts), md(tn)))
