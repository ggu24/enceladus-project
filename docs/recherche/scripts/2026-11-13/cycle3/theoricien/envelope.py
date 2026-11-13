"""Enveloppe de faisabilite terminale, LCvx 3-DoF en z = ln m (Acikmese & Ploen 2007, bornes de Taylor comme
autonomy/lcvx_example.py:29). Gravite uniforme g = 0.1135 m/s^2 (rotation/maree negligees sur < 2 km).
Landers : ENCORE (m = 3000 - 219.6 kg a la porte terminale, 500 N, T_min 150 N, Isp 370 s) ;
L4 [SUPPOSE] m = 700 kg (600/800 en sensibilite), 500 N, T_min 50 N (10 %), Isp 320 s.
Cible : coupure a h_c = 5 m, v = (0,0,-0.3) m/s (forme P17). Pas de glideslope (portee maximale).
Usage : python envelope.py [ENCORE L4 L4_600 L4_800] -> envelope_<landers>.json"""
import json, sys, numpy as np, cvxpy as cp
G = 0.1135; G0 = 9.80665; HC = 5.0; VC = 0.3
LAND = dict(ENCORE=dict(m=3000 - 219.6, T=500., Tmin=150., isp=370.),
            L4=dict(m=700., T=500., Tmin=50., isp=320.),
            L4_600=dict(m=600., T=500., Tmin=50., isp=320.),
            L4_800=dict(m=800., T=500., Tmin=50., isp=320.))

def solve(L, r0, v0, rf, vf, tf, N=40, free_xy=False):
    m0, a = L['m'], 1 / (L['isp'] * G0); dt = tf / N
    r = cp.Variable((N + 1, 3)); v = cp.Variable((N + 1, 3)); u = cp.Variable((N, 3)); s = cp.Variable(N); z = cp.Variable(N + 1)
    g = np.array([0, 0, -G]); c = [r[0] == r0, v[0] == v0, z[0] == np.log(m0), v[N] == vf, r[N, 2] == rf[2]]
    if not free_xy: c += [r[N, :2] == rf[:2]]
    for k in range(N):
        tk = k * dt; z0 = np.log(m0 - a * L['T'] * tk); mu1 = L['Tmin'] * np.exp(-z0); mu2 = L['T'] * np.exp(-z0); dz = z[k] - z0
        c += [v[k + 1] == v[k] + dt * (u[k] + g), r[k + 1] == r[k] + dt * v[k] + dt ** 2 / 2 * (u[k] + g),
              z[k + 1] == z[k] - a * dt * s[k], cp.norm(u[k]) <= s[k],
              s[k] >= mu1 * (1 - dz + 0.5 * cp.square(dz)), s[k] <= mu2 * (1 - dz), r[k + 1, 2] >= HC - 1e-6]
    p = cp.Problem(cp.Maximize(z[N]), c)
    try: p.solve(solver=cp.CLARABEL)
    except Exception: return None
    if p.status != 'optimal': return None
    un = np.linalg.norm(u.value, axis=1); sl = s.value
    slack = float(np.max((sl - un) / sl))          # 0 => relaxation sans perte a chaque noeud
    return dict(fuel=m0 - float(np.exp(z.value[N])), slack=slack, sat=float(np.mean(sl * np.exp(z.value[:-1]) > 0.99 * L['T'])))

def best_tf(L, r0, v0, rf, vf, tgrid, **kw):
    best = None
    for tf in tgrid:
        s = solve(L, r0, v0, rf, vf, tf, **kw)
        if s and (best is None or s['fuel'] < best['fuel']): best = dict(s, tf=float(tf))
    return best

def prof(L, h, k=0.5, vcap=None):  # profil vertical recommande : fraction k de la deceleration nette disponible
    an = L['T'] / L['m'] - G; v = np.sqrt(VC ** 2 + 2 * k * an * max(h - HC, 0)); return min(v, vcap) if vcap else v

def main(which):
    out = dict(a=[], b=[], c=[])
    for name, L in [(w, LAND[w]) for w in which]:
        an = L['T'] / L['m'] - G
        # (a) vitesse verticale max admissible a l'entree (h0, vx0), sol horizontal libre
        for h0 in (100., 250., 500., 1000., 2000.):
            for vx0 in (0., 5.):
                lo, hi = 0.0, 1.3 * np.sqrt(2 * an * h0) + 1
                for _ in range(9):
                    mid = (lo + hi) / 2; tst = (h0 / mid) * np.array([0.7, 1.0, 1.4, 2.0, 3.0])
                    s = best_tf(L, [0, 0, h0], [vx0, 0, -mid], [0, 0, HC], [0, 0, -VC], tst, N=30, free_xy=True)
                    if s: lo = mid; sl = s
                    else: hi = mid
                rec = dict(lander=name, h0=h0, vx0=vx0, vz_max=round(lo, 2), vz_formula=round(np.sqrt(VC**2 + 2 * an * (h0 - HC)), 2), slack=sl['slack'], sat=sl['sat'])
                out['a'].append(rec); print(json.dumps(rec), flush=True)
        if name.startswith('L4_'): continue
        # (b) portee laterale depuis h_d, entree sur le profil recommande (k = 0.5), tf <= facteur * t_nom
        for hd in (50., 100., 250., 500., 1000., 2000.):
            vz = prof(L, hd); tnom = 2 * (hd - HC) / (vz + VC)   # temps du profil a deceleration constante
            for fac in (1.0, 1.5):
                lo, hi = 0.0, 2 * (L['T'] / L['m']) * (fac * tnom) ** 2 / 4 + 10
                for _ in range(10):
                    mid = (lo + hi) / 2
                    s = best_tf(L, [0, 0, hd], [0, 0, -vz], [mid, 0, HC], [0, 0, -VC], [fac * tnom * x for x in (0.7, 0.85, 1.0)], N=30)
                    if s: lo = mid; sl = s
                    else: hi = mid
                alat = np.sqrt((L['T'] / L['m']) ** 2 - G ** 2)
                rec = dict(lander=name, hd=hd, vz_entry=round(vz, 2), tnom=round(tnom, 1), tf_factor=fac, reach=round(lo, 1),
                           ratio_aT2_4=round(lo / (alat * (fac * tnom) ** 2 / 4), 3), slack=sl['slack'])
                out['b'].append(rec); print(json.dumps(rec), flush=True)
        # (c) cout d'un divert de d metres depuis h_d (tf libre sur grille jusqu'a 2 t_nom), moins le cout vertical
        for hd in (100., 250., 500., 1000.):
            vz = prof(L, hd); tnom = 2 * (hd - HC) / (vz + VC); tg = tnom * np.array([0.8, 1.0, 1.2, 1.5, 2.0])
            base = best_tf(L, [0, 0, hd], [0, 0, -vz], [0, 0, HC], [0, 0, -VC], tg)
            for d in (10., 20., 40., 60.):
                s = best_tf(L, [0, 0, hd], [0, 0, -vz], [d, 0, HC], [0, 0, -VC], tg)
                rec = dict(lander=name, hd=hd, d=d, vz_entry=round(vz, 2), base_fuel=round(base['fuel'], 3) if base else None,
                           extra_fuel=None if not (s and base) else round(s['fuel'] - base['fuel'], 3), tf=s['tf'] if s else None,
                           slack=s['slack'] if s else None)
                out['c'].append(rec); print(json.dumps(rec), flush=True)
    json.dump(out, open(__file__.replace('.py', '_' + '_'.join(which) + '.json'), 'w'), indent=1)

if __name__ == '__main__':
    main(sys.argv[1:] or list(LAND))
