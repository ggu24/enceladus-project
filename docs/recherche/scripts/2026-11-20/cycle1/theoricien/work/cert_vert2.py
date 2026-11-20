"""Theoricien, nuit du 20 nov. 2026, cycle 1 : certificat exact m_j SOUS A'' (dhat=3), instrumentation de mc_final_vert2.run SANS le modifier.
Adapte de docs/recherche/scripts/2026-11-17/cycle3/theoricien/cert_run.py. Differences :
 - import mc_final_vert2 ; le sous-probleme du code (M.sub ORIGINAL) est appele tel quel (pas de copie) -> trajectoire identique ;
 - hook seulement sur l'appel RTI de la ligne 'M.sub(t[j:], xhj, Xs, W, Dj)' avec kk == 0 (1re iteration de la replanification j) ;
   les replanifications MODE == 'scvx' (saut de dhat > dhs) ne sont pas certifiees (pas d'appel RTI) : comptees a part ;
 - build() reprend les contraintes ACTUELLES de mc_term_TR.sub : plancher aux noeuds, HSUB (sous-noeuds), GATE, boite SOFT, masse seche, TR ;
   la borne de poussee utilise TF[0] du code = min(1-beta_j, 1-dhat_j) sous dhat=3 (beta_eff) ; T_min ignore (tmin=0 dans la config) ;
 - rho = min_k (TF[0] abar_k - sigmabar_k)/abar_k : marge de la reference REELLE (plan j' decale, construit sous la borne de j') sous la borne de j
   = rho~_j exact (pas d'hypothese d'ecretage, contrairement a cert_a2p.py du 19).
Usage : python cert_vert2.py <options mc_final_vert2> ids=2000,2001 out=CERT_x.jsonl"""
import sys, os, json, time, numpy as np, cvxpy as cp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mc_final_vert2 as F
M = F.M; A, model, ld, L, Sx, AS = M.A, M.model, M.ld, M.L, M.Sx, M.AS
REC = []; NSKIP = [0]


def build(t, x0, X, W, Delta, mode):
    N = len(t) - 1
    Ad, Bd, cd = A.zoh_holdT(t, X, W)
    xs = cp.Variable((N + 1, 7)); xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); cons = [xx[0] == x0]; extra = {}
    if mode == 'E':
        us = cp.Variable((N, 3)); ss = cp.Variable(N); u, sg = us * AS, ss * AS
        cons += [cp.norm(us[k]) <= ss[k] for k in range(N)] + [ss >= 0]
    else:
        da = cp.Variable((N, 3)); s = cp.Variable(N)
        u = W[:, :3] + da * AS; sg = W[:, 3] + s * AS
        cons += [cp.norm(da[k]) <= s[k] for k in range(N)]
        abar = ld.T_max / L * np.exp(-X[:N, 6]) / AS
        if mode == 'm':
            tau = cp.Variable(); extra['tau'] = tau; cons += [cp.norm(da[k]) <= tau * abar[k] for k in range(N)]
    for k in range(N):
        zr = X[k, 6]
        cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k]]
        if mode != 'm': cons += [sg[k] <= M.TF[0] * ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
        if k == 0: continue
        p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
        if np.linalg.norm(p_) - model.R / L < 0: continue
        cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= M.HFLOOR]
    if M.HSUB and M.HFLOOR > 0:   # copie de mc_term_TR.sub (sous-noeuds)
        dts = np.diff(np.asarray(t, float)); low = np.array([min(M.hgt(X[k]), M.hgt(X[k + 1])) < M.HSUBH for k in range(N)])
        for s_ in (0.25, 0.5, 0.75):
            c0, c2 = 2 * s_ ** 3 - 3 * s_ ** 2 + 1, -2 * s_ ** 3 + 3 * s_ ** 2; c1, c3 = (s_ ** 3 - 2 * s_ ** 2 + s_) * dts, (s_ ** 3 - s_ ** 2) * dts
            RR = c0 * X[:N, :3] + c1[:, None] * X[:N, 3:6] + c2 * X[1:N + 1, :3] + c3[:, None] * X[1:N + 1, 3:6]
            Pp = model.r_site / L + RR @ model.C.T; nr = np.linalg.norm(Pp, axis=1); hh = nr - model.R / L; G = (Pp / nr[:, None]) @ model.C
            m_ = low & (hh >= 0)
            if not m_.any(): continue
            G = G * m_[:, None]; rhs = np.where(m_, M.HFLOOR - hh + np.sum(G * RR, axis=1), -1e3)
            RX = c0 * xx[:N, :3] + cp.multiply(np.tile(c1[:, None], (1, 3)), xx[:N, 3:6]) + c2 * xx[1:N + 1, :3] + cp.multiply(np.tile(c3[:, None], (1, 3)), xx[1:N + 1, 3:6])
            cons += [cp.sum(cp.multiply(G, RX), axis=1) >= rhs]
    if M.GATE > 0:
        uh = model.r_site / np.linalg.norm(model.r_site); P = np.eye(3) - np.outer(uh, uh)
        for k in range(max(1, N - M.GK), N):
            rel = model.C @ xx[k, :3]; cons += [uh @ rel >= np.tan(np.radians(M.GATE)) * cp.norm(P @ rel)]
    cons += [xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
    if M.SOFT:
        dr = model.C @ (xx[N, :3] - M.XG[:3]); dv = model.C @ (xx[N, 3:6] - M.XG[3:6]); cons += [cp.abs(dr) <= M.BR, cp.abs(dv) <= M.BV]
    else: cons += [xx[N, :6] == M.XG]
    obj = cp.Minimize(extra['tau']) if mode == 'm' else cp.Minimize(0)
    return cp.Problem(obj, cons), extra


def st(p):
    try: p.solve(solver='CLARABEL'); return p.status
    except Exception: return 'exc'


ORIG = M.sub


def wrapped(t, x0, X, W, Delta, lam=1e3):
    fr = sys._getframe(1)
    if fr.f_code.co_name == 'run':
        lo = fr.f_locals
        if lo.get('kk', 0) == 0 and 'Xs' in lo and lo.get('xhj') is x0:
            j = lo['j']; N = len(t) - 1
            pE, _ = build(t, x0, X, W, Delta, 'E'); sE = st(pE)
            pC, _ = build(t, x0, X, W, Delta, 'C'); sC = st(pC)
            pm, ex = build(t, x0, X, W, Delta, 'm'); sm = st(pm)
            abar = ld.T_max / L * np.exp(-X[:N, 6]); tf = float(M.TF[0])
            rho = float(np.min((tf * abar - W[:, 3]) / abar))
            REC.append(dict(j=j, N=N, tf=round(tf, 5), dhat_pl=round(float(F.DHP[0]), 5), mode=lo.get('MODE'), E=sE, C=sC,
                            m=(float(ex['tau'].value) if sm in ('optimal', 'optimal_inaccurate') else None), m_st=sm, rho=rho,
                            h3=float(np.max(np.linalg.norm(W[:, :3], axis=1) - W[:, 3])), h_m=round(float(M.hgt(lo['xt']) * L), 1)))
    return ORIG(t, x0, X, W, Delta, lam)


M.sub = wrapped
if __name__ == '__main__':
    kw = F.kw; nom = M.nominal(); ids = [int(s) for s in kw['ids'].split(',')]
    fo = open(HERE + '/' + kw.get('out', 'CERT.jsonl'), 'a')
    for i in ids:
        REC.clear(); tic = time.time(); r = F.run(i, nom)
        nfin = {d['j']: d['nu'] for d in r.get('trace', [])}
        for d in REC: d['nu_final'] = nfin.get(d['j'])
        o = dict(i=i, ok=r['ok'], why=r['why'], fuel=r['fuel'], hmin_cont_m=r['hmin_cont_m'], nu_max=r['nu_max'], dh_plan=r.get('dh_plan'), cert=list(REC), cpu=round(time.time() - tic, 1))
        print(json.dumps(dict(i=i, ok=r['ok'], fuel=r['fuel'], hmin=r['hmin_cont_m'], ncert=len(REC), cpu=o['cpu'])), flush=True)
        for d in REC: print('  j=%2d tf=%.4f E=%s C=%s m=%s rho=%.4f' % (d['j'], d['tf'], d['E'], d['C'], d['m'] if d['m'] is None else '%.4f' % d['m'], d['rho']), flush=True)
        fo.write(json.dumps(o) + '\n'); fo.flush()
