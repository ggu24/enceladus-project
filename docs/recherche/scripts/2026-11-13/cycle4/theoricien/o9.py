"""O9 : joint vs sequentiel. python o9.py "NRHO L2" L2   (lit joint_L2.npz produit par apoapsis_scvx out=)
S1 : periapse cible a h_p, a D km en amont du site (direction d'arrivee de l'arc naturel), allumage t_lead avant le periapse,
     freinage SCvx seul tb=1800 s, Nb=40. S2 : petite grille (D, t_lead) autour du meilleur h_p.
Robustesse : allumage decale de dt = +-60 s (arc balistique inchange), freinage re-optimise (meme tb) et rejeu en boucle ouverte."""
import sys, json, time, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0] or '.')
import seq
A, model, ld, L = seq.A, seq.model, seq.ld, seq.L
name, tag = sys.argv[1], sys.argv[2]
G0 = 9.80665; R = model.R / L; c = np.r_[0, 0, -R]
x0 = A.start_state(name, 'apo'); tp, _ = A.time_to_periapsis(x0, 9 * 3600)
xa = seq.ball(x0, 0, tp - 900); uh = np.r_[xa[:2], 0]; uh /= np.linalg.norm(uh)
log = open(f'o9_{tag}.jsonl', 'w')
def emit(d): print(json.dumps(d), flush=True); log.write(json.dumps(d) + '\n'); log.flush()

xp_nat = seq.ball(x0, 0, tp)[:3]
def target(hp, Dkm, y0, nstep=4):
    th = Dkm / R; n = np.cos(th) * np.r_[0, 0, 1] + np.sin(th) * uh; Pf = c + (R + hp) * n
    y = np.array(y0, float); P0 = seq.ball(np.r_[x0[:3], x0[3:6] + y[:3], x0[6]], 0, y[3])[:3]
    for lam in np.linspace(1.0 / nstep, 1.0, nstep):   # homotopie depuis le point courant (reste sur la branche longue)
        P = (1 - lam) * P0 + lam * Pf; y = _newton(P, y)
    return y, float(np.linalg.norm(_F(Pf, y)[:3]) * L)
def _F(P, y):
    x = x0.copy(); x[3:6] += y[:3]; xe = seq.ball(x, 0, y[3])
    return np.r_[xe[:3] - P, (xe[:3] - c) @ xe[3:6] * 1e2]
def _newton(P, y):
    F = lambda y: _F(P, y)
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

def openloop(xi, t, W, dt):
    """commande nominale rejouee telle quelle, allumage decale de dt (etat balistique au vrai instant)."""
    x = xi.copy()
    for k in range(len(t) - 1): x = A.one_step_TG(x, W[k], t[k], t[k + 1])
    return dict(ol_miss_r_km=round(float(np.linalg.norm(x[:3])), 3), ol_miss_v_ms=round(float(np.linalg.norm(x[3:6]) * L), 2))

def chain(x1, ti, tb, label, extra, robust=False):
    t = np.linspace(ti, ti + tb, 41); xi = seq.ball(x1, 0, ti)
    r, X, W = seq.brake(xi, t, iters=40)
    row = dict(label=label, **extra, t_ign=round(ti, 1), h_ign_km=round(float(np.linalg.norm(xi[:3] - c) - R), 2),
               v_ign_ms=round(float(np.linalg.norm(xi[3:6]) * L), 1), **r, fuel_total=round(ld.m0 - r['m_end'], 3))
    emit(row)
    if robust:
        for dt in (-60.0, 60.0):
            xs = seq.ball(x1, 0, ti + dt); ts = t + dt
            rr, _, _ = seq.brake(xs, ts, iters=40)
            emit(dict(label=label + f'_dt{dt:+.0f}', **extra, dt=dt, **rr, fuel_total=round(ld.m0 - rr['m_end'], 3), **openloop(xs, ts, W, dt)))
    return row

tic = time.time()
# --- joint : rebrancher le freinage seul sur l'etat d'allumage du joint (controle) + robustesse
d = np.load(f'joint_{tag}.npz'); tj, Xj = d['t'], d['X']
chain(seq.ball(Xj[1], tj[1], tj[1]) if False else None, 0, 0, 'skip', {}) if False else None
x1j = Xj[1]   # etat apres la poussee de desorbitation (t = 120 s)
def chain_j(ti, tb, label, robust):
    # meme chaine mais l'arc part de x1j a t=tj[1]
    t = np.linspace(ti, ti + tb, 41); xi = seq.ball(x1j, tj[1], ti)
    r, X, W = seq.brake(xi, t, iters=40); emit(dict(label=label, **r, fuel_total=round(ld.m0 - r['m_end'], 3)))
    if robust:
        for dt in (-60.0, 60.0):
            xs = seq.ball(x1j, tj[1], ti + dt); ts = t + dt; rr, _, _ = seq.brake(xs, ts, iters=40)
            emit(dict(label=label + f'_dt{dt:+.0f}', dt=dt, **rr, fuel_total=round(ld.m0 - rr['m_end'], 3), **openloop(xs, ts, d['W'][2:], dt)))
chain_j(tj[2], 1800.0, 'joint_arc_brake_only', True)
# --- S1 : balayage h_p (periapse au-dessus du pole, D = 0 ; t_lead = 900 s). D = 120 km amont coute 78 m/s (rotation de l'apside depuis l'apoapse) : abandonne
best, yw = None, np.r_[0, 0, 0, tp]
res = {}
for hp in (2.0, 5.0, 10.0, 20.0):
    t0 = time.time(); y, err = target(hp, 0.0, yw); yw = y; tt = time.time() - t0
    dv = float(np.linalg.norm(y[:3]) * L); m1 = ld.m0 * np.exp(-dv / (ld.isp * G0))
    x1 = x0.copy(); x1[3:6] += y[:3]; x1[6] = np.log(m1)
    ex = dict(hp=hp, D=0.0, t_lead=900.0, dv_deorb_ms=round(dv, 3), fuel_deorb=round(ld.m0 - m1, 3), T_peri=round(y[3], 1), tgt_err_m=round(err, 5), tgt_cpu=round(tt, 1))
    row = chain(x1, y[3] - 900.0, 1800.0, 'S1', ex); res[hp] = (y, x1)
    if row['feas'] and (best is None or row['fuel_total'] < best[0]['fuel_total']): best = (row, hp)
emit(dict(label='S1_best', hp=best[1] if best else None, fuel=best[0]['fuel_total'] if best else None, cpu=round(time.time() - tic)))
# --- S2 : grille (D, t_lead) au meilleur h_p
hp = best[1] if best else 5.0; yw = res[hp][0]; s2 = best
for Dkm in (0.0,):
    y, err = target(hp, Dkm, yw)
    dv = float(np.linalg.norm(y[:3]) * L); m1 = ld.m0 * np.exp(-dv / (ld.isp * G0)); x1 = x0.copy(); x1[3:6] += y[:3]; x1[6] = np.log(m1)
    for tl in (750.0, 1050.0):
        ex = dict(hp=hp, D=Dkm, t_lead=tl, dv_deorb_ms=round(dv, 3), fuel_deorb=round(ld.m0 - m1, 3), T_peri=round(y[3], 1), tgt_err_m=round(err, 5))
        row = chain(x1, y[3] - tl, 1800.0, 'S2', ex); res[(Dkm, tl)] = (y, x1)
        if row['feas'] and (s2 is None or row['fuel_total'] < s2[0]['fuel_total']): s2 = (row, (Dkm, tl))
emit(dict(label='S2_best', cfg=str(s2[1]) if s2 else None, fuel=s2[0]['fuel_total'] if s2 else None, cpu=round(time.time() - tic)))
# robustesse de la meilleure chaine sequentielle
if s2:
    rb = s2[0]; key = s2[1] if isinstance(s2[1], tuple) else s2[1]; y, x1 = res[key]
    chain(x1, rb['t_ign'], 1800.0, 'SEQbest', dict(hp=rb['hp'], D=rb['D'], t_lead=rb['t_lead']), robust=True)
emit(dict(label='done', cpu=round(time.time() - tic)))
