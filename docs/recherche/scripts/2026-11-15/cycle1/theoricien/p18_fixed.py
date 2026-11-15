"""Cycle 1 (15 nov.), Theoricien : banc P18 a z_ref COMMUN (corrige l'artefact de p18_annulus : relaxe et exact linearises en des z_ref
differents => ensembles de contraintes differents, ecarts negatifs). Ici, pour chaque (c, N, t_f) : z_ref = solution SCP du probleme relaxe
(p18_clean.solve), puis UN sous-probleme convexe relaxe et UN exact au MEME z_ref. La borne haute devient alors
sigma_k <= a_k - b_k z_k (affine en l'etat : 'rho(z)' linearise, b_k = (T0 + c m0) e^{-zref_k} > 0 si c > -T0/m0), la borne basse reste convexe.
=> probleme relaxe = relaxation exacte du probleme exact a z_ref fixe : ecart >= 0 garanti, comptage de noeuds laches sans artefact.
Anneau etroit T_min = 400 N (stationnaire impossible), h0 = 2 km, v0 = -12 m/s, balayage fin de t_f pres des deux bords.
Usage : python p18_fixed.py > p18_fixed.jsonl"""
import json, sys, numpy as np, cvxpy as cp
sys.argv = ['x']; src = open(__file__.replace('p18_fixed.py', 'p18_clean.py')).read().split('out = []')[0]; exec(src)
Tmin = 400.0
def sub(N, tf, h0, v0, c, mode, zref):
    dt = tf / N
    h = cp.Variable(N + 1); v = cp.Variable(N + 1); z = cp.Variable(N + 1); u = cp.Variable(N); s = cp.Variable(N)
    cons = [h[0] == h0, v[0] == v0, z[0] == np.log(m0), h[N] == 0, v[N] == 0, h >= 0, u >= 0]
    for k in range(N):
        cons += [v[k + 1] == v[k] + (u[k] - g) * dt, h[k + 1] == h[k] + v[k] * dt + 0.5 * (u[k] - g) * dt ** 2, z[k + 1] == z[k] - alpha * s[k] * dt]
        e = np.exp(-zref[k]); dz = z[k] - zref[k]; a_ = T0 + c * m0
        cons += [s[k] <= a_ * e * (1 - dz) - c, s[k] >= Tmin * e * (1 - dz + cp.square(dz) / 2)]
        cons += [u[k] <= s[k]] if mode == 'relax' else [u[k] == s[k]]
    p = cp.Problem(cp.Maximize(z[N]), cons)
    try: p.solve(solver='CLARABEL')
    except Exception: return None
    if p.status not in ('optimal', 'optimal_inaccurate'): return None
    sl = (s.value - u.value) / np.maximum(s.value, 1e-12)
    up = (a_ * np.exp(-zref[:-1]) * (1 - (z.value[:-1] - zref[:-1])) - c) - s.value
    return dict(fuel=round(float(m0 - np.exp(z.value[N])), 5), n_slack_1e3=int((sl > 1e-3).sum()), nodes=[int(q) for q in np.where(sl > 1e-3)[0]],
                slack_max=round(float(sl.max()), 4), n_upper_active=int((up < 1e-6).sum()), z=z.value)
h0, v0 = 2000.0, -12.0
for c in (2.0, 1.0, 0.0, -1.0):
    for N in (10, 20, 40, 80):
        for tf in list(np.arange(240.0, 320.0, 10.0)) + list(np.arange(400.0, 470.0, 10.0)) + [600.0]:
            r0 = solve(N, tf, h0, v0, c, 'relax')   # SCP relaxe -> z_ref
            if r0 is None:
                print(json.dumps(dict(c=c, N=N, tf=float(tf), relax_scp=False)), flush=True); continue
            dt = tf / N; zr = sub(N, tf, h0, v0, c, 'relax', np.log(m0 - alpha * T0 * dt * np.arange(N + 1) * 0.7))
            # z_ref = trajectoire de masse du relaxe converge (re-resolution SCP pour recuperer z)
            zref = np.log(m0 - alpha * T0 * dt * np.arange(N + 1) * 0.7)
            for _ in range(8):
                q = sub(N, tf, h0, v0, c, 'relax', zref)
                if q is None: break
                if np.abs(q['z'] - zref).max() < 1e-10: zref = q['z']; break
                zref = q['z']
            R = sub(N, tf, h0, v0, c, 'relax', zref); E = sub(N, tf, h0, v0, c, 'exact', zref)
            print(json.dumps(dict(c=c, rho_p=-c, N=N, tf=float(tf), relax_feas=R is not None, exact_feas=E is not None,
                  relax_fuel=None if R is None else R['fuel'], exact_fuel=None if E is None else E['fuel'],
                  gap_kg=None if (R is None or E is None) else round(E['fuel'] - R['fuel'], 5),
                  n_slack=None if R is None else R['n_slack_1e3'], slack_nodes=None if R is None else R['nodes'], slack_max=None if R is None else R['slack_max'],
                  n_upper_active=None if R is None else R['n_upper_active'])), flush=True)
