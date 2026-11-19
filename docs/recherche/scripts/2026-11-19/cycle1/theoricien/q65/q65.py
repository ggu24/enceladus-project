"""Theoricien, 19 nov. 2026, cycle 1 -- Q65 : reference convexe 'brake' A LA PORTE de Klumpp (+ cone optionnel) + cout de la phase terminale.
Copie de seq.brake (seq.py l. 43-102, sha identique a 2026-11-18/cycle2/theoricien/seq.py) avec options :
  gate=1   : x_N = XG (50 m au-dessus du site, v = -1 m/s le long de la verticale, v_h = 0) au lieu de x_N = 0 (site, v = 0)
  cone=th:hc : cone d'approche (sommet au site) tan(th) ||r_h|| <= r_z aux noeuds dont l'altitude de reference < hc (km)
  mterm=m  : masse finale >= m_dry + m (kg) : reserve pour la phase terminale (meme budget de 274 kg que Klumpp)
Puis phase terminale = mc_term_TR.terminal (V1, kp=0, eb=0) simulee depuis l'etat rejoue a la porte -> ergols terminaux.
phase1=1 : apres SCvx, Phase I (min sum|nu|) SANS region de confiance, borne de poussee RELACHEE (accel <= T_max/m_lb,k, m_lb,k =
  masse minimale possible au noeud k), plancher de surface retire, masse finale >= m_dry + mterm ; 3 relinearisations.
  Relaxation exacte sauf la linearisation de la gravite (defaut non lineaire rapporte).
Usage : python q65.py pts=s:TB,... beta=0.03 gate=1 [cone=45:1.0] [mterm=4.4] [phase1=1] out=Q65.jsonl
Defaut (gate=0, mterm=0, sans cone) = seq.brake a l'identique (controle : s=233.5, TB=1667 -> 219.653 kg, FALAISE.jsonl)."""
import sys, os, pickle, json, dataclasses, time, numpy as np, cvxpy as cp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
kw = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
sys.argv = [sys.argv[0], 'orb=NRHO L2', 'kp=0']
import mc_term_TR as M
seq = M.seq; A = seq.A; model, L, AS, Sx = seq.model, seq.L, seq.AS, seq.Sx
ld0 = M.ld; T0 = ld0.T_max
nom = pickle.load(open(HERE + '/nominal_NRHO_L2.pkl', 'rb')); xi0 = nom['xi']; N = int(kw.get('N', 40))
C = model.C; UH = M.UH; Ph = np.eye(3) - np.outer(UH, UH)


def brake_g(xi, t, iters=40, lam=1e3, mref=200.0, gate=False, cone=None, mterm=0.0, ld=ld0, init=None):
    N = len(t) - 1; tb = t[-1] - t[0]; XG = M.XG if gate else np.zeros(6)
    if cone is not None and init is None:   # [cone] d'abord la porte seule, puis le cone en partant de cette solution
        _, X1, W1, _ = brake_g(xi, t, iters, lam, mref, gate, None, mterm, ld)
        return brake_g(xi, t, iters, lam, mref, gate, cone, mterm, ld, init=(X1, W1))
    X = np.empty((N + 1, 7)); W = np.zeros((N, 4)); s = (t - t[0]) / tb
    Xb = model.propagate(xi, t, np.zeros((N, 4)), rtol=1e-10, atol=1e-12)
    X[:, :6] = (1 - s)[:, None] * Xb[:, :6] + s[:, None] * XG[None, :]
    X[:, 6] = xi[6] + s * (np.log(np.exp(xi[6]) - mref) - xi[6])
    for k in range(N):
        W[k, :3] = (X[k + 1, 3:6] - X[k, 3:6]) / (t[k + 1] - t[k]) - model.accel(X[k, :3], X[k, 3:6]); W[k, 3] = np.linalg.norm(W[k, :3])
    if init is not None: X, W = init[0].copy(), init[1].copy()
    Delta = 1.0 if init is None else float(kw.get("dcone", 20.0)); zmin = np.log(ld.m_dry + mterm)   # [cone] region de confiance initiale large au 2e temps

    def Jnl(X, W):
        D = np.array([X[k + 1] - A.one_step_TG(X[k], W[k], t[k], t[k + 1]) for k in range(N)])
        return -(X[-1, 6] - X[0, 6]) * 100 + lam * np.sum(np.abs(D / Sx)) + lam * np.sum(np.abs((X[-1, :6] - XG) / Sx[:6]))
    J_old = Jnl(X, W); nuv = np.nan; tic = time.time(); it = 0
    for it in range(iters):
        Ad, Bd, cd = A.zoh_holdT(t, X, W)
        xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7))
        xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
        cons = [xx[0] == xi]
        for k in range(N):
            zr = X[k, 6]
            cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k]),
                     cp.norm(us[k]) <= ss[k], ss[k] >= 0, sg[k] <= ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
            if k == 0: continue
            p_ = model.r_site / L + C @ X[k, :3]; g_ = C.T @ p_ / np.linalg.norm(p_)
            if np.linalg.norm(p_) - model.R / L < 0: continue
            cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= 0]
            if cone is not None and 0 <= UH @ (C @ X[k, :3]) < cone[1]:
                cons += [np.tan(np.radians(cone[0])) * cp.norm(Ph @ (C @ xx[k, :3])) <= UH @ (C @ xx[k, :3])]
        cons += [xx[N, :6] == XG, xx[:, 6] >= zmin, cp.norm(xs - X / Sx, 'inf') <= Delta]
        prob = cp.Problem(cp.Minimize(-(xx[N, 6] - xi[6]) * 100 + lam * cp.sum(cp.abs(nu))), cons)
        try: prob.solve(solver='CLARABEL')
        except Exception: Delta *= 0.5; continue
        if prob.status not in ('optimal', 'optimal_inaccurate'): Delta *= 0.5; continue
        Xn = xx.value; Wn = np.c_[u.value, sg.value]
        Jn = Jnl(Xn, Wn); rho = (J_old - Jn) / max(J_old - prob.value, 1e-12)
        nuv = np.abs(nu.value).max(); dmax = np.abs((Xn - X) / Sx).max()
        if rho < 0.1 and dmax > 1e-6:
            Delta *= 0.5
            if Delta < 1e-4: break
            continue
        X, W, J_old = Xn, Wn, Jn
        if rho > 0.7: Delta = min(Delta * 2, 50)
        if dmax < 1e-5 and nuv < 1e-8: break
    xr = xi.copy(); hmin = 1e9
    for k in range(N):
        xr = A.one_step_TG(xr, W[k], t[k], t[k + 1]); hmin = min(hmin, np.linalg.norm(model.r_site / L + C @ xr[:3]) - model.R / L)
    mr = float(np.linalg.norm(xr[:3] - XG[:3]) * L * 1e3); mv = float(np.linalg.norm(xr[3:6] - XG[3:6]) * L * 1e3)
    feas = bool(hmin > -0.01 and nuv < 1e-6 and mr < 50 and mv < 0.5)
    rs = (C @ X[:, :3].T).T * 1e3; elev = [round(float(np.degrees(np.arctan2(UH @ r_, np.linalg.norm(Ph @ r_)))), 1) for r_ in rs[-6:]]
    hk = [round(float(UH @ r_), 0) for r_ in rs[-6:]]
    return dict(iters=it + 1, nu=float(nuv), fuel_brake=float(np.exp(xi[6]) - np.exp(X[-1, 6])), miss_r_m=mr, miss_v_ms=mv, hmin_km=float(hmin), feas=feas, elev_last6=elev, h_last6=hk,
                cpu=round(time.time() - tic, 1)), X, W, xr


def phase1(xi, t, X, W, gate=True, mterm=0.0, nrelin=3, Tm=None):
    """Min sum|nu| (echelle Sx), relaxation : poussee <= T_max/m_lb,k, sans plancher de surface ni region de confiance."""
    N = len(t) - 1; XG = M.XG if gate else np.zeros(6); m0 = np.exp(xi[6]); out = []
    Tm = T0 if Tm is None else Tm; mdot = Tm / (ld0.isp * 9.80665)   # kg/s a la poussee max du probleme ((1-beta) T_max)
    zmin = np.log(ld0.m_dry + mterm)
    for r in range(nrelin):
        Ad, Bd, cd = A.zoh_holdT(t, X, W)
        xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7))
        xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
        cons = [xx[0] == xi]
        for k in range(N):
            mlb = max(ld0.m_dry + mterm, m0 - mdot * (t[k + 1] - t[0]))   # masse minimale possible sur [t_k, t_k+1]
            cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k]),
                     cp.norm(us[k]) <= ss[k], ss[k] >= 0, sg[k] <= Tm / L / mlb]
        cons += [xx[N, :6] == XG, xx[N, 6] >= zmin]
        prob = cp.Problem(cp.Minimize(cp.sum(cp.abs(nu))), cons); prob.solve(solver='CLARABEL')
        Xn = xx.value; Wn = np.c_[u.value, sg.value]
        D = np.array([Xn[k + 1] - A.one_step_TG(Xn[k], Wn[k], t[k], t[k + 1]) for k in range(N)])   # defaut non lineaire = nu + erreur de linearisation
        lin = np.abs((D - Sx * nu.value) / Sx).sum()
        out.append(dict(relin=r, status=prob.status, nu_sum=float(prob.value), lin_err_sum=float(lin), nu_max=float(np.abs(nu.value).max())))
        X, W = Xn, Wn
    return out


if __name__ == '__main__':
    beta = float(kw.get('beta', 0.03)); f = 1 - beta; gate = bool(int(kw.get('gate', 1))); mterm = float(kw.get('mterm', 0))
    cone = tuple(float(v) for v in kw['cone'].split(':')) if 'cone' in kw else None
    out = open(HERE + '/' + kw.get('out', 'Q65.jsonl'), 'a')
    for p in kw['pts'].split(','):
        s, tb = map(float, p.split(':'))
        x = seq.ball(xi0, 0.0, s) if s != 0 else xi0.copy()
        ldf = dataclasses.replace(ld0, T_max=f * T0); seq.ld = ldf
        r, X, W, xr = brake_g(x, np.linspace(0.0, tb, N + 1), iters=int(kw.get('it', 40)), gate=gate, cone=cone, mterm=mterm, ld=ldf)
        seq.ld = ld0
        d = dict(s=s, TB=tb, tf=s + tb, beta=beta, gate=gate, cone=cone, mterm=mterm, **r)
        if gate and r['miss_r_m'] < 200:
            xe, td = M.terminal(xr, 0.0, np.zeros(6), kp=0.0)
            d.update(fuel_term=round(float(np.exp(xr[6]) - np.exp(xe[6])), 3), td=td)
        d['fuel_brake'] = round(d['fuel_brake'], 3)
        if int(kw.get('phase1', 0)): d['phase1'] = phase1(x, np.linspace(0.0, tb, N + 1), X, W, gate=gate, mterm=mterm, Tm=f * T0)
        print(json.dumps(d), flush=True); out.write(json.dumps(d) + '\n'); out.flush()
