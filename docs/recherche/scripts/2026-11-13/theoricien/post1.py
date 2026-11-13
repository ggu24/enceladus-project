"""Tronque le SCvx a K iterations : reference acceptee apres K iterations, rejeu non lineaire (poussee tenue)."""
import sys, pickle, json, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
import scvx_trunc as S
r = pickle.load(open(sys.argv[0].rsplit('/', 1)[0] + '/run1.pkl', 'rb'))
t, x0, L, m0 = r['t'], r['x0'], S.L, S.ld.m0
snaps = r['snaps']; out = []
# reference courante apres K iterations = dernier iterate accepte (sinon reference initiale)
acc = [s for s in snaps if s['acc']]
for K in [1, 2, 3, 5, 10, 20, 50, 100, len(snaps)]:
    ss = [s for s in snaps[:K] if s['acc']]
    s_last = snaps[K - 1]
    if not ss:
        out.append(dict(K=K, note='aucun iterate accepte')); continue
    s = ss[-1]
    X, W = s['Xn'], s['Wn']
    Xr = S.model.propagate(x0, t, W, hold='T')
    out.append(dict(K=K, t_cpu=round(s_last['t'], 1), t_per_it=round(s_last['t'] / K, 2), n_acc=len(ss),
                    fuel_plan=round(m0 - np.exp(X[-1, 6]), 2), nu_max=float(s['nu']),
                    miss_r_m=round(float(np.linalg.norm(Xr[-1, :3]) * L), 1), miss_v_ms=round(float(np.linalg.norm(Xr[-1, 3:6]) * L), 2),
                    fuel_replay=round(m0 - np.exp(Xr[-1, 6]), 2)))
    print(json.dumps(out[-1]), flush=True)
json.dump(out, open(sys.argv[0].rsplit('/', 1)[0] + '/post1.json', 'w'), indent=1)
