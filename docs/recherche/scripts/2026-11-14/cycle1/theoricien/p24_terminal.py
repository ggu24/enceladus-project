"""Critique P24 : la trajectoire de freinage change-t-elle la connaissance terminale ? Jouet LinCov sur les nominales du Reviewer
(nominal.pkl t_b=1800 s, nominal_tb2100.pkl t_b=2100 s ; X en km dans le repere du site). Dynamique double integrateur (poussee connue),
bruit d'acceleration blanc q [SUPPOSE], TRN : position 3D de bruit k * distance oblique (k = 5 mrad : '< 25 m a 5 km', Orbilander via nav_scenarios.md),
active sous 30 km, 1 Hz ; altimetre (option) : bruit 1 % de h le long de la verticale. Sortie : sigma pos / vel aux 4 derniers noeuds."""
import pickle, sys, numpy as np
R = 252.1; c = np.r_[0, 0, -R]
def run(f, k=5e-3, q=1e-4, alt=False, hmax=30.0, dt=1.0):
    d = pickle.load(open(f, 'rb')); t, X = d['t'], d['X']
    tt = np.arange(t[0], t[-1] + 1e-9, dt)
    P_ = np.interp(tt, t, X[:, 0]), np.interp(tt, t, X[:, 1]), np.interp(tt, t, X[:, 2])
    r = np.c_[P_]; h = np.linalg.norm(r - c, axis=1) - R
    P = np.diag(np.r_[[1.5 ** 2] * 3, [1.5e-3 ** 2] * 3])   # B a l'allumage, km, km/s
    F = np.eye(6); F[:3, 3:] = dt * np.eye(3); qa = q * 1e-3
    Q = np.block([[qa**2*dt**3/3*np.eye(3), qa**2*dt**2/2*np.eye(3)], [qa**2*dt**2/2*np.eye(3), qa**2*dt*np.eye(3)]])
    out = {}; tn = list(t[-4:])
    for i, ti in enumerate(tt):
        if i: P = F @ P @ F.T + Q
        if h[i] < hmax:
            s = max(k * max(h[i], 0.01), 1e-3)     # >= 1 m
            H = np.c_[np.eye(3), np.zeros((3, 3))]; Rm = s ** 2 * np.eye(3)
            if alt:
                u = (r[i] - c) / np.linalg.norm(r[i] - c); H = np.r_[H, np.r_[u, 0, 0, 0][None]]; Rm = np.diag(np.r_[[s ** 2] * 3, (0.01 * max(h[i], 0.01)) ** 2])
            K = P @ H.T @ np.linalg.inv(H @ P @ H.T + Rm); P = (np.eye(6) - K @ H) @ P
        for j, tj in enumerate(tn):
            if abs(ti - tj) < dt / 2: out[j] = (round(float(h[i]) * 1e3, 1), round(np.sqrt(np.trace(P[:3, :3])) * 1e3, 2), round(np.sqrt(np.trace(P[3:, 3:])) * 1e3, 4))
    t30 = tt[np.argmax(h < hmax)]
    return dict(file=f.split('/')[-1], k=k, q=q, alt=alt, t_below30km_s=round(t[-1] - t30), last4_nodes_h_m_sigr_m_sigv_ms=[out.get(j) for j in range(4)])
REV = sys.argv[1]
for f in ('nominal.pkl', 'nominal_tb2100.pkl'):
    for k in (5e-3, 1e-3):
        for q in (1e-4, 1e-3):
            for alt in (False, True):
                print(run(REV + '/' + f, k, q, alt))
