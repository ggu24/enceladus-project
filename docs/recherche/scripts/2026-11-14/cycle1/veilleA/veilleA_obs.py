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


# ===== Veille A : test "Baweja / Wolf" dans notre regime =====
# (i) rang et conditionnement du Gramien d'observabilite (sans prior) vs longueur d'arc, range seul vs range+Doppler
# (ii) sensibilite a la geometrie : orbiteur decale de tau le long de sa NRHO
TL = 3*86400.0
tgo = np.arange(-0.5*TL, 0.5*TL+1, 60.0)
# propagation orbiteur avant/arriere depuis x0
fw = prop(x0, tgo[tgo>=0]); bw = prop(x0, tgo[tgo<=0][::-1])[::-1]
XOall = np.vstack([bw[:-1], fw])
def orb(tau):
    idx = np.searchsorted(tgo, tau + tm - 1e-6)
    return XOall[idx]
def info(XOk, sr, srr, use_r=True, use_rr=True, kmax=None):
    Lam = np.zeros((6,6))
    for k in range(1, len(tm) if kmax is None else kmax):
        dr = XL[k,:3]-XOk[k,:3]; dvv = XL[k,3:6]-XOk[k,3:6]
        r = np.linalg.norm(dr); u = dr/r; du = (dvv-u*(u@dvv))/r
        if use_r:  h = np.r_[u, np.zeros(3)] @ Phi[k]; Lam += np.outer(h,h)/sr**2
        if use_rr: h = np.r_[du, u] @ Phi[k]; Lam += np.outer(h,h)/srr**2
    return Lam
# normalisation : position en km, vitesse en km/s -> on met a l'echelle (1 km, 1e-4 km/s) pour un conditionnement lisible
S = np.diag([1,1,1,1e-4,1e-4,1e-4])
XO0 = orb(0.0)
print('arc[h]  rang/cond  RANGE seul(10 m)        |  RANGE+DOPPLER (10 m, 1 cm/s)')
for arc_h in (0.0167, 0.5, 1, 2, 3, 4, 5, tc/3600):
    km = int(arc_h*3600/dt)+1; km = max(km,2); km=min(km,len(tm))
    out=[]
    for ur,urr in ((True,False),(True,True)):
        L = S@info(XO0, 1e-2, 1e-5, ur, urr, km)@S
        s = np.linalg.svd(L, compute_uv=False)
        rk = int((s > s[0]*1e-12).sum())
        out.append(f'rang {rk} cond {s[0]/s[-1]:9.2e}')
    print(f'{arc_h:6.2f}  {out[0]}  |  {out[1]}')
def sig_at_tc(Lam, P0):
    P = np.linalg.inv(np.diag(1/np.asarray(P0)) + Lam); Pc = Phi[-1]@P@Phi[-1].T
    return np.sqrt(np.trace(Pc[:3,:3]))*1e3, np.sqrt(np.trace(Pc[3:,3:]))*1e3
P0B = [1.5**2]*3 + [(5e-5)**2]*3
print('--- geometrie : orbiteur decale de tau [h] le long de la NRHO (prior B 1,5 km / 5 cm/s, RF 10 m / 1 cm/s) ---')
print('tau[h]  dist min-max [km]   sig_pos_RSS[m] sig_vel_RSS[m/s] (range+Dop) | range seul')
for tau in (-24,-12,-6,-3,0,3,6,12,24):
    XOk = orb(tau*3600.0)
    rho = np.linalg.norm(XL[:,:3]-XOk[:,:3],axis=1)
    a = sig_at_tc(info(XOk,1e-2,1e-5,True,True), P0B); b = sig_at_tc(info(XOk,1e-2,1e-5,True,False), P0B)
    print(f'{tau:5d}  {rho.min():7.0f}-{rho.max():7.0f}   {a[0]:9.1f} {a[1]:8.4f} | {b[0]:9.1f} {b[1]:8.4f}')
print('reference sans mesure :', sig_at_tc(np.zeros((6,6)), P0B))
print('--- conjoint lander+orbiteur (ephemeride orbiteur 300 m / 6 cm/s par axe a t0, propagee par SA STM), RF 10 m / 1 cm/s ---')
P0O = [0.3**2]*3 + [(6e-5)**2]*3
for tau in (-24,-12,-6,-3,0,3,6,12,24):
    xo = orb(tau*3600.0)[0].copy()
    XOk = prop(xo, tm)
    PhiO = np.zeros((len(tm),6,6))
    for j in range(6):
        e = np.zeros(7); e[j] = eps[j]
        PhiO[:,:,j] = (prop(xo+e, tm)[:,:6]-prop(xo-e, tm)[:,:6])/(2*eps[j])
    res=[]
    for ur in (True,):
        Lam = np.diag(1.0/np.r_[P0B, P0O])
        for k in range(1,len(tm)):
            dr = XL[k,:3]-XOk[k,:3]; dvv = XL[k,3:6]-XOk[k,3:6]
            r=np.linalg.norm(dr); u=dr/r; du=(dvv-u*(u@dvv))/r
            for H,s in ((np.r_[u,np.zeros(3)],1e-2),(np.r_[du,u],1e-5)):
                h = np.r_[H@Phi[k], -(H@PhiO[k])]; Lam += np.outer(h,h)/s**2
        P = np.linalg.inv(Lam); Pc = Phi[-1]@P[:6,:6]@Phi[-1].T
        print(f'{tau:5d}  sig_pos_RSS {np.sqrt(np.trace(Pc[:3,:3]))*1e3:8.1f} m  sig_vel_RSS {np.sqrt(np.trace(Pc[3:,3:]))*1e3:7.4f} m/s')
