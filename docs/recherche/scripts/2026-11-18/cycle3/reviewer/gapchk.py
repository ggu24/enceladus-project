import sys, os, pickle, numpy as np
R = sys.argv[1]; TM = sys.argv[2]; pk = sys.argv[3]; sys.path.insert(0, R)
sys.argv = ['x', 'tmin=' + TM, 'soft=1', 'beta=0.02995', 'br=0.030', 'bv=0.0005', 'wg=0.1', 'nomcache=' + pk]
import mc_term_TR as M
nom = pickle.load(open(pk, 'rb')); t, X, W = nom['t'], nom['X'], nom['W']; N = len(t) - 1
rng = np.random.default_rng(1)
for case in ('nominal', 'perturbe'):
    x0 = X[0].copy()
    if case == 'perturbe': x0[:3] += 500 / M.L * rng.standard_normal(3); x0[3:6] += 0.3 / M.L * rng.standard_normal(3)
    for j in (0, 20, 36):
        M.TF[0] = 1 - 0.02995
        st, Xn, Wn, nuv, _ = M.sub(t[j:], x0 if j == 0 else X[j], X[j:], W[j:], 0.5)
        if Xn is None: print(case, j, st); continue
        g = M.relax_gap(Xn, Wn); k = np.where(g > 1e-3)[0]
        print(case, 'j', j, 'nu %.1e' % nuv, 'gap max %.3f' % g.max(), 'noeuds gap>1e-3 (relatifs)', k.tolist(), 'sig/amax', np.round(Wn[k, 3] / (M.ld.T_max / M.L * np.exp(-Xn[k, 6])), 3).tolist())
