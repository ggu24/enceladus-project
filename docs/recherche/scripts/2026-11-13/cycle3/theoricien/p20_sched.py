"""Seuil de desaccord programme en altitude : delta_eff = max(delta, ksig*sigma_diff(h_hat)), h_check = h0.
Usage : python p20_sched.py [N=300] -> p20_sched.json"""
import sys, json, numpy as np, p20_fdir as p
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300; out = []
for name, Ld in p.LAND.items():
    for vd in (3.0, 6.0):
        for delta, ksig in [(5., 0.), (5., 3.), (5., 4.), (5., 6.), (20., 0.), (150., 0.)]:
            r = p.run(Ld, vd, 'CC', dict(delta=delta, hcheck=1000., ksig=ksig), N)
            rec = dict(lander=name, vdesc=vd, delta=delta, ksig=ksig, res=r); out.append(rec)
            print(name, vd, delta, ksig, ' | '.join(f"{s}:{r[s]['success']:.2f}/{r[s]['fuel_mean']}/al{r[s]['alarm_rate']}" for s in r), flush=True)
json.dump(out, open('p20_sched.json', 'w'), indent=1)
