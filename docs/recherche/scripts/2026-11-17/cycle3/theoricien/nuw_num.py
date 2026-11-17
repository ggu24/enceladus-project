"""Theoricien cycle 3 : effet numerique du poids par intervalle (Prop. 6, lambda_k = lambda max(1, c w_G (tau_k S_xv/S_xr + 1)), c=1,5).
Boucle fermee INCHANGEE (code d'origine, poids uniforme) ; a chaque appel de sub (toutes iterations RTI/SCvx), on resout EN PLUS le meme P_j
avec lambda_k, et on note : statut, iterations et temps Clarabel, |nu|max, ergols du plan (z_N), ecart terminal, pour les deux poids.
Usage (racine du repo) : python nuw_num.py <options mc_final> ids=.. out=NUM_x.jsonl"""
import sys, os, json, time, numpy as np, cvxpy as cp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mc_final as F
M = F.M; A, model, ld, L, Sx, AS = M.A, M.model, M.ld, M.L, M.Sx, M.AS
C15 = float(F.kw.get('c', 1.5)); REC = []


def wts(t, c):
    tau = t[-1] - np.asarray(t[1:], float); return np.maximum(1.0, c * M.WG * (tau * Sx[3] / Sx[0] + 1.0))


def sub_w(t, x0, X, W, Delta, lam, wk):
    N = len(t) - 1; Ad, Bd, cd = A.zoh_holdT(t, X, W)
    xs = cp.Variable((N + 1, 7)); xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1)))
    us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7)); u, sg = us * AS, ss * AS
    cons = [xx[0] == x0] + [cp.norm(us[k]) <= ss[k] for k in range(N)] + [ss >= 0]
    for k in range(N):
        zr = X[k, 6]
        cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k])]
        cons += [sg[k] <= M.TF[0] * ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
        if k == 0: continue
        p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
        if np.linalg.norm(p_) - model.R / L < 0: continue
        cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= M.HFLOOR]
    cons += [xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
    dr = model.C @ (xx[N, :3] - M.XG[:3]); dv = model.C @ (xx[N, 3:6] - M.XG[3:6])
    cons += [cp.abs(dr) <= M.BR, cp.abs(dv) <= M.BV]
    Jg = M.WG * lam * (cp.sum(cp.abs(dr)) / Sx[0] + cp.sum(cp.abs(dv)) / Sx[3])
    p = cp.Problem(cp.Minimize(-(xx[N, 6] - x0[6]) * 100 + lam * cp.sum(cp.multiply(wk, cp.sum(cp.abs(nu), axis=1))) + Jg), cons)
    tic = time.time()
    try: p.solve(solver='CLARABEL')
    except Exception as e: return dict(st='exc:' + str(e)[:60])
    out = dict(st=p.status, it=p.solver_stats.num_iters, ts=round(time.time() - tic, 3))
    if xx.value is not None:
        out.update(nu=float(np.abs(nu.value).max()), kmax=int(np.argmax(np.abs(nu.value).max(1))), fuel=float(np.exp(x0[6]) - np.exp(xx.value[N, 6])),
                   gr_m=float(np.abs(dr.value).max() * L), gv=float(np.abs(dv.value).max() * L))
    return out


ORIG = M.sub


def wrapped(t, x0, X, W, Delta, lam=1e3):
    fr = sys._getframe(1); j = fr.f_locals.get('j', -1) if fr.f_code.co_name == 'run' else -1
    kk = fr.f_locals.get('kk', -1) if fr.f_code.co_name == 'run' else -1
    a = sub_w(t, x0, X, W, Delta, lam, np.ones(len(t) - 1)); b = sub_w(t, x0, X, W, Delta, lam, wts(t, C15))
    REC.append(dict(caller=fr.f_code.co_name, j=j, kk=kk, N=len(t) - 1, uni=a, wk=b))
    return ORIG(t, x0, X, W, Delta, lam)


M.sub = wrapped
if __name__ == '__main__':
    nom = M.nominal(); fo = open(HERE + '/' + F.kw.get('out', 'NUM.jsonl'), 'a')
    for i in [int(s) for s in F.kw['ids'].split(',')]:
        REC.clear(); r = F.run(i, nom)
        fo.write(json.dumps(dict(i=i, ok=r['ok'], fuel=r['fuel'], hmin=r['hmin_cont_m'], rec=REC)) + '\n'); fo.flush()
        print(i, r['ok'], r['fuel'], r['hmin_cont_m'], len(REC), flush=True)
