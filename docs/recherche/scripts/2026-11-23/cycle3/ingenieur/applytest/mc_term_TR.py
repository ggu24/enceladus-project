"""[Copie Theoricien cycle 3 : + regle de trust region adaptee a l'innovation, options kappa=, cf. regle_TR.md]
VARIANTE mc_seq_beta.py : reserve de poussee beta (defaut 3 %) dans le planificateur, beta_j = beta (1 - j/N).
MC de la chaine sequentielle NRHO L2 (h_p = 2 km, t_lead = 960 s, t_b = 1800 s fixe, Nb = 40) sous deux scenarios de navigation.
Modele (Reviewer, cycle 5) :
  - etat VRAI a l'allumage = nominal + d, d ~ N(0, diag(sr^2 I3, sv^2 I3)) (dispersion par axe, repere du modele) ; masse exacte ;
    desorbitation et vol balistique non disperses (la dispersion est posee directement a l'allumage).
  - etat ESTIME = vrai + e_j, e_j Gauss-Markov (rho = 0.9 entre replanifications), marginale N(0, diag(ser_j^2, sev_j^2)),
    ser_j, sev_j decroissent lineairement de (ser0, sev0) a l'allumage a (serf, sevf) au dernier noeud (TRN / altimetre).
  - guidage : SCvx de freinage converge depuis l'estime a l'allumage (warm start = solution nominale), puis RTI
    (une resolution convexe par replanification, jusqu'a kmax = 3 si |nu| > 1e-6, horizon decroissant, Delta = 0.5) aux noeuds 4, 8, ..., 36, 38 ;
    SCvx initial plafonne a it0 = 12 iterations (45 s/noeud) ;
    entre deux replanifications : rejeu non lineaire 'poussee tenue' (A.one_step_TG) du plan courant sur l'etat vrai.
  - succes : |r_f| < 100 m, |v_f| < 1 m/s, ergols totaux (desorbitation + freinage) <= 274 kg, pas de passage sous la surface (> -10 m).
Usage : python mc_seq.py scen=A n=100 seed=1 out=mcA.jsonl
"""
import sys, os, json, time, pickle, numpy as np, cvxpy as cp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # [Ingenieur 17 nov.] seq.py copie localement (2026-11-13/cycle4/theoricien)
import seq
import autonomy.targeting as T_
A = seq.A; model, ld, L, AS, Sx = seq.model, seq.ld, seq.L, seq.AS, seq.Sx
G0 = 9.80665
kw = dict(a.split('=', 1) for a in sys.argv[1:])
if 'tmax' in kw: object.__setattr__(ld, 'T_max', float(kw['tmax']))   # [Ingenieur 22 nov. c2] tmax=<N> : poussee max ; Lander est un dataclass FIGE, modifie EN PLACE (instance unique partagee A.ld = seq.ld = model.lander) ; absent : 500 N (simulation/descent.py l. 37), code d'origine
scen, n, seed = kw.get('scen', 'A'), int(kw.get('n', 100)), int(kw.get('seed', 1))
# [km, km/s]
SC = dict(A=dict(sr=0.300, sv=0.3e-3, ser0=0.050, sev0=0.05e-3, serf=0.005, sevf=0.02e-3),
          B=dict(sr=1.500, sv=1.5e-3, ser0=0.300, sev0=0.30e-3, serf=0.020, sevf=0.10e-3))[scen]
for k in list(SC):
    if k in kw: SC[k] = float(kw[k])
HERE = os.path.dirname(os.path.abspath(__file__))
ORB = kw.get('orb', 'NRHO L2')   # [cycle1 16 nov., Reviewer] orbite de Boone de depart
HOMOT = int(kw.get('homot', 1))   # [Ingenieur 17 nov., Q51] homotopie par defaut ; homot=0 : seq.target (Newton direct, ancien L2)
TWS = '' if not any(k_ in kw for k_ in ('tmax', 'tb', 'tlead')) else '_T%g_tb%g_tl%g' % (ld.T_max, float(kw.get('tb', 1800.0)), float(kw.get('tlead', 960.0)))   # [c2] cache nominal par T/W (vide : nom d'origine)
NOM = kw.get('nomcache', HERE + '/nominal_' + ORB.replace(' ', '_') + ('' if HOMOT else '_seqtarget') + TWS + '.pkl')
TGTOL = float(kw.get('tgtol', 1.0))   # m : tolerance sur l'erreur au periapse (Q51) ; voir TargetingError
TGIT = int(kw.get('tgit', 60))       # iterations de Newton max par pas d'homotopie (tgit=1 : non-convergence forcee pour test)


TargetingError = T_.TargetingError
Nb, TB, TLEAD, HP = 40, float(kw.get('tb', 1800.0)), float(kw.get('tlead', 960.0)), 2.0   # [Ingenieur 22 nov. c2] tb=, tlead= optionnels (s) ; defauts d'origine


def target_homot(x0, hp, tp, nstep=4, itmax=None):
    """[Q51] autonomy.targeting.target_homot (homotopie de o9.target) sur le modele de seq."""
    return T_.target_homot(model, x0, hp, tp, nstep=nstep, itmax=TGIT if itmax is None else itmax)


def check_target(err_m, rv, meth):
    """[Q51] autonomy.targeting.check_target : TargetingError si erreur au periapse > tgtol (1 m par defaut)."""
    T_.check_target(err_m, rv, tol_m=TGTOL, what='(%s, %s)' % (meth, ORB))


def nominal():
    if os.path.exists(NOM) and not int(kw.get('nocache', 0)): return _feas_ok(pickle.load(open(NOM, 'rb')))
    x0 = A.start_state(ORB, 'apo'); tp, _ = A.time_to_periapsis(x0, 9 * 3600)
    if int(kw.get('homot', 1)):   # [cycle3 16 nov., Theoricien] homotopie + pas bornes de o9.py (2026-11-13/cycle4, l. 20-41) : branche 6,4 m/s
        dv, T, err, rv = target_homot(x0, HP, tp)
    else:
        dv, T, err, _, _ = seq.target(x0, HP, tp); rv = 0.0
    check_target(err, rv, 'homotopie' if HOMOT else 'seq.target')
    dvn = float(np.linalg.norm(dv) * L); m1 = ld.m0 * np.exp(-dvn / (ld.isp * G0))
    x1 = x0.copy(); x1[3:6] += dv; x1[6] = np.log(m1)
    ti = T - TLEAD; xi = seq.ball(x1, 0.0, ti); t = np.linspace(ti, ti + TB, Nb + 1)
    r, X, W = seq.brake(xi, t, iters=60, **(dict(tmin=TMIN, tminlin=TMINLIN) if TMIN > 0 else {}))
    d = dict(xi=xi, t=t, X=X, W=W, r=r, dv_deorb=dvn, fuel_deorb=ld.m0 - m1)
    d.update(err_m=float(err), method='homotopie' if HOMOT else 'seq.target', orb=ORB, T_peri=float(T))
    _feas_ok(d)   # [Ingenieur 23 nov. c1] AVANT la mise en cache : un nominal infaisable n'est jamais ecrit ni utilise
    tmp = NOM + '.%d.tmp' % os.getpid(); pickle.dump(d, open(tmp, 'wb')); os.replace(tmp, NOM); return d   # ecriture atomique (2 flux)


def _feas_ok(d):
    """[Ingenieur 23 nov. c1] refuse un nominal infaisable (seq.py l. 105 : hmin > -10 m, nu < 1e-6, ecart final < 50 m et < 0,5 m/s) ; nofeas=1 : ancien comportement."""
    if not d['r']['feas'] and not int(kw.get('nofeas', 0)):
        raise TargetingError('nominal infaisable (T_max %g N, TB %g s, TLEAD %g s) : nu %.3g, ecart %.3g m / %.3g m/s' % (ld.T_max, TB, TLEAD, d['r']['nu'], d['r']['miss_r_m'], d['r']['miss_v_ms']))
    return d


BETA = float(kw.get("beta", 0.03))
HOVER = int(kw.get("hover", 0)); HG = float(kw.get("hg", 0.050)); VG = float(kw.get("vg", 0.001)); HFLOOR = float(kw.get("hfloor", 0.040)) if HG > 0 else 0.0
UH = model.r_site / np.linalg.norm(model.r_site)
XG = np.r_[np.linalg.solve(model.C, HG * UH), np.linalg.solve(model.C, -VG * UH)] if HG > 0 else np.zeros(6)
GATE = float(kw.get("gate", 0)); BCONST = int(kw.get("bconst", 0)); GK = int(kw.get("gk", 6))
SOFT = int(kw.get('soft', 0)); BR = float(kw.get('br', 0.030)); BV = float(kw.get('bv', 0.5e-3)); WG = float(kw.get('wg', 0.1))   # km, km/s
TF = [1.0 - BETA]   # reserve de poussee vue par le planificateur, decroissante lineairement avec le temps (0 au dernier noeud)
TMIN = float(kw.get('tmin', 0.0)); TMINLIN = int(kw.get('tminlin', 0))   # [Ingenieur 18 nov. c3] poussee minimale rho1 = tmin T_max (0 : code inchange)
GAPS = []   # [c3] par sous-probleme resolu : max_k (sigma_k - ||u_k||) / (T_max e^{-z_k}) (exactitude de la relaxation), rempli seulement si tmin > 0
# [Ingenieur 19 nov. c1, Q69] mesure de varsigma a CHAQUE sous-probleme resolu, y compris tmin = 0 : GTR = [(contexte, iteration, max_k varsigma_k)]
GTR = []; CTX = ['?']; LASTG = [None]
HSUB = int(kw.get('hsub', 0)); HSUBH = float(kw.get('hsubh', 1.5))   # km : seuil d'altitude de reference des sous-noeuds   # [Ingenieur 19 nov. c3] 1 : plancher HFLOOR aussi en 3 sous-noeuds par intervalle (0 : code inchange)
DHF = [1.0]   # [Ingenieur 19 nov. c2, A'] facteur (1 - delta_hat) de la borne basse T_min (fixe par mc_final_vert2.py, dhat=2)
TTERM = float(kw.get('tterm', TMIN))   # [19 c1, Q70] poussee minimale chi en phase terminale (< 50 m) et dans le filet ; defaut = tmin (0 : code inchange)
TTR = []   # [19 c1] fraction ||T||/T_max commandee a chaque pas de la phase terminale / du filet (enregistree aussi a tmin = 0)
if TMIN > 0 and 'nomcache' not in kw: NOM = NOM[:-4] + '_tmin%g%s.pkl' % (TMIN, 'lin' if TMINLIN else '')


DIAG = int(kw.get('diag', 0)); LASTSUB = [None]   # [Ingenieur 21 nov. nuit c2] diag=1 : etat du dernier sous-probleme (lecture seule ; aucun effet sur le calcul)


def sub(t, x0, X, W, Delta, lam=1e3):
    N = len(t) - 1
    Ad, Bd, cd = A.zoh_holdT(t, X, W)
    xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7))
    xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
    cons = [xx[0] == x0]
    for k in range(N):
        zr = X[k, 6]
        cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k]),
                 cp.norm(us[k]) <= ss[k], ss[k] >= 0, sg[k] <= TF[0] * ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
        if TMIN > 0:   # [c3] borne basse LCvx sigma >= rho1 e^{-z0}(1 - dz + dz^2/2) (tminlin=1 : linearisee), z0 = reference SCvx
            dz = xx[k, 6] - zr
            cons += [sg[k] >= DHF[0] * TMIN * ld.T_max / L * np.exp(-zr) * (1 - dz + (0 if TMINLIN else 0.5 * cp.square(dz)))]   # [19 c2] DHF = 1 - delta_hat (dhat=2), 1 sinon
        if k == 0: continue
        p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
        if np.linalg.norm(p_) - model.R / L < 0: continue
        cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= HFLOOR]
    if HSUB and HFLOOR > 0:   # [Ingenieur 19 nov. c3] plancher HFLOOR aux SOUS-NOEUDS s = 1/4, 1/2, 3/4 de chaque [t_k, t_k+1] : position d'Hermite cubique
        # (lineaire en x_k, x_k+1), linearisee autour de la reference ; seulement sur les intervalles dont la reference passe sous HSUBH (vectorise)
        dts = np.diff(np.asarray(t, float)); low = np.array([min(hgt(X[k]), hgt(X[k + 1])) < HSUBH for k in range(N)])
        for s_ in (0.25, 0.5, 0.75):
            c0, c2 = 2 * s_ ** 3 - 3 * s_ ** 2 + 1, -2 * s_ ** 3 + 3 * s_ ** 2; c1, c3 = (s_ ** 3 - 2 * s_ ** 2 + s_) * dts, (s_ ** 3 - s_ ** 2) * dts
            RR = c0 * X[:N, :3] + c1[:, None] * X[:N, 3:6] + c2 * X[1:N + 1, :3] + c3[:, None] * X[1:N + 1, 3:6]
            Pp = model.r_site / L + RR @ model.C.T; nr = np.linalg.norm(Pp, axis=1); hh = nr - model.R / L; G = (Pp / nr[:, None]) @ model.C
            m_ = low & ((hh >= 0) | (HSUB >= 2))   # [Ingenieur 20 nov. c1] hsub=2 : sous-noeuds dont la reference passe sous la surface AUSSI contraints (hsub=1 : code du 19 inchange)
            if not m_.any(): continue
            G = G * m_[:, None]; rhs = np.where(m_, HFLOOR - hh + np.sum(G * RR, axis=1), -1e3)
            RX = c0 * xx[:N, :3] + cp.multiply(np.tile(c1[:, None], (1, 3)), xx[:N, 3:6]) + c2 * xx[1:N + 1, :3] + cp.multiply(np.tile(c3[:, None], (1, 3)), xx[1:N + 1, 3:6])
            cons += [cp.sum(cp.multiply(G, RX), axis=1) >= rhs]
    if GATE > 0:   # porte terminale : cone d'approche (sommet au site) sur les GK derniers noeuds hors noeud final
        uh = model.r_site / np.linalg.norm(model.r_site); P = np.eye(3) - np.outer(uh, uh)
        for k in range(max(1, N - GK), N):
            rel = model.C @ xx[k, :3]
            cons += [uh @ rel >= np.tan(np.radians(GATE)) * cp.norm(P @ rel)]
    cons += [xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
    if SOFT:   # R1 : porte en ensemble terminal (boite dans le repere du site) + penalite l1 sur l'ecart, plancher dur garde
        dr = model.C @ (xx[N, :3] - XG[:3]); dv = model.C @ (xx[N, 3:6] - XG[3:6])
        cons += [cp.abs(dr) <= BR, cp.abs(dv) <= BV]
        Jg = WG * lam * (cp.sum(cp.abs(dr)) / Sx[0] + cp.sum(cp.abs(dv)) / Sx[3])
    else:
        cons += [xx[N, :6] == XG]; Jg = 0
    p = cp.Problem(cp.Minimize(-(xx[N, 6] - x0[6]) * 100 + lam * cp.sum(cp.abs(nu)) + Jg), cons)
    try:
        p.solve(solver='CLARABEL')
    except Exception:
        if DIAG: LASTSUB[0] = dict(st='exc', Delta=float(Delta), N=N)
        return 'exc', None, None, np.nan, None
    if p.status not in ('optimal', 'optimal_inaccurate'):
        if DIAG: LASTSUB[0] = dict(st=p.status, Delta=float(Delta), N=N)
        return p.status, None, None, np.nan, None
    if DIAG:   # [21 c2] nu par noeud, trust region active, saturation de la borne haute, plancher, porte du plan, termes du cout
        xv = xx.value; sv = sg.value; zr = X[:N, 6]; cap = TF[0] * ld.T_max / L * np.exp(-zr) * (1 - (xv[:N, 6] - zr))
        nun = np.abs(nu.value).max(axis=1); ra = sv / cap; drv = model.C @ (xv[N, :3] - XG[:3]) * L; dvv = model.C @ (xv[N, 3:6] - XG[3:6]) * L
        LASTSUB[0] = dict(ctx=CTX[0], st=p.status, Delta=float(Delta), N=N, nu=float(nun.max()), nu_k=int(nun.argmax()), nu_n=int((nun > 1e-6).sum()),
                          nu_comp=[float(v) for v in np.abs(nu.value).max(axis=0)], tr=float(np.abs(xs.value - X / Sx).max() / Delta),
                          sat_max=float(ra.max()), n_sat=int((ra > 0.999).sum()), sat0=float(ra[0]), TF=float(TF[0]),
                          hmin_plan_m=float(min(hgt(xv[k]) for k in range(N + 1)) * L), hfloor_m=float(HFLOOR * L),
                          gate_dr_m=[float(v) for v in drv], gate_dv_ms=[float(v) for v in dvv], br_m=float(BR * L), bv_ms=float(BV * L),
                          J=float(p.value), J_nu=float(lam * np.abs(nu.value).sum()), J_gate=float(Jg.value) if SOFT else 0.0,
                          fuel_plan_kg=float(np.exp(x0[6]) - np.exp(xv[N, 6])))
    if TMIN > 0:
        Wv = np.c_[u.value, sg.value]; GAPS.append(float(relax_gap(xx.value, Wv).max()))
    g_ = relax_gap(xx.value, np.c_[u.value, sg.value]); LASTG[0] = g_; GTR.append((CTX[0], sum(1 for g in GTR if g[0] == CTX[0]), float(g_.max())))   # (noeud de replanification, n-ieme sous-probleme resolu, max varsigma)   # [19 c1] toujours
    return p.status, xx.value, np.c_[u.value, sg.value], float(np.abs(nu.value).max()), p.value


def relax_gap(X, W):
    """[c3] (sigma_k - ||u_k||) / (T_max e^{-z_k}) par noeud (0 si la relaxation est exacte)."""
    return (W[:, 3] - np.linalg.norm(W[:, :3], axis=1)) / (ld.T_max / L * np.exp(-X[:len(W), 6]))


def scvx(t, x0, X, W, iters=30, lam=1e3):
    """SCvx converge (meme logique de trust region que seq.brake), warm start (X, W)."""
    N = len(t) - 1; X = X.copy(); W = W.copy(); X[0] = x0

    def Jnl(X, W):
        D = np.array([X[k + 1] - A.one_step_TG(X[k], W[k], t[k], t[k + 1]) for k in range(N)])
        return -(X[-1, 6] - X[0, 6]) * 100 + lam * np.sum(np.abs(D / Sx)) + lam * np.sum(np.abs((X[-1, :6] - XG) / Sx[:6]))
    J_old = Jnl(X, W); Delta = 1.0; nuv = np.nan; it = 0
    for it in range(iters):
        st, Xn, Wn, nuv_, pv = sub(t, x0, X, W, Delta, lam)
        if Xn is None:
            Delta *= 0.5
            if Delta < 1e-4: break
            continue
        Jn = Jnl(Xn, Wn); rho = (J_old - Jn) / max(J_old - pv, 1e-12); dmax = np.abs((Xn - X) / Sx).max()
        if rho < 0.1 and dmax > 1e-6:
            Delta *= 0.5
            if Delta < 1e-4: break
            continue
        X, W, J_old, nuv = Xn, Wn, Jn, nuv_
        if rho > 0.7: Delta = min(Delta * 2, 50)
        if dmax < 1e-5 and nuv < 1e-8: break
    return X, W, it + 1, nuv


def gap_win(X, W, nwin):
    """[19 c1] max_k varsigma_k sur les nwin premieres commandes du plan (celles executees avant la prochaine replanification)."""
    return float(relax_gap(X, W)[:max(1, nwin)].max())


def project(X, W, nwin):
    """[19 c1] repli (c) du garde-fou : sur les nwin premieres commandes, sigma_k := ||u_k|| si ||u_k|| >= chi T_max e^{-z_k},
    sinon u_k := sigma_k u_k/||u_k|| (pousse ce que le plan brule ; garde T_min). Renvoie W corrige et le nombre de noeuds modifies."""
    W = W.copy(); nm = 0
    for k in range(min(nwin, len(W))):
        a = ld.T_max / L * np.exp(-X[k, 6]); nu_ = float(np.linalg.norm(W[k, :3]))
        if (W[k, 3] - nu_) / a <= GTHR: continue
        nm += 1
        if nu_ >= DHF[0] * TMIN * a or nu_ < 1e-15: W[k, 3] = nu_
        else: W[k, :3] *= W[k, 3] / nu_
    return W, nm


GUARD = int(kw.get('guard', 1)); GTHR = float(kw.get('gthr', 1e-4)); GEXTRA = int(kw.get('gextra', 10))   # [19 c1, Q69] garde-fou (guard=0 : coupe)


def tfloor(u, umax):
    """[19 c1, Q70] ||T|| >= chi T_max moteur allume (chi = tterm), SANS retourner le vehicule : composante verticale (repere du site)
    bornee a >= 0 (pas de poussee vers le bas), puis, si ||u|| < chi umax, composante verticale relevee a sqrt((chi umax)^2 - |u_h|^2)
    (horizontale conservee). Acceleration descendante maximale = g - chi T_max/m. tterm = 0 : u inchange. Enregistre ||u||/umax."""
    nu_ = float(np.linalg.norm(u))
    if TTERM > 0:
        us = model.C @ u; uz = max(float(UH @ us), 0.0); uh = us - float(UH @ us) * UH
        if np.linalg.norm(uz * UH + uh) < TTERM * umax: uz = np.sqrt(max((TTERM * umax) ** 2 - float(uh @ uh), 0.0))
        u = np.linalg.solve(model.C, uz * UH + uh); nu_ = float(np.linalg.norm(u))
    TTR.append(nu_ / umax); return u, nu_


def hgt(x): return float(np.linalg.norm(model.r_site / L + model.C @ x[:3]) - model.R / L)


def step_dense(x, w, t0, t1, ns=90):
    """Pas 'poussee tenue' identique a A.one_step_TG, avec sortie dense : hauteur minimale VRAIE en continu sur l'intervalle."""
    from scipy.integrate import solve_ivp
    p = np.exp(x[6]) * np.asarray(w, float)
    sol = solve_ivp(lambda s_, y: model.f(y, p / np.exp(y[6])), (t0, t1), np.asarray(x, float), method='DOP853', rtol=1e-11, atol=1e-11, dense_output=True)
    ts = np.linspace(t0, t1, ns); Y = sol.sol(ts)
    return sol.y[:, -1], min(hgt(Y[:, q]) for q in range(ns))


def terminal(x, t0, eb, dt=0.5, tmax=300.0, kv=0.3, kp=0.02):
    """Phase verticale : consigne de vitesse -VG le long de la verticale, rappel horizontal sur la position du site, estime = vrai + biais eb.
    Commande w (acceleration de poussee, unites du modele) = compensation de f naturelle (estimee) + retour ; |w| <= T_max/(L m). Integration dans le modele complet."""
    from scipy.integrate import solve_ivp
    Ci = np.linalg.inv(model.C); P = np.eye(3) - np.outer(UH, UH); tt = t0; hmin_b = 1e9
    for _ in range(int(tmax / dt)):
        xh = x.copy(); xh[:6] += eb
        r_s = model.C @ xh[:3]; v_s = model.C @ xh[3:6]
        vdz = VG
        if HOVER and np.linalg.norm(P @ v_s) * L > 0.2: vdz = 0.0   # stationnaire tant que la vitesse horizontale estimee depasse 0,2 m/s
        if HOVER and UH @ r_s * L < 2.0: vdz = VG   # sous 2 m : on descend quoi qu'il arrive
        a_s = kv * (-vdz * UH - v_s) + kp * (-(P @ r_s))
        a_s = a_s + kv * 0  # (rappel horizontal en vitesse inclus dans kv)
        fn = model.f(np.r_[xh[:6], xh[6]], np.zeros(4))[3:6]
        u = Ci @ a_s - fn; umax = ld.T_max / L * np.exp(-x[6]); nu_ = np.linalg.norm(u)
        if nu_ > umax: u = u * umax / nu_; nu_ = umax
        u, nu_ = tfloor(u, umax)   # [19 c1]
        w = np.r_[u, nu_]; p = np.exp(x[6]) * w
        ev = lambda s_, y: hgt(y); ev.terminal = True; ev.direction = -1
        sol = solve_ivp(lambda s_, y: model.f(y, p / np.exp(y[6])), (tt, tt + dt), x, method='DOP853', rtol=1e-10, atol=1e-12, events=ev)
        x = sol.y[:, -1]; tt = sol.t[-1]
        if sol.status == 1:
            v_s = model.C @ x[3:6]; vz = float(UH @ v_s * L); vh = float(np.linalg.norm(P @ v_s) * L); rh = float(np.linalg.norm(P @ (model.C @ x[:3])) * L)
            return x, dict(landed=True, t_term=round(tt - t0, 1), vz=round(vz, 3), vh=round(vh, 3), rh=round(rh, 2), hmin_before=hmin_b)
        hmin_b = min(hmin_b, hgt(x))
    return x, dict(landed=False, t_term=tmax, vz=np.nan, vh=np.nan, rh=np.nan, hmin_before=hmin_b)


def run(i, nom):
    rng = np.random.default_rng(1000 * seed + i + (0 if scen == 'A' else 500000))
    t = nom['t']; N = len(t) - 1
    xt = nom['xi'].copy(); xt[:3] += SC['sr'] * rng.standard_normal(3); xt[3:6] += SC['sv'] * rng.standard_normal(3)
    d0 = (float(np.linalg.norm(xt[:3] - nom['xi'][:3]) * L), float(np.linalg.norm(xt[3:6] - nom['xi'][3:6]) * L))
    JT = float(kw.get('jt', 0))   # >0 : convergence exponentielle de la connaissance (TRN des l'allumage), constante JT noeuds
    JON = int(kw.get('jon', 0))   # TRN active seulement a partir du noeud JON (connaissance d'allumage gardee avant)
    if JT > 0 and JON > 0: sig = lambda j: (SC['ser0'], SC['sev0']) if j < JON else (SC['serf'] + (SC['ser0'] - SC['serf']) * np.exp(-(j - JON) / JT), SC['sevf'] + (SC['sev0'] - SC['sevf']) * np.exp(-(j - JON) / JT))
    elif JT > 0: sig = lambda j: (SC['serf'] + (SC['ser0'] - SC['serf']) * np.exp(-j / JT), SC['sevf'] + (SC['sev0'] - SC['sevf']) * np.exp(-j / JT))
    else: sig = lambda j: (SC['ser0'] + (SC['serf'] - SC['ser0']) * j / (N - 1), SC['sev0'] + (SC['sevf'] - SC['sev0']) * j / (N - 1))

    RHO = float(kw.get('rho', 0.9)); E = dict(j=None, e=None)   # erreur d'estimation correlee (Gauss-Markov) entre replanifications

    def est(x, j):
        sr, sv = sig(j); s = np.r_[sr * np.ones(3), sv * np.ones(3)]
        if E['e'] is None: e = s * rng.standard_normal(6)
        else: e = RHO * E['e'] * s / E['s'] + np.sqrt(1 - RHO ** 2) * s * rng.standard_normal(6)
        E['e'], E['s'] = e, s; xh = x.copy(); xh[:6] += e; return xh
    tic = time.time(); TF[0] = 1.0 - BETA
    X, W, it0, nu0 = scvx(t, est(xt, 0), nom['X'], nom['W'], iters=int(kw.get('it0', 12)))
    fuel_plan0 = float(ld.m0 - np.exp(X[-1, 6]))
    replan = set(range(4, N - 3, 4)) | {N - 2}   # pas de replanification a 1 intervalle (6 conditions, 3 commandes)
    nfail = 0; nrti = 0; hmin = 1e9; nus = [nu0]; INNOV = []; TREP = []
    for j in range(N):
        if j in replan:
            TF[0] = 1.0 - BETA * (1.0 if BCONST else (1 - j / N))
            xh = est(xt, j); xref = X[0].copy(); Xs = X.copy(); Xs[0] = xh
            # REGLE TR (Theoricien, cycle 3) : Delta_j = max(Delta0, kappa * ||Sx^-1 (xh - xref)||_inf), xref = reference propagee au noeud j
            innov = float(np.abs((xh - xref) / Sx).max()); D0 = float(kw.get('Delta', 0.5)); KAP = float(kw.get('kappa', 0))
            Dj = max(D0, KAP * innov) if KAP > 0 else D0; INNOV.append(innov); tic_r = time.time()
            for k_ in range(int(kw.get('kmax', 3))):   # RTI : 1 resolution ; jusqu'a kmax si la commande virtuelle reste > 1e-6
                st, Xn, Wn, nuv, _ = sub(t[j:], xh, Xs, W, Dj)
                if Xn is None: nfail += 1; break
                X, W = Xn, Wn; Xs = X.copy(); nrti += 1
                if nuv < 1e-6: break
            nus.append(nuv); TREP.append(time.time() - tic_r)
        xt, hseg = step_dense(xt, W[0], t[j], t[j + 1]); hmin = min(hmin, hseg)
        X, W = X[1:], W[1:]
    fuel_brk = float(ld.m0 - np.exp(xt[6]))
    gr = model.C @ xt[:3] - HG * UH; gv = model.C @ xt[3:6] + VG * UH   # ecart a la porte (km, km/s), repere du site
    gate_err = (float(np.linalg.norm(gr) * L), float(np.linalg.norm(gv) * L))
    if HG > 0:
        sr, sv = sig(N - 1); eb = np.r_[sr * rng.standard_normal(3), sv * rng.standard_normal(3)]   # biais de connaissance tenu pendant la phase verticale
        xt, td = terminal(xt, t[-1], eb)
    else: td = None
    fuel = float(ld.m0 - np.exp(xt[6])); mr = float(np.linalg.norm(xt[:3]) * L); mv = float(np.linalg.norm(xt[3:6]) * L)
    if td is not None:
        vz, vh, rh = td['vz'], td['vh'], td['rh']; hmin_all = min(hmin, td['hmin_before'])
        ok = bool(td['landed'] and hmin > 0 and abs(vz) <= 1.5 and vh <= 0.5 and rh < 100 and fuel <= 274.0)
        why = [] if ok else [w for w, c in (('surface_freinage', hmin <= 0), ('pas_pose', not td['landed']), ('vz', abs(vz) > 1.5), ('vh', vh > 0.5), ('rh', rh >= 100), ('ergols', fuel > 274)) if c]
    else:
        ok = bool(mr < 100 and mv < 1.0 and fuel <= 274.0 and hmin > -0.01); why = []
    return dict(gate_err_m=round(gate_err[0], 2), gate_err_v=round(gate_err[1], 3), fuel_brk=round(fuel_brk, 3), fuel_term=round(fuel - fuel_brk, 3), td=td, why=why, hmin_cont_m=round(hmin * L, 2), scen=scen, i=i, d0_r_m=round(d0[0], 1), d0_v_ms=round(d0[1], 3), it0=it0, nu0=nu0, fuel_plan0=round(fuel_plan0, 3),
                fuel=round(fuel, 3), miss_r_m=round(mr, 2), miss_v_ms=round(mv, 4), hmin_m=round(hmin * L, 2), n_rti_fail=nfail, n_rti=nrti,
                nu_max=float(np.nanmax(nus)), innov_max=round(max(INNOV), 3), t_replan_med_s=round(float(np.median(TREP)), 3), t_replan_max_s=round(max(TREP), 3), ok=ok, cpu=round(time.time() - tic, 1))


if __name__ == '__main__':
    nom = nominal()
    print(json.dumps(dict(nominal=dict(fuel_total=round(ld.m0 - nom['r']['m_end'], 3), feas=nom['r']['feas'], iters=nom['r']['iters'],
                                       h_ign_km=round(hgt(nom['xi']), 2), v_ign_ms=round(float(np.linalg.norm(nom['xi'][3:6]) * L), 1)), SC=SC)), flush=True)
    f = open(HERE + '/' + kw.get('out', f'mc{scen}.jsonl'), 'a')
    i0 = int(kw.get('i0', 0))
    for i in range(i0, i0 + n):
        r = run(i, nom); print(json.dumps(r), flush=True); f.write(json.dumps(r) + '\n'); f.flush()
