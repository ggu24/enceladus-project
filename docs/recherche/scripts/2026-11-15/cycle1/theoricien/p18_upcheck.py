"""Controle : la borne haute rho(z) est-elle active (tolerance relative 1e-4) dans les cas de p18_fixed ? Quelques cas. Usage : python p18_upcheck.py"""
import json, sys, numpy as np
sys.argv = ['x']; __file__ = __file__.replace('p18_upcheck.py', 'p18_fixed.py'); src = open(__file__).read().split('h0, v0 = 2000.0')[0]; exec(src)
h0, v0 = 2000.0, -12.0
for c in (2.0, 0.0, -1.0):
    for tf in (260.0, 300.0, 400.0):
        N = 40; dt = tf / N; zref = np.log(m0 - alpha * T0 * dt * np.arange(N + 1) * 0.7)
        for _ in range(8):
            q = sub(N, tf, h0, v0, c, 'relax', zref)
            if q is None: break
            zref = q['z']
        E = sub(N, tf, h0, v0, c, 'exact', zref)
        if E is None: print(c, tf, 'exact infaisable'); continue
        # reconstruit s a partir de z : s_k = (z_k - z_{k+1})/(alpha dt)
        s = (E['z'][:-1] - E['z'][1:]) / (alpha * dt); a_ = T0 + c * m0
        ub = a_ * np.exp(-zref[:-1]) * (1 - (E['z'][:-1] - zref[:-1])) - c; lb = Tmin * np.exp(-zref[:-1])
        print(json.dumps(dict(c=c, tf=tf, n_upper=int((ub - s < 1e-4 * ub).sum()), n_lower=int((s - lb < 1e-3 * lb).sum()), n_inter=int(((ub - s >= 1e-4 * ub) & (s - lb >= 1e-3 * lb)).sum()), N=N)))
