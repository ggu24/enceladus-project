"""Analyse des certificats m_j sous A'' (cert_vert2.py) vs m_j du 17 (CERT_L2.jsonl, configuration A/L2) utilises hier."""
import json, numpy as np, sys, os
H = os.path.dirname(os.path.abspath(__file__))
J = [4, 8, 12, 16, 20, 24, 28, 32, 36, 38]
L2 = [json.loads(l) for l in open('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-19/cycle3/theoricien/CERT_L2.jsonl')]
def tab(R, lab):
    rows = [(o['i'], r) for o in R for r in o['cert'] if r['m'] is not None]
    print('\n== %s : %d graines, %d replanifications avec m (%d sans m)' % (lab, len(R), len(rows), sum(1 for o in R for r in o['cert'] if r['m'] is None)))
    print(' j  | n | test L m<=rho | C exact | E | m med   m max  | rho med')
    tl = tc = nl = 0
    for j in J:
        rr = [r for i, r in rows if r['j'] == j]
        if not rr: print('%3d | 0' % j); continue
        L = sum(r['m'] <= r['rho'] + 1e-12 for r in rr); Cx = sum(r['C'] == 'optimal' for r in rr); E = sum(r['E'] == 'optimal' for r in rr)
        m = np.array([r['m'] for r in rr]); rho = np.array([r['rho'] for r in rr])
        print('%3d | %d | %d | %d | %d | %.4f %.4f | %.4f' % (j, len(rr), L, Cx, E, np.median(m), m.max(), np.median(rho)))
        if j >= 28: tl += L; tc += Cx; nl += len(rr)
    print(' noeuds 28-38 : test L %d/%d = %.1f %% ; C exact %d/%d = %.1f %%' % (tl, nl, 100 * tl / max(nl, 1), tc, nl, 100 * tc / max(nl, 1)))
    return rows
tab(L2, 'CERT_L2 du 17 (config. L2, m_j de A, utilises hier)')
allr = []
for f, lab in (('CERT_A2P_d0.jsonl', "A'' delta=0"), ('CERT_A2P_d08.jsonl', "A'' delta=0,8 %"), ('CERT_A2P_d2.jsonl', "A'' delta=2 %")):
    p = H + '/' + f
    if os.path.exists(p):
        R = [json.loads(l) for l in open(p)]; allr += tab(R, lab + ' (graines ' + ','.join(str(o['i']) for o in R) + ')')
print('\nTOTAL replanifications certifiees sous A\'\' (avec m) :', len(allr))
# comparaison m_j A'' (toutes delta) vs L2 aux noeuds 28-38
for j in (28, 32, 36, 38):
    a = [r['m'] for i, r in allr if r['j'] == j]; b = [r['m'] for o in L2 for r in o['cert'] if r['m'] is not None and r['j'] == j]
    print('j=%d  m med A\'\' %.4f (n=%d)  vs  L2 du 17 %.4f (n=%d)' % (j, np.median(a) if a else np.nan, len(a), np.median(b), len(b)))
