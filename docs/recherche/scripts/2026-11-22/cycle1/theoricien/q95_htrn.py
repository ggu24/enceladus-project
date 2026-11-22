"""Q95 (Theoricien, 22 nov. c1) : sigma_delta au noeud 16 selon l'altitude de debut de TRN, jouet lineaire derive de
scripts/2026-11-21/cycle1/theoricien/obs6.py (memes profils theta, ||u||, h ; memes SIGA, QA, QB, gravite).
Changements : sigma TRN = max(strn, ptrn*h) avec strn=20 m, ptrn=0.005 (config C, run_mc.sh:6) ; htrn parametre ;
modele 'confirmatoire' : biais vrai fixe dans le site (sb = 100 ug), etats dr, dv, b_s, delta (10) ;
modele 'strapdown axial' : + b_par (11 etats, colonne -u, present moteur allume).
Deux estimateurs : (J) filtre conjoint optimal ; (S) 'separe' : l'EKF n'utilise que la navigation (pas le canal poussee),
et delta_hat = 1 - <a_mes - b_hat, u>/|u|^2 => erreur = u^T(b - b_hat)/|u| (+ b_par/|u|) ; sigma_S(j) = sigma(u_j^T e_b(j))/|u_j|
(borne basse de l'erreur instantanee du code, RLS a gain >= 0,3 ~ moyenne des 3-4 derniers noeuds [SUPPOSE]).
Profil bang [SUPPOSE] comme [G] de obs6. Usage : nice -n 19 python q95_htrn.py"""
import numpy as np
from scipy.linalg import expm
ug = 9.80665e-6; dt = 45.0; MU = 7.211e9; RE = 252.1e3
J = np.arange(0, 39); jt = [4, 8, 12, 16, 20, 24, 28, 32, 36, 38]
th = np.interp(J, jt, [0, 11.7, 15.1, 20.6, 23.7, 28.1, 32.8, 43.1, 65.1, 65.2])
hh = np.interp(J, jt, [26388, 17564, 11632, 8171, 6316, 5067, 3716, 2000, 667, 261]); hh[J < 4] = 26388 + (4 - J[J < 4]) * 2500.0
AB = np.where(J >= 4, np.interp(J, [4, 38], [0.160, 0.1755]), 0.0)
SIGA = np.sqrt(2.5e-7 / 45.0); QA = 2.5e-7; QB = 1e-12
G = MU / RE ** 3 * (3 * np.diag([0, 0, 1.0]) - np.eye(3))
def uvec(j):
    ph = np.radians(25.0 + th[j]); return np.array([-np.cos(ph), 0.0, np.sin(ph)])
def run(htrn_km, axial=False, sbs=100, sbp=100, sd=0.01, strn=20.0, ptrn=0.005, thr=True, sigr0=491.1, sigv0=0.2291, halt=20e3):
    NX = 11 if axial else 10
    P = np.diag([sigr0**2]*3 + [sigv0**2]*3 + [(sbs*ug)**2]*3 + ([(sbp*ug)**2] if axial else []) + [sd**2])
    iD = NX - 1; out = {}
    for j in J:
        uj = uvec(max(j, 4)); a = AB[j]; Hs, Rs = [], []
        if hh[j] < halt: r = np.zeros(NX); r[2] = 1; Hs.append(r); Rs.append((1 + 0.01*hh[j])**2)
        if hh[j] < htrn_km*1e3:
            s = max(strn, ptrn*hh[j])
            for k in range(3): r = np.zeros(NX); r[k] = 1; Hs.append(r); Rs.append(s**2)
        if thr and a > 0.01*0.167:
            r = np.zeros(NX); r[6:9] = -uj
            if axial: r[9] = -1.0
            r[iD] = a; Hs.append(r); Rs.append(SIGA**2)
        if Hs:
            H = np.array(Hs); Rm = np.diag(Rs); S = H@P@H.T + Rm; K = P@H.T@np.linalg.inv(S); I_ = np.eye(NX) - K@H; P = I_@P@I_.T + K@Rm@K.T
        out[j] = P.copy()
        F = np.zeros((NX, NX)); F[:3, 3:6] = np.eye(3); F[3:6, :3] = G; F[3:6, 6:9] = -np.eye(3)
        if axial and a > 0: F[3:6, 9] = -uj
        Ph = expm(F*dt); Qd = np.zeros((NX, NX)); Qd[3:6, 3:6] = QA*dt*np.eye(3); Qd[6:9, 6:9] = QB*dt*np.eye(3)
        P = Ph@P@Ph.T + Qd
    return out
def sig_sep(out, j, axial):
    u = uvec(max(j, 4)); c = np.zeros(out[j].shape[0]); c[6:9] = u
    if axial: c[9] = 1.0
    return np.sqrt(c@out[j]@c)/AB[j]
print('h(j) km :', ' '.join(f'j{j}:{hh[j]/1e3:.1f}' for j in (0, 2, 3, 4, 8, 12, 16, 20, 24, 28)))
print('sigma TRN (m) a 30/20/10/5 km :', [max(20, 0.005*h) for h in (30e3, 20e3, 10e3, 5e3)])
for axial in (False, True):
    print(f"\n=== modele {'strapdown axial (b_s + b_par, 11 etats)' if axial else 'confirmatoire (b_s fixe site, 10 etats)'} ; prior b 100 ug, delta 1 % ===")
    print(' htrn | (J) s_delta j12 j16 j20 j24 j28 [%] | (S) nav seule -> s(u^T e_b)/|u| j12 j16 j20 j24 [%] | corr(u^T b, delta) j16 (J)')
    for htrn in (5, 10, 20, 30):
        oJ = run(htrn, axial); oN = run(htrn, axial, thr=False)
        sJ = [100*np.sqrt(oJ[j][-1, -1]) for j in (12, 16, 20, 24, 28)]
        sS = [100*sig_sep(oN, j, axial) for j in (12, 16, 20, 24)]
        P = oJ[16]; u = uvec(16); c = np.zeros(P.shape[0]); c[6:9] = u
        if axial: c[9] = 1
        cor = (c@P[:, -1])/np.sqrt((c@P@c)*P[-1, -1])
        print(f'  {htrn:3d} | ' + ' '.join(f'{x:5.2f}' for x in sJ) + '   | ' + ' '.join(f'{x:5.2f}' for x in sS) + f'   | {cor:+.2f}')
print('\n=== sensibilite (modele confirmatoire, htrn=30) : prior delta (sigma_delta,0) 0,16 / 0,5 / 3 % -> (J) s_delta j16 ===')
for sd in (0.0016, 0.005, 0.03):
    print(f'  sd0={100*sd:.2f} % : htrn 30 -> {100*np.sqrt(run(30, sd=sd)[16][-1,-1]):.3f} %, htrn 5 -> {100*np.sqrt(run(5, sd=sd)[16][-1,-1]):.3f} %')
print('\n=== sensibilite : TRN sans terme en h (ptrn=0, sigma 20 m) ===')
for htrn in (5, 30):
    o = run(htrn, ptrn=0.0); oN = run(htrn, ptrn=0.0, thr=False)
    print(f'  htrn {htrn} : (J) j16 {100*np.sqrt(o[16][-1,-1]):.3f} % ; (S) j16 {100*sig_sep(oN,16,False):.3f} %')
