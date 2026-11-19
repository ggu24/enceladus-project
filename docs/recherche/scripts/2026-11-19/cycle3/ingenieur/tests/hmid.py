import json,sys
for f in sys.argv[1:]:
    for r in map(json.loads,open(f)):
        tr=[t for t in r.get('trace',[]) if 12<=t['j']<=28]
        if tr: m=min(tr,key=lambda t:t['h_m']); print(f.split('/')[-1], r['i'], 'h min aux noeuds de replanification 12-28 : %.1f m (j=%d)'%(m['h_m'],m['j']), 'h_m j=24 :', [t['h_m'] for t in r['trace'] if t['j']==24])
