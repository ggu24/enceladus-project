import numpy as np
rng = np.random.default_rng(np.random.SeedSequence(20261124))
def strat(n):
    u = rng.random(n) - 0.5; d = -0.02 + 0.04 * (np.arange(1, n + 1) - 0.5 + u) / n; return rng.permutation(d)
L2 = strat(390); P3 = strat(230)
with open('DELTAS_v3.csv', 'w') as f:
    f.write('graine,bloc,delta\n')
    for k, d in enumerate(L2): f.write(f'{3100+k},L2,{d:.6f}\n')
    for k, d in enumerate(P3): f.write(f'{3500+k},P3,{d:.6f}\n')
