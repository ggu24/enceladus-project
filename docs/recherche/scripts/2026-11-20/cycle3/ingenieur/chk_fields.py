"""Compare champ par champ (et feuille par feuille) une ligne jsonl a une reference, hors cpu et t_replan_med_s. Usage : chk_fields.py ref.jsonl new.jsonl graine"""
import json, sys
ref, new, i = sys.argv[1], sys.argv[2], int(sys.argv[3])
A = [r for r in map(json.loads, open(ref)) if r.get('i') == i][0]; B = [r for r in map(json.loads, open(new)) if r.get('i') == i][0]
SKIP = {'cpu', 't_replan_med_s'}
ka, kb = set(A) - SKIP, set(B) - SKIP
diff = [k for k in ka & kb if A[k] != B[k]]
def leaves(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if p == '' and k in SKIP: continue
            yield from leaves(v, p + '/' + k)
    elif isinstance(o, list):
        for q, v in enumerate(o): yield from leaves(v, p + '/' + str(q))
    else: yield p, o
la, lb = dict(leaves(A)), dict(leaves(B))
print(f"seed {i} champs communs {len(ka & kb)} (hors cpu, t_replan_med_s) ; differents : {diff} ; ajoutes : {sorted(kb - ka)} ; manquants : {sorted(ka - kb)}")
print(f"feuilles {len(la)} communes {len(set(la) & set(lb))} differentes {[k for k in set(la) & set(lb) if la[k] != lb[k]][:10]} manquantes {sorted(set(la) - set(lb))[:10]} ajoutees {sorted(set(lb) - set(la))[:10]}")
