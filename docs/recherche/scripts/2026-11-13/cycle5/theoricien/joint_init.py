"""O9 equitable : SCvx JOINT (copie locale de autonomy.apoapsis_scvx.solve, repo intact) au MEME allumage que la chaine
sequentielle (t_ign = T_peri(h_p) - t_lead), initialise par la solution sequentielle convergee (tb fixe) :
  X[0] = x0 (apoapse), W[0] = dv/dt_burn (impulsion etalee sur 120 s), X[1] = arc balistique apres impulsion a t=120 s,
  X[2:] , W[2:] = freinage sequentiel. Grille t = [0, 120, linspace(t_ign, t_ign + tb, 41)] identique au repo.
Usage : python joint_init.py "NRHO L2" hp=2 tlead=990 [iters=200 tb=1800] -> joint_init_<tag>.log/.npz"""
import sys, inspect, json, numpy as np
import autonomy.apoapsis_scvx as A
import seq_tf_libre as S
name = sys.argv[1]; kw = dict(a.split('=', 1) for a in sys.argv[2:])
hp, tl, tb, iters = float(kw.get('hp', 2)), float(kw.get('tlead', 990)), float(kw.get('tb', 1800)), int(kw.get('iters', 200))
ch = S.Chain(name); x1, info = ch.deorbit(hp); ti = info['T_peri'] - tl; xi = ch.state_at(x1, ti)
rs, Xs, Ws, ts = S.brake_tf(xi, ti, tb, free=False, iters=60)
print('SEQ', json.dumps(dict(**info, t_ign=ti, fuel_total=round(A.ld.m0 - rs['m_end'], 3), feas=rs['feas'])), flush=True)
dvv = x1[3:6] - ch.x0[3:6]
X1 = S.ball(x1, 0.0, 120.0)
Xi = np.vstack([ch.x0, X1, Xs]); Wi = np.vstack([np.r_[dvv / 120.0, np.linalg.norm(dvv) / 120.0], np.zeros(4), Ws])
INIT = (Xi, Wi)
src = inspect.getsource(A.solve)
src = src.replace("    lam, Delta = 1e3, 1.0", "    X, W = INIT[0].copy(), INIT[1].copy()\n    lam, Delta = 1e3, float(os.environ.get('DELTA0', '0.25'))")
ns = dict(vars(A)); ns['INIT'] = INIT
exec(src, ns)
t_lead_joint = ch.tp - ti            # convention du repo : tc = tp - t_lead
r = ns['solve'](name, 'apo', t_lead=t_lead_joint, tb=tb, iters=iters)
assert abs(r['t'][2] - ti) < 1e-6, (r['t'][2], ti)
print('JOINT', json.dumps({k: (float(v) if not isinstance(v, str) else v) for k, v in r.items() if k not in ('t', 'W', 'X')}), flush=True)
print('DIFF joint - seq [kg] =', round(float(r['fuel']) - (A.ld.m0 - rs['m_end']), 3))
np.savez(f"joint_init_{name.replace(' ', '_')}_hp{hp:g}_tl{tl:g}.npz", t=r['t'], X=r['X'], W=r['W'])
