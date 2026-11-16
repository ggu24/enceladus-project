"""Cycle 3 : construit nominal_Halo_P3_L1.pkl (homotopie) et compare le profil de poussee (fraction de T_max par noeud) a L2 (cycle2/reviewer)."""
import sys, pickle, json, numpy as np
sys.argv = [sys.argv[0], 'orb=Halo P3 L1', 'beta=0.03']
import mc_term_TR as M
d = M.nominal(); ld, L = M.ld, M.L
def prof(d):
    W, X = d['W'], d['X']; return np.array([W[k, 3] * L * np.exp(X[k, 6]) / ld.T_max for k in range(len(W))])
print(json.dumps(dict(dv_deorb=round(d['dv_deorb'], 3), fuel_deorb=round(d['fuel_deorb'], 3), fuel_brake=round(d['r']['fuel_brake'], 3), total=round(d['fuel_deorb'] + d['r']['fuel_brake'], 3), t0=round(d['t'][0], 1), feas=d['r']['feas'], nu=d['r']['nu'], iters=d['r']['iters'])))
d2 = pickle.load(open('/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle2/reviewer/nominal_NRHO_L2.pkl', 'rb'))
print('L2 total', round(d2['fuel_deorb'] + d2['r']['fuel_brake'], 3), 'dv', round(d2['dv_deorb'], 3))
p3, p2 = prof(d), prof(d2)
for k in range(40): print(k, round(p3[k], 4), round(p2[k], 4))
