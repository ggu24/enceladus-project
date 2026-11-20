"""Theoricien 20 nov. c1 : modele reduit plan (freinage horizontal + gravite effective) pour le mecanisme A' vs A''.
Etat (h, vx, vz) ; vx' = -ax ; vz' = -g_eff(t) + az ; h' = vz ; ||a|| <= c a_m (poussee REELLE planifiee). g_eff(t) = g - vx_nom(t)^2/R (fige sur le
profil nominal, iteration de point fixe x2) ; duree T FIXEE. Min ergols sum ||a|| dt. Plancher h >= hf. Terminal h = 50 m, v = 0.
c0 = 1 - beta = 0.97 (nominal ; = A'' tant que dhat <= beta) ; A' : c = 0.97 (1 - delta). Valeurs Encelade : GM 7.211e9, R 252.1 km, T/W 1.47."""
import numpy as np, cvxpy as cp
GM, R = 7.211e9, 252.1e3; g = GM / R**2; am = 1.47 * g; N = 80
h0, vx0, vz0, hf = 28e3, 170.0, -15.0, 40.0
def solve(c, T, ge=None, hfl=hf):
    dt = T / N; ge = np.full(N, g) if ge is None else ge
    h = cp.Variable(N + 1); vx = cp.Variable(N + 1); vz = cp.Variable(N + 1); a = cp.Variable((N, 2)); s = cp.Variable(N)
    cons = [h[0] == h0, vx[0] == vx0, vz[0] == vz0, h[N] == 50, vx[N] == 0, vz[N] == 0, h >= hfl]
    cons += [vx[1:] == vx[:-1] - a[:, 0] * dt, vz[1:] == vz[:-1] + (a[:, 1] - ge) * dt, h[1:] == h[:-1] + 0.5 * (vz[:-1] + vz[1:]) * dt,
             cp.norm(a, axis=1) <= s, s <= c * am]
    p = cp.Problem(cp.Minimize(cp.sum(s) * dt), cons)
    try: p.solve(solver='CLARABEL')
    except Exception: return None
    if p.status not in ('optimal', 'optimal_inaccurate'): return None
    return dict(dv=p.value, h=h.value, vx=vx.value, a=a.value, s=s.value)
def ge_of(r): return g - (r['vx'][:-1]**2) / (R + r['h'][:-1])
def solve_it(c, T, ge=None):
    r = solve(c, T, ge)
    return r
def Tmin(c, ge):
    lo, hi = 600, 4000
    for _ in range(16):
        mid = 0.5 * (lo + hi)
        if solve(c, mid, ge) is None: lo = mid
        else: hi = mid
    return hi
# g_eff fige : profil nominal a T = 1.10 Tmin(c0) (point fixe)
c0 = 0.97; ge = None
for it in range(2):
    T0 = Tmin(c0, ge); T = 1.10 * T0
    rn = solve(c0, T, ge); ge = ge_of(rn)
T0 = Tmin(c0, ge); print('g=%.4f am=%.4f ; Tmin(c0=0.97)=%.0f s' % (g, am, T0))
for marg in (1.03, 1.05, 1.10):
    T = marg * T0
    print('\n== T = %.2f Tmin(0.97) = %.0f s' % (marg, T))
    for lab, c in (('nominal / A\'\' (delta<=beta)', c0), ('A\' delta=0.8%', c0 * 0.992), ('A\' delta=2%', c0 * 0.98), ('A\'\' oracle delta=4% (>beta)', 0.96)):
        r = solve(c, T, ge)
        if r is None: print('  %-30s c=%.4f INFAISABLE (Tmin(c)=%.0f s)' % (lab, c, Tmin(c, ge))); continue
        sat = np.mean(r['s'] > 0.999 * c * am); th = np.degrees(np.arctan2(r['a'][:, 1], r['a'][:, 0])); act = r['s'] > 1e-6 * am
        hmid = r['h'][N // 4: 3 * N // 4]
        print('  %-30s c=%.4f dV=%.2f m/s  h_min(25-75%% du vol)=%7.0f m  frac sat=%.2f  theta moy (arc pousse)=%.1f deg  1/sin^2=%.2f  Tmin(c)=%.0f' % (
            lab, c, r['dv'], hmid.min(), sat, th[act].mean(), np.mean(1/np.sin(np.radians(th[act]))**2), Tmin(c, ge)))
# sensibilite analytique : dTmin/dc
e = 1e-3; print('\n dln Tmin / dln c a c0 = %.2f' % ((np.log(Tmin(c0 * (1 + e), ge)) - np.log(Tmin(c0 * (1 - e), ge))) / (2 * e) / 1))
