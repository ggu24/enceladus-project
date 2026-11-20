"""Table de la strate de stress (graines 2300-2329) : delta ~ U[0,005 ; 0,02], eu_ug ~ N(0, 100^2) le long de la poussee. SeedSequence(20261120 + 3)."""
import numpy as np
rg = np.random.default_rng(np.random.SeedSequence(20261123))
d = rg.uniform(0.005, 0.02, 30); e = rg.normal(0.0, 100.0, 30)
with open('STRESS.csv', 'w') as f:
    f.write('graine,delta,eu_ug,sbf_ug\n')
    for k in range(30): f.write(f'{2300+k},{d[k]:.6f},{e[k]:.2f},100\n')
