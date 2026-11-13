"""Frontiere de faisabilite en h_d : Boole (demi-plans) vs exact (MC), meme carte que cc_terminal.py (graine 3), eps=1 %.
Pour chaque h_d : fraction de sites faisables, distance au site faisable le plus proche, ratio risque vrai / eps au site Boole."""
import json, numpy as np
from scipy.stats import norm
from scipy.ndimage import label
rng = np.random.default_rng(3)
C = rng.uniform(-300, 300, (60, 2)); R = rng.uniform(8, 30, 60); C = np.vstack([C, [0, 0]]); R = np.r_[R, 25.]
eps = 0.01; sig = lambda h: 2.0 + 0.02 * h
xs = np.arange(-200, 201, 8.0); P = np.array([[x, y] for x in xs for y in xs]); dist = np.linalg.norm(P, axis=1)
d = np.linalg.norm(P[:, None] - C[None], axis=2) - R[None]
E0 = np.random.default_rng(7).standard_normal((3000, 2))
out = []
for hd in range(500, 1501, 50):
    s = sig(hd)
    B = np.where(d < 0, 1.0, norm.sf(d / s)).sum(1)
    # exact MC (memes tirages pour tous les sites), seulement la ou B < 50 eps (ailleurs risque exact > eps presque surement : verifie sur 200 sites)
    pe = np.ones(len(P)); idx = np.where((B < 50 * eps) & (d.min(1) > 0))[0]
    E = E0 * s
    for j in idx:
        Q = P[j] + E
        pe[j] = (np.linalg.norm(Q[:, None] - C[None], axis=2) < R[None]).any(1).mean()
    okB, okE = B <= eps, pe <= eps
    r = dict(hd=hd, sigma=s, fracB=round(okB.mean(), 4), fracE=round(okE.mean(), 4),
             dB=float(dist[okB].min()) if okB.any() else None, dE=float(dist[okE].min()) if okE.any() else None,
             compB=int(label(okB.reshape(len(xs), -1))[1]), compE=int(label(okE.reshape(len(xs), -1))[1]),
             ratio_true_over_eps_at_B=round(float(pe[okB][np.argmin(dist[okB])] / eps), 2) if okB.any() else None)
    out.append(r); print(json.dumps(r), flush=True)
json.dump(out, open(__file__.replace('.py', '.json'), 'w'), indent=1)
