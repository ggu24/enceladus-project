"""Theoricien 18 nov. : F*_thr = ergols minimaux sous la contrainte de manette de Klumpp (pleine poussee (1-beta)Tmax jusqu'a t_f - t_rec, <= eta_sat ensuite),
allumage s et duree TB donnes. Usage : python thr_sweep.py pts=s:TB,... trec=120 es=0.90 beta=0.03 out=THR.jsonl"""
import sys, os, pickle, json, dataclasses, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
kw = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
import seq_thr as S
ld = S.ld; T0 = ld.T_max; N = 40
nom = pickle.load(open(HERE + '/nominal_NRHO_L2.pkl', 'rb')); xi = nom['xi']
beta = float(kw.get('beta', 0.03)); trec = float(kw.get('trec', 120)); es = float(kw.get('es', 0.90))
out = open(HERE + '/' + kw.get('out', 'THR.jsonl'), 'a')
for p in kw['pts'].split(','):
    s, tb = map(float, p.split(':')); tic = time.time(); krec = N - int(round(trec / (tb / N)))
    x = S.ball(xi, 0.0, s) if s != 0 else xi.copy()
    S.ld = dataclasses.replace(ld, T_max=(1 - beta) * T0)
    r, X, W = S.brake_thr(x, np.linspace(0.0, tb, N + 1), krec, es, iters=int(kw.get('it', 40)))
    S.ld = ld
    d = dict(s=s, TB=tb, tf=s + tb, beta=beta, trec=trec, krec=krec, eta_sat=es, feas=bool(r['feas']), nu=r['nu'], fuel=round(float(r['fuel_brake']), 3), miss_v=r['miss_v_ms'], cpu=round(time.time() - tic, 1))
    print(json.dumps(d), flush=True); out.write(json.dumps(d) + '\n'); out.flush()
