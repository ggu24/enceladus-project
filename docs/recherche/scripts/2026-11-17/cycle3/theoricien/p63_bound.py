"""Theoricien cycle 3 : borne inferieure des ergols d'une loi a poussee FIXE (1-beta) abar (direction seule commandee), NRHO L2 nominal.
Argument : a poussee fixe, ergols = mdot*(1-beta)*t_b ; la duree de combustion minimale depuis un allumage donne est le temps minimal
pour atteindre la cible avec |a| <= (1-beta) abar (commande temps-minimal = pleine poussee, donc realisable a poussee fixe).
On l'obtient par bisection sur l'horizon TB' de seq.brake (SCvx min-ergols, borne de poussee T_max <- (1-beta) T_max) : TB'_min = plus petit
horizon faisable (nu < 1e-6). Allumage decale de s secondes le long de l'arc balistique du nominal. Cible = celle de seq.brake (x_N = 0).
Usage (racine du repo) : python p63_bound.py beta=0.03"""
import sys, os, pickle, json, dataclasses, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv += ['orb=NRHO L2']
import mc_term_TR as M
seq = M.seq; ld = M.ld; G0 = 9.80665
beta = float(M.kw.get('beta', 0.03)); T0 = ld.T_max
nom = pickle.load(open(HERE + '/nominal_NRHO_L2.pkl', 'rb')); xi = nom['xi']; N = 40
mdot = T0 / (ld.isp * G0)


def feas(x, tb, f):
    seq.ld = dataclasses.replace(ld, T_max=f * T0)   # ld est un dataclass gele ; seq.brake lit le global seq.ld (borne de poussee seule)
    r, _, Wb = seq.brake(x, np.linspace(0.0, tb, N + 1), iters=int(M.kw.get('it', 40)))
    seq.ld = ld
    r['thr_min'] = float(np.min(Wb[:, 3] / (f * T0 / M.L * np.exp(-0.0) ) )) if False else None
    return bool(r['feas']), r


out = open(HERE + '/P63_BOUND.jsonl', 'a')
print('reference beta=0, TB=1800 : fuel=211.335 kg (deja verifie, log precedent)', flush=True)
for s in [float(v) for v in M.kw.get('shifts', '-120,0,120,240,360').split(',')]:
    x = seq.ball(xi, 0.0, s) if s != 0 else xi.copy()
    lo, hi = 1300.0, 1800.0 - s if s > 0 else 1800.0
    okh, rh = feas(x, hi, 1 - beta)
    if not okh:
        hi2 = hi + 300; okh, rh = feas(x, hi2, 1 - beta); hi = hi2
    if not okh: print('s=%g : infaisable meme a %g s' % (s, hi), flush=True); out.write(json.dumps(dict(s=s, tbmin=None)) + '\n'); continue
    best = rh
    for _ in range(int(M.kw.get('nb', 5))):
        mid = 0.5 * (lo + hi); okm, rm = feas(x, mid, 1 - beta)
        if okm: hi, best = mid, rm
        else: lo = mid
    fuel_fixed = (1 - beta) * mdot * hi
    d = dict(s=s, beta=beta, tbmin=hi, tb_lo=lo, fuel_fixed_kg=round(fuel_fixed, 2), fuel_minfuel_at_tbmin=round(best['fuel_brake'], 2), miss_r=best['miss_r_m'], miss_v=best['miss_v_ms'])
    print(json.dumps(d), flush=True); out.write(json.dumps(d) + '\n'); out.flush()
