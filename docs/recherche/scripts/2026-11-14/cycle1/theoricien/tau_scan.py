"""Critique croisee : dephasage orbiteur tau (orbiteur = orbite de Boone naturelle a t + tau), lander inchange (meme DOI, meme arrivee
=> meme cout ergols lander par construction). Orbiteur estime conjointement (300 m / 6 cm/s). Grille (tau, t_lead) pour tester la separabilite.
Usage : python tau_scan.py "NRHO L2" """
import sys, os, json, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import navcov as N
name = sys.argv[1]; ch = N.S.Chain(name); x1, info = ch.deorbit(2.0); Tp = info['T_peri']
P0L = np.r_[[1.5 ** 2] * 3, [5e-5 ** 2] * 3]; P0O = np.r_[[0.3 ** 2] * 3, [6e-5 ** 2] * 3]
xo0 = ch.x0[:6].copy()
for tau_h in (-4, -2, -1, -0.5, 0, 0.5, 1, 2, 3, 4):
    xot = N.prop_stm(xo0, np.array([0.0, tau_h * 3600.0]) if tau_h > 0 else np.array([0.0, tau_h * 3600.0]))[0][-1] if tau_h != 0 else xo0
    for tl in (750.0, 990.0, 1500.0, 2500.0):
        ti = Tp - tl; t = np.r_[np.arange(0.0, ti, 60.0), ti]
        XL, PhiL = N.prop_stm(x1[:6], t); XO, PhiO = N.prop_stm(xot, t); xi = np.r_[XL[-1], x1[6]]
        rho = np.linalg.norm(XL[:, :3] - XO[:, :3], axis=1)
        for sn, sens in {'rf10m_1cms': {'rf': (1e-2, 1e-5)}, 'rf1m_1mms': {'rf': (1e-3, 1e-6)}, 'opt1mrad+rf10m': {'opt': 1e-3, 'rf': (1e-2, 1e-5)}}.items():
            for cut in (0.0, 3600.0):   # RF coupe 1 h avant l'allumage (proxy occultation du Terrain)
                s2 = dict(sens); s2['on_k'] = (lambda k, t=t, ti=ti, cut=cut: t[k] <= ti - cut)
                Pl, nm = N.kf(t, XL, PhiL, XO, PhiO, s2, P0L, P0O, 0.0)
                print(json.dumps(dict(orbit=name, tau_h=tau_h, t_lead=tl, sens=sn, cut_h=cut / 3600, nmeas=nm, rho_min=round(rho[1:].min()), rho_end=round(rho[-1]), **N.metrics(Pl, xi, ti, Tp, x1))), flush=True)
