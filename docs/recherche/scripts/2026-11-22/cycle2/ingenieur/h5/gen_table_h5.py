"""Table delta du mini-pilote htrn=5 (cycle 3 du 22 nov. 2026) : meme loi que gen_table_v3.py (uniforme stratifiee sur [-2 %, +2 %], permutee),
SeedSequence(20261127) (v3 : 20261124). NRHO L2, graines 2930-2989 (60).  Usage : python3 -I gen_table_h5.py <sortie.csv>"""
import sys
import numpy as np
rng = np.random.default_rng(np.random.SeedSequence(20261127))
def strat(n):
    u = rng.random(n) - 0.5; d = -0.02 + 0.04 * (np.arange(1, n + 1) - 0.5 + u) / n; return rng.permutation(d)
D = strat(60)
with open(sys.argv[1], 'w') as f:
    f.write('graine,bloc,delta\n')
    for k, d in enumerate(D): f.write(f'{2930+k},L2H5,{d:.6f}\n')
