"""Resume d'un jsonl MC avec les definitions de stats_conf3.py (22 nov., l. 2-4 et 34-40) : principal = contact ET hmin_cont_m>10 ET rh_map_m<100,
contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ; site vrai = contact ET td.rh<100 ET hmin>10 ; filet = champ fb38 non vide ; tov nb>0.
Usage : python3 -I stats_tw.py <f.jsonl> [...]"""
import json, sys, numpy as np
from scipy import stats
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def crash(r): return exc(r) or (not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5
filet = lambda r: bool(r.get('fb38'))
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
for p in sys.argv[1:]:
    R = [json.loads(l) for l in open(p)]; n = len(R); R = [r for r in R if not exc(r)] + [r for r in R if exc(r)]
    k = sum(prim(r) for r in R); h = np.array([r['hmin_cont_m'] for r in R]); fu = np.array([r['fuel'] for r in R]); fk = np.array([r['fuel_brk'] for r in R])
    print('%s : n=%d (graines %d-%d) ; principal %d/%d (CP90u %.1f %%) ; site vrai %d ; crash %d ; filet %d ; hmin min %.1f med %.1f ; ergols moy %.2f [%.2f ; %.2f], freinage moy %.2f ; tov nb>0 : %d ; ok(champ brut) %d'
          % (p.split('/')[-1], n, min(r['i'] for r in R), max(r['i'] for r in R), k, n, 100 * cp(k, n), sum(site(r) for r in R), sum(crash(r) for r in R), sum(filet(r) for r in R),
             h.min(), np.median(h), fu.mean(), fu.min(), fu.max(), fk.mean(), sum(1 for r in R if (r.get('tov') or {}).get('nb', 0) > 0), sum(r['ok'] for r in R)))
    for r in R:
        if not prim(r) or filet(r): print('   graine', r['i'], 'principal', prim(r), 'filet', r.get('fb38'), 'td', r['td'], 'rh_map', r['rh_map_m'], 'hmin', r['hmin_cont_m'], 'fuel', r['fuel'])
