"""Table des deficits delta des mini-pilotes du cycle 2 (22 nov. 2026) : meme loi que gen_table_v3.py (uniforme stratifiee sur [-2 %, +2 %],
permutee), graine de table SeedSequence(20261125) (v3 : 20261124). (a) P3 : 2900-2929 ; (b) htrn=5, L2 : 2930-2959.
Usage : python3 -I gen_table_c2.py <sortie.csv>"""
import sys
import numpy as np
rng = np.random.default_rng(np.random.SeedSequence(20261125))
def strat(n):
    u = rng.random(n) - 0.5; d = -0.02 + 0.04 * (np.arange(1, n + 1) - 0.5 + u) / n; return rng.permutation(d)
PA = strat(30); PB = strat(30)
with open(sys.argv[1], 'w') as f:
    f.write('graine,bloc,delta\n')
    for k, d in enumerate(PA): f.write(f'{2900+k},P3,{d:.6f}\n')
    for k, d in enumerate(PB): f.write(f'{2930+k},L2H5,{d:.6f}\n')
