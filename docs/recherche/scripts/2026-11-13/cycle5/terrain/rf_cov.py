"""Jouet (Terrain, cycle 5) : que vaut une mesure RF distance + vitesse radiale vers UN orbiteur resté en NRHO
pendant le vol balistique de ~6 h (apoapse -> allumage du freinage) ?

Hypothèses [SUPPOSÉ] : CR3BP Saturne-Encelade du repo (EnceladusDescent saturn='exact'), orbiteur sur l'orbite de Boone
non perturbée (éphéméride connue à sigma_eph près, traitée en 'consider' grossier), lander = apoapse + DOI impulsionnelle
rétrograde réglée pour passer à h_p = 2 km du site ; pas d'accélération non modélisée ; mesures toutes les 60 s ;
information linéarisée (matrice de Fisher) sur l'état initial du lander, propagée par la STM jusqu'à t_c = t_p - 990 s.
Usage : python -I rf_cov.py "NRHO L2"
"""
import sys
sys.path.insert(0, '/home/claude/enceladus-project')
import numpy as np
from scipy.optimize import brentq
from autonomy.apoapsis_scvx import start_state, model

name = sys.argv[1] if len(sys.argv) > 1 else 'NRHO L2'
x0 = start_state(name, 'apo')
T = 10 * 3600.0


from scipy.integrate import solve_ivp
W0 = np.zeros(4)
def prop(x, t):
    sol = solve_ivp(lambda s, y: model.f(y, W0), (t[0], t[-1]), np.asarray(x, float), t_eval=t, method='DOP853', rtol=1e-11, atol=1e-12)
    return sol.y.T


tg = np.linspace(0, T, 6001)
Xo = prop(x0, tg)
v0 = x0[3:6]; vh = v0 / np.linalg.norm(v0)


def lander(dv):
    x = x0.copy(); x[3:6] = v0 - dv * vh
    return x


def dmin(dv):
    X = prop(lander(dv), tg)
    d = np.linalg.norm(X[:, :3], axis=1)
    return d.min(), tg[np.argmin(d)]

# DOI : Newton 3-D pour passer a 2 km a la verticale du site a t_tgt = instant du periapse naturel
d_nat, tp_nat = dmin(0.0)
up = model.C.T @ model.r_site; up = up / np.linalg.norm(up)
tgt = 2.0 * up
def rT(dvec):
    x = x0.copy(); x[3:6] = v0 + dvec
    return prop(x, np.array([0.0, tp_nat]))[-1, :3]
dvec = np.zeros(3)
for it in range(12):
    r = rT(dvec); e = r - tgt
    if np.linalg.norm(e) < 1e-4: break
    J = np.column_stack([(rT(dvec + 1e-7 * np.eye(3)[j]) - r) / 1e-7 for j in range(3)])
    dvec = dvec - np.linalg.solve(J, e)
def lander(dv=None):
    x = x0.copy(); x[3:6] = v0 + dvec
    return x
dv = np.linalg.norm(dvec)
X = prop(lander(), tg); d = np.linalg.norm(X[:, :3], axis=1)
dm, tp = d.min(), tg[np.argmin(d)]
tc = tp - 990.0
print(f'{name}: periapse naturel {d_nat:.1f} km du site a t={tp_nat/3600:.2f} h ; DOI {dv*1e3:.2f} m/s (Newton 3-D) -> {dm:.2f} km a t_p={tp/3600:.2f} h ; t_c={tc/3600:.2f} h')

dt = 60.0
tm = np.arange(0.0, tc + 1e-6, dt)
tm = np.r_[tm, tc] if tm[-1] < tc else tm
xl0 = lander()
XL = prop(xl0, tm)
XO = prop(x0, tm)
# STM par differences finies centrales
eps = np.r_[1e-3 * np.ones(3), 1e-6 * np.ones(3)]  # km, km/s
Phi = np.zeros((len(tm), 6, 6))
for j in range(6):
    e = np.zeros(7); e[j] = eps[j]
    Xp = prop(xl0 + e, tm); Xm = prop(xl0 - e, tm)
    Phi[:, :, j] = (Xp[:, :6] - Xm[:, :6]) / (2 * eps[j])

rho = np.linalg.norm(XL[:, :3] - XO[:, :3], axis=1)
print(f'distance orbiteur-lander : {rho.min():.0f}-{rho.max():.0f} km')


def run(sig_r_km, sig_rr_kms, P0diag, label, use_rr=True, use_r=True, tstop=None):
    Lam = np.diag(1.0 / np.asarray(P0diag))
    for k in range(1, len(tm)):
        if tstop is not None and tm[k] > tstop: break
        dr = XL[k, :3] - XO[k, :3]; dvv = XL[k, 3:6] - XO[k, 3:6]
        r = np.linalg.norm(dr); u = dr / r
        Hr = np.r_[u, np.zeros(3)]
        du = (dvv - u * (u @ dvv)) / r
        Hrr = np.r_[du, u]
        for H, s, on in ((Hr, sig_r_km, use_r), (Hrr, sig_rr_kms, use_rr)):
            if on:
                h = H @ Phi[k]
                Lam += np.outer(h, h) / s ** 2
    P0 = np.linalg.inv(Lam)
    Pc = Phi[-1] @ P0 @ Phi[-1].T
    # repere local au site : z vertical (axe du site), composantes
    sp = np.sqrt(np.diag(Pc)[:3]) * 1e3; sv = np.sqrt(np.diag(Pc)[3:]) * 1e3
    print(f'{label:58s} sigma_pos [m] x,y,z = {sp[0]:8.1f} {sp[1]:8.1f} {sp[2]:8.1f} | sigma_vel [m/s] = {sv[0]:.3f} {sv[1]:.3f} {sv[2]:.3f}')
    return sp, sv

P0B = [1.5**2] * 3 + [(5e-5)**2] * 3     # 1,5 km et 5 cm/s par axe a l'apoapse
P0A = [0.1**2] * 3 + [(2e-5)**2] * 3     # 100 m et 2 cm/s (Orbilander notionnel, 3sigma/3)
run(1e9, 1e9, P0B, 'B sans mesure (propagation seule de 1,5 km / 5 cm/s)', use_r=False, use_rr=False)
run(1e9, 1e9, P0A, 'A sans mesure (propagation seule de 100 m / 2 cm/s)', use_r=False, use_rr=False)
for sr, srr in ((1e-3, 1e-6), (1e-2, 1e-5), (0.1, 1e-4)):
    run(sr, srr, P0B, f'B + RF range {sr*1e3:g} m, Doppler {srr*1e6:g} mm/s')
run(1e-3, 1e-6, P0B, 'B + Doppler seul 1 mm/s', use_r=False)
run(1e-3, 1e-6, P0B, 'B + range seul 1 m', use_rr=False)
run(1e-2, 1e-5, [1e4] * 3 + [1e-4] * 3, 'RF seul (prior plat 100 km, 10 m/s), 10 m / 1 cm/s')
# consider grossier : erreur d'ephemeride de l'orbiteur = biais commun ; on l'ajoute en RSS (sigma_eph par axe)
for se in (0.1, 1.0):
    print(f'  [consider] ephemeride orbiteur {se*1e3:.0f} m par axe : ajouter ~{se*1e3:.0f} m en RSS a la position relative (borne grossiere, non modelisee)')

# --- estimation conjointe lander + orbiteur (erreur d'ephemeride de l'orbiteur propagee par SA STM) ---
PhiO = np.zeros((len(tm), 6, 6))
xo0 = x0.copy()
for j in range(6):
    e = np.zeros(7); e[j] = eps[j]
    PhiO[:, :, j] = (prop(xo0 + e, tm)[:, :6] - prop(xo0 - e, tm)[:, :6]) / (2 * eps[j])


def run_joint(sr, srr, P0L, P0O, label, hmask=None):
    Lam = np.diag(1.0 / np.r_[P0L, P0O])
    for k in range(1, len(tm)):
        if hmask is not None and np.linalg.norm(XL[k, :3]) < hmask: continue
        dr = XL[k, :3] - XO[k, :3]; dvv = XL[k, 3:6] - XO[k, 3:6]
        r = np.linalg.norm(dr); u = dr / r
        du = (dvv - u * (u @ dvv)) / r
        for H, s in ((np.r_[u, np.zeros(3)], sr), (np.r_[du, u], srr)):
            h = np.r_[H @ Phi[k], -(H @ PhiO[k])]
            Lam += np.outer(h, h) / s ** 2
    P = np.linalg.inv(Lam)
    Pc = Phi[-1] @ P[:6, :6] @ Phi[-1].T
    sp = np.sqrt(np.diag(Pc)[:3]) * 1e3; sv = np.sqrt(np.diag(Pc)[3:]) * 1e3
    print(f'{label:58s} sigma_pos [m] x,y,z = {sp[0]:8.1f} {sp[1]:8.1f} {sp[2]:8.1f} | sigma_vel [m/s] = {sv[0]:.3f} {sv[1]:.3f} {sv[2]:.3f}')

print('--- conjoint (orbiteur sans mesure propre apres t0) ---')
for PO, lab in ((P0A, 'orbiteur 100 m / 2 cm/s'), ([0.3**2]*3 + [(6e-5)**2]*3, 'orbiteur 300 m / 6 cm/s'), (P0B, 'orbiteur 1,5 km / 5 cm/s')):
    for sr, srr in ((1e-3, 1e-6), (1e-2, 1e-5)):
        run_joint(sr, srr, P0B, PO, f'B + RF {sr*1e3:g} m/{srr*1e6:g} mm/s, {lab}')

print('--- conjoint, RF coupe a < 100 km du site (masque type Orbilander) puis < 300 km ---')
for hm in (100.0, 300.0):
    run_joint(1e-2, 1e-5, P0B, [0.3**2]*3 + [(6e-5)**2]*3, f'B + RF 10 m/10 mm/s, orbiteur 300 m/6 cm/s, masque {hm:.0f} km', hmask=hm)
    run_joint(1e-2, 1e-5, P0B, P0A, f'B + RF 10 m/10 mm/s, orbiteur 100 m/2 cm/s, masque {hm:.0f} km', hmask=hm)
