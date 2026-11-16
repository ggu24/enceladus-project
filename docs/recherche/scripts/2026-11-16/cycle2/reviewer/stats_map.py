"""python stats_map.py A.jsonl [B.jsonl ...] : deux criteres (contact au site vrai = 'ok' existant ; contact dans le repere de la carte),
Wilson 95 %, ecarts r_h vrai / carte, ergols, hmin, biais de carte ; appariement de chaque fichier contre le premier (ids communs).
Reviewer, nuit du 16 nov. 2026, cycle 1."""
import json, sys, numpy as np
from scipy.stats import binomtest


def load(p): return {json.loads(l)['i']: json.loads(l) for l in open(p)}


def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f'[{100*(c-h):.1f} ; {100*(c+h):.1f}]'


def okmap(r):   # meme critere que 'ok', mais r_h mesure dans le repere de la carte (distance au site defini sur la carte)
    td = r['td']
    return bool(td['landed'] and r['hmin_cont_m'] > 0 and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['rh_map_m'] < 100 and r['fuel'] <= 274.0)


def q(a): return f'{np.median(a):.1f} / {np.percentile(a,95):.1f} / {np.max(a):.1f}'


F = [load(p) for p in sys.argv[1:]]
for p, D in zip(sys.argv[1:], F):
    ids = sorted(D); n = len(ids); L = [D[i] for i in ids if D[i]['td']['landed']]
    kH = sum(D[i]['ok'] and D[i]['hmin_cont_m'] > 10 for i in ids)
    print(f'== {p}')
    print(f'  CRITERE PRE-ENREGISTRE (ok et h_min > 10 m) : {kH}/{len(ids)} = {100*kH/len(ids):.1f} % Wilson {wilson(kH,len(ids))}')
    kHm = sum(okmap(D[i]) and D[i]['hmin_cont_m'] > 10 for i in ids)
    print(f'  idem, r_h dans le repere de la carte : {kHm}/{len(ids)} = {100*kHm/len(ids):.1f} % Wilson {wilson(kHm,len(ids))} | h_min<=10 : {[i for i in ids if D[i]["hmin_cont_m"]<=10]}')
    k = sum(D[i]['ok'] for i in ids); km = sum(okmap(D[i]) for i in ids)
    modes = {}
    for i in ids:
        for w in D[i]['why']: modes[w] = modes.get(w, 0) + 1
    nn = {}
    for i in ids:
        for t in D[i].get('trace', []):
            if (t['nu'] if t['nu'] is not None else 1) > 1e-3: nn[t['j']] = nn.get(t['j'], 0) + 1
    print(f'== {p} (orb {D[ids[0]].get("orb")}) ids {ids[0]}..{ids[-1]} n={n}')
    print(f'  succes site vrai : {k}/{n} = {100*k/n:.1f} % Wilson {wilson(k,n)} | modes {modes}')
    print(f'  succes repere carte : {km}/{n} = {100*km/n:.1f} % Wilson {wilson(km,n)}')
    print(f'  r_h vrai med/p95/max {q([r["td"]["rh"] for r in L])} m | r_h carte {q([r["rh_map_m"] for r in L])} m | |b_h| {q([D[i]["bmap_h_m"] for i in ids])} m')
    print(f'  hmin freinage min {min(D[i]["hmin_cont_m"] for i in ids):.2f} m, p5 {np.percentile([D[i]["hmin_cont_m"] for i in ids],5):.2f} m | |v_z| max {max(abs(r["td"]["vz"]) for r in L):.2f} | v_h max {max(r["td"]["vh"] for r in L):.2f} | t_term min {min(r["td"]["t_term"] for r in L):.1f} s')
    print(f'  ergols med/p95/max {q([D[i]["fuel"] for i in ids])} kg | porte (vrai) {q([D[i]["gate_err_m"] for i in ids])} m | nav porte r {q([D[i]["nav_gate"]["r_m"] for i in ids])} m | nu>1e-3 par noeud {dict(sorted(nn.items()))}')
    print(f'  echecs : ' + '; '.join(f'{i} {D[i]["why"]} rh={D[i]["td"]["rh"]} rh_map={D[i]["rh_map_m"]} bh={D[i]["bmap_h_m"]} bz={D[i]["bmap_z_m"]} hmin={D[i]["hmin_cont_m"]} vz={D[i]["td"]["vz"]}' for i in ids if not D[i]['ok']))
    if D is not F[0]:
        B = F[0]; c_ = sorted(set(B) & set(D))
        okH = lambda r: r['ok'] and r['hmin_cont_m'] > 10
        bH = sum(okH(B[i]) and not okH(D[i]) for i in c_); cH = sum(okH(D[i]) and not okH(B[i]) for i in c_)
        print(f'  [critere h_min>10] apparie : gagne {cH}, perd {bH}, McNemar exact p = {binomtest(min(bH,cH), bH+cH, .5).pvalue if bH+cH else 1:.4f} ; d(h_min) med {np.median([D[i]["hmin_cont_m"]-B[i]["hmin_cont_m"] for i in c_]):+.2f} m')
        b = sum(B[i]['ok'] and not D[i]['ok'] for i in c_); c = sum(D[i]['ok'] and not B[i]['ok'] for i in c_)
        df = [D[i]['fuel'] - B[i]['fuel'] for i in c_ if D[i]['ok'] and B[i]['ok']]
        print(f'  apparie contre {sys.argv[1]} sur {len(c_)} ids : ce fichier gagne {c}, perd {b}, McNemar exact p = {binomtest(min(b,c), b+c, .5).pvalue if b+c else 1:.4f} ; d(ergols) med {np.median(df) if df else float("nan"):+.2f} kg'
              f' ; d(hmin) med {np.median([D[i]["hmin_cont_m"]-B[i]["hmin_cont_m"] for i in c_]):+.2f} m')
