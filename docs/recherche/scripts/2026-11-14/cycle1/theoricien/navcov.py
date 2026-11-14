"""Cycle 1 (14 nov.), Theoricien : la connaissance d'etat a l'allumage depend-elle de la trajectoire ?
Filtre de Kalman lineaire (covariance seulement) le long de l'arc balistique post-DOI -> allumage, CR3BP du repo
(EnceladusDescent saturn='exact', coordonnees du repere du site, km, km/s). STM par equations variationnelles (model.jac_x).
Chaine S1 (DOI ciblee h_p au-dessus du pole) = seq_tf_libre.Chain (copie locale). Repo non modifie.
Mesures : OPT = direction lander -> centre d'Encelade (2 angles, sigma_theta), option LIMB = distance par rayon apparent ;
          RF = distance + vitesse radiale vers l'orbiteur reste sur l'orbite de Boone (etat orbiteur estime conjointement, a priori).
Sorties par cas : sigma pos/vel (norme 3D, 1 sigma), sigma radial (altitude) a l'allumage, sigma d'altitude et d'instant au periapse predit.
Usage : python navcov.py "NRHO L2" > out_L2.jsonl
"""
import sys, json, time, numpy as np
import os; sys.path.insert(0, '/home/claude/enceladus-project'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scipy.integrate import solve_ivp
import seq_tf_libre as S
A = S.A; model = A.model
W0 = np.zeros(4)

def rhs(t, y):
    x = np.r_[y[:6], 0.0]; Ph = y[6:].reshape(6, 6)
    J = model.jac_x(x)[:6, :6]
    return np.r_[model.f(x, W0)[:6], (J @ Ph).ravel()]

def prop_stm(x6, tgrid):
    y0 = np.r_[x6, np.eye(6).ravel()]
    sol = solve_ivp(rhs, (tgrid[0], tgrid[-1]), y0, t_eval=tgrid, method='DOP853', rtol=1e-11, atol=1e-13)
    Y = sol.y.T
    return Y[:, :6], Y[:, 6:].reshape(-1, 6, 6)

def kf(t, XL, PhiL, XO, PhiO, sens, P0L, P0O, qa, tcm=None, sig_exec=0.0):
    """Filtre de Kalman discret 12 etats (lander, orbiteur). Transition k->k+1 : Phi(t_{k+1}) Phi(t_k)^-1."""
    R = model.R / A.L; c = np.r_[0, 0, -R]
    P = np.diag(np.r_[P0L, P0O]); nm = 0
    for k in range(len(t)):
        if k > 0:
            dt = t[k] - t[k - 1]
            FL = PhiL[k] @ np.linalg.inv(PhiL[k - 1]); FO = PhiO[k] @ np.linalg.inv(PhiO[k - 1])
            F = np.zeros((12, 12)); F[:6, :6] = FL; F[6:, 6:] = FO
            Q = np.zeros((12, 12))
            for o in (0, 6):   # acceleration blanche non modelisee, densite qa^2 [km^2/s^3]
                Q[o:o+3, o:o+3] += qa ** 2 * dt ** 3 / 3 * np.eye(3); Q[o:o+3, o+3:o+6] += qa ** 2 * dt ** 2 / 2 * np.eye(3)
                Q[o+3:o+6, o:o+3] += qa ** 2 * dt ** 2 / 2 * np.eye(3); Q[o+3:o+6, o+3:o+6] += qa ** 2 * dt * np.eye(3)
            P = F @ P @ F.T + Q
            if tcm is not None and t[k - 1] < tcm <= t[k]:
                P[3:6, 3:6] += sig_exec ** 2 * np.eye(3)   # erreur d'execution de la TCM (non mesuree)
        if not sens.get('on_k', lambda k: True)(k): continue
        Hs, Rs = [], []
        r = XL[k, :3]; d = c - r; rho = np.linalg.norm(d); u = d / rho
        if 'opt' in sens:
            Hr = -(np.eye(3) - np.outer(u, u)) / rho          # d u / d r
            # 3 lignes de rang 2 : on projette sur 2 axes orthogonaux a u
            e1 = np.cross(u, [1, 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
            for e in (e1, e2):
                h = np.zeros(12); h[:3] = e @ Hr; Hs.append(h); Rs.append(sens['opt'] ** 2)
        if 'limb' in sens:   # distance via rayon angulaire apparent alpha = asin(R/rho), sigma_alpha = sens['limb']
            h = np.zeros(12); h[:3] = -u
            Hs.append(h); Rs.append((rho * np.sqrt(rho ** 2 - R ** 2) / R * sens['limb']) ** 2)
        if 'rf' in sens and np.linalg.norm(XL[k, :3] - XO[k, :3]) > 1e-6:   # pas de mesure a t=0 (lander = orbiteur)
            dr = XL[k, :3] - XO[k, :3]; dv = XL[k, 3:6] - XO[k, 3:6]; rr = np.linalg.norm(dr); e = dr / rr
            de = (dv - e * (e @ dv)) / rr
            Hs.append(np.r_[e, 0, 0, 0, -e, 0, 0, 0]); Rs.append(sens['rf'][0] ** 2)
            Hs.append(np.r_[de, e, -de, -e]); Rs.append(sens['rf'][1] ** 2)
        if Hs:
            H = np.array(Hs); Rm = np.diag(Rs)
            Sm = H @ P @ H.T + Rm; K = P @ H.T @ np.linalg.inv(Sm)
            IKH = np.eye(12) - K @ H; P = IKH @ P @ IKH.T + K @ Rm @ K.T; nm += 1
    return P[:6, :6], nm

_JC = {}
def metrics(Pl, xi, ti, Tp, x1):
    """sigma 3D pos/vel, sigma radial a l'allumage, sigma altitude et instant au periapse predit (application balistique)."""
    R = model.R / A.L; c = np.r_[0, 0, -R]
    sp = np.sqrt(np.trace(Pl[:3, :3])) * 1e3; sv = np.sqrt(np.trace(Pl[3:, 3:])) * 1e3
    ur = (xi[:3] - c) / np.linalg.norm(xi[:3] - c); uv = xi[3:6] / np.linalg.norm(xi[3:6])
    sh = np.sqrt(ur @ Pl[:3, :3] @ ur) * 1e3; sat = np.sqrt(uv @ Pl[:3, :3] @ uv) * 1e3
    # application vers le periapse predit : (h_p, t_p) en fonction de l'etat a ti, par differences finies
    def hp_tp(x6):
        tt = np.linspace(ti, Tp + 600, 1201)
        sol = solve_ivp(lambda s, y: model.f(np.r_[y, 0.0], W0)[:6], (tt[0], tt[-1]), x6, t_eval=tt, method='DOP853', rtol=1e-11, atol=1e-13)
        d = np.linalg.norm(sol.y[:3].T - c, axis=1); i = np.argmin(d); i = min(max(i, 1), len(tt) - 2)
        a, b, cc = d[i - 1], d[i], d[i + 1]; den = a - 2 * b + cc; off = 0.5 * (a - cc) / den if den != 0 else 0.0
        return np.r_[b - 0.25 * (a - cc) * off - R, tt[i] + off * (tt[1] - tt[0])]
    key = (round(ti, 3), round(Tp, 3))
    if key not in _JC:
      f0 = hp_tp(xi[:6]); J = np.zeros((2, 6))
      for j, hstep in enumerate([1e-3] * 3 + [1e-6] * 3):
        e = np.zeros(6); e[j] = hstep; J[:, j] = (hp_tp(xi[:6] + e) - hp_tp(xi[:6] - e)) / (2 * hstep)
      _JC[key] = (f0, J)
    f0, J = _JC[key]
    Pp = J @ Pl @ J.T
    return dict(sig_r_m=round(sp, 1), sig_v_cms=round(sv * 100, 2), sig_h_ign_m=round(sh, 1), sig_along_ign_m=round(sat, 1),
                sig_hp_m=round(np.sqrt(Pp[0, 0]) * 1e3, 1), sig_tp_s=round(np.sqrt(Pp[1, 1]), 2), hp_pred_km=round(f0[0], 3))

if __name__ == '__main__':
    name = sys.argv[1]; which = sys.argv[2] if len(sys.argv) > 2 else 'all'
    ch = S.Chain(name); xo0 = ch.x0[:6].copy()
    P0L = np.r_[[1.5 ** 2] * 3, [5e-5 ** 2] * 3]      # scenario B a l'apoapse (nav_scenarios.md, rf_cov.py l.103)
    P0O = np.r_[[0.3 ** 2] * 3, [6e-5 ** 2] * 3]      # orbiteur 300 m / 6 cm/s par axe (nav_scenarios.md l.42)
    SENS = {'none': {}, 'opt1mrad': {'opt': 1e-3}, 'opt0.1mrad': {'opt': 1e-4},
            'opt1+limb': {'opt': 1e-3, 'limb': 1e-3}, 'rf10m_1cms': {'rf': (1e-2, 1e-5)}, 'rf1m_1mms': {'rf': (1e-3, 1e-6)}}
    for hp in (2.0, 5.0):
        tic = time.time(); x1, info = ch.deorbit(hp); Tp = info['T_peri']; tdeorb = time.time() - tic
        for tlead in (600.0, 990.0, 1500.0, 2500.0, 4000.0):
            ti = Tp - tlead
            for cad in (60.0, 600.0):
                t = np.r_[np.arange(0.0, ti, cad), ti]
                tic = time.time(); XL, PhiL = prop_stm(x1[:6], t); XO, PhiO = prop_stm(xo0, t); tstm = time.time() - tic
                xi = np.r_[XL[-1], x1[6]]
                for sn, sens in SENS.items():
                    if which != 'all' and sn not in which.split(','): continue
                    for qa in (0.0, 1e-11, 1e-9):    # densite spectrale d'acceleration [km/s^2/sqrt(Hz)] : 0 ; 1e-8 m/s^2/rtHz ; 1e-6 m/s^2/rtHz [SUPPOSE]
                        for tcm in ((None, 0.0), (ti - 3600.0, 5e-6), (ti / 2, 5e-6)):
                            if sn not in ('opt1mrad', 'rf10m_1cms') and tcm[0] is not None: continue
                            tic = time.time()
                            Pl, nm = kf(t, XL, PhiL, XO, PhiO, sens, P0L, P0O, qa, *tcm)
                            tkf = time.time() - tic; tic = time.time()
                            m = metrics(Pl, xi, ti, Tp, x1)
                            row = dict(orbit=name, hp=hp, t_lead=tlead, t_ign_h=round(ti / 3600, 3), cad=cad, sens=sn, qa=qa,
                                       tcm=None if tcm[0] is None else round((ti - tcm[0]) / 3600, 2), nmeas=nm, **m,
                                       cpu_stm=round(tstm, 2), cpu_kf=round(tkf, 3), cpu_metrics=round(time.time() - tic, 2), cpu_deorbit=round(tdeorb, 1))
                            print(json.dumps(row), flush=True)
