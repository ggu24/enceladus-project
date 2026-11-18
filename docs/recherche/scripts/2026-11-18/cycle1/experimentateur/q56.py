"""Q56 : E_j (P_j sans nu) et nu_j par noeud, nuwk=0 vs nuwk=1, einfo=2. Fichiers v4/Q56_nuwk*_E2*.jsonl + reference Ingenieur NUWK_E2_190."""
import json, glob
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-17/cycle3/ingenieur/NUWK_E2_190.jsonl'
D = '/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/experimentateur/v4/'
rows = []
for f, w in [(D + 'Q56_nuwk0_E2_190.jsonl', 0), (R, 1), (D + 'Q56_nuwk0_E2.jsonl', 0), (D + 'Q56_nuwk1_E2.jsonl', 1)]:
    try: L = [json.loads(l) for l in open(f) if l.strip()]
    except FileNotFoundError: continue
    for d in L: rows.append((d['i'], w, d, f.split('/')[-1]))
for i, w, d, f in sorted(rows, key=lambda x: (x[0], x[1])):
    if 'exc' in d: print(i, 'nuwk=%d' % w, 'EXCEPTION', d['exc']); continue
    nu = {t['j']: t['nu'] for t in d['trace']}
    E = {int(k[1:]): v for k, v in d.items() if k[0] == 'E' and k[1:].isdigit()}
    inf = [j for j in sorted(E) if 'infeas' in str(E[j]).lower()]
    print('graine %d nuwk=%d (%s) : E infaisables aux noeuds %s ; nu_j>1e-6 : %s ; nu_max %.2e ; ergols %.3f kg ; h_min %.2f m ; rh_map %.2f m' %
          (i, w, f, inf, {j: '%.1e' % v for j, v in sorted(nu.items()) if v and v > 1e-6}, d['nu_max'], d['fuel'], d['hmin_cont_m'], d['rh_map_m']))
