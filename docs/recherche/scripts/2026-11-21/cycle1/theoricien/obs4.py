"""Modele 'code' : biais vrai = b_s (site, 3) + b_par (scalaire, le long de la poussee, present seulement moteur allume = e_u de eu_vec).
Filtre a 4 etats de biais : sous-matrice du Gramien de obs6 sans bv1, bv2 ; covariance a posteriori avec prior transverse ~ 0."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import obs6 as O
keep = [0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 12]
for name, kw in [('bang plan', dict(bang=True)), ('bang sans rotation', dict(bang=True, rot=False)), ('bang plan, canal poussee seul', dict(bang=True, nav=False))]:
    Inf = O.run(prior=False, Q=False, ret_info=True, **kw)[np.ix_(keep, keep)]
    D = np.sqrt(np.maximum(np.diag(Inf), 1e-300)); s = np.linalg.svd(Inf / np.outer(D, D), compute_uv=False)
    print(f'{name:32s} rang {int(np.sum(s > 1e-9 * s[0]))}/11')
ug = O.ug
for sbv in (100, 300):
    out = O.run(bang=True, sbv=sbv, sbvt=1e-3)
    print(f'4 etats de biais, prior b_par {sbv} ug, bang : ' + ' | '.join(f'j{j}: s(b_par) {np.sqrt(out[j][11,11])/ug:5.1f} ug, s(delta) {100*np.sqrt(out[j][12,12]):.3f} %' for j in (12, 24, 28, 38)))
