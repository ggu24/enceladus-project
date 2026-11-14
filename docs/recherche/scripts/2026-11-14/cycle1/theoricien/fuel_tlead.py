"""Cout ergols (ENCORE) en fonction de t_lead a ARRIVEE FIXE t_f0 (cf. API.md), free=False. Usage : python fuel_tlead.py "NRHO L2" 600,1500"""
import sys, os, json; sys.path.insert(0, '/home/claude/enceladus-project'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seq_tf_libre as S
ch = S.Chain(sys.argv[1]); x1, info = ch.deorbit(2.0); tf0 = info['T_peri'] - 990 + 1800
for tl in [float(v) for v in sys.argv[2].split(',')]:
    ti = info['T_peri'] - tl; xi = ch.state_at(x1, ti)
    r, X, W, t = S.brake_tf(xi, ti, tb0=tf0 - ti, free=False, iters=60)
    print(json.dumps(dict(orbit=sys.argv[1], t_lead=tl, tb=tf0 - ti, fuel_total=round(S.A.ld.m0 - r['m_end'], 3), **{k: r[k] for k in ('feas', 'iters', 'cpu', 'miss_r_m', 'hmin_km')}, fuel_deorb=info['fuel_deorb'])), flush=True)
