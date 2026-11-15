"""Cycle 2 (A1) : covariance RF a l'allumage avec biais de distance estime (etat 13, a priori 10 m, constant) et bruit de processus
(acceleration non modelisee de niveau a [km/s^2], modelisee en blanc de densite a^2 * TAU_C, TAU_C = 600 s [SUPPOSE]) sur lander ET orbiteur.
Orbiteur estime conjointement (300 m / 6 cm/s), a priori lander B (1,5 km / 5 cm/s). NRHO L2, h_p 2 km, t_lead 960 s (= MC Reviewer).
Usage : python tau_bias.py > tau_bias.jsonl"""
import sys, os, json, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import navcov as N
TAU_C = 600.0
ch = N.S.Chain('NRHO L2'); x1, info = ch.deorbit(2.0); Tp = info['T_peri']; ti = Tp - 960.0
t = np.r_[np.arange(0.0, ti, 60.0), ti]; XL, PhiL = N.prop_stm(x1[:6], t); xi = np.r_[XL[-1], x1[6]]
P0L = np.r_[[1.5 ** 2] * 3, [5e-5 ** 2] * 3]; P0O = np.r_[[0.3 ** 2] * 3, [6e-5 ** 2] * 3]

def kf13(XO, PhiO, sr, srr, a, bias_sig, cut):
    n = 13; P = np.diag(np.r_[P0L, P0O, bias_sig ** 2 if bias_sig > 0 else 1e-30])
    q = a ** 2 * TAU_C
    for k in range(len(t)):
        if k > 0:
            dt = t[k] - t[k - 1]; F = np.eye(n)
            F[:6, :6] = PhiL[k] @ np.linalg.inv(PhiL[k - 1]); F[6:12, 6:12] = PhiO[k] @ np.linalg.inv(PhiO[k - 1])
            Q = np.zeros((n, n))
            for o in (0, 6):
                Q[o:o+3, o:o+3] = q * dt ** 3 / 3 * np.eye(3); Q[o:o+3, o+3:o+6] = Q[o+3:o+6, o:o+3] = q * dt ** 2 / 2 * np.eye(3); Q[o+3:o+6, o+3:o+6] = q * dt * np.eye(3)
            P = F @ P @ F.T + Q
        if t[k] > ti - cut: continue
        dr = XL[k, :3] - XO[k, :3]; dv = XL[k, 3:6] - XO[k, 3:6]; rr = np.linalg.norm(dr)
        if rr < 1e-6: continue
        e = dr / rr; de = (dv - e * (e @ dv)) / rr
        H = np.array([np.r_[e, 0, 0, 0, -e, 0, 0, 0, 1.0], np.r_[de, e, -de, -e, 0.0]]); Rm = np.diag([sr ** 2, srr ** 2])
        K = P @ H.T @ np.linalg.inv(H @ P @ H.T + Rm); I = np.eye(n) - K @ H; P = I @ P @ I.T + K @ Rm @ K.T
    return P[:6, :6], P[12, 12]

for tau_h in (0, 1, 2, 3, 6, 12):
    xot = N.prop_stm(ch.x0[:6].copy(), np.array([0.0, tau_h * 3600.0]))[0][-1] if tau_h else ch.x0[:6].copy()
    XO, PhiO = N.prop_stm(xot, t)
    for a in (0.0, 1e-9, 1e-8):
        for b in (0.0, 1e-2):
            for cut in (0.0, 3600.0):
                Pl, pb = kf13(XO, PhiO, 1e-2, 1e-5, a, b, cut)
                m = N.metrics(Pl, xi, ti, Tp, x1)
                sax = np.sqrt(np.diag(Pl)); 
                print(json.dumps(dict(tau_h=tau_h, a=a, bias_m=b * 1e3, cut_h=cut / 3600, sig_bias_post_m=round(np.sqrt(pb) * 1e3, 2),
                    ser0_axis_km=round(float(np.sqrt(np.mean(sax[:3] ** 2))), 4), sev0_axis_kms=round(float(np.sqrt(np.mean(sax[3:] ** 2))), 7), **m)), flush=True)
