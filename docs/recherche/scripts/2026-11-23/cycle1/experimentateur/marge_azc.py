"""Q99 (23 nov.) : marge d'arret avec l'autorite verticale REELLEMENT permise par le filet fb38=5 (azc = 0,04 m/s^2,
mc_final_vert2.py l. 223 et l. 243), contre la marge a pleine autorite T_max/m - g. Lecture seule des JSONL du 21 et du 22."""
import json
S = '/home/claude/enceladus-project/docs/recherche/scripts/'
FS = [('21', S + '2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl'), ('21', S + '2026-11-21/confirmatoire/res_all/CONF_P3.jsonl')] + \
     [('22', S + '2026-11-22/confirmatoire/res/CONF3_%s.jsonl' % a) for a in ('A2', 'L2', 'P3')]
contact = lambda r: r['td']['landed'] and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
prim = lambda r: isinstance(r.get('td'), dict) and contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
AZC = 0.04; VOK = 1.5
rows = []
for tag, f in FS:
    for l in open(f):
        r = json.loads(l)
        if r.get('fb38'): rows.append((tag, f.split('/')[-1], r))
print('%3s %-15s %5s %7s %6s %5s %8s %8s %6s %6s %s' % ('j', 'fichier', 'i', 'h', 'vz', 'vh', 'arret04', 'marge04', 'tdvz', 'tdvh', 'issue'))
tab = {}
for tag, fn, r in sorted(rows, key=lambda x: x[2]['fb38']['h_m'] - (x[2]['fb38']['vz']**2 - VOK**2) / (2 * AZC)):
    b = r['fb38']; s = (b['vz']**2 - VOK**2) / (2 * AZC); m = b['h_m'] - s; ok = prim(r); okc = contact(r)
    tab.setdefault((m > 0, ok), []).append(r['i'])
    print('%3s %-15s %5d %7.1f %6.2f %5.2f %8.1f %+8.1f %6.2f %6.2f %s%s' % (tag, fn, r['i'], b['h_m'], b['vz'], b['vh'], s, m, r['td']['vz'], r['td']['vh'],
          'OK' if ok else 'ECHEC', '' if ok == okc else ' (contact %s)' % okc))
print('\nTable (marge04 > 0, issue OK) :', {k: len(v) for k, v in tab.items()})
print('n filets =', len(rows))
