"""Falaise -60 s : la solution nominale (allumage t_ign) precedee de 60 s de vol balistique est admissible pour
l'allumage t_ign - 60 s avec tb = 1860 s. On initialise SCvx (tb fixe 1860 puis tb libre) par cette solution interpolee.
python cliff_warm.py "NRHO L2" [dt=-60]"""
import sys, json, numpy as np
import seq_tf_libre as S
A = S.A; ld = A.ld
name = sys.argv[1]; dt = float(dict(a.split('=') for a in sys.argv[2:]).get('dt', -60))
ch = S.Chain(name); x1, info = ch.deorbit(2.0); ti = info['T_peri'] - 990.0
r0, X0, W0, t0 = S.brake_tf(ch.state_at(x1, ti), ti, 1800.0, free=False)
print('NOM', round(ld.m0 - r0['m_end'], 3), flush=True)
ti2 = ti + dt; tb2 = 1800.0 - dt; xi2 = ch.state_at(x1, ti2); t2 = ti2 + np.linspace(0, 1, 41) * tb2
X = np.empty((41, 7)); W = np.zeros((40, 4))
for k, tk in enumerate(t2):
    if tk <= ti: X[k] = ch.state_at(x1, tk)
    else:
        j = min(np.searchsorted(t0, tk) - 1, 39); a = (tk - t0[j]) / (t0[j + 1] - t0[j]); X[k] = (1 - a) * X0[j] + a * X0[j + 1]
for k in range(40):
    if t2[k + 1] > ti:
        j = min(max(np.searchsorted(t0, 0.5 * (t2[k] + t2[k + 1])) - 1, 0), 39); W[k] = W0[j]
for free in (False, True):
    r, X_, W_, t_ = S.brake_tf(xi2, ti2, tb2, free=free, init=(X, W), iters=60)
    print(json.dumps(dict(label=f'warm_dt{dt:+.0f}_free{int(free)}', **r, fuel_total=round(ld.m0 - r['m_end'] + 0 * info['fuel_deorb'], 3))), flush=True)
    if free: break
    X, W = X_, W_
