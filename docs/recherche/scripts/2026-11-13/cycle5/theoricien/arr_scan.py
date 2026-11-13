"""Recherche 1-D sur l'instant d'ARRIVEE t_f (tb = t_f - t_ign), allumage fixe. t_f mesure par rapport a l'arrivee nominale
t_f0 = T_peri - 990 + 1800 (optimum cycle 4). python arr_scan.py "NRHO L2" hp=2 tlead=1110 darr=-60,0,60,120"""
import sys, json
_kw = dict(a.split('=', 1) for a in sys.argv[2:])
if 'J2' in _kw:   # J2 Cassini : meme remplacement que cycle3/reviewer/run_j2cassini.py
    import autonomy.apoapsis_scvx as A
    from simulation.descent import EnceladusDescent, Lander
    A.model = EnceladusDescent(saturn='exact', lander=Lander(T_min=0.0), length_unit=A.L, J2=float(_kw['J2'])); A.ld = A.model.lander
import seq_tf_libre as S
kw = dict(a.split('=', 1) for a in sys.argv[2:]); ch = S.Chain(sys.argv[1]); hp = float(kw.get('hp', 2)); tl = float(kw.get('tlead', 1110))
x1, info = ch.deorbit(hp)
for da in [float(v) for v in kw.get('darr', '0').split(',')]:
    tb = 1800.0 - 990.0 + tl + da
    print(json.dumps(dict(darr=da, J2=S.A.model.J2, **ch.run(hp, tl, 0.0, tb, False))), flush=True)
