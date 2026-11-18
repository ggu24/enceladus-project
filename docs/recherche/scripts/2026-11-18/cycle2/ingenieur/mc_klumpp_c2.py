"""[Ingenieur, nuit du 18 nov. 2026, cycle 2] mc_klumpp_c2.py = copie de cycle1/ingenieur/mc_klumpp.py FIGE (sha256 0d806a66...) + 2 options, identiques au fige par defaut :
  p63bprof=1 : reserve beta*(t) lue dans bstar.json (option bprof=, cles = noeuds j du convexe, instants nom['t'][j]) : beta(t) = BPROF[k] du plus grand k avec t >= nom['t'][k]
    (meme profil par morceaux que la branche A, ou la reserve est appliquee aux replanifications j = 4, 8, ..., 36, 38) ; apres le noeud 38 : beta = BPROF[38] = 0.
  p63igm=fixed p63ign=<s> : allumage force a t0 + s (alias explicite du mode time, deja present).
[Ingenieur, nuit du 18 nov. 2026, cycle 1] mc_klumpp.py = copie de cycle3/ingenieur/mc_p63.py + ROUTINE DE MANETTE de Klumpp 1971 (Throttle Routine, NOTES_P63 4) :
  poussee saturee a (1-beta) T_max tant que la poussee commandee |F_c| >= p63thr (1-beta) T_max (avant reprise), puis manette modulee
  |T| = clip(|F_c|, p63tmin T_max, (1-beta) T_max) ; option p63klump=1 (defaut). t_go par la cubique en jerk (Eq. 12) en phases 1 et 2 (p63jz, p63jz2).
  Sortie : t_recov_s (reprise de manette, depuis t0), marge_recov_s = instant de la porte - reprise.
[Origine, nuit du 17 nov. 2026, cycle 3] Loi classique LOYALE guid=p63 (type Apollo P63, Klumpp), dans le MEME MC que mc_final_v4.py
(meme tirage d'etat vrai, d'erreur d'allumage, de biais de carte et d'accelerometre ; meme EKF, memes mesures aux noeuds de 45 s ;
meme phase verticale M.terminal (V1, kp) sous la porte). Importe mc_final_v4.py (meme dossier) sans le modifier.

Loi (notations : tau = temps restant t_go, a = acceleration TOTALE, g = acceleration naturelle du modele gelee a l'etat estime) :
  - poussee de MODULE FIXE |T| = (1 - beta) T_max (beta = option beta=, meme reserve que le convexe), seule la direction est commandee ;
  - acceleration totale quadratique en temps a(s) = c0 + c1 s + c2 s^2, s in [0, tau], qui atteint (r_T, v_T, a_T) en s = tau
    (forme de Klumpp 1974, eq. de la 'quadratic guidance' [SUPPOSE : forme retrouvee par derivation, voir NOTES_P63.md de la Veille]) ;
    direction de poussee = (c0 - g)/|c0 - g| ;
  - t_go tau resolu a chaque pas pour que le module demande |c0(tau) - g| egale le module disponible (1 - beta) T_max / m
    (racine la plus proche du t_go precedent decompte ; a defaut, tau minimisant l'ecart) ; coefficients geles sous P63FRZ s ;
  - phase 1 (P63) : cible 'high gate' (hauteur p63h m au-dessus du site, p63d m en amont le long de la vitesse horizontale nominale,
    vitesse verticale -p63vz m/s, horizontale p63vh m/s vers le site, acceleration totale a_T = p63az m/s^2 verticale) ;
    phase 2 (approche) : bascule quand tau < p63sw s ; cible = porte XG (30 m, 0,5 m/s) avec a_T = 0 ;
  - allumage : vol balistique jusqu'a t0 + p63ign s (t0 = allumage nominal du convexe), p63ign choisi par tir 1-D sur le nominal sans bruit.
Usage : python mc_p63.py <options de mc_final_v4> guid=p63 p63ign=... [p63h= p63d= p63vz= p63vh= p63az= p63sw= p63frz=] ids=... out=...
        p63nav=perfect : estime = vrai (nominal sans bruit) ; p63disp=0 : pas de dispersion de l'etat vrai (nominal)."""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mc_final_v4 as F   # meme EKF (MEAS, Phi_Q, prop_est), memes tirages que mc_final_v4
M = F.M; A, model, ld, L, Sx = M.A, M.model, M.ld, M.L, M.Sx
kw = F.kw; C, Ci, UHs, PHs = F.C, F.Ci, F.UHs, F.PHs
P63H = float(kw.get('p63h', 500.0)); P63D = float(kw.get('p63d', 0.0)); P63VZ = float(kw.get('p63vz', 5.0)); P63VH = float(kw.get('p63vh', 0.0))
P63AZ = float(kw.get('p63az', 0.0)); P63SW = float(kw.get('p63sw', 20.0)); P63FRZ = float(kw.get('p63frz', 8.0)); P63DT = float(kw.get('p63dt', 2.0))
P63KAP = float(kw.get('p63kap', 1.0)); P63THR2 = int(kw.get('p63thr2', 0)); P63ROOT = kw.get('p63root', 'min'); P63ROOT2 = kw.get('p63root2', 'min'); P63IGN = float(kw.get('p63ign', 0.0)); P63NAV = kw.get('p63nav', 'ekf'); P63DISP = int(kw.get('p63disp', 1)); P63TF = float(kw.get('p63tmax', 3000.0))


def quad_coef(r, v, rT, vT, aT, T):
    """a(s) = c0 + c1 s + c2 s^2 avec r(T) = rT, v(T) = vT, a(T) = aT (acceleration totale)."""
    Mx = np.array([[T, T ** 2 / 2, T ** 3 / 3], [T ** 2 / 2, T ** 3 / 6, T ** 4 / 12], [1.0, T, T ** 2]])
    rhs = np.vstack([vT - v, rT - r - v * T, aT])
    return np.linalg.solve(Mx, rhs)   # lignes : c0, c1, c2 (chacune en 3D)


def to_model(r_s_km, v_s_kms, a_s_kms2):
    """Repere du site (km, km/s, km/s^2 ; origine au site) -> repere du modele (km, km/s) : convention de M.XG (C @ x[:3] = position relative au site)."""
    return Ci @ r_s_km, Ci @ v_s_kms, Ci @ a_s_kms2


P63THR = float(kw.get('p63thr', 0.78)); P63TMIN = float(kw.get('p63tmin', 0.10)); P63KL = int(kw.get('p63klump', 1)); P63JZ2 = float(kw.get('p63jz2', kw.get('p63jz', 1.0e-5)))


def throttle(na, amax, recovered, thr=None, tmin_frac=None, amax_full=None):
    """Routine de manette (Klumpp 1971, Throttle Routine ; NOTES_P63 4). na = |acceleration de poussee commandee|, amax = (1-beta) T_max / m.
    Avant reprise : module = amax tant que na >= thr * amax ; des que na < thr * amax, reprise (definitive, pas de zone interdite ici).
    Apres reprise : module = clip(na, tmin_frac * amax_full, amax). Retourne (module, recovered)."""
    thr = P63THR if thr is None else thr; tmin_frac = P63TMIN if tmin_frac is None else tmin_frac
    amax_full = amax if amax_full is None else amax_full
    if not recovered and na >= thr * amax: return amax, False
    return float(min(max(na, tmin_frac * amax_full), amax)), True


P63TGO = kw.get('p63tgo', 'mod'); P63TGO2 = kw.get('p63tgo2', P63TGO); P63JZ = float(kw.get('p63jz', 1.0e-5))   # mod : |demande| = disponible ; jerk : cubique de Klumpp (Eq. 12), jerk cible en portee p63jz m/s^3
EZ = [None, None]; P63EZ2 = kw.get('p63ez2', 'z')


def solve_tgo_jerk(xh, tgt, Tprev, Tlo=2.0, Thi=P63TF):
    """Klumpp 1974 Eq. (12) (NOTES_P63.md 3) avec T = -tau < 0 : J T^3 + 6 A_TZ T^2 + (18 V_TZ + 6 V_Z) T + 24 (R_TZ - R_Z) = 0,
    composantes Z = portee (direction horizontale nominale vers le site). Racine reelle tau in [Tlo, Thi] la plus proche de Tprev (sinon la plus grande)."""
    ez = EZ[0] if (tgt is not TGT2[0] or P63EZ2 == 'z') else EZ[1]; rT, vT, aT = tgt   # p63ez2=v : cubique sur l'axe vertical en phase 2 [ecart a Klumpp, SUPPOSE]
    co = [(P63JZ2 if tgt is TGT2[0] else P63JZ) * 1e-3, 6 * ez @ aT, 18 * ez @ vT + 6 * ez @ xh[3:6], 24 * (ez @ rT - ez @ xh[:3])]
    rts = [-r.real for r in np.roots(co) if abs(r.imag) < 1e-9 * max(1, abs(r)) and Tlo <= -r.real <= Thi]
    if not rts: return (float(Tprev) if Tprev is not None else Thi), False
    if Tprev is None: return float(max(rts)), True
    Tn = float(min(rts, key=lambda T: abs(T - Tprev)))
    if P63TGOC > 0 and abs(Tn - Tprev) > max(P63TGOC, 0.2 * Tprev):   # [reprise 02:50, SUPPOSE] continuite du t_go : la racine suivie a disparu
        return float(Tprev), False                                     # (portee restante ~0 en phase 2) -> t_go simplement decompte, pas de saut
    return Tn, True


TGT2 = [None]
P63BPROF = int(kw.get('p63bprof', 0))
P63IGNTHR = float(kw.get('p63ignthr', 0.85)); P63IGNLO = float(kw.get('p63ignlo', 150.0)); P63IGNHI = float(kw.get('p63ignhi', 300.0)); ETAIGN = [None]   # p63igm=demand
P63TGOC = float(kw.get('p63tgoc', 0.0))   # 0 : comportement d'origine ; > 0 : saut de t_go maximal admis (s), au-dela t_go decompte


def solve_tgo(xh, tgt, amax, Tprev, Tlo=2.0, Thi=P63TF, root=None):
    if (P63TGO if tgt is not TGT2[0] else P63TGO2) == 'jerk': return solve_tgo_jerk(xh, tgt, Tprev, Tlo, Thi)
    root = root or (P63ROOT if tgt is not TGT2[0] else P63ROOT2)
    rT, vT, aT = tgt; g = model.f(xh, np.zeros(4))[3:6]
    def f(T):
        c = quad_coef(xh[:3], xh[3:6], rT, vT, aT, T); return np.linalg.norm(c[0] - g) - amax
    if Tprev is None:
        Ts = np.arange(Thi, Tlo, -5.0) if root == 'max' else np.arange(Tlo, Thi, 5.0)
    else:
        Ts = np.r_[np.arange(Tprev, Tlo, -2.0)[::-1][::-1], np.arange(Tprev + 2.0, min(Thi, Tprev + 300.0), 2.0)]
        Ts = Ts[np.argsort(np.abs(Ts - Tprev))]
    fs = {}
    def fv(T):
        if T not in fs: fs[T] = f(T)
        return fs[T]
    if Tprev is None:   # p63root=min (defaut) : plus petite racine (balayage montant) ; max : plus grande (balayage descendant)
        for k in range(len(Ts) - 1):
            if np.sign(fv(Ts[k])) != np.sign(fv(Ts[k + 1])): a_, b_ = min(Ts[k], Ts[k + 1]), max(Ts[k], Ts[k + 1]); break
        else:
            return float(min(Ts, key=lambda T: abs(fv(T)))), False
    else:   # racine la plus proche de Tprev : on cherche un changement de signe dans un voisinage croissant
        a_ = b_ = None
        for d in np.arange(2.0, 302.0, 2.0):
            for lo, hi in ((Tprev - d, Tprev - d + 2.0), (Tprev + d - 2.0, Tprev + d)):
                if lo < Tlo or hi > Thi: continue
                if np.sign(fv(lo)) != np.sign(fv(hi)): a_, b_ = lo, hi; break
            if a_ is not None: break
        if a_ is None:   # pas de racine au voisinage : recherche globale (p63root), sinon t_go decompte [SUPPOSE]
            T2, ok2 = solve_tgo(xh, tgt, amax, None, Tlo, Thi, root)
            return (T2, True) if ok2 else (float(Tprev), False)
    fa = fv(a_)
    for _ in range(30):
        m_ = 0.5 * (a_ + b_); fm = f(m_)
        if np.sign(fm) == np.sign(fa): a_, fa = m_, fm
        else: b_ = m_
    return float(0.5 * (a_ + b_)), True


def run_p63(i, nom):
    seed, scen = M.seed, M.scen; SC = M.SC
    rng = np.random.default_rng(1000 * seed + i + (0 if scen == 'A' else 500000))
    t = nom['t']
    xt = nom['xi'].copy(); dsp = np.r_[SC['sr'] * rng.standard_normal(3), SC['sv'] * rng.standard_normal(3)]
    if P63DISP: xt[:6] += dsp
    XT0 = xt.copy()
    rn = np.random.default_rng(7000000 + 1000 * seed + i); rm = np.random.default_rng(9000000 + 1000 * seed + i)
    zz = rm.standard_normal(4); F.BMAP[0] = F.SMAP * (PHs @ zz[:3]) + F.SMAPZ * zz[3] * UHs
    P = np.diag(np.r_[[F.SER0 ** 2] * 3, [F.SEV0 ** 2] * 3, [F.SB ** 2] * 3]); F.BMH[0] = np.zeros(3)
    if F.EBIAS: P = np.pad(P, ((0, 3), (0, 3))); P[9:12, 9:12] = F.EBS ** 2 * PHs + F.EBSZ ** 2 * np.outer(UHs, UHs)
    e0 = np.sqrt(np.diag(P[:9, :9])) * rn.standard_normal(9); b = e0[6:9].copy(); bh = np.zeros(3)
    if P63NAV == 'perfect': e0[:] = 0; b[:] = 0
    xh = xt.copy(); xh[:3] -= Ci @ e0[:3] / L; xh[3:6] -= Ci @ e0[3:6] / L; xh0 = xh.copy()
    # cibles (repere modele)
    v_s = C @ nom['xi'][3:6]; vh = PHs @ v_s; eh = vh / np.linalg.norm(vh)
    TG1 = to_model(P63H * 1e-3 * UHs - P63D * 1e-3 * eh, -P63VZ * 1e-3 * UHs + P63VH * 1e-3 * eh, P63AZ * 1e-3 * UHs)
    TG2 = (M.XG[:3], M.XG[3:6], np.zeros(3))
    TGT2[0] = TG2; EZ[0] = Ci @ eh; EZ[1] = Ci @ UHs
    P63IGM = kw.get('p63igm', 'time'); assert P63IGM in ('time', 'fixed', 'range', 'demand'), P63IGM   # [c2] fixed = time (allumage force a t0 + p63ign) ; time : allumage a t0 + p63ign ; range : allumage quand la portee ESTIMEE (EKF) atteint la portee du nominal a t0 + p63ign (algorithme d'allumage simplifie, cf. Klumpp Fig. 11) [SUPPOSE]
    if P63IGM == 'range':
        xb_, _ = M.step_dense(nom['xi'].copy(), np.zeros(4), t[0], t[0] + P63IGN, ns=2); XIGN = float(eh @ (C @ xb_[:3]))
    ETAIGN[0] = None
    tic = time.time(); t0 = t[0]; tt = t0; hmin = 1e9; tnext = t0 + 45.0; PH = 1; Tg = None; nstep = 0; TRC = []; tsw = None; nnr = 0; tig = t0 + P63IGN
    BETA = M.BETA; BETA_ = BETA; frz = None;
    if P63BPROF:
        BP_ = F.BPROF; assert BP_ is not None, 'p63bprof=1 exige bprof=<bstar.json>'
        BPK_ = sorted(BP_); BPT_ = [t[k] for k in BPK_]
        def beta_t(tt_):
            kk_ = [k for k, tk in zip(BPK_, BPT_) if tt_ >= tk - 1e-9]; return BP_[kk_[-1]] if kk_ else BETA
    else:
        def beta_t(tt_): return BETA
    BMIN_ = [BETA]
    tend = None; SGN = [1.0]; REC = [False]; trec = None; thrlog = []
    while True:
        if P63NAV != 'perfect' and tt >= tnext - 1e-9:
            xh, P, bh = F.MEAS(xt, xh, P, bh, rn); tnext += 45.0
        if P63NAV == 'perfect': xh = xt.copy()
        dtq = P63DT
        if P63IGM == 'range' and tig > tt - 1e-9:
            xr_ = float(eh @ (C @ xh[:3])); vr_ = float(eh @ (C @ xh[3:6]))
            if xr_ >= XIGN - 1e-9: tig = tt
            else: tig = tt + max((XIGN - xr_) / vr_, 0.0) if vr_ > 0 else tt + 20.0
        if P63IGM == 'demand' and tig > tt - 1e-9:   # [reprise 02:45] allumage sur la DEMANDE estimee (Klumpp Fig. 11, simplifie) : allumer des que
            # eta = |c0(t_go jerk) - g| / ((1-beta) T_max / m), calcule sur l'estime EKF vers la cible haute, atteint p63ignthr ; fenetre [t0+p63ignlo, t0+p63ignhi]
            if tt >= t0 + P63IGNLO - 1e-9:
                am_ = (1 - beta_t(tt)) * ld.T_max / L * np.exp(-xh[6]); T_, _ = solve_tgo(xh, TG1, P63KAP * am_, None)
                c_ = quad_coef(xh[:3], xh[3:6], *TG1, T_); eta_ = float(np.linalg.norm(c_[0] - model.f(xh, np.zeros(4))[3:6]) / am_)
                if eta_ >= P63IGNTHR or tt >= t0 + P63IGNHI - 1e-9: tig = tt; ETAIGN[0] = round(eta_, 4)
                else: tig = tt + P63DT
            else: tig = t0 + P63IGNLO
        if tt < tig - 1e-9:   # vol balistique avant allumage
            dtq = min(P63DT * 10, tig - tt); w = np.zeros(4)
            if P63IGM == 'fixed':   # [c2] meme decoupage du vol balistique que p63igm=demand (pas de 2 s des t0+p63ignlo) : a p63ign = t_ign de demand, tirage identique
                dtq = min(dtq, (t0 + P63IGNLO - tt) if tt < t0 + P63IGNLO - 1e-9 else P63DT)
        else:
            BETA_ = beta_t(tt); BMIN_[0] = min(BMIN_[0], BETA_); amax = (1 - BETA_) * ld.T_max / L * np.exp(-xh[6])
            tgt = TG1 if PH == 1 else TG2
            if frz is None:
                Tg, okr = solve_tgo(xh, tgt, P63KAP * amax, None if Tg is None else max(Tg - dtq_prev, 2.0))
                nnr += (not okr)
                if PH == 1 and Tg < P63SW: PH = 2; tsw = tt; Tg, okr = solve_tgo(xh, TG2, P63KAP * amax, None); tgt = TG2
                if PH == 2 and Tg < P63FRZ:
                    frz = (tt, tt + Tg, quad_coef(xh[:3], xh[3:6], *tgt, Tg))
            g = model.f(xh, np.zeros(4))[3:6]
            if frz is None: c = quad_coef(xh[:3], xh[3:6], *tgt, Tg); acmd = c[0] - g
            else:
                s_ = tt - frz[0]; c = frz[2]; acmd = c[0] + c[1] * s_ + c[2] * s_ ** 2 - g
                if tt >= frz[1] - 1e-9: tend = tt; break
                dtq = min(dtq, frz[1] - tt)
            na = np.linalg.norm(acmd)
            if P63KL:   # routine de manette de Klumpp
                amag, rec = throttle(na, amax, REC[0], amax_full=amax / (1 - BETA_))
                if rec and not REC[0]: trec = tt
                REC[0] = rec
                u = acmd / na * amag * np.exp(xh[6] - xt[6]); w = np.r_[u, np.linalg.norm(u)]; acmd = None
                if nstep % 10 == 0: thrlog.append((round(tt - t0, 1), round(na / amax, 3), round(amag / amax, 3)))
            elif PH == 2 and P63THR2:   # [variante NON conforme au module fixe] manette vers le bas seulement en phase 2 : |T| = min(|demande|, (1-beta) T_max)
                u = acmd / na * min(na, amax) * np.exp(xh[6] - xt[6]); w = np.r_[u, np.linalg.norm(u)]; acmd = None
            elif na < amax and P63KAP < 1 and P63TGO == 'mod':   # [SUPPOSE] marge : l'exces de module est 'gaspille' en travers (signe alterne a chaque pas), module total = amax
                ep = np.cross(acmd, Ci @ UHs); ep = ep / np.linalg.norm(ep); acmd = acmd + SGN[0] * np.sqrt(amax ** 2 - na ** 2) * ep; SGN[0] = -SGN[0]
            if acmd is not None:
                u = acmd / np.linalg.norm(acmd) * amax * np.exp(xh[6] - xt[6])   # module de POUSSEE fixe : acceleration = (1-beta) T_max / m_vraie
                w = np.r_[u, np.linalg.norm(u)]
        dtq_prev = dtq
        if TRACE and nstep % 10 == 0: TRC.append(dict(t=round(tt - t0, 1), ph=PH, tgo=None if Tg is None else round(Tg, 1), h_m=round(M.hgt(xt) * L, 1), vz=round(float(UHs @ (C @ xt[3:6]) * L), 2), vh=round(float(np.linalg.norm(PHs @ (C @ xt[3:6])) * L), 2), x_m=round(float(eh @ (C @ xt[:3]) * L), 1), m=round(float(np.exp(xt[6])), 1)))
        xn_, hs_ = M.step_dense(xt, w, tt, tt + dtq, ns=8); hmin = min(hmin, hs_)
        if P63NAV != 'perfect':
            Phi, Qd = F.Phi_Q(xh, dtq); P = Phi @ P @ Phi.T + Qd
            wm = w.copy(); wm[:3] = w[:3] + Ci @ (b - bh) / L
            xh = F.prop_est(xh, wm, tt, tt + dtq)
            nz = np.linalg.cholesky(Qd[:6, :6] + 1e-18 * np.eye(6)) @ rn.standard_normal(6)
            xh[:3] += Ci @ nz[:3] / L; xh[3:6] += Ci @ nz[3:6] / L
            b = b + np.sqrt(F.QB * dtq) * rn.standard_normal(3); xh[6] = xn_[6]
        else: xh = xn_.copy()
        xt = xn_; tt += dtq; nstep += 1
        if hs_ < -1e-3 or tt - t0 > 6000 or xt[6] < np.log(ld.m_dry): break
    fuel_brk = float(ld.m0 - np.exp(xt[6]))
    gr = C @ xt[:3] - M.HG * M.UH; gv = C @ xt[3:6] + M.VG * M.UH; gate_err = (float(np.linalg.norm(gr) * L), float(np.linalg.norm(gv) * L))
    eb = (xh - xt)[:6]; crashed = hmin < -1e-3
    if crashed or tend is None: td = dict(landed=False, t_term=0, vz=np.nan, vh=np.nan, rh=np.nan, hmin_before=hmin)
    else: xt, td = M.terminal(xt, tt, eb, kp=float(kw.get('kp', 0.02)))
    fuel = float(ld.m0 - np.exp(xt[6])); vz, vh_, rh = td['vz'], td['vh'], td['rh']
    ok = bool(td['landed'] and hmin > 0 and abs(vz) <= 1.5 and vh_ <= 0.5 and rh < 100 and fuel <= 274.0)
    why = [] if ok else [w_ for w_, c_ in (('surface_freinage', hmin <= 0), ('pas_pose', not td['landed']), ('vz', not abs(vz) <= 1.5), ('vh', not vh_ <= 0.5), ('rh', not rh < 100), ('ergols', fuel > 274)) if c_]
    xs_f = C @ xt[:3] * L; bm = F.BMAP[0]
    out = dict(guid='p63', i=i, ok=ok, why=why, gate_err_m=round(gate_err[0], 2), gate_err_v=round(gate_err[1], 3), fuel=round(fuel, 3), fuel_brk=round(fuel_brk, 3),
               td={k: (float(v) if isinstance(v, (float, np.floating)) else v) for k, v in td.items()}, hmin_cont_m=round(hmin * L, 2), t_burn_s=round(tt - tig, 1), t_switch_s=None if tsw is None else round(tsw - t0, 1), t_recov_s=None if trec is None else round(trec - t0, 1), t_gate_s=None if tend is None else round(tend - t0, 1), marge_recov_s=None if (trec is None or tend is None) else round(tend - trec, 1),
               n_noroot=nnr, n_steps=nstep, e_ign_r_m=round(float(np.linalg.norm((xh0 - XT0)[:3]) * L), 1), orb=M.ORB,
               bmap_h_m=round(float(np.linalg.norm(PHs @ bm)), 2), rh_map_m=round(float(np.linalg.norm(PHs @ (xs_f + bm))), 2),
               nav_gate=dict(r_m=round(float(np.linalg.norm(eb[:3]) * L), 2), v=round(float(np.linalg.norm(eb[3:]) * L), 4)),
               cfg=dict(p63igm=kw.get('p63igm', 'time'), t_ign_s=round(tig - t[0], 2), eta_ign=ETAIGN[0], p63ignthr=P63IGNTHR, p63ignlo=P63IGNLO, p63ignhi=P63IGNHI, p63tgoc=P63TGOC, p63ez2=P63EZ2, p63klump=P63KL, p63thr=P63THR, p63tmin=P63TMIN, p63jz2=P63JZ2, p63thr2=P63THR2, p63tgo2=P63TGO2, p63kap=P63KAP, p63root2=P63ROOT2, p63tgo=P63TGO, p63jz=P63JZ, p63root=P63ROOT, p63ign=P63IGN, p63h=P63H, p63d=P63D, p63vz=P63VZ, p63vh=P63VH, p63az=P63AZ, p63sw=P63SW, p63frz=P63FRZ, p63dt=P63DT, beta=BETA, p63bprof=P63BPROF, beta_min=BMIN_[0], nav=P63NAV, disp=P63DISP),
               cpu=round(time.time() - tic, 1))
    if TRACE: out['trace'] = TRC; out['thr'] = thrlog
    return out


TRACE = F.TRACE

if __name__ == '__main__':
    nom = M.nominal()
    f = open(HERE + '/' + kw.get('out', 'P63.jsonl'), 'a')
    i0 = int(kw.get('i0', 0)); ids = [int(s) for s in kw['ids'].split(',')] if 'ids' in kw else range(i0, i0 + int(kw.get('n', 1)))
    for i in ids:
        try: r = run_p63(i, nom)
        except Exception as e_:
            import traceback; r = dict(i=i, ok=False, exc=repr(e_), tb=traceback.format_exc()[-2000:], orb=M.ORB, guid='p63')
        print(json.dumps({k: v for k, v in r.items() if k not in ('trace', 'thr')}), flush=True); f.write(json.dumps(r) + '\n'); f.flush()
