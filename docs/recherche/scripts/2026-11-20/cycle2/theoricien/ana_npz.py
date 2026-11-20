"""Theoricien c2 : certificat m_j hors ligne depuis les npz dumpcert de l'Ingenieur (noeuds 28-38), meme build que cycle1/theoricien/work/cert_vert2.py."""
import sys, glob, json, re, numpy as np
C = "scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 beta=0.02995 ebias=1 fb38=5 dhat=3 dhf=rls gb=1 hsub=1".split()
S = '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad'
sys.argv = ['x'] + C + ['orb=NRHO L2', 'bprof=%s/cycle1/theoricien/work/bstar.json' % S]
sys.path.insert(0, S + '/cycle1/theoricien/work')
import cert_vert2 as CV
M = CV.M; L, ld = M.L, M.ld
out = []
for f in sorted(glob.glob('%s/cycle2/ingenieur/run/cert_CERT_d*_*.npz' % S)):
    d, i = re.findall(r'CERT_d(\d)_(\d+)', f)[0]; z = np.load(f, allow_pickle=True)
    for j in (28, 32, 36, 38):
        if 'mode_%d' % j not in z.files: continue
        mode = str(z['mode_%d' % j])
        if mode == 'scvx': out.append(dict(d=d, i=int(i), j=j, mode=mode)); continue
        t, x0, X, W, Dj = z['t_%d' % j], z['xhj_%d' % j], z['Xs_%d' % j], z['W_%d' % j], float(z['Dj_%d' % j])
        M.TF[0] = float(z['TF_%d' % j]); N = len(t) - 1
        pm, ex = CV.build(t, x0, X, W, Dj, 'm'); sm = CV.st(pm)
        pC, _ = CV.build(t, x0, X, W, Dj, 'C'); sC = CV.st(pC)
        abar = ld.T_max / L * np.exp(-X[:N, 6]); rho = float(np.min((M.TF[0] * abar - W[:, 3]) / abar))
        out.append(dict(d=d, i=int(i), j=j, mode=mode, m=float(ex['tau'].value) if sm in ('optimal', 'optimal_inaccurate') else None, C=sC, rho=rho))
json.dump(out, open('%s/cycle2/theoricien/CERT_NPZ.json' % S, 'w'))
print(len(out))
