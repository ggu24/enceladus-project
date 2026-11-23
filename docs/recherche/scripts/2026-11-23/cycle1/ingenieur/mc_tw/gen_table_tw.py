"""Table delta du test de stress T/W (23 nov. 2026, cycle 1, Ingenieur) : meme loi que gen_table_v3.py (stratifiee uniforme sur [-0,02 ; 0,02],
permutee), graine de table SeedSequence(20261129) (v3 : 20261124 ; deja utilisees au depot : 20261121-20261128). NRHO L2, graines 4200-4219 (1000 N)
et 4220-4229 (400 N, si faisable). Usage : python3 -I gen_table_tw.py <sortie.csv>"""
import sys, numpy as np
rng = np.random.default_rng(np.random.SeedSequence(20261129))
def strat(n):
    u = rng.random(n) - 0.5; d = -0.02 + 0.04 * (np.arange(1, n + 1) - 0.5 + u) / n; return rng.permutation(d)
T1 = strat(20); T4 = strat(10)
with open(sys.argv[1], 'w') as f:
    f.write('graine,bloc,delta\n')
    for k, d in enumerate(T1): f.write(f'{4200+k},T1000,{d:.6f}\n')
    for k, d in enumerate(T4): f.write(f'{4220+k},T400,{d:.6f}\n')
