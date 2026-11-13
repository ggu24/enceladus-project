"""Freinage seul en 'real-time iteration' : UNE resolution convexe SCvx par intervalle de 45 s, horizon decroissant,
depuis un etat disperse a t_c. Compare au SCvx itere jusqu'a convergence depuis le meme etat.
Usage : python rti.py dr_km=2 dv_ms=2 thr=1.0 Delta=0.3 lam=1e3 [conv=1]"""
import sys, json, time, pickle, numpy as np, cvxpy as cp
here = sys.argv[0].rsplit('/', 1)[0]; sys.path.insert(0, here)
import scvx_trunc as S
kw = dict(a.split('=') for a in sys.argv[1:])
dr, dv, thr = float(kw.get('dr_km', 2)), float(kw.get('dv_ms', 2)), float(kw.get('thr', 1.0))
Delta0, lam, conv = float(kw.get('Delta', 0.3)), float(kw.get('lam', 1e3)), kw.get('conv', '0') == '1'
Tfac = float(kw.get('Tfac', 1.0))   # borne de poussee vue par le planificateur (reserve beta = 1 - Tfac)
model, ld, L, AS = S.model, S.ld, S.L, S.AS
r = pickle.load(open(here + '/run1.pkl', 'rb'))
k0 = r['k0']; t_all = r['t'][k0:]; Xref = r['X'][k0:].copy(); Wref = r['W'][k0:].copy()
Sx = np.r_[np.ones(3), np.ones(3) * 0.1, 1.0]
rng = np.random.default_rng(0)
e = lambda n: (lambda v: v / np.linalg.norm(v))(rng.standard_normal(n))
xc = Xref[0].copy(); xc[:3] += dr * e(3); xc[3:6] += dv / L * e(3)

def sub(t, x0, X, W, Delta, Tfac=1.0):
    N = len(t) - 1
    Ad, Bd, cd = S.zoh_holdT(t, X, W)
    xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7))
    xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
    cons = [xx[0] == x0]
    for k in range(N):
        cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k]),
                 cp.norm(us[k]) <= ss[k], ss[k] >= 0,
                 sg[k] <= Tfac * ld.T_max / L * np.exp(-X[k, 6]) * (1 - (xx[k, 6] - X[k, 6]))]
    cons += [xx[N, :6] == 0, xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
    p = cp.Problem(cp.Minimize(-(xx[N, 6] - x0[6]) * 100 + lam * cp.sum(cp.abs(nu))), cons)
    p.solve(solver='CLARABEL')
    return p.status, xx.value, np.c_[u.value, sg.value], np.abs(nu.value).max()

def step_true(x, w, t0, t1):   # vrai moteur : poussee tenue, facteur thr sur la poussee (debit inchange : pire cas)
    p = np.exp(x[6]) * np.asarray(w, float); p[:3] *= thr
    from scipy.integrate import solve_ivp
    return solve_ivp(lambda s, y: model.f(y, p / np.exp(y[6])), (t0, t1), x, method='DOP853', rtol=1e-10, atol=1e-10).y[:, -1]

out = dict(dr_km=dr, dv_ms=dv, thr=thr, Delta=Delta0, lam=lam)
# --- RTI : une resolution par intervalle
tic = time.time(); x = xc.copy(); X, W = Xref.copy(), Wref.copy(); X[0] = x
log = []
for j in range(len(t_all) - 1):
    t = t_all[j:]
    if len(t) - 1 >= 1:
        st, Xn, Wn, nuv = sub(t, x, X, W, Delta0, Tfac)
        if st not in ('optimal', 'optimal_inaccurate'):
            log.append(dict(j=j, status=st)); Wn = W; Xn = X; nuv = np.nan
    x = step_true(x, Wn[0], t[0], t[1])
    log.append(dict(j=j, nu=float(nuv), fuel_plan=float(ld.m0 - np.exp(Xn[-1, 6])) if Xn is not None else None,
                    dev_km=float(np.linalg.norm(x[:3] - Xn[1, :3]))))
    X, W = Xn[1:].copy(), Wn[1:].copy(); X[0] = x
out['rti'] = dict(cpu=round(time.time() - tic, 1), miss_r_m=float(np.linalg.norm(x[:3]) * L), miss_v_ms=float(np.linalg.norm(x[3:6]) * L),
                  fuel=float(ld.m0 - np.exp(x[6])), nu_first=log[0].get('nu'), nu_max=float(np.nanmax([l.get('nu', np.nan) for l in log])),
                  n_fail=sum('status' in l for l in log),
                  nu_traj=[round(l.get('nu', np.nan), 9) for l in log[:6]] + [round(l.get('nu', np.nan), 9) for l in log[-4:]],
                  fuel_plan_traj=[round(l['fuel_plan'], 2) for l in log if l.get('fuel_plan') is not None][:6])
print(json.dumps(out['rti']), flush=True)
if conv:   # SCvx itere (trust region adaptative) depuis xc jusqu'a convergence : reference
    tic = time.time(); X, W = Xref.copy(), Wref.copy(); X[0] = xc; Delta = 1.0; it = 0
    for it in range(60):
        st, Xn, Wn, nuv = sub(t_all, xc, X, W, Delta)
        dmax = np.abs((Xn - X) / Sx).max(); X, W = Xn, Wn
        if dmax < 1e-4 and nuv < 1e-8: break
    xr = xc.copy()
    for k in range(len(t_all) - 1): xr = step_true(xr, W[k], t_all[k], t_all[k + 1])
    out['conv'] = dict(iters=it + 1, cpu=round(time.time() - tic, 1), fuel_plan=float(ld.m0 - np.exp(X[-1, 6])), nu=float(nuv),
                       miss_r_m=float(np.linalg.norm(xr[:3]) * L), miss_v_ms=float(np.linalg.norm(xr[3:6]) * L), fuel=float(ld.m0 - np.exp(xr[6])))
    print(json.dumps(out['conv']), flush=True)
json.dump(out, open(here + f'/rti_dr{dr}_dv{dv}_thr{thr}_D{Delta0}_lam{lam}_T{Tfac}.json', 'w'), indent=1)
