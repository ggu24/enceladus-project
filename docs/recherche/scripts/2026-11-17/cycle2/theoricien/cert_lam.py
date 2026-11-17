"""Test de l'exactitude de la penalite l1 sur nu (Theoricien, cycle 2). A chaque replanification j in {32, 36, 38} (1re iteration),
on resout en plus le sous-probleme du code avec le poids de nu multiplie par FAC (penalite de porte WG*lam inchangee) et on note max|nu|.
Prediction (PREDICTION.txt, mecanisme) : nu36 -> ~0 des que FAC > WG*(tau_max*Sx_v/Sx_r + 1) = 1,45 (tau = 135 s) ; le run lui-meme n'est pas modifie
(la solution du code est gardee), seules des resolutions supplementaires sont faites."""
import sys, os, json, numpy as np, cvxpy as cp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cert_run as CR
M, F = CR.M, CR.F; A, model, ld, L, Sx, AS = M.A, M.model, M.ld, M.L, M.Sx, M.AS
OUT = []


def sub_fac(t, x0, X, W, Delta, fac, lam=1e3):
    N = len(t) - 1; Ad, Bd, cd = A.zoh_holdT(t, X, W)
    xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7))
    xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
    cons = [xx[0] == x0]
    for k in range(N):
        zr = X[k, 6]
        cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k]),
                 cp.norm(us[k]) <= ss[k], ss[k] >= 0, sg[k] <= M.TF[0] * ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
        if k == 0: continue
        p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
        if np.linalg.norm(p_) - model.R / L < 0: continue
        cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= M.HFLOOR]
    cons += [xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
    dr = model.C @ (xx[N, :3] - M.XG[:3]); dv = model.C @ (xx[N, 3:6] - M.XG[3:6])
    cons += [cp.abs(dr) <= M.BR, cp.abs(dv) <= M.BV]
    Jg = M.WG * lam * (cp.sum(cp.abs(dr)) / Sx[0] + cp.sum(cp.abs(dv)) / Sx[3])
    p = cp.Problem(cp.Minimize(-(xx[N, 6] - x0[6]) * 100 + fac * lam * cp.sum(cp.abs(nu)) + Jg), cons)
    p.solve(solver='CLARABEL')
    if p.status not in ('optimal', 'optimal_inaccurate'): return p.status, None, None
    n = np.abs(nu.value); kmax = int(np.unravel_index(n.argmax(), n.shape)[0])
    return p.status, float(n.max()), kmax


W0 = CR.wrapped


def wrapped2(t, x0, X, W, Delta, lam=1e3):
    fr = sys._getframe(1)
    if fr.f_code.co_name == 'run' and fr.f_locals.get('kk', 0) == 0 and fr.f_locals['j'] in (32, 36, 38):
        j = fr.f_locals['j']; rec = dict(j=j)
        for fac in (1.0, 1.3, 1.6, 3.0, 10.0):
            st, nm, km = sub_fac(t, x0, X, W, Delta, fac); rec['fac%g' % fac] = (st, nm, None if km is None else j + km)
        OUT.append(rec)
    sys._getframe(0).f_locals  # noqa
    return CR.sub_cap(t, x0, X, W, Delta, lam)


M.sub = wrapped2
if __name__ == '__main__':
    kw = F.kw; nom = M.nominal(); fo = open(HERE + '/' + kw.get('out', 'LAM.jsonl'), 'a')
    for i in [int(s) for s in kw['ids'].split(',')]:
        OUT.clear(); r = F.run(i, nom)
        o = dict(i=i, ok=r['ok'], fuel=r['fuel'], hmin=r['hmin_cont_m'], tests=list(OUT)); print(json.dumps(o), flush=True); fo.write(json.dumps(o) + '\n'); fo.flush()
