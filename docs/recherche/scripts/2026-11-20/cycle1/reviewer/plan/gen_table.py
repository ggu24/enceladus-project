# Reviewer 20 nov. c1 : table pre-tiree des deficits delta par graine du confirmatoire (proposition v0, choix chi1/chi3 a trancher au cycle 2)
import numpy as np, sys
rng = np.random.default_rng(np.random.SeedSequence(20261121))   # graine de la TABLE (independante des flux du simulateur)
G = np.arange(1100, 2000)
u = rng.random(G.size); z = rng.standard_normal(G.size)
out = open('DELTAS_1100_1999_v0.csv', 'w'); out.write('graine,strate,u01,delta,z_eu\n')
for g, a, b in zip(G, u, z):
    s = 'D' if (g - 1100) % 2 == 0 else 'B'           # D : deficit [+0,5 ; +2] % ; B : [-2 ; +0,5] %
    lo, hi = (0.005, 0.02) if s == 'D' else (-0.02, 0.005)
    out.write(f'{g},{s},{a:.6f},{lo + (hi - lo) * a:.6f},{b:.6f}\n')
