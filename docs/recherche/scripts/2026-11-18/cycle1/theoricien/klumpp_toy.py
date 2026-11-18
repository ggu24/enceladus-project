"""Theoricien 18 nov. cycle1 : jouet plan 2-corps (Encelade spherique, pas de Saturne) de la loi de Klumpp (eq. 7 + t_go par la cubique en jerk eq. 12)
avec routine de manette : saturation a (1-beta)Tmax tant que demande > eta_sat*(1-beta)Tmax, hysteresis +0.05. Etat initial = allumage du nominal L2
(h=38.7 km, v_h=190 m/s, v_z=-88.5 m/s, m=2994.6 kg, P63_THEORIE s1). Reperes : x portee vers le site (site en x=0), z altitude. Cible : porte
(x=0, z=30 m, v=(0,-0.5) m/s), A_TG = poussee eta_f inclinee de theta_f (freinant) + gravite. Bouton de ciblage : portee initiale x0 (Klumpp Fig.22),
reglee par bisection pour que la reprise de manette ait lieu t_rec avant la fin. Usage : python klumpp_toy.py"""
import numpy as np, json, sys
H0, V0, VZ0, M0 = 2227.0, 82.6, 0.0, 2870.0   # noeud 26 du nominal convexe L2 (t_go = 630 s)
R = 252.1e3; g0 = 0.1135; GM = g0 * R**2; ve = 370 * 9.80665; Tm = 0.1378 * ve; beta = 0.03; Fav = (1 - beta) * Tm
def grav(p):
    q = p + np.r_[0, R]; return -GM * q / np.linalg.norm(q)**3
def run(x0, eta_sat, eta_f, th_f, KJ=0.0, dt=0.5, mf=2785.0, tmax=2600, verbose=False):
    ph = abs(x0) / R; p = np.r_[-(R + H0) * np.sin(ph), (R + H0) * np.cos(ph) - R]   # x0 = portee le long de la surface (arc), conversion exacte au repere plan du site
    v = V0 * np.r_[np.cos(ph), np.sin(ph)] + VZ0 * np.r_[-np.sin(ph), np.cos(ph)]; m = M0
    # cible
    RT = np.r_[0, 30.0]; VT = np.r_[0, -0.5]; th = np.radians(th_f); af = eta_f * Fav / mf
    AT = af * np.r_[-np.sin(th), np.cos(th)] + grav(RT)
    JZ = -KJ * eta_f * Fav * eta_f * Fav / ve * np.sin(th) / mf**2     # jerk de portee (signe : decel qui croit)
    T = -2 * abs(x0) / V0; sat = True; t = 0.0; trec = None; fuel = 0.0; hmin = 1e9; nsw = 0
    while t < tmax:
        # Newton sur la cubique (eq.12, composante portee) depuis T precedent
        for _ in range(20):
            f = JZ * T**3 + 6 * AT[0] * T**2 + (18 * VT[0] + 6 * v[0]) * T + 24 * (RT[0] - p[0])
            df = 3 * JZ * T**2 + 12 * AT[0] * T + 18 * VT[0] + 6 * v[0]
            if abs(df) < 1e-12: break
            dT = -f / df; T += dT
            if abs(dT) < abs(T) / 128: break
        if T > -8.0: break                                        # fin de la phase de guidage (singularite en T=0)
        A = 12 * (RT - p) / T**2 + 6 * (VT + v) / T + AT
        F = m * (A - grav(p)); dem = np.linalg.norm(F) / Fav
        if sat and dem < eta_sat: sat = False; nsw += 1; trec = -T if trec is None else trec
        elif (not sat) and dem > min(1.0, eta_sat + 0.05): sat = True; nsw += 1
        Fm = Fav if sat else np.clip(np.linalg.norm(F), 0.05 * Fav, Fav)
        a = Fm / m * F / np.linalg.norm(F) + grav(p)
        v = v + a * dt; p = p + v * dt; dm = Fm / ve * dt; m -= dm; fuel += dm; t += dt; T += dt
        alt = np.linalg.norm(p + np.r_[0, R]) - R; hmin = min(hmin, alt)
        if alt < 0: break
    return dict(x0=x0, fuel=round(fuel, 2), t=t, trec=trec, nsw=nsw, pf=[round(c, 1) for c in p], vf=[round(c, 2) for c in v], hmin=round(hmin, 1), Tend=round(T, 1))
if __name__ == '__main__':
    kw = dict(a.split('=') for a in sys.argv[1:])
    for x0 in [float(c) for c in kw.get('x0s', '-150e3,-200e3,-250e3,-300e3').split(',')]:
        print(json.dumps(run(x0, float(kw.get('es', 0.92)), float(kw.get('ef', 0.85)), float(kw.get('th', 25)))))
