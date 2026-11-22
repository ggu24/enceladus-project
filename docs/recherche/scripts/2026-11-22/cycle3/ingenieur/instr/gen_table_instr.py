"""Table delta du run d'instrumentation du temps de calcul (cycle 3, 22 nov. 2026) : meme loi que gen_table_v3.py, SeedSequence(20261128),
graines 2990-2999 puis 3730-3749 (30), NRHO L2.  Usage : python3 -I gen_table_instr.py <sortie.csv>"""
import sys
import numpy as np
rng = np.random.default_rng(np.random.SeedSequence(20261128))
def strat(n):
    u = rng.random(n) - 0.5; d = -0.02 + 0.04 * (np.arange(1, n + 1) - 0.5 + u) / n; return rng.permutation(d)
D = strat(30); G = list(range(2990, 3000)) + list(range(3730, 3750))
with open(sys.argv[1], 'w') as f:
    f.write('graine,bloc,delta\n')
    for g, d in zip(G, D): f.write(f'{g},L2TI,{d:.6f}\n')
