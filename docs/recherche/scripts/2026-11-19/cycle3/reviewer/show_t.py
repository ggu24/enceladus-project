"""Reviewer c3 : resume des tirages de test (graines choisies). Usage : python -I show_t.py f1.jsonl [f2 ...] [ids=1021,1015]"""
import json, sys
ids = None; fs = []
for a in sys.argv[1:]:
    if a.startswith('ids='): ids = set(int(x) for x in a[4:].split(','))
    else: fs.append(a)
for f in fs:
    for l in open(f):
        try: r = json.loads(l)
        except Exception: continue
        if 'i' not in r or (ids and r['i'] not in ids): continue
        acts = [(g['j'], g['act']) for g in r.get('gplan', []) if g.get('act')]
        hn = [t['h_m'] for t in r.get('trace', [])]
        print('%-34s %d ok=%s why=%s hmin_cont=%.1f hmin_nodes=%s fuel=%.2f fb=%s nu_max=%.2g dh_f=%s gd=%s acts=%s htrace_min=%s' % (
            f.split('/')[-1][:34], r['i'], r['ok'], r['why'], r['hmin_cont_m'], r.get('hmin_nodes_m'), r['fuel'],
            None if not r.get('fb38') else r['fb38'].get('j'), r.get('nu_max', float('nan')), r.get('dh_final'),
            {k: v for k, v in r.get('gd', {}).items() if v}, acts, min(hn) if hn else None))
