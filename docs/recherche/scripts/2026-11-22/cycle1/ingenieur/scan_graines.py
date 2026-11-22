"""Balayage de TOUS les .jsonl du repo : graines (champ 'i') deja utilisees ; verifie qu'une plage candidate est libre.
Usage : nice -n 19 python3 -I scan_graines.py <racine repo> a-b [c-d ...]"""
import json, os, sys
R = sys.argv[1]; used = {}; nf = nl = bad = 0
for d, _, fs in os.walk(R):
    if '/.git' in d: continue
    for f in fs:
        if not f.endswith('.jsonl'): continue
        p = os.path.join(d, f); nf += 1
        for l in open(p, errors='replace'):
            nl += 1
            try: r = json.loads(l)
            except Exception: bad += 1; continue
            if isinstance(r, dict) and isinstance(r.get('i'), int): used.setdefault(r['i'], set()).add(os.path.relpath(p, R))
print('%d fichiers jsonl, %d lignes, %d illisibles, %d graines distinctes (min %d max %d)' % (nf, nl, bad, len(used), min(used), max(used)))
for a in sys.argv[2:]:
    lo, hi = map(int, a.split('-')); hit = sorted(i for i in used if lo <= i <= hi)
    print('plage %s : %s' % (a, 'LIBRE' if not hit else 'OCCUPEE %d graines, ex. %s dans %s' % (len(hit), hit[:5], sorted(used[hit[0]])[:3])))
# plus grandes plages libres au-dessus de 3000
s = sorted(i for i in used if i >= 3000); print('graines >= 3000 utilisees :', (s[0], s[-1], len(s)) if s else 'aucune')
