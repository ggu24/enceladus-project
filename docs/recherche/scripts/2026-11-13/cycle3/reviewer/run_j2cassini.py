"""Rejoue autonomy.apoapsis_scvx (sans modifier le repo) avec un J2 donne (defaut Cassini 5.56e-3 a 252.1 km, Q17).
Usage : python run_j2cassini.py "NRHO L2" apo J2 [t_lead=900 tb=1800 iters=200]"""
import sys
import autonomy.apoapsis_scvx as A
from simulation.descent import EnceladusDescent, Lander
J2 = float(sys.argv[3])
A.model = EnceladusDescent(saturn='exact', lander=Lander(T_min=0.0), length_unit=A.L, J2=J2)
A.ld = A.model.lander
kw = dict(a.split('=', 1) for a in sys.argv[4:])
kw = {k: (int(v) if k in ('Nb', 'iters') else float(v)) for k, v in kw.items()}
r = A.solve(sys.argv[1], sys.argv[2], **kw)
print('J2 =', A.model.J2, 'kw =', kw)
print({k: v for k, v in r.items() if k not in ('t', 'W', 'X')})
