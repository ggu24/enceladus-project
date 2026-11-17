"""Compare EG (jsonl) aux memes graines de FINAL_L2 (convexe). Critere carte : landed, hmin>0, |vz|<=1.5, vh<=0.5, rh_map<100, ergols<=274 ; site vrai : champ ok."""
import sys, json, numpy as np
cv = {r['i']: r for r in map(json.loads, open(sys.argv[1]))}; eg = {r['i']: r for r in map(json.loads, open(sys.argv[2]))}
def carte(r):
    if 'exc' in r: return False
    td = r['td']; return bool(td['landed'] and r['hmin_cont_m'] > 0 and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['rh_map_m'] < 100 and r['fuel'] <= 274)
ids = sorted(set(cv) & set(eg)); print('graines', ids)
print('i | cvx: carte vrai ergols rh_map | eg: carte vrai ergols rh_map vz vh hmin why')
for i in ids:
    a, b = cv[i], eg[i]
    print(i, '|', carte(a), a['ok'], a['fuel'], a['rh_map_m'], '|', carte(b), b.get('ok'), b.get('fuel'), b.get('rh_map_m'), b.get('td', {}).get('vz'), b.get('td', {}).get('vh'), b.get('hmin_cont_m'), b.get('why', b.get('exc')))
fa = np.array([cv[i]['fuel'] for i in ids]); fb = np.array([eg[i].get('fuel', np.nan) for i in ids])
print('succes carte cvx %d/%d, eg %d/%d ; site vrai cvx %d, eg %d' % (sum(carte(cv[i]) for i in ids), len(ids), sum(carte(eg[i]) for i in ids), len(ids), sum(cv[i]['ok'] for i in ids), sum(bool(eg[i].get('ok')) for i in ids)))
print('ergols cvx moy %.2f kg, eg moy %.2f kg ; ecart apparie moy %.2f kg (min %.2f, max %.2f)' % (fa.mean(), np.nanmean(fb), np.nanmean(fb - fa), np.nanmin(fb - fa), np.nanmax(fb - fa)))
def carte_sans_ergols(r):
    if 'exc' in r: return False
    td = r['td']; return bool(td['landed'] and r['hmin_cont_m'] > 0 and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['rh_map_m'] < 100)
print('carte SANS le critere ergols <= 274 kg : cvx %d/%d, eg %d/%d' % (sum(carte_sans_ergols(cv[i]) for i in ids), len(ids), sum(carte_sans_ergols(eg[i]) for i in ids), len(ids)))
print('h_min freinage (m) eg :', [eg[i].get('hmin_cont_m') for i in ids], '; cvx :', [cv[i]['hmin_cont_m'] for i in ids])
print('saturations eg (pas de 5 s) :', [eg[i].get('n_sat') for i in ids], '; duree de freinage eg (s) :', [eg[i].get('tgo_end_s') for i in ids])
