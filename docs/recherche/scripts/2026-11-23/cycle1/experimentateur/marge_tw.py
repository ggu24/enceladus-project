"""Critique croisee c1 : marge d'arret a_net = min(a_zc, T_max/m - g) appliquee aux filets du MC T/W de l'Ingenieur (lecture seule)."""
import json
S = '/tmp/claude-0/-home-claude-enceladus-project/5ce9621c-5781-5a2f-b8a1-fa31ea61210d/scratchpad/cycle1/ingenieur/mc_tw/'
contact = lambda r: r['td']['landed'] and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
prim = lambda r: isinstance(r.get('td'), dict) and contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
for f, T in (('TW_T1000.jsonl', 1000.), ('TW_T400.jsonl', 400.)):
    R = [json.loads(l) for l in open(S + f)]; F = [r for r in R if r.get('fb38')]
    print('== %s : %d tirages, %d filets' % (f, len(R), len(F)))
    for r in F:
        b = r['fb38']; m = 3000 - r['fuel']; an = min(0.04, T / m - 0.1135)
        mg = b['h_m'] - (b['vz']**2 - 1.5**2) / (2 * an); t = r['td']
        print('  %d h %.1f vz %+.2f vh %.2f rh %.1f | a_net %.4f marge %+.1f -> predit %s | td vz %s vh %s fuel %.1f rh_map %s -> %s'
              % (r['i'], b['h_m'], b['vz'], b['vh'], b.get('rh_m', -1), an, mg, 'OK' if mg > 0 else 'ECHEC', t.get('vz'), t.get('vh'), r['fuel'], r['rh_map_m'], 'OK' if prim(r) else 'ECHEC'))
