"""Analyse de CERT_L2.jsonl (+ CERT_val, CERT_V1_158_161) : faux positifs / couverture du certificat (C), de P_j sans nu (E), du test lemme (L : m <= rho)."""
import json, sys, collections, numpy as np
D = sys.argv[1] if len(sys.argv) > 1 else '.'
TH = 1e-3; WV = 0.5


def load(f):
    try: return [json.loads(l) for l in open(D + '/' + f)]
    except FileNotFoundError: return []


R = load('CERT_L2.jsonl')
rows = [(o['i'], r) for o in R for r in o['cert']]
print('graines %d, replanifications %d' % (len(R), len(rows)))
feas = lambda s: s in ('optimal', 'optimal_inaccurate')
def okobs(r): return r['nu_final'] is not None and r['nu_final'] <= TH
tests = dict(C=lambda r: feas(r['C']), E=lambda r: feas(r['E']), L=lambda r: r['m'] is not None and r['m'] <= r['rho'] + 1e-12)
for name, f in tests.items():
    tp = sum(1 for _, r in rows if f(r) and okobs(r)); fp = sum(1 for _, r in rows if f(r) and not okobs(r))
    nok = sum(1 for _, r in rows if okobs(r)); nbad = len(rows) - nok
    print('%s : certifie & nu<=1e-3 %d ; FAUX POSITIFS (certifie & nu>1e-3) %d ; couverture %d/%d = %.1f %% ; obs nu>1e-3 : %d' % (name, tp, fp, tp, nok, 100 * tp / max(nok, 1), nbad))
    fpl = [(i, r['j'], r['nu_final']) for i, r in rows if f(r) and not okobs(r)]
    if fpl: print('    FP :', fpl)
print('\npar noeud : n | nu>1e-3 | C | E | L | couverture C parmi OK | rho med | m med')
for j in sorted({r['j'] for _, r in rows}):
    rr = [r for _, r in rows if r['j'] == j]; ok = [r for r in rr if okobs(r)]
    print('j=%2d  %3d | %2d | %3d | %3d | %3d | %5.1f %% | %.4f | %s' % (j, len(rr), len(rr) - len(ok), sum(feas(r['C']) for r in rr), sum(feas(r['E']) for r in rr),
          sum(tests['L'](r) for r in rr), 100 * sum(feas(r['C']) for r in ok) / max(len(ok), 1), np.median([r['rho'] for r in rr]),
          '%.4f' % np.median([r['m'] for r in rr if r['m'] is not None])))
print('\n1re iteration : nu1 > 1e-3 alors que E faisable (penalite inexacte ?) :')
for i, r in rows:
    if feas(r['E']) and (r.get('nu1') or 0) > TH:
        print('   graine %d j=%d nu1=%.2e nu_final=%.2e C=%s nu_v_site(m/s)=%s nu_r_site(m)=%s' % (i, r['j'], r['nu1'], r['nu_final'], r['C'], r.get('nu_v_site_ms'), r.get('nu_r_site_m')))
print('\n1re iteration : E infaisable :', [(i, r['j'], '%.1e' % (r.get('nu1') or np.nan), '%.1e' % r['nu_final']) for i, r in rows if not feas(r['E'])])
print('(H3) max ||ubar||-sigmabar :', max(r['h3_slack'] for _, r in rows))
print('\n=== Tache 3 : nu36 par composante vs w_v = %.1f m/s, et nu38 ===' % WV)
for f in ('CERT_L2.jsonl', 'CERT_V1_158_161.jsonl'):
    for o in load(f):
        c = {r['j']: r for r in o['cert']}; a, b = c.get(36), c.get(38)
        if a is None: continue
        if f == 'CERT_L2.jsonl' and (a['nu_final'] or 0) <= TH: continue
        print('%s graine %d ok=%s hmin=%.1f | nu36 fin=%.2e  max|nu_v| 1re it=%.3f m/s (site %s) max|nu_r|=%.2f m | nu38 fin=%s  delta38 dv_site=%s dr=%s' % (
            f[:8], o['i'], o['ok'], o['hmin_cont_m'], a['nu_final'], a.get('nu_v_ms', np.nan), a.get('nu_v_site_ms'), a.get('nu_r_m', np.nan),
            None if b is None else '%.2e' % b['nu_final'], None if b is None else b['dv_site'], None if b is None else b['dr_site_m']))
