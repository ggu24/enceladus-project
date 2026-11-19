"""O9 : chaine sequentielle (S1/S2) contre SCvx joint (autonomy/apoapsis_scvx.py).
S1 : desorbitation impulsionnelle a l'apoapse par ciblage (Newton, jacobienne par differences finies sur le propagateur)
     pour que l'arc balistique passe au periapse a h_p au-dessus du pole Sud (4 inconnues dv, T ; 4 equations r(T)=h_p e3,
     r.v=0), puis freinage SCvx seul depuis l'etat balistique a t_ign = T - t_lead, duree tb.
Usage : python seq.py "NRHO L2" hp=2,5,10,20 tlead=600,900 tb=1800 [Nb=40 iters=60] out=fichier.json
Ne modifie pas le repo : importe autonomy.apoapsis_scvx (modele, zoh_holdT, one_step_TG)."""
import sys, json, time, numpy as np, cvxpy as cp
import autonomy.apoapsis_scvx as A
model, ld, L, AS = A.model, A.ld, A.L, A.AS
Sx = np.r_[np.ones(3), np.ones(3) * 0.1, 1.0]
G0 = 9.80665


def ball(x, t0, t1):
    if t1 == t0: return np.array(x, float)
    return model.propagate(x, np.array([t0, t1]), np.zeros((1, 4)), rtol=1e-11, atol=1e-11)[-1]


def target(x0, hp_km, T0, y0=None):
    """Newton sur (dv[3] km/s, T) : r(T) = hp e3 (km), r.v(T) = 0."""
    y = np.r_[0, 0, 0, T0] if y0 is None else np.array(y0, float)

    def F(y):
        x = x0.copy(); x[3:6] += y[:3]
        xe = ball(x, 0.0, y[3])
        return np.r_[xe[:3] - np.r_[0, 0, hp_km], xe[:3] @ xe[3:6] * 1e2], xe
    for it in range(60):
        f, xe = F(y)
        if np.linalg.norm(f[:3]) < 1e-6 and abs(f[3]) < 1e-7: break
        J = np.empty((4, 4)); h = np.r_[1e-7, 1e-7, 1e-7, 1e-2]
        for j in range(4):
            yp = y.copy(); yp[j] += h[j]; J[:, j] = (F(yp)[0] - f) / h[j]
        dy = np.linalg.solve(J, -f)
        s = 1.0
        while s > 1e-3:
            if np.linalg.norm(F(y + s * dy)[0]) < np.linalg.norm(f): break
            s *= 0.5
        y = y + s * dy
    f, xe = F(y)
    return y[:3], y[3], np.linalg.norm(f[:3]) * L, it, y


def brake(xi, t, iters=60, lam=1e3, verbose=False, mref=200.0, tmin=0.0, tminlin=0):
    """SCvx freinage seul (meme sous-probleme que apoapsis_scvx.solve, sans arcs de desorbitation/coast)."""
    N = len(t) - 1; tb = t[-1] - t[0]
    X = np.empty((N + 1, 7)); W = np.zeros((N, 4))
    s = (t - t[0]) / tb
    Xb = model.propagate(xi, t, np.zeros((N, 4)), rtol=1e-10, atol=1e-12)   # arc balistique
    X[:, :6] = (1 - s)[:, None] * Xb[:, :6]       # reference : arc balistique ramene vers le site
    X[:, 6] = xi[6] + s * (np.log(np.exp(xi[6]) - mref) - xi[6])
    for k in range(N):
        W[k, :3] = (X[k + 1, 3:6] - X[k, 3:6]) / (t[k + 1] - t[k]) - model.accel(X[k, :3], X[k, 3:6])
        W[k, 3] = np.linalg.norm(W[k, :3])
    Delta = 1.0

    def Jnl(X, W):
        D = np.array([X[k + 1] - A.one_step_TG(X[k], W[k], t[k], t[k + 1]) for k in range(N)])
        return -(X[-1, 6] - X[0, 6]) * 100 + lam * np.sum(np.abs(D / Sx)) + lam * np.sum(np.abs(X[-1, :6] / Sx[:6]))
    J_old = Jnl(X, W); nuv = np.nan; ok = False; tic = time.time()
    for it in range(iters):
        Ad, Bd, cd = A.zoh_holdT(t, X, W)
        xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7))
        xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
        cons = [xx[0] == xi]
        for k in range(N):
            zr = X[k, 6]
            cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k]),
                     cp.norm(us[k]) <= ss[k], ss[k] >= 0,
                     sg[k] <= ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
            if tmin > 0:   # [Ingenieur 18 nov. c3] borne basse LCvx (Acikmese & Ploen 2007) : sigma >= rho1 e^{-z0} (1 - dz + dz^2/2), z0 = reference
                dz = xx[k, 6] - zr
                cons += [sg[k] >= tmin * ld.T_max / L * np.exp(-zr) * (1 - dz + (0 if tminlin else 0.5 * cp.square(dz)))]
            if k == 0: continue
            p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
            if np.linalg.norm(p_) - model.R / L < 0: continue   # reference sous la surface : contrainte relachee a cette iteration
            cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= 0]
        cons += [xx[N, :6] == 0, xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
        prob = cp.Problem(cp.Minimize(-(xx[N, 6] - xi[6]) * 100 + lam * cp.sum(cp.abs(nu))), cons)
        try:
            prob.solve(solver='CLARABEL')
        except Exception as e:
            if verbose: print('EXC', e)
            Delta *= 0.5; continue
        if prob.status not in ('optimal', 'optimal_inaccurate'):
            if verbose: print('status', prob.status)
            Delta *= 0.5; continue
        Xn = xx.value; Wn = np.c_[u.value, sg.value]
        Jn = Jnl(Xn, Wn); rho = (J_old - Jn) / max(J_old - prob.value, 1e-12)
        nuv = np.abs(nu.value).max(); dmax = np.abs((Xn - X) / Sx).max()
        if verbose: print(it, round(Jn, 4), round(rho, 3), Delta, f"{nuv:.1e}", round(ld.m0 - np.exp(Xn[-1, 6]), 3), flush=True)
        if rho < 0.1 and dmax > 1e-6:
            Delta *= 0.5
            if Delta < 1e-4: break
            continue
        X, W, J_old = Xn, Wn, Jn
        if rho > 0.7: Delta = min(Delta * 2, 50)
        if dmax < 1e-5 and nuv < 1e-8: break
    # rejeu non lineaire (poussee tenue)
    xr = xi.copy(); hmin = 1e9
    for k in range(N):
        xr = A.one_step_TG(xr, W[k], t[k], t[k + 1])
        hmin = min(hmin, np.linalg.norm(model.r_site / L + model.C @ xr[:3]) - model.R / L)
    return dict(iters=it + 1, cpu=round(time.time() - tic, 1), nu=float(nuv), fuel_brake=float(np.exp(xi[6]) - np.exp(X[-1, 6])),
                m_end=float(np.exp(X[-1, 6])), miss_r_m=float(np.linalg.norm(xr[:3]) * L), miss_v_ms=float(np.linalg.norm(xr[3:6]) * L),
                hmin_km=float(hmin), feas=bool(hmin > -0.01 and nuv < 1e-6 and np.linalg.norm(xr[:3]) * L < 50 and np.linalg.norm(xr[3:6]) * L < 0.5)), X, W


if __name__ == '__main__':
    name = sys.argv[1]
    kw = dict(a.split('=', 1) for a in sys.argv[2:])
    hps = [float(v) for v in kw.get('hp', '2,5,10,20').split(',')]
    tls = [float(v) for v in kw.get('tlead', '600,900').split(',')]
    tbs = [float(v) for v in kw.get('tb', '1800').split(',')]
    Nb, iters = int(kw.get('Nb', 40)), int(kw.get('iters', 60))
    dts = [float(v) for v in kw.get('dt', '0').split(',')]   # erreurs d'horaire a l'allumage [s]
    x0 = A.start_state(name, 'apo')
    tp, _ = A.time_to_periapsis(x0, 9 * 3600)
    xp = ball(x0, 0, tp)
    out = dict(name=name, tp_nat=tp, hp_nat_km=float(np.linalg.norm(model.r_site / L + model.C @ xp[:3]) - model.R / L),
               rows=[])
    print(json.dumps({k: out[k] for k in ('name', 'tp_nat', 'hp_nat_km')}), flush=True)
    ywarm = None
    for hp in hps:
        tic = time.time(); dv, T, err, nit, ywarm = target(x0, hp, tp, ywarm)
        tt = time.time() - tic
        dvn = float(np.linalg.norm(dv) * L); m1 = ld.m0 * np.exp(-dvn / (ld.isp * G0))
        x1 = x0.copy(); x1[3:6] += dv; x1[6] = np.log(m1)
        for tl in tls:
            for tb in tbs:
                for dt in dts:
                    ti = T - tl + dt
                    xi = ball(x1, 0.0, ti)
                    t = np.linspace(ti, ti + tb, Nb + 1)
                    r, _, _ = brake(xi, t, iters=iters)
                    row = dict(hp=hp, dv_deorb_ms=round(dvn, 3), fuel_deorb=round(ld.m0 - m1, 3), T=round(T, 1), target_err_m=round(err, 4),
                               target_cpu=round(tt, 1), t_lead=tl, tb=tb, dt=dt, v_ign_ms=round(float(np.linalg.norm(xi[3:6]) * L), 1),
                               h_ign_km=round(float(np.linalg.norm(model.r_site / L + model.C @ xi[:3]) - model.R / L), 2), **r,
                               fuel_total=round(ld.m0 - r['m_end'], 3))
                    out['rows'].append(row); print(json.dumps(row), flush=True)
    json.dump(out, open(kw.get('out', f'seq_{name.replace(" ", "_")}.json'), 'w'), indent=1)
