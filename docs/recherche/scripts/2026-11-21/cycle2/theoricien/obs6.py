"""Jouet lineaire : observabilite de (b_s, b_v, delta) dans l'EKF du freinage (Theoricien, 21 nov. c1).
Etats (13) : dr(3), dv(3), b_s(3, site), b_v(3, repere poussee : e1 transverse dans le plan, e2 = normale n, e3 = poussee), delta.
Repere site : x = horizontal (plan du freinage), y = n (hors plan), z = radial.
Profils : theta(j) et a(j) = ||u|| (m/s^2) de DIAG_S4.txt (graine 2017), h(j) du champ trace de B1.jsonl (graine 2010) ; interpoles.
Hypotheses [SUPPOSE] : poussee dans un plan (phi0 = 25 deg au-dessus de l'horizontale au noeud 4), roulis nul autour de la poussee,
gravite d'Encelade a gradient constant (r = 252 km), canal 'poussee' = IMU vs commande (bruit SIGA), bruit non correle a la VRW.
Usage : python obs6.py"""
import numpy as np
from scipy.linalg import expm
ug = 9.80665e-6; dt = 45.0; MU = 7.211e9; RE = 252.1e3
J = np.arange(0, 39)
jt = [4, 8, 12, 16, 20, 24, 28, 32, 36, 38]
th = np.interp(J, jt, [0, 11.7, 15.1, 20.6, 23.7, 28.1, 32.8, 43.1, 65.1, 65.2])          # deg, DIAG_S4 graine 2017
aa = np.interp(J, [3, 4, 8, 12, 16, 20, 24, 28, 32, 36, 38], [0, 0.0199, 0.161, 0.1643, 0.1661, 0.1675, 0.169, 0.1714, 0.1732, 0.1748, 0.1755]); aa[J < 4] = 0.0
hh = np.interp(J, jt, [26388, 17564, 11632, 8171, 6316, 5067, 3716, 2000, 667, 261], left=None); hh[J < 4] = 26388 + (4 - J[J < 4]) * 2500.0  # [SUPPOSE] au-dessus de j=4
AB = np.where(J >= 4, np.interp(J, [4, 38], [0.160, 0.1755]), 0.0)   # [SUPPOSE] profil bang : plein regime des le noeud 4, ||u|| croit par la baisse de masse seule
SIGA = np.sqrt(2.5e-7 / 45.0); QA = 2.5e-7; QB = 1e-12
G = MU / RE ** 3 * (3 * np.diag([0, 0, 1.0]) - np.eye(3))
n = np.array([0, 1.0, 0])

def frame(j, phi0=25.0, psi_amp=0.0):
    ph = np.radians(phi0 + th[j]); ps = np.radians(psi_amp * np.sin(np.pi * j / 38.0))
    u = np.array([-np.cos(ph) * np.cos(ps), np.sin(ps), np.sin(ph) * np.cos(ps)]); u /= np.linalg.norm(u)
    e1 = np.cross(n, u); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    return np.c_[e1, e2, u], u

def run(bang=False, sthr=0.0, rot=True, psi=0.0, nav=True, thr=True, coast=False, prior=True, Q=True, dimu=1, sbs=100, sbv=100, sd=0.01, ret_info=False, sbvt=None):
    NX = 13; R0, u0 = frame(4, psi_amp=psi)
    A_ = AB if bang else aa
    P = np.diag([491.1 ** 2] * 3 + [0.2291 ** 2] * 3 + [(sbs * ug) ** 2] * 3 + [((sbv if sbvt is None else sbvt) * ug) ** 2] * 2 + [(sbv * ug) ** 2] + [sd ** 2]) if prior else np.eye(NX) * 1e30
    Inf = np.zeros((NX, NX)); Phi_tot = np.eye(NX); out = {}
    for j in J:
        Rj, uj = frame(j, psi_amp=psi) if rot else (R0, u0)
        if j < 4: Rj, uj = R0, u0                       # avant allumage : attitude d'allumage tenue
        # --- mesures au noeud j ---
        Hs, Rs = [], []
        if nav and hh[j] < 20e3:
            hrow = np.zeros(NX); hrow[2] = 1; Hs.append(hrow); Rs.append((1 + 0.01 * hh[j]) ** 2)
        if nav and hh[j] < 5e3:
            for k in range(3):
                hrow = np.zeros(NX); hrow[k] = 1; Hs.append(hrow); Rs.append(20.0 ** 2)
        if thr and A_[j] > 0.01 * 0.167:
            hrow = np.zeros(NX); hrow[6:9] = -uj; hrow[9:12] = -(Rj.T @ uj); hrow[12] = A_[j]; Hs.append(hrow); Rs.append(SIGA ** 2 + (sthr * A_[j]) ** 2)
        if coast and j < 4:                              # IMU en vol balistique : mesure directe b_s + R0 b_v (si biais present moteur eteint)
            for k in range(3):
                hrow = np.zeros(NX); hrow[6 + k] = 1; hrow[9:12] = R0[k]; Hs.append(hrow); Rs.append(SIGA ** 2)
        if Hs:
            H = np.array(Hs); Rm = np.diag(Rs)
            Inf += Phi_tot.T @ H.T @ np.linalg.solve(Rm, H @ Phi_tot)
            if ret_info: pass
            else:
              S = H @ P @ H.T + Rm; K = P @ H.T @ np.linalg.inv(S); I_ = np.eye(NX) - K @ H; P = I_ @ P @ I_.T + K @ Rm @ K.T
        out[j] = P.copy()
        # --- propagation [t_j, t_j+1] ---
        F = np.zeros((NX, NX)); F[:3, 3:6] = np.eye(3); F[3:6, :3] = G; F[3:6, 6:9] = -np.eye(3); F[3:6, 9:12] = -Rj
        if dimu == 0: F[3:6, 12] = -A_[j] * uj        # l'EKF propage la poussee commandee : delta entre dans la navigation
        Ph = expm(F * dt); Qd = np.zeros((NX, NX))
        if Q: Qd[3:6, 3:6] = QA * dt * np.eye(3); Qd[6:12, 6:12] = QB * dt * np.eye(6)
        P = Ph @ P @ Ph.T + Qd; Phi_tot = Ph @ Phi_tot
    if ret_info: return Inf
    return out

def rank(Inf):
    s = np.linalg.svd(Inf / np.max(np.abs(np.diag(Inf))), compute_uv=False)   # normalisation grossiere
    D = np.sqrt(np.maximum(np.diag(Inf), 1e-300)); Ns = Inf / np.outer(D, D)
    s2 = np.linalg.svd(Ns, compute_uv=False); return int(np.sum(s2 > 1e-9 * s2[0])), s2[-3:]

def nullvec(Inf, labels):
    D = np.sqrt(np.maximum(np.diag(Inf), 1e-300)); Ns = Inf / np.outer(D, D); w, V = np.linalg.eigh(Ns)
    v = V[:, 0] / D; v /= np.max(np.abs(v))
    return ' '.join(f'{l}:{x:+.2f}' for l, x in zip(labels, v) if abs(x) > 0.05), w[0] / w[-1]

L = ['rx', 'ry', 'rz', 'vx', 'vy', 'vz', 'bsx', 'bsy', 'bsz', 'bv1', 'bv2', 'bv3', 'd']
print('=== Rang du Gramien d\'information (sans prior, Q = 0), 13 etats ===')
for name, kw in [('plan (rotation 65 deg dans le plan)', dict(rot=True)),
                 ('sans rotation (theta = 0)', dict(rot=False)),
                 ('rotation + excursion hors plan 10 deg', dict(rot=True, psi=10.0)),
                 ('plan, canal poussee seul (pas de TRN/altimetre)', dict(rot=True, nav=False)),
                 ('plan, navigation seule (pas de canal poussee)', dict(rot=True, thr=False)),
                 ('plan + calibration balistique (noeuds 0-3)', dict(rot=True, coast=True))]:
    Inf = run(prior=False, Q=False, ret_info=True, **kw); r, s = rank(Inf); nv, c = nullvec(Inf, L)
    print(f'{name:52s} rang {r:2d}/13 | dir. la moins observable : {nv} (val.p. rel. {c:.1e})')
print()
print('=== Ecarts-types a posteriori (prior r 491 m, v 0,23 m/s, b_s 100 ug, b_v 100 ug, delta 1 %; Q de l\'EKF) ===')
def tab(title, **kw):
    out = run(**kw); print(title)
    print('   j    h(km) |  s(bs_x) s(bs_y) s(bs_z) | s(bv1) s(bv2) s(bv3)  [ug] | s(delta) %  | corr(bv3,delta)')
    for j in [8, 12, 16, 20, 24, 28, 32, 36, 38]:
        P = out[j]; s = np.sqrt(np.diag(P)); c = P[11, 12] / (s[11] * s[12])
        print(f'  {j:2d}  {hh[j]/1e3:6.2f}  | {s[6]/ug:7.1f} {s[7]/ug:7.1f} {s[8]/ug:7.1f} | {s[9]/ug:6.1f} {s[10]/ug:6.1f} {s[11]/ug:6.1f}       | {100*s[12]:7.3f}     | {c:+.2f}')
tab('[A] reference : 6 etats de biais + delta, plan, tous canaux', rot=True)
tab('[B] meme chose, pas de rotation (theta = 0)', rot=False)
tab('[C] plan + calibration balistique 4 noeuds (biais present moteur eteint)', rot=True, coast=True)
tab('[D] plan, prior b_v 300 ug', rot=True, sbv=300)
tab('[E] plan, prior b_v 300 ug + calibration balistique', rot=True, sbv=300, coast=True)
tab('[F] plan, dimu = 0 (EKF propage la poussee commandee)', rot=True, dimu=0)

print()
print('=== Profil bang (pas de rampe de poussee 4-8) ===')
for name, kw in [('bang, tous canaux', dict(bang=True)), ('bang, canal poussee seul', dict(bang=True, nav=False)),
                 ('bang, sans rotation', dict(bang=True, rot=False))]:
    Inf = run(prior=False, Q=False, ret_info=True, **kw); r, s_ = rank(Inf); nv, c = nullvec(Inf, L)
    print(f'{name:52s} rang {r:2d}/13 | dir. la moins observable : {nv} (val.p. rel. {c:.1e})')
tab('[G] bang, plan, tous canaux', bang=True)
tab('[H] bang + bruit de poussee 0,1 % de ||u|| dans le canal poussee', bang=True, sthr=1e-3)
tab('[I] bang, canal poussee seul + priors (pas de TRN/altimetre)', bang=True, nav=False)
tab('[J] bang, prior b_v 300 ug', bang=True, sbv=300)
tab('[K] bang, prior b_v 300 ug + calibration balistique', bang=True, sbv=300, coast=True)
tab('[L] bang, sans rotation', bang=True, rot=False)
