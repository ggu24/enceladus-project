"""Table des deficits delta des pilote NL (cycle 2) (22 nov. 2026) : meme loi que gen_table_v3.py (uniforme stratifiee sur [-2 %, +2 %],
permutee), graine de table SeedSequence(20261126) (v3 : 20261124 ; c2 : 20261125). Pilote NL (nurel local) : L2, 4000-4029 (seule la 1re table de 30 est utilisee).
Usage : python3 -I gen_table_c2.py <sortie.csv>"""
import sys
import numpy as np
rng = np.random.default_rng(np.random.SeedSequence(20261126))
def strat(n):
    u = rng.random(n) - 0.5; d = -0.02 + 0.04 * (np.arange(1, n + 1) - 0.5 + u) / n; return rng.permutation(d)
PA = strat(30)
with open(sys.argv[1], 'w') as f:
    f.write('graine,bloc,delta\n')
    for k, d in enumerate(PA): f.write(f'{4000+k},L2NL,{d:.6f}\n')
