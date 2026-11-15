"""Covariance RF 6x6 du lander a l'allumage (filtre 13 etats de tau_bias.py, copie locale), pour tau in {0,2} h.
Config retenue : a = 1e-9 km/s^2 (bruit de processus), biais de distance a priori 10 m, coupure RF 1 h avant l'allumage [SUPPOSE, cas pire du 14 : 1,27 km/axe].
Sortie : P0_tau{0,2}.npy (km, km/s, repere du modele de autonomy.apoapsis_scvx)."""
import sys, os, json, numpy as np
sys.argv = sys.argv[:1]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
src = open(HERE + '/tau_bias.py').read().split('for tau_h in')[0]
exec(src)
CUT = float(os.environ.get('CUT', 3600.0))
for tau_h in (0, 2):
    xot = N.prop_stm(ch.x0[:6].copy(), np.array([0.0, tau_h * 3600.0]))[0][-1] if tau_h else ch.x0[:6].copy()
    XO, PhiO = N.prop_stm(xot, t)
    Pl, pb = kf13(XO, PhiO, 1e-2, 1e-5, 1e-9, 1e-2, CUT)
    np.save(HERE + f'/P0_tau{tau_h}_cut{int(CUT)}.npy', Pl)
    s = np.sqrt(np.diag(Pl)); print(json.dumps(dict(tau_h=tau_h, cut_s=CUT, sig_r_axis_m=[round(v*1e3,1) for v in s[:3]], sig_v_axis_ms=[round(v*1e3,3) for v in s[3:]])), flush=True)
