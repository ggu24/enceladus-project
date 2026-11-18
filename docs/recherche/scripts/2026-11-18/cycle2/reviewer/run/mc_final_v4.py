"""[Ingenieur, nuit du 17 nov. 2026, cycle 3] mc_final_v4.py = mc_final_v3.py (cycle 2, avec option nuw) +
  - nuwk=1 (nuc=1.5) : poids de nu par intervalle conforme a la Prop. 6 (lemme_P25_v3.md 4.6), lambda_k = lambda max(1, c w_G (tau_k S_xv/S_xr + 1)),
    dans le sous-probleme ET dans le merite Jnl du SCvx initial (mc_term_TR.py, nu_weights) ; defaut nuwk=0 : code identique ;
  - einfo=1 : statut de P_36 et P_38 resolus avec nu = 0 (cles E36, E38 de la sortie) ; aucun effet sur la trajectoire.
[Ingenieur, nuit du 17 nov. 2026, cycle 1] SCRIPT MC UNIQUE (mc_final.py) = fusion de
  - 2026-11-16/cycle4/reviewer/mc_ekf.py   (filet fb38=1..5, fbth ; defaut fb38=0)
  - 2026-11-16/cycle4/theoricien/mc_ekf.py (EKF 12 etats a biais de carte ebias=1, qm, ebs, ebsz ; defaut ebias=0)
  appliquee comme le diff (cycle3/reviewer/mc_ekf.py -> cycle4/theoricien/mc_ekf.py) sur la version Reviewer cycle 4.
  Importe mc_term_TR.py et seq.py LOCAUX (meme dossier). Nominal : homotopie par defaut (homot=1), TargetingError si l'erreur
  au periapse > tgtol (1 m) ; cache pickle nominal_<orb>[_seqtarget].pkl dans ce dossier (nomcache= pour un autre chemin).
  ATTENTION reproductibilite : les MC L2 du 16 nov. utilisaient seq.target (homot=0) ; rejouer avec homot=0 (cf. REPRO.txt).
Historique : Reviewer, nuit du 15 nov. 2026, cycle 1 : cas principal (NRHO L2, ENCORE, scen. B, porte 50 m, regle TR kappa) avec
NAVIGATION PAR FILTRE en boucle a la place du Gauss-Markov prescrit de mc_term_TR.py (importe tel quel pour sub/scvx/step_dense/terminal).
nav=gm  : modele prescrit d'origine (pour rejouer les graines du 14 avec traces).
nav=ekf : EKF a etat d'erreur (9 etats, repere du site, SI) : dr, dv, biais accelerometre b.
  - Allumage : erreur d'estime tiree de la covariance du filtre RF (tau_bias.py, tau=0, a=1e-8 km/s^2, biais 10 m, RF continu :
    0,491 km / 0,229 m/s par axe) [diagonale : correlations du filtre RF NON reprises, SUPPOSE].
  - Mecanisation inertielle : l'estime est propage NON LINEAIREMENT dans le modele complet (CR3BP + Encelade) avec l'acceleration
    de poussee MESUREE = commandee + (b - b_hat) + bruit blanc ; b ~ N(0, sb^2) tenu constant (biais residuel apres calibration en croisiere).
  - Covariance : F = [[0,I,0],[G(r),0,-I],[0,0,0]], G = gradient de gravite d'Encelade (point masse) ; Q = densite qa (VRW) et qb (marche du biais).
  - Mesures a chaque noeud (45 s) : altimetre (h < halt km), sigma = 1 m + palt*h, H = radiale ; TRN position 3D sigma strn des h < htrn.
    Residus calcules non lineairement (h(x_vrai)+bruit - h(x_hat)) -> EKF. Mise a jour de Joseph.
  - Phase verticale : biais tenu = erreur du filtre a la porte (comme l'original tient un biais tire de sig(N-1)).
  - NEES par noeud (9 etats et 6 etats) enregistre.
Usage : python mc_ekf.py scen=B kappa=1.5 nav=ekf n=150 i0=0 out=E_main.jsonl [trace=1]"""
import sys, os, json, time, numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_term_TR as M
model, ld, L, Sx, A = M.model, M.ld, M.L, M.Sx, M.A
kw = M.kw
NAV = kw.get('nav', 'ekf'); TRACE = int(kw.get('trace', 0))
SER0 = float(kw.get('ser0n', 491.1)); SEV0 = float(kw.get('sev0n', 0.2291))      # m, m/s par axe (tau_bias.jsonl, tau=0, a=1e-8, biais 10 m, cut 0)
SB = float(kw.get('sb', 3e-4)); QA = float(kw.get('qa', 2.5e-7)); QB = float(kw.get('qb', 1e-12))   # m/s^2 ; m^2/s^3 ; m^2/s^5 [SUPPOSE]
HALT = float(kw.get('halt', 20.0)); PALT = float(kw.get('palt', 0.01)); HTRN = float(kw.get('htrn', 5.0)); STRN = float(kw.get('strn', 20.0)); PTRN = float(kw.get('ptrn', 0.0))   # sigma TRN = max(strn, ptrn*h) par axe
MU = float(kw.get('mu', 7.211e9))   # m^3/s^2, GM d'Encelade
C = model.C; Ci = np.linalg.inv(C)
# [cycle1 16 nov., Reviewer] BIAIS DE CARTE : erreur constante (par graine) du repere de la carte, vue par la mesure TRN seule.
# coord. carte d'un point = coord. vraies + BMAP ; le site cible est l'origine de la carte (vrai : -BMAP).
SMAP = float(kw.get('smap', 0.0)); SMAPZ = float(kw.get('smapz', 0.0))   # m, sigma par axe horizontal / vertical
UHs = model.r_site / np.linalg.norm(model.r_site); PHs = np.eye(3) - np.outer(UHs, UHs)
BMAP = [np.zeros(3)]
# [cycle4 16 nov., Theoricien] EBIAS=1 : 3 etats de biais de carte (TRN) dans l'EKF (etats 9-11, repere du site, m), marche aleatoire
# de densite QM (m^2/s), P0 = EBS^2 (horizontal, PHs) + EBSZ^2 (vertical) ; TRN : y = r + b_carte ; altimetre non biaise. EBIAS=0 : code d'origine.
EBIAS = int(kw.get('ebias', 0)); NX = 12 if EBIAS else 9
QM = float(kw.get('qm', 1e-6)); EBS = float(kw.get('ebs', 40.0)); EBSZ = float(kw.get('ebsz', 60.0))
BMH = [np.zeros(3)]   # biais de carte estime (b_hat)
TRDIR = kw.get('tracedir', None)   # [Ingenieur 17 nov. cycle 2] trace=2 : pickle par graine (A_k, B_k, c_k, references, nu) dans ce dossier
REPROP = int(kw.get('reprop', 0))   # [Ingenieur 17 nov. cycle 2, Q53]
AIMMAP = int(kw.get('aimmap', 0))   # [Reviewer 17 nov.] 1 : point vise = site de la carte (correction horizontale par b_hat) ; 0 : comportement d'origine


def site(x):   # etat modele -> position/vitesse repere du site (m, m/s)
    return C @ x[:3] * L, C @ x[3:6] * L


def prop_est(x, w, t0, t1):
    p = np.exp(x[6]) * np.asarray(w, float)
    sol = solve_ivp(lambda s_, y: model.f(y, p / np.exp(y[6])), (t0, t1), np.asarray(x, float), method='DOP853', rtol=1e-10, atol=1e-12)
    return sol.y[:, -1]


def Phi_Q(xh, dt):
    p = model.r_site + C @ xh[:3] * L; r = np.linalg.norm(p); u = p / r
    G = MU / r ** 3 * (3 * np.outer(u, u) - np.eye(3))
    F = np.zeros((NX, NX)); F[:3, 3:6] = np.eye(3); F[3:6, :3] = G; F[3:6, 6:9] = -np.eye(3)
    Phi = expm(F * dt)
    Qc = np.zeros((NX, NX)); Qc[3:6, 3:6] = QA * np.eye(3); Qc[6:9, 6:9] = QB * np.eye(3)
    if EBIAS: Qc[9:12, 9:12] = QM * np.eye(3)
    # Van Loan
    n = NX; Mv = np.zeros((2 * n, 2 * n)); Mv[:n, :n] = -F; Mv[:n, n:] = Qc; Mv[n:, n:] = F.T
    E = expm(Mv * dt); Qd = E[n:, n:].T @ E[:n, n:]
    return Phi, 0.5 * (Qd + Qd.T)


SUB = int(kw.get('sub', 1)); ALTMAX = int(kw.get('altmax', 0))
# [cycle2 16 nov., Reviewer] BPROF : profil beta par noeud (json, comme la copie du Theoricien, cycle1/theoricien/mc_ekf.py l. 52, 113)
BPROF = {int(k_): float(v_) for k_, v_ in json.load(open(kw['bprof'])).items()} if 'bprof' in kw else None
NO38 = int(kw.get('no38', 0))   # 1 : pas de replanification au noeud N-2 (plan du noeud 36 execute jusqu'a la porte)
# [cycle4 16 nov., Reviewer, Q49] FB38 : regle de repli pre-enregistree (PREREG.txt) : si nu_j > 1e-3 au noeud 38 (fb38=1) ou 36/38 (fb38=2) -> loi P66 (M.terminal) jusqu'au contact
FB38 = int(kw.get('fb38', 0)); FBTH = float(kw.get('fbth', 1e-3))
EINFO = int(kw.get('einfo', 0))   # [Ingenieur 17 nov. cycle 3] 1 : indicateur E_j (P_j resolu avec nu = 0, statut) aux noeuds N-4 et N-2 ; 2 : a toutes les replanifications ; ne change aucun calcul


def MEAS(xt, xh, P, bh, rn):
    h_true = M.hgt(xt) * L; h_est = M.hgt(xh) * L; Hs = []; ys = []; Rs = []
    if h_true < HALT * 1e3:
        p = model.r_site + C @ xh[:3] * L; u = p / np.linalg.norm(p)
        s_ = max(1.0, PALT * max(h_true, 0)) if ALTMAX else 1.0 + PALT * max(h_true, 0)
        Hs.append(np.r_[u, np.zeros(NX - 3)]); ys.append(h_true + s_ * rn.standard_normal() - h_est); Rs.append(s_ ** 2)
    if h_true < HTRN * 1e3:
        rt, _ = site(xt); rh_, _ = site(xh); st_ = max(STRN, PTRN * h_true)
        for a in range(3):
            hh = np.zeros(NX); hh[a] = 1
            if EBIAS: hh[9 + a] = 1
            Hs.append(hh); ys.append(rt[a] + BMAP[0][a] + st_ * rn.standard_normal() - rh_[a] - BMH[0][a]); Rs.append(st_ ** 2)
    if Hs:
        H = np.array(Hs); y = np.array(ys); R = np.diag(Rs)
        K = P @ H.T @ np.linalg.inv(H @ P @ H.T + R); dx = K @ y; I_ = np.eye(NX) - K @ H; P = I_ @ P @ I_.T + K @ R @ K.T
        xh = xh.copy(); xh[:3] += Ci @ dx[:3] / L; xh[3:6] += Ci @ dx[3:6] / L; bh = bh + dx[6:9]
        if EBIAS: BMH[0] = BMH[0] + dx[9:12]
    return xh, P, bh


def terminal_pv(x, t0, eb, dt=0.5, tmax=400.0, kv=0.3, retarget=False, kpos=0.01, vmax=2.0, desc=False, ad=0.05, azc=0.04):
    """[cycle4, Reviewer, fb38=3, POST HOC] P66 + stationnaire a priorite verticale : v_z cmd = 0 tant que |v_h estimee| > 0,2 m/s
    (sous 2 m : -VG), sinon -VG ; saturation : composante verticale (gravite comprise) servie d'abord, horizontale bornee au reste de T_max."""
    UH = M.UH; Pm = np.eye(3) - np.outer(UH, UH); tt = t0; hmin_b = 1e9; h_desc = None; t_hov = 0.0
    for _ in range(int(tmax / dt)):
        xh = x.copy(); xh[:6] += eb
        r_s = C @ xh[:3]; v_s = C @ xh[3:6]
        vdz = M.VG; vhc = np.zeros(3)
        if retarget:
            rhv = Pm @ r_s * L; nr = np.linalg.norm(rhv)
            if nr > 1e-9: vhc = -rhv / nr * (min(kpos * nr, np.sqrt(2 * ad * nr), 10.0) if desc else min(kpos * nr, vmax)) / L
            busy = nr > 20.0 or np.linalg.norm(Pm @ v_s - vhc) * L > 0.2
        else: busy = np.linalg.norm(Pm @ v_s) * L > 0.2
        if busy and UH @ r_s * L >= 2.0 and h_desc is None: vdz = float(np.clip((UH @ r_s * L - 40.0) / 40.0, 0, 2)) / 1e3 if desc else 0.0; t_hov += dt
        elif h_desc is None: h_desc = round(M.hgt(x) * L, 1)
        a_s = kv * (-vdz * UH - v_s + (vhc if h_desc is None else 0 * vhc))
        fn = model.f(np.r_[xh[:6], xh[6]], np.zeros(4))[3:6]
        us = a_s - C @ fn; umax = ld.T_max / L * np.exp(-x[6])          # repere du site (C orthogonale)
        uz = float(UH @ us); uhv = Pm @ us
        if desc: gz = -float(UH @ (C @ fn)); uz = gz + float(np.clip(uz - gz, -azc / 1e3, azc / 1e3))
        uz = float(np.clip(uz, -umax, umax)); hmax = np.sqrt(max(umax ** 2 - uz ** 2, 0.0))
        if np.linalg.norm(uhv) > hmax: uhv = uhv * hmax / np.linalg.norm(uhv)
        u = Ci @ (uz * UH + uhv); nu_ = np.linalg.norm(u)
        w = np.r_[u, nu_]; p = np.exp(x[6]) * w
        ev = lambda s_, y: M.hgt(y); ev.terminal = True; ev.direction = -1
        sol = solve_ivp(lambda s_, y: model.f(y, p / np.exp(y[6])), (tt, tt + dt), x, method='DOP853', rtol=1e-10, atol=1e-12, events=ev)
        x = sol.y[:, -1]; tt = sol.t[-1]
        if sol.status == 1:
            v_s = C @ x[3:6]; vz = float(UH @ v_s * L); vh = float(np.linalg.norm(Pm @ v_s) * L); rh = float(np.linalg.norm(Pm @ (C @ x[:3])) * L)
            return x, dict(landed=True, t_term=round(tt - t0, 1), vz=round(vz, 3), vh=round(vh, 3), rh=round(rh, 2), hmin_before=hmin_b, h_desc=h_desc, t_hover=t_hov)
        hmin_b = min(hmin_b, M.hgt(x))
    return x, dict(landed=False, t_term=tmax, vz=np.nan, vh=np.nan, rh=np.nan, hmin_before=hmin_b, h_desc=h_desc, t_hover=t_hov)


assert np.allclose(C @ C.T, np.eye(3))


GUID = kw.get('guid', 'cvx')   # [Ingenieur 17 nov. cycle 2] cvx (defaut) : chaine convexe ; eg : E-guidance (acceleration lineaire en temps) reciblee
EGDT = float(kw.get('egdt', 5.0)); EGTF = kw.get('egtf', 'opt'); EGMARG = float(kw.get('egmarg', 0.95)); EGFRZ = float(kw.get('egfrz', 10.0)); EGRS = int(kw.get('egrs', 0))
EGNAV = kw.get('egnav', 'ekf'); EGCOR = int(kw.get('egcor', 0))   # ekf : meme EKF ; perfect : estime = vrai (test nominal sans bruit)


def eg_coef(xh, T):
    """E-guidance (acceleration de poussee lineaire en temps, gravite + termes de repere geles sur le temps restant T) :
    u(tau) = a0 + a1 tau, tau in [0, T], r(T) = r_G, v(T) = v_G (porte XG). ZEM = r_G - r - v T - g T^2/2 ; ZEV = v_G - v - g T.
    a0 = 6 ZEM/T^2 - 2 ZEV/T ; a1 = -12 ZEM/T^3 + 6 ZEV/T^2 (derivation : integrer deux fois u + g, cf. RAPPORT.md, eq. (EG))."""
    g = model.f(np.r_[xh[:3], np.zeros(3) if EGCOR == 0 else xh[3:6], xh[6]], np.zeros(4))[3:6]   # egcor=0 : acceleration naturelle a vitesse nulle (sans Coriolis), gelee
    zem = M.XG[:3] - xh[:3] - xh[3:6] * T - 0.5 * g * T ** 2; zev = M.XG[3:6] - xh[3:6] - g * T
    return 6 * zem / T ** 2 - 2 * zev / T, -12 * zem / T ** 3 + 6 * zev / T ** 2


def eg_cost(xh, T, ns=60):
    """Cout predit (proportionnel aux ergols) : int_0^T |u| dtau ; +inf si max |u| > EGMARG * T_max / m (saturation predite)."""
    a0, a1 = eg_coef(xh, T); tau = np.linspace(0, T, ns); un = np.linalg.norm(a0[None] + tau[:, None] * a1[None], axis=1)
    if un.max() > EGMARG * ld.T_max / L * np.exp(-xh[6]): return np.inf
    return float(np.trapezoid(un, tau))


def eg_tgo(xh, Tlo=60.0, Thi=3000.0):
    """t_go : recherche 1-D (grille 10 s puis section doree locale) du minimum de eg_cost sous la contrainte de saturation predite.
    Si aucun T n'est admissible : plus petit T de cout minimal sans contrainte (la commande saturera)."""
    Ts = np.arange(Tlo, Thi + 1, 10.0); cs = np.array([eg_cost(xh, T_) for T_ in Ts])
    if not np.isfinite(cs).any(): return float(Ts[np.argmin([eg_cost_nc(xh, T_) for T_ in Ts])]), False
    k = int(np.argmin(cs)); a_, b_ = Ts[max(k - 1, 0)], Ts[min(k + 1, len(Ts) - 1)]; gr = (np.sqrt(5) - 1) / 2
    for _ in range(20):
        c_, d_ = b_ - gr * (b_ - a_), a_ + gr * (b_ - a_)
        if eg_cost(xh, c_) <= eg_cost(xh, d_): b_ = d_
        else: a_ = c_
    return float(0.5 * (a_ + b_)), True


def eg_cost_nc(xh, T, ns=60):
    a0, a1 = eg_coef(xh, T); tau = np.linspace(0, T, ns); return float(np.trapezoid(np.linalg.norm(a0[None] + tau[:, None] * a1[None], axis=1), tau))


EGCOR = int(kw.get('egcor', 0)); EGKAP = float(kw.get('egkap', 0.9)); EGIGN = float(kw.get('egign', 0.0)); EGSW = float(kw.get('egsw', 120.0))


def eg_T_thr(xh, kap):
    """Mode egtf=thr (freinage a poussee ~constante, type phase de freinage Apollo [SUPPOSE]) : plus grand t_go T dans [5, 4000] s (pas 5 s,
    balayage descendant) tel que |a0(T)| >= kap * T_max / m ; None si |a0| < kap T_max/m pour tout T (commande sous la poussee disponible)."""
    um = kap * ld.T_max / L * np.exp(-xh[6])
    if EGTF == 'thrmin':   # variante : plus PETIT t_go T tel que |a0(T)| <= kap T_max/m (freinage le plus court admissible)
        for T_ in np.arange(5.0, 4000.0, 5.0):
            if np.linalg.norm(eg_coef(xh, T_)[0]) <= um: return float(T_)
        return None
    for T_ in np.arange(4000.0, 4.0, -5.0):
        if np.linalg.norm(eg_coef(xh, T_)[0]) >= um: return float(T_)
    return None


def run_eg(i, nom):
    """Meme tirage (etat vrai, erreur d'allumage, biais de carte, biais accelerometre) que run(); navigation EKF identique (mesures aux noeuds de 45 s,
    propagation de l'estime par sous-pas de EGDT s) ; guidage E-guidance recalcule tous les EGDT s ; apres t_f : meme phase verticale M.terminal (V1, kp)."""
    seed, scen = M.seed, M.scen; SC = M.SC
    rng = np.random.default_rng(1000 * seed + i + (0 if scen == 'A' else 500000))
    t = nom['t']; N = len(t) - 1
    xt = nom['xi'].copy(); xt[:3] += SC['sr'] * rng.standard_normal(3); xt[3:6] += SC['sv'] * rng.standard_normal(3)
    XT0 = xt.copy()
    rn = np.random.default_rng(7000000 + 1000 * seed + i); rm = np.random.default_rng(9000000 + 1000 * seed + i)
    zz = rm.standard_normal(4); BMAP[0] = SMAP * (PHs @ zz[:3]) + SMAPZ * zz[3] * UHs
    P = np.diag(np.r_[[SER0 ** 2] * 3, [SEV0 ** 2] * 3, [SB ** 2] * 3]); BMH[0] = np.zeros(3)
    if EBIAS: P = np.pad(P, ((0, 3), (0, 3))); P[9:12, 9:12] = EBS ** 2 * PHs + EBSZ ** 2 * np.outer(UHs, UHs)
    e0 = np.sqrt(np.diag(P[:9, :9])) * rn.standard_normal(9); b = e0[6:9].copy(); bh = np.zeros(3)
    if EGNAV == 'perfect': e0[:] = 0; b[:] = 0
    xh = xt.copy(); xh[:3] -= Ci @ e0[:3] / L; xh[3:6] -= Ci @ e0[3:6] / L; xh0 = xh.copy()
    tic = time.time(); t0 = t[0]
    PH = [2]
    if EGTF == 'fixed': tf = t[-1]; feas0 = None
    elif EGTF in ('thr', 'thrmin'): PH[0] = 1; tf = t0 + 1e6; feas0 = None
    else: T0, feas0 = eg_tgo(xh); tf = t0 + T0
    tf0 = tf; tt = t0; hmin = 1e9; nsat = 0; nstep = 0; TRC = []; tnext_meas = t0 + 45.0; usat_max = 0.0
    while tt < tf - 1e-9:
        if EGNAV != 'perfect' and tt >= tnext_meas - 1e-9:
            xh, P, bh = MEAS(xt, xh, P, bh, rn); tnext_meas += 45.0
            if EGRS and EGTF != 'fixed' and tf - tt > 4 * EGFRZ: T_, _ = eg_tgo(xh, Tlo=max(EGFRZ, 10.0), Thi=tf - tt + 600.0); tf = tt + T_
        if EGNAV == 'perfect': xh = xt.copy()
        if PH[0] == 1 and tt < t0 + EGIGN - 1e-9: T1 = None   # vol balistique jusqu'a l'allumage du freinage (retard EGIGN s, regle d'allumage calibree sur le nominal)
        elif PH[0] == 1:
            T1 = eg_T_thr(xh, EGKAP)
            if T1 is None or T1 < EGSW:   # bascule en phase 2 : t_go fige (decompte), E-guidance classique
                PH[0] = 2; tf = tt + (T1 if T1 is not None else eg_tgo(xh, Tlo=10.0, Thi=2 * EGSW)[0]); tsw = tt
            else: tf = tt + T1
        if nstep == 0: tf0 = tf
        Tg = tf - tt; dtq = min(EGDT, Tg)
        if PH[0] == 1 and T1 is None: a0 = a1 = u = np.zeros(3)
        elif Tg > EGFRZ or nstep == 0: a0, a1 = eg_coef(xh, Tg); u = a0
        else: u = a0 + a1 * (tt - tfrz) if 'tfrz' in dir() else a0   # gel des coefficients sous EGFRZ s (singularite en t_go -> 0)
        if Tg > EGFRZ: tfrz = tt
        umax = ld.T_max / L * np.exp(-xt[6]); nu_ = np.linalg.norm(u); usat_max = max(usat_max, nu_ / umax)
        if nu_ > umax: u = u * umax / nu_; nu_ = umax; nsat += 1
        wj = np.r_[u, nu_]
        if TRACE and (nstep % 9 == 0): TRC.append(dict(t=round(tt - t0, 1), tgo=round(Tg, 1), h_m=round(M.hgt(xt) * L, 1), u_frac=round(float(nu_ / umax), 3),
                                                     err_r_m=round(float(np.linalg.norm((xh - xt)[:3]) * L), 1)))
        xn_, hs_ = M.step_dense(xt, wj, tt, tt + dtq, ns=12); hmin = min(hmin, hs_)
        if EGNAV != 'perfect':
            Phi, Qd = Phi_Q(xh, dtq); P = Phi @ P @ Phi.T + Qd
            wm = wj.copy(); wm[:3] = wj[:3] + Ci @ (b - bh) / L
            xh = prop_est(xh, wm, tt, tt + dtq)
            nz = np.linalg.cholesky(Qd[:6, :6] + 1e-18 * np.eye(6)) @ rn.standard_normal(6)
            xh[:3] += Ci @ nz[:3] / L; xh[3:6] += Ci @ nz[3:6] / L
            b = b + np.sqrt(QB * dtq) * rn.standard_normal(3); xh[6] = xn_[6]
        else: xh = xn_.copy()
        xt = xn_; tt += dtq; nstep += 1
        if hs_ < -0.05 / L * 0 - 1e-3: break   # passage sous la surface (> 1 m) : arret, echec
    fuel_brk = float(ld.m0 - np.exp(xt[6]))
    gr = C @ xt[:3] - M.HG * M.UH; gv = C @ xt[3:6] + M.VG * M.UH; gate_err = (float(np.linalg.norm(gr) * L), float(np.linalg.norm(gv) * L))
    eb = (xh - xt)[:6]
    crashed = hmin < -1e-3
    if crashed: td = dict(landed=False, t_term=0, vz=np.nan, vh=np.nan, rh=np.nan, hmin_before=hmin)
    else: xt, td = M.terminal(xt, tt, eb, kp=float(kw.get('kp', 0.02)))
    fuel = float(ld.m0 - np.exp(xt[6])); vz, vh, rh = td['vz'], td['vh'], td['rh']
    ok = bool(td['landed'] and hmin > 0 and abs(vz) <= 1.5 and vh <= 0.5 and rh < 100 and fuel <= 274.0)
    why = [] if ok else [w for w, c in (('surface_freinage', hmin <= 0), ('pas_pose', not td['landed']), ('vz', abs(vz) > 1.5), ('vh', vh > 0.5), ('rh', rh >= 100), ('ergols', fuel > 274)) if c]
    xs_f = C @ xt[:3] * L; bm = BMAP[0]
    out = dict(guid='eg', egtf=EGTF, egnav=EGNAV, i=i, ok=ok, why=why, gate_err_m=round(gate_err[0], 2), gate_err_v=round(gate_err[1], 3), fuel=round(fuel, 3), fuel_brk=round(fuel_brk, 3),
               td=td, hmin_cont_m=round(hmin * L, 2), tgo0_s=round(tf0 - t0, 1), t_switch_s=round(tsw - t0, 1) if 'tsw' in dir() else None, tgo_end_s=round(tf - t0, 1), tgo0_feas=feas0, n_sat=nsat, n_steps=nstep, u_frac_max=round(usat_max, 3),
               e_ign_r_m=round(float(np.linalg.norm((xh0 - XT0)[:3]) * L), 1), orb=M.ORB, bmap_h_m=round(float(np.linalg.norm(PHs @ bm)), 2),
               rh_map_m=round(float(np.linalg.norm(PHs @ (xs_f + bm))), 2), nav_gate=dict(r_m=round(float(np.linalg.norm(eb[:3]) * L), 2), v=round(float(np.linalg.norm(eb[3:]) * L), 4)),
               cpu=round(time.time() - tic, 1))
    if TRACE: out['trace'] = TRC
    return out


def run(i, nom):
    if GUID == 'eg': return run_eg(i, nom)
    seed, scen = M.seed, M.scen; SC = M.SC; kwm = kw
    rng = np.random.default_rng(1000 * seed + i + (0 if scen == 'A' else 500000))
    t = nom['t']; N = len(t) - 1
    xt = nom['xi'].copy(); xt[:3] += SC['sr'] * rng.standard_normal(3); xt[3:6] += SC['sv'] * rng.standard_normal(3)   # meme vrai etat que TR_main
    XT0 = xt.copy()
    d0 = (float(np.linalg.norm(xt[:3] - nom['xi'][:3]) * L), float(np.linalg.norm(xt[3:6] - nom['xi'][3:6]) * L))
    rn = np.random.default_rng(7000000 + 1000 * seed + i)   # flux separe pour la navigation
    rm = np.random.default_rng(9000000 + 1000 * seed + i)   # flux separe pour la carte (ne perturbe pas les autres flux : appariement exact smap=0 / smap>0)
    zz = rm.standard_normal(4); BMAP[0] = SMAP * (PHs @ zz[:3]) + SMAPZ * zz[3] * UHs
    TRC = []; PK = []; M.NSKIP[0] = 0; EJ = {}
    if NAV == 'gm':
        sig = lambda j: (SC['ser0'] + (SC['serf'] - SC['ser0']) * j / (N - 1), SC['sev0'] + (SC['sevf'] - SC['sev0']) * j / (N - 1))
        RHO = 0.9; E = dict(e=None)

        def est(x, j):
            sr, sv = sig(j); s = np.r_[sr * np.ones(3), sv * np.ones(3)]
            if E['e'] is None: e = s * rng.standard_normal(6)
            else: e = RHO * E['e'] * s / E['s'] + np.sqrt(1 - RHO ** 2) * s * rng.standard_normal(6)
            E['e'], E['s'] = e, s; xh = x.copy(); xh[:6] += e; return xh
        xh0 = est(xt, 0)
    else:
        P = np.diag(np.r_[[SER0 ** 2] * 3, [SEV0 ** 2] * 3, [SB ** 2] * 3])
        BMH[0] = np.zeros(3); NEES12 = []; TB_ = []
        if EBIAS:
            P = np.pad(P, ((0, 3), (0, 3))); P[9:12, 9:12] = EBS ** 2 * PHs + EBSZ ** 2 * np.outer(UHs, UHs)
        e0 = np.sqrt(np.diag(P[:9, :9])) * rn.standard_normal(9)      # e = vrai - estime (site, SI)
        b = e0[6:9].copy(); bh = np.zeros(3)                 # biais vrai, biais estime
        xh = xt.copy(); xh[:3] -= Ci @ e0[:3] / L; xh[3:6] -= Ci @ e0[3:6] / L
        xh0 = xh.copy(); NEES9 = []; NEES6 = []
    TF = M.TF; BETA = M.BETA; TF[0] = 1.0 - BETA
    tic = time.time()
    X, W, it0, nu0 = M.scvx(t, xh0, nom['X'], nom['W'], iters=int(kwm.get('it0', 12)))
    fuel_plan0 = float(ld.m0 - np.exp(X[-1, 6]))
    replan = set(range(4, N - 3, 4)) | ({N - 2} if not NO38 else set())
    NFB = [0]; TRIG = [None]; nfail = 0; nrti = 0; hmin = 1e9; nus = [nu0]; INNOV = []; TREP = []
    for j in range(N):
        if NAV == 'ekf' and j > 0:
            # ---------- mesures au noeud j ----------
            if SUB == 1: xh, P, bh = MEAS(xt, xh, P, bh, rn)
            rt, vt = site(xt); rh_, vh_ = site(xh); e = np.r_[rt - rh_, vt - vh_, b - bh]
            NEES9.append(float(e @ np.linalg.solve(P[:9, :9], e))); NEES6.append(float(e[:6] @ np.linalg.solve(P[:6, :6], e[:6])))
            if EBIAS:
                e12 = np.r_[e, BMAP[0] - BMH[0]]; NEES12.append(float(e12 @ np.linalg.solve(P, e12)))
                TB_.append(dict(j=j, bz_hat=round(float(UHs @ BMH[0]), 2), sbz=round(float(np.sqrt(UHs @ P[9:12, 9:12] @ UHs)), 2),
                                bh_hat=round(float(np.linalg.norm(PHs @ BMH[0])), 2), sbh=round(float(np.sqrt(np.trace(PHs @ P[9:12, 9:12] @ PHs) / 2)), 2)))
        if j in replan:
            BREL = int(kwm.get('brel', 0))   # V2 : reserve beta tenue jusqu'au noeud BREL inclus, puis liberee (0)
            TF[0] = (1.0 - BETA if j <= BREL else 1.0) if BREL > 0 else 1.0 - BETA * (1.0 if M.BCONST else (1 - j / N))
            if BPROF is not None: TF[0] = 1.0 - BPROF[j]
            xhj = est(xt, j) if NAV == 'gm' else xh.copy()
            if NAV == 'ekf' and EBIAS and AIMMAP: xhj[:3] += Ci @ (PHs @ BMH[0]) / L   # [Reviewer, exploratoire] viser le site de la CARTE (-b_hat horizontal), pas l'origine de l'estime
            xref = X[0].copy(); Xs = X.copy(); Xs[0] = xhj
            if REPROP:   # [Q53] reference re-propagee non lineairement depuis l'estime avec la commande du plan precedent (H2 vraie par construction)
                for k2 in range(len(Xs) - 1): Xs[k2 + 1] = A.one_step_TG(Xs[k2], W[k2], t[j + k2], t[j + k2 + 1])
            innov = float(np.abs((xhj - xref) / Sx).max()); D0 = float(kwm.get('Delta', 0.5)); KAP = float(kwm.get('kappa', 0))
            Dj = max(D0, KAP * innov) if KAP > 0 else D0; INNOV.append(innov); tic_r = time.time(); kk = 0; nuv = np.nan
            Xo, Wo = X.copy(), W.copy()   # plan precedent (decale), pour le repli R2
            KM = int(kwm.get('kmaxl', kwm.get('kmax', 3))) if j >= N - 4 else int(kwm.get('kmax', 3))   # R3 : SCvx (kmaxl iterations) aux 2 dernieres replanifications (36, 38)
            ITS = []
            if (EINFO == 1 and j in (N - 4, N - 2)) or EINFO >= 2:   # einfo=2 : E_j a toutes les replanifications   # E_j : P_j sans nu, memes donnees que la 1re iteration RTI (Theoricien cycle 2, cert_run.py mode 'E')
                ns_ = M.NSKIP[0]; stE = M.sub(t[j:], xhj, Xs, W, Dj, nonu=True)[0]; M.NSKIP[0] = ns_
                EJ['E%d' % j] = 'faisable' if stE in ('optimal', 'optimal_inaccurate') else stE
            if TRACE >= 2:   # saut de l'estime par rapport a la reference propagee, et ecart terminal de la reference a la porte (repere du site, m, m/s)
                d_ = xhj - xref; eNr = Xs[-1, :6] - M.XG
                J2 = dict(dr_m=(C @ d_[:3] * L).round(3).tolist(), dv=(C @ d_[3:6] * L).round(5).tolist(), dz_log=float(d_[6]),
                          eNr_r_m=(C @ eNr[:3] * L).round(3).tolist(), eNr_v=(C @ eNr[3:6] * L).round(5).tolist())
            for k_ in range(KM):
                st, Xn, Wn, nuv, _ = M.sub(t[j:], xhj, Xs, W, Dj)
                if TRACE >= 2:
                    it_ = dict(st=st, nu_max=float(nuv) if nuv == nuv else None)
                    if Xn is not None:
                        nuA = M.LAST['nu'] * Sx; ka = int(np.argmax(np.abs(M.LAST['nu']).max(axis=1)))   # commande virtuelle physique (unites modele) ; noeud du max de |nu| (normalise)
                        eN = Xn[-1, :6] - M.XG
                        it_.update(k_nu=j + ka, nu_r_m=float(np.linalg.norm(C @ nuA[ka, :3]) * L), nu_v=float(np.linalg.norm(C @ nuA[ka, 3:6]) * L), nu_z=float(nuA[ka, 6]),
                                   nu_r_max_m=float(np.linalg.norm(nuA[:, :3], axis=1).max() * L), nu_v_max=float(np.linalg.norm(nuA[:, 3:6], axis=1).max() * L),
                                   eN_r_m=(C @ eN[:3] * L).round(3).tolist(), eN_v=(C @ eN[3:6] * L).round(5).tolist(), m_end=float(np.exp(Xn[-1, 6])))
                    ITS.append(it_)
                    if TRDIR: PK.append(dict(j=j, it=len(ITS) - 1, **{k2: M.LAST.get(k2) for k2 in ('Ad', 'Bd', 'cd', 'Xref', 'Wref', 't', 'x0', 'Delta', 'TF', 'status', 'nu', 'Xsol', 'Wsol')}))
                if Xn is None: nfail += 1; break
                X, W = Xn, Wn; Xs = X.copy(); nrti += 1; kk += 1
                if nuv < 1e-6: break
            FB = float(kwm.get('fb', 0))
            if FB > 0 and (Xn is None or not (nuv <= FB)): X, W = Xo, Wo; NFB[0] += 1   # R2 : repli sur le plan precedent si commande virtuelle > FB
            nus.append(nuv); TREP.append(time.time() - tic_r)
            fbn = ({N - 2} if FB38 in (1, 3, 4, 5) else {N - 4, N - 2}) if FB38 else set()
            if j in fbn and (Xn is None or not (nuv <= FBTH)): TRIG[0] = j
            if TRACE:
                er = (xhj - xt)[:6]
                TRC.append(dict(j=j, h_m=round(M.hgt(xt) * L, 1), innov=round(innov, 3), Dj=round(Dj, 3), k=kk, nu=float(nuv) if nuv == nuv else None,
                                err_r_m=round(float(np.linalg.norm(er[:3]) * L), 1), err_v=round(float(np.linalg.norm(er[3:]) * L), 3),
                                ez_m=round(float(UHs @ (C @ er[:3]) * L), 2), evz=round(float(UHs @ (C @ er[3:6]) * L), 3), sz_m=round(float(np.sqrt(UHs @ P[:3,:3] @ UHs)), 2) if NAV == 'ekf' else None))
                if TRACE >= 2: TRC[-1].update(J2, its=ITS)
        if TRIG[0] is not None: break
        wj = W[0].copy()
        if NAV == 'ekf' and SUB > 1:   # cadence fine : propagation + mesures toutes les dt/SUB secondes
            ts_ = np.linspace(t[j], t[j + 1], SUB + 1); xs_ = xt
            for q in range(SUB):
                xn_, hs_ = M.step_dense(xs_, wj, ts_[q], ts_[q + 1], ns=12); hmin = min(hmin, hs_)
                dt = ts_[q + 1] - ts_[q]; Phi, Qd = Phi_Q(xh, dt); P = Phi @ P @ Phi.T + Qd
                wm = wj.copy(); wm[:3] = wj[:3] + Ci @ (b - bh) / L
                xh = prop_est(xh, wm, ts_[q], ts_[q + 1])
                nz = np.linalg.cholesky(Qd[:6, :6] + 1e-18 * np.eye(6)) @ rn.standard_normal(6)
                xh[:3] += Ci @ nz[:3] / L; xh[3:6] += Ci @ nz[3:6] / L
                b = b + np.sqrt(QB * dt) * rn.standard_normal(3); xh[6] = xn_[6]; xs_ = xn_
                xh, P, bh = MEAS(xs_, xh, P, bh, rn)
            xt = xs_; X, W = X[1:], W[1:]; continue
        xt_new, hseg = M.step_dense(xt, wj, t[j], t[j + 1]); hmin = min(hmin, hseg)
        if NAV == 'ekf':
            dt = t[j + 1] - t[j]
            Phi, Qd = Phi_Q(xh, dt); P = Phi @ P @ Phi.T + Qd
            wm = wj.copy(); wm[:3] = wj[:3] + Ci @ (b - bh) / L        # acceleration de poussee mesuree moins biais estime (km/s^2, modele)
            xh = prop_est(xh, wm, t[j], t[j + 1])
            nz = np.linalg.cholesky(Qd[:6, :6] + 1e-18 * np.eye(6)) @ rn.standard_normal(6)   # bruit accelerometre integre
            xh[:3] += Ci @ nz[:3] / L; xh[3:6] += Ci @ nz[3:6] / L
            b = b + np.sqrt(QB * dt) * rn.standard_normal(3)
            xh[6] = xt_new[6]   # masse connue
        xt = xt_new
        X, W = X[1:], W[1:]
    fuel_brk = float(ld.m0 - np.exp(xt[6]))
    gr = C @ xt[:3] - M.HG * M.UH; gv = C @ xt[3:6] + M.VG * M.UH
    gate_err = (float(np.linalg.norm(gr) * L), float(np.linalg.norm(gv) * L))
    if NAV == 'gm':
        sr, sv = sig(N - 1); eb = np.r_[sr * rng.standard_normal(3), sv * rng.standard_normal(3)]; nav_gate = None
    else:
        eb = (xh - xt)[:6]
        if EBIAS and AIMMAP: eb[:3] += Ci @ (PHs @ BMH[0]) / L
        nav_gate = dict(r_m=round(float(np.linalg.norm(eb[:3]) * L), 2), v=round(float(np.linalg.norm(eb[3:]) * L), 4),
                                            sig_r_m=round(float(np.sqrt(np.trace(P[:3, :3]))), 2), sig_v=round(float(np.sqrt(np.trace(P[3:6, 3:6]))), 4))
    if TRIG[0] is not None:
        vts = C @ xt[3:6] * L; fbinfo = dict(j=TRIG[0], h_m=round(M.hgt(xt) * L, 1), vz=round(float(UHs @ vts), 3), vh=round(float(np.linalg.norm(PHs @ vts)), 3),
                                             rh_m=round(float(np.linalg.norm(PHs @ (C @ xt[:3] * L))), 1), hmin_m=round(hmin * L, 2))
    if TRIG[0] is not None and FB38 == 3: xt, td = terminal_pv(xt, t[TRIG[0]], eb)
    elif TRIG[0] is not None and FB38 == 5: xt, td = terminal_pv(xt, t[TRIG[0]], eb, tmax=700.0, retarget=True, desc=True)
    elif TRIG[0] is not None and FB38 == 4: xt, td = terminal_pv(xt, t[TRIG[0]], eb, tmax=700.0, retarget=True)
    else: xt, td = M.terminal(xt, t[-1] if TRIG[0] is None else t[TRIG[0]], eb, kp=float(kw.get('kp', 0.02)))   # V1 : kp=0 -> 'atterrir ou l'on est' (amortissement de v_h seul)
    fuel = float(ld.m0 - np.exp(xt[6]))
    vz, vh, rh = td['vz'], td['vh'], td['rh']
    ok = bool(td['landed'] and hmin > 0 and abs(vz) <= 1.5 and vh <= 0.5 and rh < 100 and fuel <= 274.0)
    why = [] if ok else [w for w, c in (('surface_freinage', hmin <= 0), ('pas_pose', not td['landed']), ('vz', abs(vz) > 1.5), ('vh', vh > 0.5), ('rh', rh >= 100), ('ergols', fuel > 274)) if c]
    out = dict(nav=NAV, i=i, ok=ok, why=why, gate_err_m=round(gate_err[0], 2), gate_err_v=round(gate_err[1], 3), fuel=round(fuel, 3), fuel_brk=round(fuel_brk, 3),
               td=td, hmin_cont_m=round(hmin * L, 2), d0_r_m=round(d0[0], 1), d0_v_ms=round(d0[1], 3), e_ign_r_m=round(float(np.linalg.norm((xh0 - XT0)[:3]) * L), 1), e_ign_v=round(float(np.linalg.norm((xh0 - XT0)[3:6]) * L), 3),
               it0=it0, fuel_plan0=round(fuel_plan0, 3), n_rti_fail=nfail, n_rti=nrti, nu_max=float(np.nanmax(nus)), innov_max=round(max(INNOV), 3),
               t_replan_med_s=round(float(np.median(TREP)), 3), nav_gate=nav_gate, n_fallback=NFB[0], cpu=round(time.time() - tic, 1))
    xs_f = C @ xt[:3] * L; bm = BMAP[0]
    out['gate_ez_m'] = round(float(UHs @ (C @ eb[:3]) * L), 2); out['gate_evz'] = round(float(UHs @ (C @ eb[3:6]) * L), 3); out['gate_h_true_m'] = round(M.hgt(xt) * L, 2) if False else None
    out.update(orb=M.ORB, bmap_h_m=round(float(np.linalg.norm(PHs @ bm)), 2), bmap_z_m=round(float(UHs @ bm), 2),
               rh_map_m=round(float(np.linalg.norm(PHs @ (xs_f + bm))), 2))   # distance horizontale au site DE LA CARTE (dans le repere carte)
    if NAV == 'ekf': out.update(nees9=[round(v, 2) for v in NEES9], nees6=[round(v, 2) for v in NEES6])
    if NAV == 'ekf' and EBIAS: out.update(ebias=1, nees12=[round(v, 2) for v in NEES12], btrace=TB_, bz_hat_m=round(float(UHs @ BMH[0]), 2), bh_hat_m=round(float(np.linalg.norm(PHs @ BMH[0])), 2),
                                         bh_err_m=round(float(np.linalg.norm(PHs @ (BMAP[0] - BMH[0]))), 2))
    if FB38: out['fb38'] = fbinfo if TRIG[0] is not None else None
    if TRACE: out['trace'] = TRC
    if 'nuw' in kw: out.update(nuw=M.NUW, nutau=M.NUTAU, nu_j={int(d_['j']): d_['nu'] for d_ in TRC} if TRACE else None)
    if EINFO: out.update(EJ)
    if M.NUWK: out.update(nuwk=1, nuc=M.NUC, nu_j={int(d_['j']): d_['nu'] for d_ in TRC} if TRACE else None)
    if 'reprop' in kw or 'floorfix' in kw: out.update(reprop=REPROP, floorfix=M.FLOORFIX, n_floor_skip=M.NSKIP[0])   # absent par defaut (sorties identiques)
    if TRACE >= 2 and TRDIR:
        import pickle; os.makedirs(TRDIR, exist_ok=True); fn_ = os.path.join(TRDIR, '%s_%d.pkl' % (M.ORB.replace(' ', '_'), i))
        pickle.dump(dict(i=i, orb=M.ORB, Sx=Sx, XG=M.XG, C=C, L=L, UH=UHs, replans=PK, units='etat modele (km, km/s, z=ln m) ; xx=xs*Sx ; x_{k+1}=Ad x_k+Bd [u,sigma]+cd+Sx*nu_k'), open(fn_, 'wb')); out['trace_pkl'] = fn_
    return out


if __name__ == '__main__':
    nom = M.nominal()
    f = open(os.path.dirname(os.path.abspath(__file__)) + '/' + kw.get('out', 'E.jsonl'), 'a')
    i0 = int(kw.get('i0', 0)); ids = [int(s) for s in kw['ids'].split(',')] if 'ids' in kw else range(i0, i0 + int(kw.get('n', 1)))
    for i in ids:
        try: r = run(i, nom)
        except Exception as e_:   # [Reviewer 17 nov.] PREREG : une exception compte comme echec et doit etre ecrite
            import traceback; r = dict(i=i, ok=False, exc=repr(e_), tb=traceback.format_exc()[-2000:], orb=M.ORB)
        print(json.dumps(r)[:400], flush=True); f.write(json.dumps(r) + '\n'); f.flush()
