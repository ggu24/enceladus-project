"""[Ingenieur 18 nov. c3] Nominal L2 sans bruit avec poussee minimale tmin (freinage seq.brake depuis l'etat d'allumage du cache nominal).
python nom_tmin.py 0,0.2,0.4,0.1 [lin=0] ; ecrit nom_tmin.jsonl et nominal_NRHO_L2_tmin<f>.pkl (cache pour mc_final.py tmin=)."""
import sys, os, json, pickle, time, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import seq
ld, L = seq.ld, seq.L
nom = pickle.load(open(H + '/nominal_NRHO_L2.pkl', 'rb'))
lin = int(dict(a.split('=') for a in sys.argv[2:]).get('lin', 0)) if len(sys.argv) > 2 else 0
for f in [float(v) for v in sys.argv[1].split(',')]:
    tic = time.time()
    r, X, W = seq.brake(nom['xi'], nom['t'], iters=60, tmin=f, tminlin=lin)
    amax = ld.T_max / L * np.exp(-X[:-1, 6])
    thr = np.linalg.norm(W[:, :3], axis=1) / amax; sgf = W[:, 3] / amax; gap = sgf - thr
    lo = f * (1 - 0)  # borne basse en fraction (dz ~ 0 a convergence)
    row = dict(tmin=f, lin=lin, wall=round(time.time() - tic, 1), **r, fuel_total=float(nom['fuel_deorb'] + r['fuel_brake']),
               gap_max=float(gap.max()), gap_nodes=[int(k) for k in np.where(gap > 1e-4)[0]], thr_min=float(thr.min()), thr_max=float(thr.max()),
               n_at_tmin=int(np.sum(sgf < f + 1e-3)) if f > 0 else 0, n_at_tmax=int(np.sum(sgf > 1 - 1e-3)),
               thr=[round(v, 4) for v in thr], sig=[round(v, 4) for v in sgf])
    print(json.dumps(row), flush=True)
    open(H + '/nom_tmin.jsonl', 'a').write(json.dumps(row) + '\n')
    if f > 0:
        d = dict(nom); d.update(X=X, W=W, r=r, tmin=f, tminlin=lin)
        pickle.dump(d, open(H + '/nominal_NRHO_L2_tmin%g%s.pkl' % (f, 'lin' if lin else ''), 'wb'))
