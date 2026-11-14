"""Chaine sequentielle a temps final libre (cycle 5, Theoricien). Ne modifie pas le repo.
S1 : desorbitation impulsionnelle a l'apoapse, ciblage Newton (homotopie, comme cycle4/o9.py) d'un periapse a h_p au-dessus du pole Sud.
S2 : freinage SCvx depuis l'etat balistique a t_ign, duree tb LIBRE par dilatation du temps :
     grille t_k = t_ign + s_k * tb (s_k uniforme), tb variable de decision. La dynamique (model.f) est AUTONOME
     (pas de t explicite), donc d x_{k+1} / d tb = (s_{k+1} - s_k) * f(x_{k+1}, w_k) a commande tenue : lineaire exact au 1er ordre.
     Sous-probleme : x_{k+1} = Ad x_k + Bd w_k + cd + C_k (tb - tb_ref) + nu_k, |tb - tb_ref| <= 100 s * Delta, tb in [tb_min, tb_max].

API reutilisable :
    import sys; sys.path.insert(0, '<ce dossier>'); import seq_tf_libre as S
    ch = S.Chain('NRHO L2')                  # etat a l'apoapse, periapse naturel
    x1, info = ch.deorbit(hp_km=2.0)         # etat apres l'impulsion (t=0), info: dv, T_peri, fuel_deorb
    xi = ch.state_at(x1, t_ign)              # etat balistique a t_ign (peut etre perturbe par l'utilisateur, ex. MC)
    r, X, W, t = S.brake_tf(xi, t_ign, tb0=1800.)  # r: fuel_brake, m_end, tb, feas, miss_r_m, miss_v_ms, iters, cpu...
    row = ch.run(hp_km=2.0, t_lead=990., dt=0., tb0=1800., free=True)   # tout-en-un, fuel_total = m0 - m_end
Une ligne de commande : python seq_tf_libre.py "NRHO L2" hp=2 tlead=990 dt=0 [free=1 tb0=1800 iters=60]
"""
import sys, os, json, time, numpy as np, cvxpy as cp
import autonomy.apoapsis_scvx as A
G0 = 9.80665
Sx = np.r_[np.ones(3), np.ones(3) * 0.1, 1.0]


def M():   # lu dynamiquement (permet de remplacer A.model, ex. J2 Cassini)
    return A.model, A.model.lander, A.L


def ball(x, t0, t1):
    model, _, _ = M()
    if t1 == t0: return np.array(x, float)
    return model.propagate(x, np.array([t0, t1]), np.zeros((1, 4)), rtol=1e-11, atol=1e-11)[-1]


def brake_tf(xi, ti, tb0=1800.0, Nb=40, iters=60, free=True, tb_lim=(600.0, 4000.0), lam=1e3, mref=200.0, verbose=False, init=None, dtb_scale=20.0):
    """free=True : d'abord SCvx a tb0 fixe (convergence), puis SCvx a tb libre initialise par cette solution
    (le tb libre depuis la reference grossiere diverge : mesure 04:49, carburant -> 274 kg, |nu| bloque a 3e-3)."""
    model, ld, L = M()
    if free and init is None:
        r0, X0, W0, _ = brake_tf(xi, ti, tb0, Nb, iters, False, tb_lim, lam, mref, verbose)
        r, X, W, t = brake_tf(xi, ti, tb0, Nb, iters, True, tb_lim, lam, mref, verbose, init=(X0, W0), dtb_scale=dtb_scale)
        r['fuel_brake_fixed'] = r0['fuel_brake']; r['iters_fixed'] = r0['iters']; r['cpu'] = round(r['cpu'] + r0['cpu'], 1)
        if not r['feas'] or r['fuel_brake'] > r0['fuel_brake']:   # garde-fou : jamais pire que tb fixe
            r0['fallback_fixed'] = True; r0['tb_free_try'] = r['tb']; r0['fuel_free_try'] = r['fuel_brake']
            return r0, X0, W0, ti + np.linspace(0, 1, Nb + 1) * tb0
        return r, X, W, t
    AS = A.AS
    s = np.linspace(0.0, 1.0, Nb + 1); ds = np.diff(s); N = Nb
    tb = float(tb0); t = ti + s * tb
    X = np.empty((N + 1, 7)); W = np.zeros((N, 4))
    Xb = model.propagate(xi, t, np.zeros((N, 4)), rtol=1e-10, atol=1e-12)
    X[:, :6] = (1 - s)[:, None] * Xb[:, :6]
    X[:, 6] = xi[6] + s * (np.log(np.exp(xi[6]) - mref) - xi[6])
    for k in range(N):
        W[k, :3] = (X[k + 1, 3:6] - X[k, 3:6]) / (t[k + 1] - t[k]) - model.accel(X[k, :3], X[k, 3:6])
        W[k, 3] = np.linalg.norm(W[k, :3])
    Delta = 1.0
    if init is not None:
        X, W = np.array(init[0], float), np.array(init[1], float); Delta = 0.25

    def Jnl(X, W, tb):
        t = ti + s * tb
        D = np.array([X[k + 1] - A.one_step_TG(X[k], W[k], t[k], t[k + 1]) for k in range(N)])
        return -(X[-1, 6] - X[0, 6]) * 100 + lam * np.sum(np.abs(D / Sx)) + lam * np.sum(np.abs(X[-1, :6] / Sx[:6]))
    J_old = Jnl(X, W, tb); nuv = np.nan; tic = time.time(); it = -1
    for it in range(iters):
        t = ti + s * tb
        Ad, Bd, cd = A.zoh_holdT(t, X, W)
        C = np.zeros((N, 7))
        if free:
            for k in range(N):
                xe = A.one_step_TG(X[k], W[k], t[k], t[k + 1]); p = np.exp(X[k, 6]) * W[k]
                C[k] = ds[k] * model.f(xe, p * np.exp(-xe[6]))
        xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N); nu = cp.Variable((N, 7)); dtb = cp.Variable()
        xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1))); u, sg = us * AS, ss * AS
        cons = [xx[0] == xi]
        for k in range(N):
            zr = X[k, 6]
            cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + C[k] * dtb + cp.multiply(Sx, nu[k]),
                     cp.norm(us[k]) <= ss[k], ss[k] >= 0,
                     sg[k] <= ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
            if k == 0: continue
            p_ = model.r_site / L + model.C @ X[k, :3]; g_ = model.C.T @ p_ / np.linalg.norm(p_)
            if np.linalg.norm(p_) - model.R / L < 0: continue
            cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= 0]
        cons += [xx[N, :6] == 0, xx[:, 6] >= np.log(ld.m_dry), cp.norm(xs - X / Sx, 'inf') <= Delta]
        if free:
            cons += [cp.abs(dtb) <= dtb_scale * Delta, tb + dtb >= tb_lim[0], tb + dtb <= tb_lim[1]]
        else:
            cons += [dtb == 0]
        prob = cp.Problem(cp.Minimize(-(xx[N, 6] - xi[6]) * 100 + lam * cp.sum(cp.abs(nu))), cons)
        try:
            prob.solve(solver='CLARABEL')
        except Exception as e:
            if verbose: print('EXC', e)
            Delta *= 0.5; continue
        if prob.status not in ('optimal', 'optimal_inaccurate'):
            Delta *= 0.5; continue
        Xn = xx.value; Wn = np.c_[u.value, sg.value]; tbn = tb + float(dtb.value)
        if J_old - prob.value < 1e-6 and it > 0:   # decroissance predite sous le bruit d'integration : converge
            break
        Jn = Jnl(Xn, Wn, tbn); rho = (J_old - Jn) / max(J_old - prob.value, 1e-12)
        nuv = np.abs(nu.value).max(); dmax = max(np.abs((Xn - X) / Sx).max(), abs(tbn - tb) / dtb_scale)
        if verbose: print(it, round(Jn, 4), round(rho, 3), Delta, f"{nuv:.1e}", round(ld.m0 - np.exp(Xn[-1, 6]), 3), round(tbn, 1), flush=True)
        if rho < 0.1 and dmax > 1e-6:
            Delta *= 0.5
            if Delta < 1e-4: break
            continue
        X, W, J_old, tb = Xn, Wn, Jn, tbn
        if rho > 0.7: Delta = min(Delta * 2, 50)
        if dmax < 1e-5 and nuv < 1e-8: break
    t = ti + s * tb
    xr = xi.copy(); hmin = 1e9
    for k in range(N):
        xr = A.one_step_TG(xr, W[k], t[k], t[k + 1])
        hmin = min(hmin, np.linalg.norm(model.r_site / L + model.C @ xr[:3]) - model.R / L)
    mr, mv = float(np.linalg.norm(xr[:3]) * L), float(np.linalg.norm(xr[3:6]) * L)
    r = dict(iters=it + 1, cpu=round(time.time() - tic, 1), nu=float(nuv), tb=round(tb, 2), fuel_brake=float(np.exp(xi[6]) - np.exp(X[-1, 6])),
             m_end=float(np.exp(X[-1, 6])), miss_r_m=mr, miss_v_ms=mv, hmin_km=float(hmin),
             feas=bool(hmin > -0.01 and nuv < 1e-6 and mr < 50 and mv < 0.5))
    return r, X, W, t


class Chain:
    def __init__(self, name):
        model, ld, L = M()
        self.name = name; self.x0 = A.start_state(name, 'apo')
        self.tp, _ = A.time_to_periapsis(self.x0, 9 * 3600)
        self.R = model.R / L; self.c = np.r_[0, 0, -self.R]; self._y = {}

    def state_at(self, x1, t):
        return ball(x1, 0.0, t)

    def _F(self, P, y):
        x = self.x0.copy(); x[3:6] += y[:3]; xe = ball(x, 0, y[3])
        return np.r_[xe[:3] - P, (xe[:3] - self.c) @ xe[3:6] * 1e2]

    def _newton(self, P, y):
        F = lambda y: self._F(P, y)
        for it in range(60):
            f = F(y)
            if np.linalg.norm(f[:3]) < 1e-6 and abs(f[3]) < 1e-7: break
            J = np.empty((4, 4)); h = np.r_[1e-7, 1e-7, 1e-7, 1e-2]
            for j in range(4):
                yp = y.copy(); yp[j] += h[j]; J[:, j] = (F(yp) - f) / h[j]
            dy = np.linalg.solve(J, -f); dy *= min(1.0, 600.0 / max(abs(dy[3]), 1e-9), 5e-3 / max(np.linalg.norm(dy[:3]), 1e-12)); s = 1.0
            while s > 1e-3 and np.linalg.norm(F(y + s * dy)) >= np.linalg.norm(f): s *= 0.5
            y = y + s * dy
        return y

    def deorbit(self, hp_km, nstep=4):
        """meme ciblage que cycle4/o9.py (D = 0, homotopie depuis le periapse naturel, branche longue)."""
        _, ld, L = M()
        if hp_km not in self._y:
            y = np.r_[0, 0, 0, self.tp]; Pf = self.c + (self.R + hp_km) * np.r_[0, 0, 1]
            P0 = ball(np.r_[self.x0[:3], self.x0[3:6] + y[:3], self.x0[6]], 0, y[3])[:3]
            for lam in np.linspace(1.0 / nstep, 1.0, nstep):
                y = self._newton((1 - lam) * P0 + lam * Pf, y)
            self._y[hp_km] = (y, float(np.linalg.norm(self._F(Pf, y)[:3]) * L))
        y, err = self._y[hp_km]
        dv = float(np.linalg.norm(y[:3]) * L); m1 = ld.m0 * np.exp(-dv / (ld.isp * G0))
        x1 = self.x0.copy(); x1[3:6] += y[:3]; x1[6] = np.log(m1)
        return x1, dict(dv_deorb_ms=round(dv, 3), fuel_deorb=round(ld.m0 - m1, 3), T_peri=round(float(y[3]), 1), tgt_err_m=round(err, 5))

    def run(self, hp_km=2.0, t_lead=990.0, dt=0.0, tb0=1800.0, free=True, iters=60, Nb=40):
        _, ld, L = M()
        x1, info = self.deorbit(hp_km)
        ti = info['T_peri'] - t_lead + dt; xi = self.state_at(x1, ti)
        r, X, W, t = brake_tf(xi, ti, tb0=tb0, free=free, iters=iters, Nb=Nb)
        return dict(name=self.name, hp=hp_km, t_lead=t_lead, dt=dt, free=free, tb0=tb0, t_ign=round(ti, 1), **info, **r,
                    fuel_total=round(ld.m0 - r['m_end'], 3))


if __name__ == '__main__':
    kw = dict(a.split('=', 1) for a in sys.argv[2:])
    ch = Chain(sys.argv[1])
    for hp in [float(v) for v in kw.get('hp', '2').split(',')]:
        for tl in [float(v) for v in kw.get('tlead', '990').split(',')]:
            for dt in [float(v) for v in kw.get('dt', '0').split(',')]:
                print(json.dumps(ch.run(hp, tl, dt, float(kw.get('tb0', 1800)), kw.get('free', '1') == '1', int(kw.get('iters', 60)))), flush=True)
