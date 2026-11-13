"""Divert terminal sous contrainte de chance avec navigation qui s'ameliore PENDANT le divert, sigma(h, theta).
Meme carte que cc_front.py (graine 3, 61 disques, eps = 1 %, Boole demi-plans).
Modele [SUPPOSE] : information de position accumulee  d(sigma^-2)/dt = q0 f(theta) / h^2 (releves d'amers, bruit angulaire),
f(theta) = 0.3 + 0.7 exp(-((theta-35 deg)/15 deg)^2) (optimum interieur ~35 deg, cf. veilleA/toy/fim_tilt.py : 30-40 deg a 2 km),
option gap : q = 0 pour h dans [400, 800] m (trou entre portee TRN camera et portee HDA lidar).
sigma prior 40 m a h0 = 1500 m ; descente verticale a 5 m/s (camera au nadir, f(0)) jusqu'a h_d, puis divert lateral
bang-bang a inclinaison theta constante, vertical tenu : T = m g / cos theta, a_lat = g tan theta, t_div = 2 sqrt(d / a_lat),
duree de la phase finale = max(t_div, (h_d - h_c)/v_d), altitude lineaire en t. Ergols = int T dt / (Isp g0).
Le site est choisi a h_d avec la sigma_final PREDITE (covariance deterministe) : risque Boole(p, sigma_final(|p|)) <= eps.
Usage : python cc_tilt.py lander=L4|ENCORE gap=0|1"""
import sys, json, numpy as np
from scipy.stats import norm
from scipy.ndimage import label
kw = dict(a.split('=') for a in sys.argv[1:]); lander = kw.get('lander', 'L4'); gap = kw.get('gap', '0') == '1'; hbl = float(kw.get('blind', 0))   # pas d'information sous hbl (portee min, panache, poussiere)
m, T, Isp = (800., 500., 320.) if lander == 'L4' else (3000., 500., 370.)
g, g0, h0, vd, hc, eps = 0.113, 9.80665, 1500., 5.0, 4.0, 0.01
thmax = np.degrees(np.arccos(m * g / T))
rng = np.random.default_rng(3)
C = rng.uniform(-300, 300, (60, 2)); R = rng.uniform(8, 30, 60); C = np.vstack([C, [0, 0]]); R = np.r_[R, 25.]
xs = np.arange(-200, 201, 8.0); P = np.array([[x, y] for x in xs for y in xs]); dist = np.linalg.norm(P, axis=1)
dd = np.linalg.norm(P[:, None] - C[None], axis=2) - R[None]
f = lambda th: 0.3 + 0.7 * np.exp(-((np.degrees(th) - 35) / 15) ** 2)
q0 = 72.0
q = lambda h, th: q0 * f(th) / np.maximum(h, 1.0) ** 2 * (0.0 if False else 1.0) * (np.where((h > 400) & (h < 800), 0.0, 1.0) if gap else 1.0) * np.where(h < hbl, 0.0, 1.0)
def info_seg(h1, h2, tdur, th, n=60):     # integrale de q le long d'une descente lineaire h1 -> h2 en tdur
    s = np.linspace(0, 1, n + 1); hm = h1 + (h2 - h1) * (s[:-1] + s[1:]) / 2
    return np.sum(q(hm, th)) * tdur / n
dgrid = np.r_[0.0, np.geomspace(2, 290, 30)]
res = []
for hd in np.arange(max(150, hbl + 50), 1501, 50.0):
    I0 = 1 / 40.0**2 + info_seg(h0, hd, (h0 - hd) / vd, 0.0)
    pre = m * g * (h0 - hd) / vd / (Isp * g0)
    row_best = None; per_th = []
    for thd in np.arange(5, thmax + 1e-9, 5.0):
        th = np.radians(thd); alat = g * np.tan(th)
        tdiv = 2 * np.sqrt(dgrid / alat); tdesc = (hd - hc) / vd; ttot = np.maximum(tdiv, tdesc)
        sig = np.empty(len(dgrid)); fuel = np.empty(len(dgrid))
        for i, d in enumerate(dgrid):
            hdiv = hd - (hd - hc) * tdiv[i] / ttot[i]          # altitude a la fin du divert
            I = I0 + info_seg(hd, hdiv, tdiv[i], th) + info_seg(hdiv, hc, ttot[i] - tdiv[i], 0.0)
            sig[i] = I ** -0.5
            fuel[i] = pre + (m * g / np.cos(th) * tdiv[i] + m * g * (ttot[i] - tdiv[i])) / (Isp * g0)
        sp = np.interp(dist, dgrid, sig); fp = np.interp(dist, dgrid, fuel)
        B = np.where(dd < 0, 1.0, norm.sf(dd / sp[:, None])).sum(1)
        ok = B <= eps
        if ok.any():
            j = np.argmin(np.where(ok, fp, np.inf))
            cand = dict(th=thd, fuel=float(fp[j]), site=P[j].tolist(), d=float(dist[j]), sig_site=float(sp[j]), ncomp=int(label(ok.reshape(len(xs), -1))[1]))
        else:
            cand = dict(th=thd, fuel=np.inf)
        per_th.append(cand)
        if row_best is None or cand['fuel'] < row_best['fuel']: row_best = cand
    Jth = [c['fuel'] for c in per_th]
    # nombre de minima locaux en theta (a h_d fixe)
    fin = np.isfinite(Jth); nloc_th = sum(1 for i in range(len(Jth)) if fin[i] and all(Jth[i] < Jth[k] for k in (i - 1, i + 1) if 0 <= k < len(Jth)))
    r = dict(hd=float(hd), sig_hd=round(I0 ** -0.5, 2), best=row_best, nloc_theta=nloc_th,
             feasible_thetas=[c['th'] for c in per_th if np.isfinite(c['fuel'])])
    res.append(r); print(json.dumps(r), flush=True)
J = np.array([r['best']['fuel'] for r in res])
print('thmax', round(thmax, 1), 'hd* =', res[int(np.argmin(J))]['hd'], 'J*=', round(J.min(), 3))
json.dump(res, open(sys.argv[0].replace('.py', f'_{lander}_gap{int(gap)}_bl{int(hbl)}.json'), 'w'), indent=1)
