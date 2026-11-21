"""Complement de obs6.py : combinaisons hors plan et cas avec excursion hors plan (psi)."""
import sys; sys.argv = ['x']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import obs6 as O
ug = O.ug
for name, kw in [('bang plan', dict(bang=True)), ('bang psi=10 deg', dict(bang=True, psi=10.0)), ('bang psi=20 deg', dict(bang=True, psi=20.0))]:
    P = O.run(**kw)[38]
    for lab, v in [('bsy+bv2', (7, 10, 1, 1)), ('bsy-bv2', (7, 10, 1, -1))]:
        w = O.np.zeros(13); w[v[0]] = v[2]; w[v[1]] = v[3]; w /= O.np.linalg.norm(w)
        print(f'{name:18s} j=38 sigma({lab})/sqrt2-norm = {O.np.sqrt(w @ P @ w)/ug:6.1f} ug', end=' | ')
    print(f'sigma(bv2) = {O.np.sqrt(P[10,10])/ug:6.1f} ug, sigma(delta) = {100*O.np.sqrt(P[12,12]):.3f} %')
