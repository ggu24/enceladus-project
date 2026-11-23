"""Table delta du pilote filet releve fbv (23 nov. 2026, cycle 2, Ingenieur) : meme loi que gen_table_v3.py (stratifiee uniforme sur [-0,02 ; 0,02],
permutee), graine de table SeedSequence(20261130) (deja utilisees au depot : 20261121, 20261123-20261129). NRHO L2, graines 5000-5399 (400).
Usage : python3 -I gen_table_fbv.py <sortie.csv>"""
import sys, numpy as np
rng = np.random.default_rng(np.random.SeedSequence(20261130))
def strat(n):
    u = rng.random(n) - 0.5; d = -0.02 + 0.04 * (np.arange(1, n + 1) - 0.5 + u) / n; return rng.permutation(d)
L = strat(400)
with open(sys.argv[1], 'w') as f:
    f.write('graine,bloc,delta\n')
    for k, d in enumerate(L): f.write(f'{5000+k},FBV,{d:.6f}\n')
