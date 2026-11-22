"""Etat au declenchement du filet du noeud 38 (champ fb38) pour les 23 filets du confirmatoire du 21 (lecture seule)."""
import json, csv, numpy as np
S = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/confirmatoire/'
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(S + 'DELTAS_v2.csv'))}
R = [json.loads(l) for f in ['res_L2A/CONF_L2.jsonl', 'res_all/CONF_P3.jsonl'] for l in open(S + f)]
F = [r for r in R if r.get('fb38')]
contact = lambda r: r['td']['landed'] and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
print('%5s %6s %3s %7s %7s %6s %6s %6s %6s %5s' % ('i', 'delta%', 'j', 'h_m', 'vz', 'vh', 'rh_m', 'tterm', 'fuel', 'ok'))
for r in F:
    b = r['fb38']
    print('%5d %+6.2f %3d %7.1f %7.2f %6.2f %6.1f %6.1f %6.1f %5s' % (r['i'], 100 * DT[r['i']], b['j'], b['h_m'], b['vz'], b['vh'], b['rh_m'], r['td'].get('t_term', np.nan), r['fuel'], contact(r)))
for k in ('h_m', 'vz', 'vh', 'rh_m'):
    v = np.array([r['fb38'][k] for r in F]); print('%-5s med %.2f min %.2f max %.2f' % (k, np.median(v), v.min(), v.max()))
t = np.array([r['td'].get('t_term', np.nan) for r in F]); print('t_term (duree phase terminale apres filet) med %.1f min %.1f max %.1f s' % (np.nanmedian(t), np.nanmin(t), np.nanmax(t)))
O = [r for r in R if not r.get('fb38')]; t0 = np.array([r['td'].get('t_term', np.nan) for r in O]); print('t_term hors filets med %.1f' % np.nanmedian(t0))
print('noeuds j :', sorted({r['fb38']['j'] for r in F}), ' n =', len(F))
print('\n== Marge d\'arret vertical au filet : h - vz^2/(2 a_net), a_net = T_max/m - g_E (m = 3000 - fuel au contact, borne basse de m)')
for r in sorted(F, key=lambda r: r['fb38']['vz']):
    b = r['fb38']; m = 3000 - r['fuel']; a = 500 / m - 0.1135
    print('  %5d vz %+6.2f vh %5.2f h %6.1f  arret %6.1f m  marge %+6.1f m  t_term %6.1f  %s' % (r['i'], b['vz'], b['vh'], b['h_m'], b['vz']**2 / (2 * a), b['h_m'] - b['vz']**2 / (2 * a), r['td']['t_term'], 'OK' if contact(r) else 'ECHEC'))
