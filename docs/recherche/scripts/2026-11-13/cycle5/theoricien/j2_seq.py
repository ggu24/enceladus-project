"""J2 Cassini (5.56e-3 a 252.1 km, comme cycle3/reviewer/run_j2cassini.py) sur la chaine sequentielle tf libre.
python j2_seq.py "NRHO L2" J2 hp=2 tlead=930,990,1050"""
import sys, json
import autonomy.apoapsis_scvx as A
from simulation.descent import EnceladusDescent, Lander
A.model = EnceladusDescent(saturn='exact', lander=Lander(T_min=0.0), length_unit=A.L, J2=float(sys.argv[2])); A.ld = A.model.lander
import seq_tf_libre as S
kw = dict(a.split('=', 1) for a in sys.argv[3:]); ch = S.Chain(sys.argv[1])
for tl in [float(v) for v in kw.get('tlead', '990').split(',')]:
    print(json.dumps(dict(J2=A.model.J2, **ch.run(float(kw.get('hp', 2)), tl, 0.0, 1800.0, True))), flush=True)
