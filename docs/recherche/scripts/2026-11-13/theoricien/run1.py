import sys, pickle, numpy as np
sys.path.insert(0, '.')
import scvx_trunc as S
r = S.solve('NRHO L2', 'apo', t_lead=900., tb=1800., iters=200, verbose=True)
pickle.dump({k: v for k, v in r.items()}, open('run1.pkl', 'wb'))
print({k: v for k, v in r.items() if k not in ('t','W','X','snaps','x0')})
