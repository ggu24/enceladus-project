"""Complement : t_lead = 750 s (borne basse faisable a arrivee fixe, fuel_L2.jsonl) pour NRHO L2 et Halo P3 L1, hp 2, cad 60, qa 0."""
import sys, os, json, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import navcov as N
for name in sys.argv[1:]:
    ch = N.S.Chain(name); x1, info = ch.deorbit(2.0); Tp = info['T_peri']
    P0L = np.r_[[1.5 ** 2] * 3, [5e-5 ** 2] * 3]; P0O = np.r_[[0.3 ** 2] * 3, [6e-5 ** 2] * 3]
    for tl in (750.0, 990.0, 2500.0):
        ti = Tp - tl; t = np.r_[np.arange(0.0, ti, 60.0), ti]
        XL, PhiL = N.prop_stm(x1[:6], t); XO, PhiO = N.prop_stm(ch.x0[:6].copy(), t); xi = np.r_[XL[-1], x1[6]]
        for sn, sens in {'opt1mrad': {'opt': 1e-3}, 'opt0.1mrad': {'opt': 1e-4}, 'opt1+limb': {'opt': 1e-3, 'limb': 1e-3}, 'rf10m_1cms': {'rf': (1e-2, 1e-5)}, 'rf1m_1mms': {'rf': (1e-3, 1e-6)}}.items():
            Pl, nm = N.kf(t, XL, PhiL, XO, PhiO, sens, P0L, P0O, 0.0)
            print(json.dumps(dict(orbit=name, t_lead=tl, sens=sn, **N.metrics(Pl, xi, ti, Tp, x1))), flush=True)
