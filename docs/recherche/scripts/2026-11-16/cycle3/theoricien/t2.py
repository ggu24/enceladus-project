"""Cycle 3, tache 2 (sans MC) : graine 109 (L2, biais carte). Taux de remontee de l'estime vertical vs erreur de vitesse verticale, et borne 1-D."""
import json, json as J
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-16/'
bs = J.load(open('bstar.json')); DT = 45.0
for f in ('cycle1/reviewer/Z_map.jsonl', 'cycle2/reviewer/BS_L2.jsonl'):
    d = [x for x in map(json.loads, open(R + f)) if x['i'] == 109][0]; T = d['trace']
    print('==', f, '| hmin', d['hmin_cont_m'], '| bmap_z', d['bmap_z_m'], '| porte ez/evz', d['gate_ez_m'], d['gate_evz'])
    for a, b in zip(T[:-1], T[1:]):
        dtt = (b['j'] - a['j']) * DT; rate = (b['ez_m'] - a['ez_m']) / dtt
        print(f"  j {a['j']:2d}->{b['j']:2d} h {a['h_m']:7.0f}->{b['h_m']:6.0f} m | ez {a['ez_m']:7.2f}->{b['ez_m']:6.2f} | d(ez)/dt {rate:+.3f} m/s | evz(j2) {b['evz']:+.3f} | ez/sz(j2) {b['ez_m']/b['sz_m']:+.1f}")
        dh = abs(b['ez_m'] - a['ez_m'])
        for N0 in (1.47, 1.57):
            pass
        print(f"     borne 1-D beta=(1-1/N0)dh/h, dh={dh:.1f} m, h={a['h_m']:.0f} : {100*(1-1/1.47)*dh/a['h_m']:.2f} % (N0 1,47) / {100*(1-1/1.57)*dh/a['h_m']:.2f} % (1,57) ; libere V1 {100*0.03*(1-a['j']/40):.2f} %, beta* {100*bs[str(a['j'])]:.2f} %")
    # derive verticale non vue entre le dernier noeud de replanif (38) et la porte (40)
    t38 = T[-1]; print(f"  derive evz(38) x 90 s = {t38['evz']*90:.1f} m ; evz(36) x 180 s = {T[-2]['evz']*180:.1f} m")
