"""Ingenieur 17 nov. : construit et met en cache un nominal ; imprime ses chiffres. Usage : python mk_nom.py orb="NRHO L2" [homot=0] [tgit=1]"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_term_TR as M
t0 = time.time()
try:
    d = M.nominal()
    print(json.dumps(dict(orb=M.ORB, method=d.get('method'), dv_deorb=round(d['dv_deorb'], 3), fuel_deorb=round(d['fuel_deorb'], 3), fuel_brake=round(d['r']['fuel_brake'], 3),
          total=round(d['fuel_deorb'] + d['r']['fuel_brake'], 3), err_m=d.get('err_m'), t0=round(d['t'][0], 1), feas=d['r']['feas'], cache=M.NOM, cpu=round(time.time() - t0, 1))))
except M.TargetingError as e:
    print('TargetingError:', e, 'cpu', round(time.time() - t0, 1)); sys.exit(3)
