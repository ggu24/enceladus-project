"""[Ingenieur 20 nov. c1] Test gbt : seuil |delta_hat - delta_hat du plan| du repli (b) conditionne en option.
Cas : graine 1021, configuration R4' du 19 nov. (dhat=2 dh0=0.02 dthr=0.02 gb=1 hsub=1), gbt=2e-3. Au noeud 16, |Delta delta_hat| = 1,28e-3 :
avant (code du 19, seuil fige 1e-3, option gbt ignoree) le repli (b) est refuse (act 'c') -> ECHEC ; apres (gbt=2e-3) (b) est accepte (act 'b') -> PASSE.
Usage : python test_gbt.py <jsonl de la graine 1021>"""
import json, sys
r = [x for x in map(json.loads, open(sys.argv[1])) if x.get('i') == 1021][-1]
acts = [(g['j'], g['act'], g.get('ddh'), g.get('b_ref')) for g in r.get('gplan', []) if g['act']]
a16 = [a for a in acts if a[0] == 16]
print(json.dumps(dict(i=1021, gbt=r.get('gbt'), acts=acts, gd=r['gd'], ok=r['ok'], hmin_cont_m=r['hmin_cont_m'], fuel=r['fuel'])))
ok = bool(a16) and a16[0][1] == 'b'
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
