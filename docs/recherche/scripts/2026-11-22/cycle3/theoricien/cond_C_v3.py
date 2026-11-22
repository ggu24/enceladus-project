"""Condition (C) sur le confirmatoire v3 (Theoricien, 22 nov. c3), lecture seule de CONF3_L2/P3.jsonl.
Memes definitions que scripts/2026-11-21/cycle4/theoricien/NUREL_P25.md : declenchement = entree de nurel.rel (noeud, nu avant, nu apres) ;
redeclenchement = >= 2 entrees ; liberation inefficace = nu apres > seuil (1e-3) ou None. Doublons : premier enregistrement par graine (regle 3 du gabarit).
Usage : python cond_C_v3.py <run_v3>"""
import json, sys, collections, statistics as st
R = sys.argv[1]
def is_contact(r):
    t = r.get('td') or {}
    return bool(t.get('landed')) and abs(t.get('vz', 9)) <= 1.5 and t.get('vh', 9) <= 0.5 and r.get('fuel', 1e9) <= 274
def prim(r):   # critere principal, copie de chk_conf3.py l. 78-81 (is_exc non reproduit : enregistrements sans 'td' -> echec)
    h = r.get('hmin_cont_m'); return is_contact(r) and h is not None and h > 10 and r.get('rh_map_m', float('inf')) < 100
for blk in ('L2', 'P3'):
    seen = {}; 
    for l in open(f'{R}/CONF3_{blk}.jsonl'):
        d = json.loads(l)
        if d['i'] not in seen: seen[d['i']] = d
    D = list(seen.values()); n = len(D)
    trig = [d for d in D if d.get('nurel') and d['nurel']['rel']]
    nrel = sum(len(d['nurel']['rel']) for d in trig)
    first = collections.Counter(d['nurel']['rel'][0][0] for d in trig)
    multi = [d for d in trig if len(d['nurel']['rel']) >= 2]
    ineff = [(d['i'], r[0], r[2]) for d in trig for r in d['nurel']['rel'] if (r[2] is None or r[2] > d['nurel']['thr'])]
    def hm(x): return x.get('hmin_cont_m')
    print(f'=== {blk} : n = {n} graines ; succes (critere principal) = {sum(prim(d) for d in D)} ; champ ok du code = {sum(bool(d.get("ok")) for d in D)} ; filets fb38>0 = {sum(1 for d in D if d.get("fb38"))}')
    print(f'  declenchees : {len(trig)}/{n} ; liberations : {nrel}')
    print(f'  noeud du 1er declenchement : {dict(sorted(first.items()))}')
    print(f'  >= 2 declenchements : {len(multi)}/{len(trig)} ; motifs : {collections.Counter(tuple(r[0] for r in d["nurel"]["rel"]) for d in multi).most_common()}')
    late = [d['i'] for d in multi if d['nurel']['rel'][0][0] <= 24 and any(r[0] >= 28 for r in d['nurel']['rel'][1:])]
    print(f'  signature (C) violee (1er <= 24, re-declenchement >= 28) : {len(late)} graines {late[:20]}')
    consec = sum(1 for d in multi if any(b[0] - a[0] in (2, 4) for a, b in zip(d['nurel']['rel'], d['nurel']['rel'][1:])))
    print(f'  dont re-declenchement au plan suivant immediat : {consec}')
    print(f'  liberations inefficaces : {len(ineff)} ; noeuds {collections.Counter(x[1] for x in ineff)} ; graines {sorted(set(x[0] for x in ineff))[:20]}')
    for lab, S in (('declenchees, 1 fois', [d for d in trig if len(d['nurel']['rel']) == 1]), ('declenchees, >=2', multi), ('non declenchees', [d for d in D if d not in trig])):
        h = [hm(d) for d in S if hm(d) is not None]
        if h: print(f'  h_min_cont {lab:22s}: n={len(S)} min {min(h):.1f} mediane {st.median(h):.1f} m ; echecs principal {sum(not prim(d) for d in S)} ; filets {sum(1 for d in S if d.get("fb38"))}')
