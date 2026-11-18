"""[Theoricien 18 nov. c3] Freinage SCvx (seq.brake patche par l'Ingenieur, option tmin) depuis l'etat d'allumage nominal L2,
horizon t_f fixe (N=40), poussee minimale f T_max. Ecrit une ligne dans TF_TMIN.jsonl : ergols, profil sigma/a_max, ecart sigma-||u||.
Usage (racine du repo) : nice -n 19 python tf_tmin.py <tf_s> <f>"""
import sys, os, json, pickle, time, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import seq_tmin as S
ld, L = S.ld, S.L
nom = pickle.load(open(H + '/nominal_NRHO_L2.pkl', 'rb'))
tf, f = float(sys.argv[1]), float(sys.argv[2])
t = np.linspace(nom['t'][0], nom['t'][0] + tf, 41)
tic = time.time()
r, X, W = S.brake(nom["xi"], t, iters=int(sys.argv[3]) if len(sys.argv) > 3 else 60, tmin=f)
a = ld.T_max / L * np.exp(-X[:-1, 6])
sg = W[:, 3] / a; th = np.linalg.norm(W[:, :3], axis=1) / a; gap = sg - th
row = dict(tf=tf, f=f, wall=round(time.time() - tic, 1), feas=r['feas'], nu=r['nu'], iters=r['iters'], fuel_brake=round(r['fuel_brake'], 3),
           miss_r_m=r['miss_r_m'], miss_v_ms=r['miss_v_ms'], hmin_km=r['hmin_km'], gap_max=float(gap.max()),
           gap_nodes=[int(k) for k in np.where(gap > 1e-4)[0]], n_lo=int(np.sum(sg < f + 2e-3)) if f > 0 else int(np.sum(sg < 2e-3)),
           sig=[round(float(v), 4) for v in sg], gap=[float('%.2e' % v) for v in gap])
print(json.dumps(row)); open(H + '/TF_TMIN.jsonl', 'a').write(json.dumps(row) + '\n')
pickle.dump(dict(t=t, X=X, W=W, f=f, tf=tf, xi=nom['xi']), open(H + '/sol_tf%d_f%g.pkl' % (tf, f), 'wb'))
