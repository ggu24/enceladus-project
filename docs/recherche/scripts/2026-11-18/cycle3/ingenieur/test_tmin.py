"""[Ingenieur 18 nov. c3] Test de l'option tmin du sous-probleme convexe M.sub.
python test_tmin.py <dossier contenant mc_term_TR.py>   (lancer depuis la racine du repo)
Echoue sur la copie d'origine (option absente : sigma descend sous rho1 e^{-z}), passe sur la copie patchee."""
import sys, os, pickle, numpy as np
D = os.path.abspath(sys.argv[1]); sys.path.insert(0, D)
TM = 0.6   # au-dessus de la manette minimale du nominal sans borne -> la borne est forcement active quelque part
sys.argv = ['x', 'tmin=%g' % TM, 'hg=0', 'beta=0', 'nomcache=' + os.path.dirname(os.path.abspath(__file__)) + '/nominal_NRHO_L2.pkl']
import mc_term_TR as M
nom = pickle.load(open(sys.argv[4].split('=', 1)[1], 'rb'))
t, X, W = nom['t'], nom['X'], nom['W']
amax0 = M.ld.T_max / M.L * np.exp(-X[:-1, 6])
assert (W[:, 3] / amax0).min() < TM, 'nominal sans borne deja au-dessus de TM : test non discriminant'
st, Xn, Wn, nuv, pv = M.sub(t, X[0], X, W, 0.5)
assert Xn is not None, st
dz = Xn[:-1, 6] - X[:-1, 6]
lb = TM * amax0 * (1 - dz + 0.5 * dz ** 2)
viol = (lb - Wn[:, 3]) / amax0
print('status', st, 'nu', nuv, 'max violation borne basse (fraction T_max) =', viol.max(), 'sigma/amax min =', (Wn[:, 3] / amax0).min())
assert viol.max() < 1e-6, 'borne basse sigma >= rho1 e^{-z0}(1-dz+dz^2/2) violee'
print('OK')
