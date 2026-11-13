"""Robustesse +-60 s de la meilleure chaine sequentielle (h_p = 2 km, t_lead = 990 s) : re-optimisation et boucle ouverte.
python robust_seq.py "NRHO L2" L2 -> robust_seq_L2.jsonl"""
import sys, json, numpy as np
exec(open('o9.py').read().split('tic = time.time()')[0])
log = open(f'robust_seq_{tag}.jsonl', 'w')
def emit(d): print(json.dumps(d), flush=True); log.write(json.dumps(d) + '\n'); log.flush()
y, err = target(2.0, 0.0, np.r_[0, 0, 0, tp])
dv = float(np.linalg.norm(y[:3]) * L); m1 = ld.m0 * np.exp(-dv / (ld.isp * G0)); x1 = x0.copy(); x1[3:6] += y[:3]; x1[6] = np.log(m1)
ti = y[3] - 990.0; t = np.linspace(ti, ti + 1800, 41); xi = seq.ball(x1, 0, ti)
r, X, W = seq.brake(xi, t, iters=40); emit(dict(label='seq_nom', fuel_total=round(ld.m0 - r['m_end'], 3), feas=r['feas']))
for dt in (-60.0, 60.0):
    xs = seq.ball(x1, 0, ti + dt); ts = t + dt; rr, _, _ = seq.brake(xs, ts, iters=40)
    emit(dict(label=f'seq_dt{dt:+.0f}', fuel_total=round(ld.m0 - rr['m_end'], 3), feas=rr['feas'], **openloop(xs, ts, W, dt)))
