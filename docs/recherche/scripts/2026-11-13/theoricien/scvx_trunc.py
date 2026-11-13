"""SCvx (trust region + virtual control) depuis l'apoapse (ou le periapse) des orbites de Boone.

Recherche quotidienne du 2026-11-10 (docs/recherche/journal/2026-11-10.md), statut A CONSOLIDER :
t_c (debut du freinage) et t_b (duree du freinage) sont fixes a la main, pas de glide slope,
altitude imposee aux noeuds seulement, arret sur effondrement de la trust region.

Grille non uniforme : intervalle 0 = arc de desorbitation (poussee libre, dt_burn),
intervalle 1 = coast balistique (u = 0, sigma = 0) jusqu'a t_c, puis Nb intervalles de freinage.
T_min = 0, saturn='exact', length_unit = 1e3 (km). Rejeu hold='T'.
Usage : python -m autonomy.apoapsis_scvx "NRHO L2" apo [t_lead=900 tb=1800 iters=150] [fig=chemin.png]
Variables d'environnement : TIGHT=1 (tolerances Clarabel serrees), TMAX_H, ALT, HOLD_T,
EXACT_T (defaut 1 : linearisation exacte du pas a poussee tenue, zoh_holdT ; EXACT_T=0 = ancien modele
hold='u' + correction affine, incoherent au 1er ordre ; journal 2026-11-11, cycle 1).
"""
import sys, time
from dataclasses import replace
import numpy as np, cvxpy as cp
from scipy.integrate import solve_ivp
from simulation.boone import boone_orbits
from simulation.descent import EnceladusDescent, Lander
from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from autonomy.steps import zoh_ltv

L = 1e3
model = EnceladusDescent(saturn='exact', lander=Lander(T_min=0.0), length_unit=L)
ld = model.lander
import os
ALT = os.environ.get('ALT', '1') == '1'
HOLD_T = os.environ.get('HOLD_T', '1') == '1'
EXACT_T = os.environ.get('EXACT_T', '1') == '1'   # linearisation coherente (voir zoh_holdT)
AS = 1e-4                       # echelle des commandes [km/s^2]


def start_state(name, where):
    cr = saturn_enceladus_cr3bp()
    o = boone_orbits(cr, [name])[name]
    r2 = np.linalg.norm(o.state_vec[:, :3] - np.asarray(cr.m2_pos), axis=1)
    i = np.argmax(r2) if where == 'apo' else np.argmin(r2)
    return model.from_cr3bp(o.state_vec[i, :6])


def time_to_periapsis(x0, tmax):
    t = np.linspace(0, tmax, 2001)
    X = model.propagate(x0, t, np.zeros((len(t) - 1, 4)), rtol=1e-10, atol=1e-12)
    d = np.linalg.norm(X[:, :3], axis=1)
    return t[np.argmin(d)], X


def one_step(x, w, t0, t1, hold='u'):
    return model.propagate(x, np.array([t0, t1]), [w], hold=hold)[-1]


def one_step_TG(x, w, t0, t1, rtol=1e-11, atol=1e-11):
    """Pas non lineaire 'poussee tenue' coherent avec la relaxation : T = m_k u_k et Gamma = m_k sigma_k tenus,
    debit massique pilote par Gamma (identique a hold='T' quand ||u|| = sigma, cas lossless)."""
    p = np.exp(x[6]) * np.asarray(w, float)
    rhs = lambda s, y: model.f(y, p / np.exp(y[6]))
    return solve_ivp(rhs, (t0, t1), np.asarray(x, float), method='DOP853', rtol=rtol, atol=atol).y[:, -1]


def zoh_holdT(t, X, W, rtol=1e-10, atol=1e-12):
    """Linearisation EXACTE au 1er ordre du pas one_step_TG par rapport a (x_k, w_k) (STM augmentee par p = m_k w_k).
    x_{k+1} ~ Ad x_k + Bd w_k + cd, exact en (X[k], W[k]) et coherent au 1er ordre (erreur O(Delta^2))."""
    N, n, m = len(t) - 1, 7, 4
    Bc, a = model.B(), ld.alpha * model.L
    Ad, Bd, cd = np.empty((N, n, n)), np.empty((N, n, m)), np.empty((N, n))
    for k in range(N):
        p = np.exp(X[k, 6]) * np.asarray(W[k], float)

        def rhs(s, y):
            x = y[:n]; Px = y[n:n + n * n].reshape(n, n); Pp = y[n + n * n:].reshape(n, m)
            ez = np.exp(-x[6])
            A = model.jac_x(x).copy()
            A[3:6, 6] += -p[:3] * ez          # d(T e^-z)/dz
            A[6, 6] += a * p[3] * ez          # d(-a Gamma e^-z)/dz
            Fp = Bc * ez                      # dF/dp
            return np.concatenate([model.f(x, p * ez), (A @ Px).ravel(), (A @ Pp + Fp).ravel()])
        y0 = np.concatenate([X[k], np.eye(n).ravel(), np.zeros(n * m)])
        y1 = solve_ivp(rhs, (t[k], t[k + 1]), y0, method='DOP853', rtol=rtol, atol=atol).y[:, -1]
        Px, Pp = y1[n:n + n * n].reshape(n, n), y1[n + n * n:].reshape(n, m)
        Ad[k] = Px + np.outer(Pp @ p, np.eye(n)[6])   # dp/dz_k = p
        Bd[k] = Pp * np.exp(X[k, 6])                   # dp/dw_k = m_k I
        cd[k] = y1[:n] - Ad[k] @ X[k] - Bd[k] @ W[k]
    return Ad, Bd, cd


def solve(name, where, t_lead=600.0, tb=1500.0, Nb=40, dt_burn=120.0, iters=40, verbose=True):
    x0 = start_state(name, where)
    if where == 'apo':
        tp, _ = time_to_periapsis(x0, float(os.environ.get('TMAX_H', '9')) * 3600)
        tc = tp - t_lead
        t = np.r_[0.0, dt_burn, np.linspace(tc, tc + tb, Nb + 1)]
        coast = [1]
    else:
        tc = 0.0
        t = np.linspace(0.0, tb, Nb + 1)
        coast = []
    N = len(t) - 1
    # reference initiale : orbite naturelle jusqu'a tc, puis interpolation lineaire vers le site
    X = np.empty((N + 1, 7)); W = np.zeros((N, 4))
    X[0] = x0
    k0 = N - Nb
    for k in range(k0):
        X[k + 1] = one_step(X[k], W[k], t[k], t[k + 1])
    xc = X[k0]
    s = (t[k0:] - t[k0]) / tb
    X[k0:, :6] = (1 - s)[:, None] * xc[:6]
    X[k0:, 6] = np.log(ld.m0) + s * (np.log(ld.m0 - 220) - np.log(ld.m0))
    for k in range(k0, N):
        W[k, :3] = (X[k + 1, 3:6] - X[k, 3:6]) / (t[k + 1] - t[k]) - model.accel(X[k, :3], X[k, 3:6])
        W[k, 3] = np.linalg.norm(W[k, :3])
    lam, Delta = 1e3, 1.0         # penalite virtual control, rayon trust region (unites scalees)
    Sx = np.r_[np.ones(3) * 1.0, np.ones(3) * 0.1, 1.0]   # echelles etat : km, 100 m/s, z

    def defects(X, W):
        if EXACT_T:
            return np.array([X[k + 1] - one_step_TG(X[k], W[k], t[k], t[k + 1]) for k in range(N)])
        return np.array([X[k + 1] - one_step(X[k], W[k], t[k], t[k + 1], hold='T') for k in range(N)])

    def Jnl(X, W):
        D = defects(X, W)
        return -(X[-1, 6] - X[0, 6]) * 100 + lam * np.sum(np.abs(D / Sx)) + lam * (np.sum(np.abs(X[-1, :6] / Sx[:6])))

    hist = []
    snaps = []
    tic = time.time()
    J_old = Jnl(X, W)
    for it in range(iters):
        if EXACT_T:
            Ad, Bd, cd = zoh_holdT(t, X, W)
        else:
            Ad, Bd, cd = zoh_ltv(model.f, model.jac_x, model.B(), t, X, W, rtol=1e-10, atol=1e-12)
        if HOLD_T and not EXACT_T:   # correction affine : modele exact en hold='T' sur la reference (1er ordre)
            for k in range(N):
                if k not in coast:
                    cd[k] += one_step(X[k], W[k], t[k], t[k + 1], 'T') - one_step(X[k], W[k], t[k], t[k + 1], 'u')
        xs = cp.Variable((N + 1, 7)); us = cp.Variable((N, 3)); ss = cp.Variable(N)
        nu = cp.Variable((N, 7))
        xx = cp.multiply(xs, np.tile(Sx, (N + 1, 1)))      # etat physique
        u, sg = us * AS, ss * AS
        cons = [xx[0] == x0]
        for k in range(N):
            cons += [xx[k + 1] == Ad[k] @ xx[k] + Bd[k] @ cp.hstack([u[k], sg[k]]) + cd[k] + cp.multiply(Sx, nu[k])]
            if k in coast:
                cons += [us[k] == 0, ss[k] == 0]
            else:
                zr = X[k, 6]
                cons += [cp.norm(us[k]) <= ss[k], ss[k] >= 0,
                         sg[k] <= ld.T_max / L * np.exp(-zr) * (1 - (xx[k, 6] - zr))]
        cons += [xx[N, :6] == 0, xx[:, 6] >= np.log(ld.m_dry)]
        if ALT:    # altitude >= 0 (sphere R), linearisee : h convexe => sous-estimateur, conservatif
            for k in range(k0, N):
                p_ = model.r_site / L + model.C @ X[k, :3]
                g_ = model.C.T @ p_ / np.linalg.norm(p_)
                cons += [np.linalg.norm(p_) - model.R / L + g_ @ (xx[k, :3] - X[k, :3]) >= 0]
        cons += [cp.norm(xs - X / Sx, 'inf') <= Delta]
        fuel = -(xx[N, 6] - x0[6]) * 100
        obj = fuel + lam * cp.sum(cp.abs(nu))
        prob = cp.Problem(cp.Minimize(obj), cons)
        prob.solve(solver='CLARABEL', **({} if os.environ.get('TIGHT') != '1' else dict(tol_gap_abs=1e-12, tol_gap_rel=1e-12, tol_feas=1e-12)))
        if prob.status not in ('optimal', 'optimal_inaccurate'):
            print("status", prob.status); Delta *= 0.5; nuv = np.nan; continue
        Xn = xx.value; Wn = np.c_[u.value, sg.value]
        Jn = Jnl(Xn, Wn); Lpred = prob.value
        rho = (J_old - Jn) / max(J_old - Lpred, 1e-12)
        nuv = np.abs(nu.value).max()
        dmax = np.abs((Xn - X) / Sx).max()
        if verbose:
            print(f"it {it:2d} J={Jn:.4f} L={Lpred:.4f} rho={rho:.3f} Delta={Delta:.3g} |nu|={nuv:.2e} dx={dmax:.2e} "
                  f"fuel={np.exp(x0[6]) - np.exp(Xn[-1, 6]):.2f} kg", flush=True)
        hist.append((it, Jn, rho, Delta, nuv))
        snaps.append(dict(it=it, t=time.time()-tic, rho=rho, nu=nuv, Xn=Xn.copy(), Wn=Wn.copy(), acc=not (rho < 0.1 and dmax > 1e-6)))
        if rho < 0.1 and dmax > 1e-6:
            Delta *= 0.5
            if Delta < 1e-4:      # stagnation : defauts residuels au niveau de la tolerance d'integration
                break
            continue
        X, W, J_old = Xn, Wn, Jn
        if rho > 0.7: Delta = min(Delta * 2, 50)
        if dmax < 1e-5 and nuv < 1e-8:
            break
    cpu = time.time() - tic
    # rejeu poussee tenue
    Xr = model.propagate(x0, t, W, hold='T')
    m = np.exp(X[:-1, 6])
    T = np.linalg.norm(W[:, :3], axis=1) * m * L
    thr = W[:, 3] * m * L > 1e-3
    lossless = np.max(np.abs(np.linalg.norm(W[thr, :3], axis=1) - W[thr, 3]) / W[thr, 3]) if thr.any() else 0
    res = dict(name=name, where=where, iters=it + 1, cpu=cpu, nu=nuv,
               err_r=np.linalg.norm(Xr[-1, :3]) * L, err_v=np.linalg.norm(Xr[-1, 3:6]) * L,
               fuel=ld.m0 - np.exp(X[-1, 6]), fuel_replay=ld.m0 - np.exp(Xr[-1, 6]),
               dur=t[-1], lossless=lossless, burn0=T[0], dv0=np.linalg.norm(W[0, :3]) * L * (t[1] - t[0]),
               Tmax_used=T.max(), t=t, W=W, X=X, snaps=snaps, x0=x0, k0=k0)
    return res


def plot(r, path):
    """Poussee, altitude et distance au site le long de la solution (rejeu hold='T' dense)."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    t, W, X = r['t'], r['W'], r['X']
    m = np.exp(X[:-1, 6])
    T = np.linalg.norm(W[:, :3], axis=1) * m * L
    _, td, Xd = model.propagate(X[0], t, W, hold='T', n_dense=20)
    h = (np.linalg.norm(model.r_site[None] / L + Xd[:, :3] @ model.C.T, axis=1) - model.R / L)
    d = np.hypot(Xd[:, 0], Xd[:, 1])
    tb0 = t[-41] if len(t) > 41 else t[0]
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))
    ax[0].step(t[:-1] / 3600, T, where='post'); ax[0].set_xlabel('t [h]'); ax[0].set_ylabel('poussee [N]')
    ax[0].set_title('Poussee (bang-off-bang)')
    ax[1].plot((td - tb0) / 60, h); ax[1].set_xlabel('t - debut freinage [min]'); ax[1].set_ylabel('altitude [km]')
    ax[1].set_xlim(-5, (t[-1] - tb0) / 60); ax[1].set_ylim(-1, max(5, h[td >= tb0 - 300].max() * 1.05))
    ax[1].set_title('Altitude (freinage)')
    ax[2].plot(td / 3600, d); ax[2].set_yscale('log'); ax[2].set_xlabel('t [h]'); ax[2].set_ylabel('distance horizontale au site [km]')
    ax[2].set_title(f"{r['name']} : {r['fuel_replay']:.1f} kg, {t[-1] / 3600:.2f} h")
    fig.tight_layout(); fig.savefig(path, dpi=110); plt.close(fig)


if __name__ == '__main__':
    name = sys.argv[1] if len(sys.argv) > 1 else 'NRHO L2'
    where = sys.argv[2] if len(sys.argv) > 2 else 'apo'
    kw = dict(a.split('=', 1) for a in sys.argv[3:])
    fig = kw.pop('fig', None)
    out = kw.pop('out', None)
    kw = {k: (int(v) if k in ('Nb', 'iters') else float(v)) for k, v in kw.items()}
    r = solve(name, where, **kw)
    print({k: v for k, v in r.items() if k not in ('t', 'W', 'X')})
    if out:
        np.savez(out, t=r['t'], W=r['W'], X=r['X'])
    if fig:
        plot(r, fig)
