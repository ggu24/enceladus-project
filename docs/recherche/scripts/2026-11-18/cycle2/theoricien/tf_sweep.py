"""Theoricien 18 nov. cycle1 : ergols minimaux de freinage (SCvx seq.brake) en fonction de l'allumage s (decalage le long de l'arc balistique
du nominal L2, s>0 = plus tard) et de la duree de combustion TB ; arrivee t_f = s + TB comptee depuis l'allumage nominal.
Borne de poussee f*T_max uniforme (f = 1-beta). Usage : python tf_sweep.py pts=s:TB,s:TB beta=0 it=40 out=TF.jsonl"""
import sys, os, pickle, json, dataclasses, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
kw = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
sys.argv = [sys.argv[0], 'orb=NRHO L2']
import mc_term_TR as M
seq = M.seq; ld = M.ld; T0 = ld.T_max
nom = pickle.load(open(HERE + '/nominal_NRHO_L2.pkl', 'rb')); xi = nom['xi']; N = 40
beta = float(kw.get('beta', 0)); f = 1 - beta
out = open(HERE + '/' + kw.get('out', 'TF.jsonl'), 'a')
for p in kw['pts'].split(','):
    s, tb = map(float, p.split(':')); tic = time.time()
    x = seq.ball(xi, 0.0, s) if s != 0 else xi.copy()
    seq.ld = dataclasses.replace(ld, T_max=f * T0)
    r, X, W = seq.brake(x, np.linspace(0.0, tb, N + 1), iters=int(kw.get('it', 40)))
    seq.ld = ld
    thr = W[:, 3] / (f * T0 / M.L * np.exp(-X[:-1, 6])) if True else None
    d = dict(s=s, TB=tb, tf=s + tb, beta=beta, feas=bool(r['feas']), fuel=round(float(r['fuel_brake']), 3), miss_r=r.get('miss_r_m'), miss_v=r.get('miss_v_ms'), nu=r.get('nu'), hmin_m=round(r.get('hmin_km',0)*M.L*1e3,2) if False else r.get('hmin_km'), iters=r.get('iters'),
             thr=[round(float(v), 2) for v in thr], cpu=round(time.time() - tic, 1))
    print(json.dumps({k: v for k, v in d.items() if k != 'thr'}), flush=True); out.write(json.dumps(d) + '\n'); out.flush()
