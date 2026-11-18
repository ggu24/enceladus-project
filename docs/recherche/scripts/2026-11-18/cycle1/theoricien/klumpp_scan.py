"""Balayage du jouet : pour (eta_sat, eta_f, theta_f), bisection sur x0 pour la plus courte portee qui reussit (porte atteinte, hmin>10 m),
puis reprise de manette t_rec et ergols ; et x0 donnant t_rec ~ 60 / 120 s."""
import json, numpy as np
from klumpp_toy import run
def ok(r): return r['hmin'] > 10 and abs(r['pf'][0]) < 100 and abs(r['vf'][1]) < 2 and r['trec'] is not None
out = open('KLUMPP_SCAN.jsonl', 'w')
for es, ef, th in [(0.92,0.85,25),(0.95,0.85,25),(0.88,0.85,25),(0.86,0.85,25),(0.84,0.85,25),(0.90,0.80,25),(0.85,0.80,25),(0.95,0.90,25),(0.92,0.85,10),(0.92,0.85,35),(0.92,0.85,45),(0.80,0.75,30),(0.75,0.70,20),(0.70,0.60,0),(0.61,0.57,25)]:
    xs = np.arange(-23.0e3, -27.01e3, -0.25e3); rows = [run(x, es, ef, th) for x in xs]
    good = [r for r in rows if ok(r)]
    res = dict(eta_sat=es, eta_f=ef, th_f=th, n_ok=len(good), n=len(rows))
    if good:
        g0 = good[0]; res.update(x0_first=g0['x0'], trec_first=round(g0['trec'], 1), fuel_first=g0['fuel'])
        for tgt in (60, 120):
            c = min(good, key=lambda r: abs(r['trec'] - tgt)); res['x0_trec%d' % tgt] = c['x0']; res['trec%d' % tgt] = round(c['trec'], 1); res['fuel_trec%d' % tgt] = c['fuel']
    fails = [r for r in rows if not ok(r)]
    res['fail_x0'] = [r['x0'] for r in fails][:6]
    print(json.dumps(res)); out.write(json.dumps(res) + '\n')
