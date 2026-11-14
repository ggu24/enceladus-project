"""Terrain cycle 1 (14 nov.) : la connaissance d'etat a l'allumage depend-elle des choix de trajectoire ?
Variables balayees : (i) duree du vol balistique Dt (instant de la DOI = t_p_nat - Dt sur la NRHO naturelle),
(ii) fenetre RF (RF seulement jusqu'a t_c - W), (iii) erreur d'execution de la DOI (avec/sans).
Meme jouet que docs/recherche/scripts/2026-11-13/cycle5/terrain/rf_cov.py (Fisher lineaire, STM par DF, pas de bruit de process).
Variante : orbiteur dephase de tau le long de la NRHO (geometrie orbiteur-lander), Dt = 6 h.
Usage : python -I nav_phase.py "NRHO L2"
"""
import sys
sys.path.insert(0, '/home/claude/enceladus-project')
import numpy as np
from scipy.integrate import solve_ivp
from autonomy.apoapsis_scvx import start_state, model

name = sys.argv[1] if len(sys.argv) > 1 else 'NRHO L2'
x0 = start_state(name, 'apo')
W0 = np.zeros(4)
def prop(x, t):
    t = np.atleast_1d(t)
    if t[-1] == t[0]:
        return np.asarray(x, float)[None, :]
    sol = solve_ivp(lambda s, y: model.f(y, W0), (t[0], t[-1]), np.asarray(x, float), t_eval=t, method='DOP853', rtol=1e-11, atol=1e-12)
    return sol.y.T
tg = np.linspace(0, 10*3600, 6001)
Xn = prop(x0, tg); d = np.linalg.norm(Xn[:, :3], axis=1); tp = tg[np.argmin(d)]
up = model.C.T @ model.r_site; up /= np.linalg.norm(up); tgt = 2.0*up
tc = tp - 990.0
cE = -model.C.T @ model.r_site / model.L; RE = model.R / model.L
print('centre Encelade (repere site) =', cE, ' R =', RE)
def los(a, b):
    d = b - a; t = np.clip(-(a-cE)@d/(d@d), 0, 1); return np.linalg.norm(a + t*d - cE) > RE
eps = np.r_[1e-3*np.ones(3), 1e-6*np.ones(3)]
P0A = np.r_[[0.1**2]*3, [(2e-5)**2]*3]
P0O = np.r_[[0.3**2]*3, [(6e-5)**2]*3]

def stm(xs, tm):
    Phi = np.zeros((len(tm), 6, 6))
    for j in range(6):
        e = np.zeros(7); e[j] = eps[j]
        Phi[:, :, j] = (prop(xs+e, tm)[:, :6] - prop(xs-e, tm)[:, :6])/(2*eps[j])
    return Phi

print(f'{name}: t_p(naturel) = {tp/3600:.2f} h, d_min naturel {d.min():.1f} km, t_c = t_p - 990 s')
print('Dt[h] DOI[m/s] | A sans mesure: sig_pos max[m] sig_vel max[m/s] | +DOI exec 1%+5mm/s | RF conjoint 10m/1cm/s tout le vol | RF coupe 1h avant t_c | RF coupe 3h avant t_c')
TAUS=(0.0, 0.5, 1.0, 2.0, 3.0, 4.0, -0.5, -1.0, -2.0, -4.0)
print('tau[h] : orbiteur = NRHO naturelle a t+tau')
for tau in TAUS:
  Dt=6.0
  ts = tp - Dt*3600
  xd = prop(x0, np.array([0.0, ts]))[-1] if ts > 0 else x0.copy()
  v0 = xd[3:6].copy()
  def rT(dv):
      x = xd.copy(); x[3:6] = v0 + dv
      return prop(x, np.array([ts, tp]))[-1, :3]
  dv = np.zeros(3)
  for it in range(15):
      r = rT(dv); e = r - tgt
      if np.linalg.norm(e) < 1e-4: break
      J = np.column_stack([(rT(dv+1e-7*np.eye(3)[j]) - r)/1e-7 for j in range(3)])
      dv = dv - np.linalg.solve(J, e)
  xl = xd.copy(); xl[3:6] = v0 + dv
  tm = np.arange(ts, tc, 60.0); tm = np.r_[tm, tc]
  xo = prop(x0, np.array([0.0, ts+tau*3600]))[-1]
  XL = prop(xl, tm); XO = prop(xo, np.r_[ts+tau*3600, tm[1:]+tau*3600])
  Phi = stm(xl, tm); PhiO = stm(xo, tm+tau*3600)
  PhiC = Phi[-1]
  # DOI execution error: 1 % magnitude (along dv) + 5 mm/s isotropic, 1 sigma
  u = dv/np.linalg.norm(dv); Qdoi = (0.01*np.linalg.norm(dv))**2*np.outer(u, u) + (5e-6)**2*np.eye(3)
  def res(P):
      sp = np.sqrt(np.diag(P)[:3])*1e3; sv = np.sqrt(np.diag(P)[3:])*1e3
      return sp.max(), sv.max()
  Pa = PhiC @ np.diag(P0A) @ PhiC.T
  P0x = np.diag(P0A).copy(); P0x[3:, 3:] += Qdoi
  Pb = PhiC @ P0x @ PhiC.T
  def joint(tstop):
      Lam = np.zeros((12, 12)); Lam[:6, :6] = np.linalg.inv(P0x); Lam[6:, 6:] = np.diag(1/P0O)
      n = 0
      for k in range(1, len(tm)):
          if tm[k] > tstop: break
          drr = XL[k, :3]-XO[k, :3]; dvv = XL[k, 3:6]-XO[k, 3:6]; r = np.linalg.norm(drr)
          if r < 1e-6 or not los(XL[k,:3], XO[k,:3]): continue
          uu = drr/r; du = (dvv - uu*(uu@dvv))/r
          for H, s in ((np.r_[uu, np.zeros(3)], 1e-2), (np.r_[du, uu], 1e-5)):
              h = np.r_[H@Phi[k], -(H@PhiO[k])]; Lam += np.outer(h, h)/s**2; n += 1
      P = np.linalg.inv(Lam)
      return res(PhiC @ P[:6, :6] @ PhiC.T), n//2
  j0, n0 = joint(tc); j1, n1 = joint(tc-3600); j3, n3 = joint(tc-3*3600)
  rho = np.linalg.norm(XL[:, :3]-XO[:, :3], axis=1).max(); rmin=np.linalg.norm(XL[:, :3]-XO[:, :3], axis=1).min()
  print(f'tau={tau:+4.1f} {Dt:4.1f} {np.linalg.norm(dv)*1e3:6.2f} | {res(Pa)[0]:7.0f} {res(Pa)[1]:6.3f} | {res(Pb)[0]:7.0f} {res(Pb)[1]:6.3f} | {j0[0]:6.0f} {j0[1]:6.3f} (n={n0}, rho={rmin:.0f}-{rho:.0f} km) | {j1[0]:6.0f} {j1[1]:6.3f} (n={n1}) | {j3[0]:6.0f} {j3[1]:6.3f} (n={n3})', flush=True)
