"""Variante 'echelle lander' du jouet cc_front (Theoricien), parametres tires de konstantinidis2020 (SIV, SV.B) :
carte 125 m, 1000 obstacles de taille 0,2-10 m uniforme ; danger = obstacle >= 0,5 m (rayon >= 0,25 m) ;
empreinte lander rayon r_L (SUPPOSE 2 m) ; risque = P(un obstacle dangereux intersecte l'empreinte), e ~ N(0, s^2 I).
On balaie s (erreur de navigation relative au site, 1 sigma) et on mesure : fraction de sites faisables (eps=1 %),
distance au site faisable le plus proche du centre, nb de composantes connexes."""
import numpy as np, json, sys
from scipy.ndimage import label
rng = np.random.default_rng(3)
L = 125.0; n = 1000
C = rng.uniform(-L/2, L/2, (n, 2)); size = rng.uniform(0.2, 10.0, n); R = size / 2
haz = size >= 0.5; C, R = C[haz], R[haz]
rL = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
eps = 0.01
xs = np.arange(-50, 50.01, 1.0); P = np.array([[x, y] for x in xs for y in xs])
E0 = np.random.default_rng(7).standard_normal((2000, 2))
dmin = (np.linalg.norm(P[:, None] - C[None], axis=2) - R[None] - rL).min(1)  # marge sans erreur
out = []
for s in [0.0, 0.25, 0.5, 1.0, 2.0, 3.0, 5.0]:
    ok = np.zeros(len(P), bool)
    for j in np.where(dmin > 0)[0]:
        if s == 0: ok[j] = True; continue
        Q = P[j] + E0 * s
        hit = (np.linalg.norm(Q[:, None] - C[None], axis=2) < (R + rL)[None]).any(1).mean()
        ok[j] = hit <= eps
    dist = np.linalg.norm(P, axis=1)
    r = dict(sigma=s, rL=rL, n_haz=int(haz.sum()), frac_ok=round(ok.mean(), 4),
             d_nearest=float(dist[ok].min()) if ok.any() else None, ncomp=int(label(ok.reshape(len(xs), -1))[1]))
    out.append(r); print(json.dumps(r), flush=True)
json.dump(out, open(__file__.replace('.py', f'_rL{rL}.json'), 'w'), indent=1)
