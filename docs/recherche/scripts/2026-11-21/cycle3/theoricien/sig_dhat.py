"""A''' : sigma_dhat(j) d'un EKF conjoint (r, v, b_s, delta) sous biais fixe dans le site (comme le confirmatoire), prior moteur sigma_d0.
Jouet obs6 (profil bang, memes hypotheses) ; b_v coupe (prior 1e-3 ug)."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import obs6 as O
from scipy.stats import norm
J = (8, 12, 16, 20, 24, 28, 32, 38)
for sb in (31, 100):
    for sd in (0.0016, 0.005, 0.01, 0.03):
        out = O.run(bang=True, sbs=sb, sbv=1e-3, sd=sd)
        s = [100 * np.sqrt(out[j][12, 12]) for j in J]
        c = [out[j][12, 6:9] @ O.frame(j)[1] / np.sqrt(out[j][12, 12] * (O.frame(j)[1] @ out[j][6:9, 6:9] @ O.frame(j)[1])) for j in (12, 24)]
        print(f's_b {sb:3d} ug, sigma_d0 {100*sd:4.2f} % : sigma_dhat(j) % = ' + ' '.join(f'j{j}:{v:.2f}' for j, v in zip(J, s)) + f' | corr(dhat, u.b_s) j12 {c[0]:+.2f} j24 {c[1]:+.2f}')
for eps in (0.05, 0.10):
    print(f'k (union sur 10 replanifications, eps = {eps}) = {norm.ppf(1 - eps / 10):.2f}')
