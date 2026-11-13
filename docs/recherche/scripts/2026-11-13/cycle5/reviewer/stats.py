"""Statistiques des MC : python stats.py mcA.jsonl mcB.jsonl ..."""
import sys, json, numpy as np
for fn in sys.argv[1:]:
    R = [json.loads(l) for l in open(fn) if l.strip()]
    if not R: print(fn, 'vide'); continue
    n = len(R); g = lambda k: np.array([r[k] for r in R], float)
    fuel, mr, mv, hm = g('fuel'), g('miss_r_m'), g('miss_v_ms'), g('hmin_m')
    ok = np.array([r['ok'] for r in R])
    ok_nosurf = (mr < 100) & (mv < 1) & (fuel <= 274)
    k = ok.sum(); p = k / n
    # intervalle de Wilson 95 %
    z = 1.96; c = (p + z * z / (2 * n)) / (1 + z * z / n); h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    q = lambda a, s: float(np.percentile(a, s))
    print(json.dumps(dict(file=fn, n=n, succes=f'{k}/{n} = {100*p:.0f} % [Wilson 95 % : {100*(c-h):.0f}-{100*(c+h):.0f} %]',
                          succes_sans_critere_surface=f'{ok_nosurf.sum()}/{n}',
                          echec_r=int((mr >= 100).sum()), echec_v=int((mv >= 1).sum()), echec_fuel=int((fuel > 274).sum()), echec_surface=int((hm <= -10).sum()),
                          fuel_p50=round(q(fuel, 50), 2), fuel_p99=round(q(fuel, 99), 2), fuel_max=round(fuel.max(), 2),
                          miss_r_p50=round(q(mr, 50), 1), miss_r_p99=round(q(mr, 99), 1), miss_v_p50=round(q(mv, 50), 3), miss_v_p99=round(q(mv, 99), 3),
                          hmin_p1=round(q(hm, 1), 1), nu_max_p50=float(np.median(g('nu_max'))), cpu_moy=round(g('cpu').mean(), 1),
                          d0_r_p50=round(q(g('d0_r_m'), 50), 0), d0_r_max=round(g('d0_r_m').max(), 0)), ensure_ascii=False))
