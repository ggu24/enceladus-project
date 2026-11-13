"""Sourced-regime check with Veille B params_P19.md (rho_max = d sin(gamma)/(k iota), footprint 100 m at 500 m)."""
import json, math
import p19_struct as m
m.TAN_FOV2 = 0.1          # 100 m x 100 m at 500 m (ELSA / SPLICE) [V params_P19 §2]
m.RHO = 2.0               # lander footprint radius 2 m [S params_P19 §3]
iota = 8.3e-5
out = []
for k in (2.0, 3.3, 4.0):
    rq = 0.5 * math.sin(math.radians(45)) / (k * iota)    # rho_max at 45 deg, d=0.5 m
    for a, name in ((0.45, 'L4'), (0.8, 'L4hi'), (0.12, 'ENCORE')):
        for vbar in (1.0, 2.0, 4.0):
            for D in (5, 10, 20, 30, 45, 60, 120, 250):
                for p in (0.1, 0.3, 0.6):
                    r = m.run_case(D, a, vbar, rq, p=p, h0=1300.0, dt=0.5)
                    if r: r.update(k=k, lander=name); out.append(r)
json.dump(out, open('p19_sourced.json', 'w'), indent=1)
for key in ('gain_I_vs_H', 'gain_I_vs_N', 'gain_In_vs_N'):
    g = [r[key] for r in out]
    print(key, 'max over', len(out), 'cases =', round(max(g), 4))
mx = max(out, key=lambda r: r['gain_In_vs_N']); print('worst nadir case', {k_: mx[k_] for k_ in ('D','a','vbar','rq','p','Phi','PN','PIn')})
print('rq range', sorted(set(round(r['rq']) for r in out)))
print('cases D<=30 : max any gain =', max(max(r['gain_I_vs_H'], r['gain_I_vs_N'], r['gain_In_vs_N']) for r in out if r['D'] <= 30))
