"""Theoricien 24 nov. c1 : zone de detection 'muette' 1e-6 <= nu <= 1e-3 (plan execute sans liberation ni filet).
Lit le champ trace (trace=1 dans RUN3 l. 7) : une entree par replanification, nu = valeur finale apres RTI (+ liberation si nurel).
Exploratoire, graines vues (confirmatoire C2), lecture seule des jsonl."""
import json, sys, collections
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/confirmatoire/res/'
for f in ('CONF3_L2.jsonl', 'CONF3_P3.jsonl', 'CONF3_A2.jsonl'):
    n = z = hi = lo = nn = 0; seeds = set(); byj = collections.Counter(); runs = 0; seen = set()
    for line in open(R + f):
        r = json.loads(line)
        if r['i'] in seen: continue   # premier enregistrement par graine
        seen.add(r['i']); runs += 1
        for e in r.get('trace', []):
            nu = e.get('nu'); n += 1
            if nu is None: nn += 1; continue
            if nu < 1e-6: lo += 1
            elif nu <= 1e-3: z += 1; seeds.add(r['i']); byj[e['j']] += 1
            else: hi += 1
    print(f"{f}: {runs} graines, {n} replanifications ; nu<1e-6 : {lo} ; 1e-6<=nu<=1e-3 : {z} ({100*z/n:.2f} %, {len(seeds)} graines) ; nu>1e-3 : {hi} ; nu absent : {nn}")
    print('   zone muette par noeud :', dict(sorted(byj.items())))
