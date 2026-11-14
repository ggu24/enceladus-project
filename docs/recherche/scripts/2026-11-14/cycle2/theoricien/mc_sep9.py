"""VARIANTE mc_seq_beta.py : reserve de poussee beta (defaut 3 %) dans le planificateur, beta_j = beta (1 - j/N).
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
sys.path.insert(0, '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-13/cycle4/theoricien')
import seq
A = seq.A; model, ld, L, AS, Sx = seq.model, seq.ld, seq.L, seq.AS, seq.Sx
G0 = 9.80665
kw = dict(a.split('=', 1) for a in sys.argv[1:])
scen, n, seed = kw.get('scen', 'A'), int(kw.get('n', 100)), int(kw.get('seed', 1))
# [km, km/s]
SC = dict(A=dict(sr=0.300, sv=0.3e-3, ser0=0.050, sev0=0.05e-3, serf=0.005, sevf=0.02e-3),
          B=dict(sr=1.500, sv=1.5e-3, ser0=0.300, sev0=0.30e-3, serf=0.020, sevf=0.10e-3))[scen]
for k in list(SC):
    if k in kw: SC[k] = float(kw[k])
HERE = os.path.dirname(os.path.abspath(__file__))
NOM = HERE + '/nominal.pkl'
Nb, TB, TLEAD, HP = 40, 1800.0, 960.0, 2.0


def nominal():
    if os.path.exists(NOM): return pickle.load(open(NOM, 'rb'))
    x0 = A.start_state('NRHO L2', 'apo'); tp, _ = A.time_to_periapsis(x0, 9 * 3600)
    dv, T, err, _, _ = seq.target(x0, HP, tp)
    dvn = float(np.linalg.norm(dv) * L); m1 = ld.m0 * np.exp(-dvn / (ld.isp * G0))
    x1 = x0.copy(); x1[3:6] += dv; x1[6] = np.log(m1)
    ti = T - TLEAD; xi = seq.ball(x1, 0.0, ti); t = np.linspace(ti, ti + TB, Nb + 1)
    r, X, W = seq.brake(xi, t, iters=60)
    d = dict(xi=xi, t=t, X=X, W=W, r=r, dv_deorb=dvn, fuel_deorb=ld.m0 - m1)
    pickle.dump(d, open(NOM, 'wb')); return d


BETA = float(kw.get("beta", 0.03))
GATE = float(kw.get("gate", 0)); BCONST = int(kw.get("bconst", 0)); GK = int(kw.get("gk", 6))
TF = [1.0 - BETA]   # reserve de poussee vue par le planificateur, decroissante lineairement avec le temps (0 au dernier noeud)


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
        if k == 0: continue
        p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
        if np.linalg.norm(p_) - model.R / L < 0: continue
        cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= 0]
    if GATE > 0:   # porte terminale : cone d'approche (sommet au site) sur les GK derniers noeuds hors noeud final
        uh = model.r_site / np.linalg.norm(model.r_site); P = np.eye(3) - np.outer(uh, uh)
        for k in range(max(1, N - GK), N):
            rel = model.C @ xx[k, :3]
            cons += [uh @ rel >= np.tan(np.radians(GATE)) * cp.norm(P @ rel)]
    cons += [xx[N, :6] == 0, xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
    p = cp.Problem(cp.Minimize(-(xx[N, 6] - x0[6]) * 100 + lam * cp.sum(cp.abs(nu))), cons)
    try:
        p.solve(solver='CLARABEL')
    except Exception:
        return 'exc', None, None, np.nan, None
    if p.status not in ('optimal', 'optimal_inaccurate'): return p.status, None, None, np.nan, None
    return p.status, xx.value, np.c_[u.value, sg.value], float(np.abs(nu.value).max()), p.value


def scvx(t, x0, X, W, iters=30, lam=1e3):
    """SCvx converge (meme logique de trust region que seq.brake), warm start (X, W)."""
    N = len(t) - 1; X = X.copy(); W = W.copy(); X[0] = x0

    def Jnl(X, W):
        D = np.array([X[k + 1] - A.one_step_TG(X[k], W[k], t[k], t[k + 1]) for k in range(N)])
        return -(X[-1, 6] - X[0, 6]) * 100 + lam * np.sum(np.abs(D / Sx)) + lam * np.sum(np.abs(X[-1, :6] / Sx[:6]))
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


def hgt(x): return float(np.linalg.norm(model.r_site / L + model.C @ x[:3]) - model.R / L)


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
    nfail = 0; nrti = 0; hmin = 1e9; nus = [nu0]
    for j in range(N):
        if j in replan:
            TF[0] = 1.0 - BETA * (1.0 if BCONST else (1 - j / N))
            xh = est(xt, j); Xs = X.copy(); Xs[0] = xh
            for k_ in range(int(kw.get('kmax', 3))):   # RTI : 1 resolution ; jusqu'a kmax si la commande virtuelle reste > 1e-6
                st, Xn, Wn, nuv, _ = sub(t[j:], xh, Xs, W, float(kw.get('Delta', 0.5)))
                if Xn is None: nfail += 1; break
                X, W = Xn, Wn; Xs = X.copy(); nrti += 1
                if nuv < 1e-6: break
            nus.append(nuv)
        xt = A.one_step_TG(xt, W[0], t[j], t[j + 1]); hmin = min(hmin, hgt(xt))
        X, W = X[1:], W[1:]
    fuel = float(ld.m0 - np.exp(xt[6])); mr = float(np.linalg.norm(xt[:3]) * L); mv = float(np.linalg.norm(xt[3:6]) * L)
    ok = bool(mr < 100 and mv < 1.0 and fuel <= 274.0 and hmin > -0.01)
    return dict(scen=scen, i=i, d0_r_m=round(d0[0], 1), d0_v_ms=round(d0[1], 3), it0=it0, nu0=nu0, fuel_plan0=round(fuel_plan0, 3),
                fuel=round(fuel, 3), miss_r_m=round(mr, 2), miss_v_ms=round(mv, 4), hmin_m=round(hmin * L, 2), n_rti_fail=nfail, n_rti=nrti,
                nu_max=float(np.nanmax(nus)), ok=ok, cpu=round(time.time() - tic, 1))


if __name__ == '__main__':
    nom = nominal()
    print(json.dumps(dict(nominal=dict(fuel_total=round(ld.m0 - nom['r']['m_end'], 3), feas=nom['r']['feas'], iters=nom['r']['iters'],
                                       h_ign_km=round(hgt(nom['xi']), 2), v_ign_ms=round(float(np.linalg.norm(nom['xi'][3:6]) * L), 1)), SC=SC)), flush=True)
    f = open(HERE + '/' + kw.get('out', f'mc{scen}.jsonl'), 'a')
    i0 = int(kw.get('i0', 0))
    for i in range(i0, i0 + n):
        r = run(i, nom); print(json.dumps(r), flush=True); f.write(json.dumps(r) + '\n'); f.flush()
