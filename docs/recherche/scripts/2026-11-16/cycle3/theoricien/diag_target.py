"""Cycle 3 : diagnostic de la branche de desorbitation P3 L1 : seq.target (Newton direct, nominal() du cycle 2) vs homotopie o9."""
import sys, time, json, numpy as np
sys.argv = [sys.argv[0], 'orb=Halo P3 L1']
import mc_term_TR as M
A, seq, L, ld = M.A, M.seq, M.L, M.ld
x0 = A.start_state('Halo P3 L1', 'apo'); tp, _ = A.time_to_periapsis(x0, 9 * 3600)
xp = seq.ball(x0, 0, tp); print('periapse naturel: tp=%.1f s, r=%s km, h=%.2f km' % (tp, np.round(xp[:3], 2), np.linalg.norm(xp[:3] - np.r_[0, 0, -M.model.R / L]) - M.model.R / L))
t0 = time.time(); dv, T, err, it, y = seq.target(x0, M.HP, tp)
print(json.dumps(dict(meth='seq.target', dv=list(np.round(np.array(dv) * L, 4)), dvn=round(float(np.linalg.norm(dv) * L), 3), T=round(float(T), 1), err_m=float(err), it=int(it), cpu=round(time.time() - t0, 1))))
t0 = time.time(); dv, T, err = M.target_homot(x0, M.HP, tp)
print(json.dumps(dict(meth='homotopie', dv=list(np.round(np.array(dv) * L, 4)), dvn=round(float(np.linalg.norm(dv) * L), 3), T=round(float(T), 1), err_m=float(err), cpu=round(time.time() - t0, 1))))
