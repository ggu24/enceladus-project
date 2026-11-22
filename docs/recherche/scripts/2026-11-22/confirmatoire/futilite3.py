"""Comptage de futilite (v3 par. 3, comptage unique a "L2 3190 fin") : echecs du critere principal (definition de stats_conf.py l. 26-29) sur L2 3100-3199. N'imprime que k_f et la decision."""
import json, sys
W = sys.argv[1]
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
D = {}
for l in open(W + '/CONF3_L2.jsonl'):
    try: r = json.loads(l)
    except Exception: continue
    D[r['i']] = r
ids = [i for i in range(3100, 3200) if i in D]
k = sum(1 for i in ids if not prim(D[i]))
print('n = %d (3100-3199 presents : %d), k_f = %d -> %s' % (len(ids), len(ids), k, 'ARRET DE L2 (futilite)' if k >= 3 else 'L2 continue'))
