"""Theoricien, cycle 2 (17 nov. 2026) : certificat m_j(delta) avec les VRAIES matrices du code (A.zoh_holdT, comme mc_term_TR.sub).
Instrumente mc_final.run sans le modifier : M.sub est remplace par sub_cap (copie ligne a ligne de mc_term_TR.sub, qui renvoie en plus nu
par composante). A chaque replanification (appel depuis run, 1re iteration RTI), on resout en plus, AVANT le sub du code et sur les memes donnees :
  (E) P_j avec nu = 0 (faisabilite exacte du sous-probleme linearise, meme trust region, plancher, boite, masse) ;
  (C) le certificat : restriction de (E) a u_k = ubar_k + da_k, sigma_k = sigmabar_k + s_k, s_k >= ||da_k|| (reference = plan precedent decale,
      ubar = W) : faisable => (E) faisable (car ||ubar_k|| <= sigmabar_k) ; les defauts D_k de la reference (Prop. 3) sont inclus d'office
      puisque les etats sont libres sous la dynamique affine exacte de P_j depuis x_j = xhat_j ;
  (m) m_j(delta) = min max_k ||da_k|| / abar_k (sans borne de poussee), et la marge rho_j = min_k ((1-beta_j) abar_k - sigmabar_k)/abar_k.
Usage (depuis la racine du repo) : python cert_run.py <options de mc_final> ids=216,238 out=CERT_x.jsonl"""
import sys, os, json, time, numpy as np, cvxpy as cp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mc_final as F
M = F.M; A, model, ld, L, Sx, AS = M.A, M.model, M.ld, M.L, M.Sx, M.AS
REC = []


def build(t, x0, X, W, Delta, mode, beta_tf):
    """mode : 'sub' (copie exacte de M.sub), 'E' (nu=0), 'C' (certificat), 'm' (correction minimale)."""
    N = len(t) - 1
    Ad, Bd, cd = A.zoh_holdT(t, X, W)
    xs = cp.Variable((N + 1, 7)); xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1)))
    cons = [xx[0] == x0]; extra = {}
    if mode == 'sub':
        us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7)); u, sg = us * AS, ss * AS
        cons += [cp.norm(us[k]) <= ss[k] for k in range(N)] + [ss >= 0]
    elif mode == 'E':
        us = cp.Variable((N, 3)); ss = cp.Variable(N); u, sg = us * AS, ss * AS; nu = None
        cons += [cp.norm(us[k]) <= ss[k] for k in range(N)] + [ss >= 0]
    else:   # C, m : correction autour de la reference W
        da = cp.Variable((N, 3)); s = cp.Variable(N); nu = None
        u = W[:, :3] + da * AS; sg = W[:, 3] + s * AS
        cons += [cp.norm(da[k]) <= s[k] for k in range(N)]
        abar = ld.T_max / L * np.exp(-X[:N, 6]) / AS; extra = dict(da=da, s=s, abar=abar)
        if mode == 'm':
            tau = cp.Variable(); extra['tau'] = tau
            cons += [cp.norm(da[k]) <= tau * abar[k] for k in range(N)]
    for k in range(N):
        zr = X[k, 6]
        dyn = Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k]
        if nu is not None: dyn = dyn + cp.multiply(Sx, nu[k])
        cons += [xx[k + 1] == dyn]
        if mode != 'm': cons += [sg[k] <= beta_tf * ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
        if k == 0: continue
        p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
        if np.linalg.norm(p_) - model.R / L < 0: continue
        cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= M.HFLOOR]
    cons += [xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
    dr = model.C @ (xx[N, :3] - M.XG[:3]); dv = model.C @ (xx[N, 3:6] - M.XG[3:6])
    cons += [cp.abs(dr) <= M.BR, cp.abs(dv) <= M.BV]
    lam = 1e3
    if mode == 'sub':
        Jg = M.WG * lam * (cp.sum(cp.abs(dr)) / Sx[0] + cp.sum(cp.abs(dv)) / Sx[3])
        obj = cp.Minimize(-(xx[N, 6] - x0[6]) * 100 + lam * cp.sum(cp.abs(nu)) + Jg)
    elif mode == 'm': obj = cp.Minimize(extra['tau'])
    else: obj = cp.Minimize(0)
    return cp.Problem(obj, cons), xx, (u, sg), nu, extra


def sub_cap(t, x0, X, W, Delta, lam=1e3):
    p, xx, (u, sg), nu, _ = build(t, x0, X, W, Delta, 'sub', M.TF[0])
    try: p.solve(solver='CLARABEL')
    except Exception: return 'exc', None, None, np.nan, None
    if p.status not in ('optimal', 'optimal_inaccurate'): return p.status, None, None, np.nan, None
    sub_cap.last_nu = nu.value
    return p.status, xx.value, np.c_[u.value, sg.value], float(np.abs(nu.value).max()), p.value


def solve_status(p):
    try: p.solve(solver='CLARABEL'); return p.status
    except Exception as e: return 'exc'


ORIG = M.sub


def wrapped(t, x0, X, W, Delta, lam=1e3):
    fr = sys._getframe(1)
    if fr.f_code.co_name != 'run':
        return sub_cap(t, x0, X, W, Delta, lam)
    lo = fr.f_locals; j = lo['j']; first = (lo.get('kk', 0) == 0)
    rec = None
    if first:
        tf = M.TF[0]; xref = lo['xref']; N = len(t) - 1
        delta = (x0 - xref)[:6]; ds = model.C @ delta[:3] * L; dvs = model.C @ delta[3:6] * L
        pE, *_ = build(t, x0, X, W, Delta, 'E', tf); stE = solve_status(pE)
        pC, *_ = build(t, x0, X, W, Delta, 'C', tf); stC = solve_status(pC)
        pm, xxm, _, _, ex = build(t, x0, X, W, Delta, 'm', tf); stm = solve_status(pm)
        abar = ld.T_max / L * np.exp(-X[:N, 6]); rho = float(np.min((tf * abar - W[:, 3]) / abar))
        sl = float(np.max(np.linalg.norm(W[:, :3], axis=1) - W[:, 3]))   # (H3) ||ubar|| <= sigmabar ? (doit etre <= ~0)
        rec = dict(j=j, N=N, tf=round(tf, 5), Delta=round(float(Delta), 4), dr_site_m=[round(float(v), 2) for v in ds], dv_site=[round(float(v), 4) for v in dvs],
                   E=stE, C=stC, m=(float(ex['tau'].value) if stm in ('optimal', 'optimal_inaccurate') else None), m_st=stm, rho=rho, h3_slack=sl,
                   h_m=round(float(M.hgt(lo['xt']) * L), 1))
    out = sub_cap(t, x0, X, W, Delta, lam)
    if first:
        nuv = sub_cap.last_nu if out[1] is not None else None
        if nuv is not None:
            nphys = nuv * Sx   # unites du modele (km, km/s, ln kg)
            rec.update(nu1=out[3], nu_r_m=float(np.abs(nphys[:, :3]).max() * L), nu_v_ms=float(np.abs(nphys[:, 3:6]).max() * L), nu_z=float(np.abs(nphys[:, 6]).max()),
                       nu_v_site_ms=[round(float(v), 4) for v in np.abs(np.array([model.C @ nphys[k, 3:6] for k in range(len(nphys))])).max(0) * L],
                       nu_r_site_m=[round(float(v), 3) for v in np.abs(np.array([model.C @ nphys[k, :3] for k in range(len(nphys))])).max(0) * L])
        else: rec.update(nu1=None)
        REC.append(rec)
    return out


M.sub = wrapped

if __name__ == '__main__':
    kw = F.kw; nom = M.nominal()
    ids = [int(s) for s in kw['ids'].split(',')]
    fo = open(HERE + '/' + kw.get('out', 'CERT.jsonl'), 'a')
    for i in ids:
        REC.clear(); tic = time.time(); r = F.run(i, nom)
        # nu final par replanification (apres kmax iterations), lu dans la trace du code
        nfin = {d['j']: d['nu'] for d in r.get('trace', [])}
        for d in REC: d['nu_final'] = nfin.get(d['j'])
        o = dict(i=i, ok=r['ok'], why=r['why'], fuel=r['fuel'], hmin_cont_m=r['hmin_cont_m'], nu_max=r['nu_max'], cert=list(REC), cpu=round(time.time() - tic, 1))
        print(json.dumps(dict(i=i, ok=r['ok'], fuel=r['fuel'], hmin=r['hmin_cont_m'], nu_max=r['nu_max'], cpu=o['cpu'])), flush=True)
        for d in REC: print('   j=%2d E=%s C=%s m=%s rho=%.4f nu1=%s nufin=%s nu_v=%s' % (d['j'], d['E'], d['C'], d['m'] if d['m'] is None else '%.4f' % d['m'], d['rho'], d.get('nu1'), d['nu_final'], d.get('nu_v_site_ms')), flush=True)
        fo.write(json.dumps(o) + '\n'); fo.flush()
