"""Regle analytique de coupure L4 sous erreur d'altitude : coupure quand h_estime <= h_c, h_vrai = h_c + e, e ~ N(0, sigma_h) (biais
tenu, cf. SALT de mc_term). Impact v_i = sqrt(v_c^2 + 2 g h_vrai). P(v_i <= v_max) >= 1 - eps  <=>  h_c + z_{1-eps} sigma_h <= H*,
H* = (v_max^2 - v_c^2) / (2 g). Si l'on exige aussi la coupure au-dessus du sol (h_vrai > 0 avec 1 - eps) : h_c >= z sigma_h,
faisable ssi sigma_h <= H* / (2 z). Verification Monte-Carlo (1e6 tirages) des formules."""
import numpy as np
from scipy.stats import norm
g, vmax, vc, eps = 0.1135, 2.0, 0.3, 0.01
z = norm.ppf(1 - eps); Hs = (vmax ** 2 - vc ** 2) / (2 * g)
print(f"H* = {Hs:.2f} m (v_c = {vc} m/s, v_max = {vmax} m/s, g = {g}) ; z_99 = {z:.3f} ; sigma_h max (deux contraintes) = {Hs / (2 * z):.2f} m")
rng = np.random.default_rng(0)
for sh in (0.5, 2.0, 3.7, 5.0, 10.0, 20.0):
    hc_max = Hs - z * sh; hc_min = z * sh
    e = sh * rng.standard_normal(1_000_000)
    for hc in (10.0, max(hc_max, 0.0)):
        h = hc + e; vi = np.sqrt(vc ** 2 + 2 * g * np.maximum(h, 0))
        print(f"sigma_h={sh:5.1f}  h_c={hc:6.2f}  P(v_i<=2)={np.mean(vi <= vmax):.4f}  P(coupure sous le sol)={np.mean(h < 0):.4f}  [h_c max 99 % = {hc_max:.2f}, h_c min 99 % = {hc_min:.2f}]")
