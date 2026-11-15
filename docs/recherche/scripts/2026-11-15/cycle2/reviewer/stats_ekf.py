"""Stats du MC EKF (E_main.jsonl) : Wilson, appariement avec TR_main.jsonl (McNemar exact), NEES moyen par noeud, echecs."""
import json, sys, numpy as np
from scipy.stats import chi2, binomtest
S = '/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/reviewer/'
E = [json.loads(l) for l in open(S + (sys.argv[1] if len(sys.argv) > 1 else 'E_main.jsonl'))]
T = {}
for l in open('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-14/cycle4/reviewer/TR_main.jsonl'):
    r = json.loads(l); T[r['i']] = r


def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(100 * (c - h), 1), round(100 * (c + h), 1)


n = len(E); k = sum(r['ok'] for r in E)
print(f'EKF : {k}/{n} = {100*k/n:.1f} %, Wilson 95 % {wilson(k, n)}')
f = np.array([r['fuel'] for r in E]); print('ergols kg : med %.1f p99 %.1f max %.1f' % (np.median(f), np.percentile(f, 99), f.max()))
g = np.array([r['gate_err_m'] for r in E]); print('erreur porte m : med %.1f p95 %.1f max %.1f' % (np.median(g), np.percentile(g, 95), g.max()))
ng = np.array([r['nav_gate']['r_m'] for r in E]); print('erreur nav a la porte m (3D) : med %.1f p95 %.1f max %.1f ; sigma filtre (3D) med %.1f' % (np.median(ng), np.percentile(ng, 95), ng.max(), np.median([r['nav_gate']['sig_r_m'] for r in E])))
ei = np.array([r['e_ign_r_m'] for r in E]); print('erreur nav allumage m (3D) : med %.0f max %.0f' % (np.median(ei), ei.max()))
print('innov max : med %.3f max %.3f' % (np.median([r['innov_max'] for r in E]), max(r['innov_max'] for r in E)))
vz = np.array([abs(r['td']['vz']) for r in E if r['td']['landed']]); print('|vz| contact : med %.2f max %.2f' % (np.median(vz), vz.max()))
# NEES
L9 = min(len(r['nees9']) for r in E); N9 = np.array([r['nees9'][:L9] for r in E]); N6 = np.array([r['nees6'][:L9] for r in E])
lo9, hi9 = chi2.ppf(0.025, 9 * n) / n, chi2.ppf(0.975, 9 * n) / n; lo6, hi6 = chi2.ppf(0.025, 6 * n) / n, chi2.ppf(0.975, 6 * n) / n
m9 = N9.mean(0); m6 = N6.mean(0)
print(f'NEES9 moyen (attendu 9, bande 95 % [{lo9:.2f}, {hi9:.2f}]) : global {m9.mean():.2f} ; noeuds hors bande : {int(((m9<lo9)|(m9>hi9)).sum())}/{L9}')
print(f'NEES6 moyen (attendu 6, bande [{lo6:.2f}, {hi6:.2f}]) : global {m6.mean():.2f} ; hors bande : {int(((m6<lo6)|(m6>hi6)).sum())}/{L9}')
print('NEES9 par noeud :', ' '.join(f'{v:.1f}' for v in m9))
# appariement
P = [(T[r['i']]['ok'], r['ok']) for r in E if r['i'] in T]
b = sum(1 for a, c in P if a and not c); c_ = sum(1 for a, c in P if c and not a)
print(f'apparies : {len(P)} ; GM ok {sum(a for a,_ in P)} ; EKF ok {sum(c for _,c in P)} ; GM ok/EKF ko {b} ; GM ko/EKF ok {c_} ; McNemar p = {binomtest(min(b,c_), b+c_, 0.5).pvalue if b+c_ else 1:.3f}')
for r in E:
    if not r['ok']:
        print('ECHEC', r['i'], r['why'], 'porte', r['gate_err_m'], 'nav_porte', r['nav_gate'], 'innov', r['innov_max'], 'nu', round(r['nu_max'], 4), 'hmin', r['hmin_cont_m'], 'td', r['td'])
        for t in r.get('trace', []): print('   ', t)
for i in (55, 67):
    for r in E:
        if r['i'] == i: print('graine', i, 'EKF ok', r['ok'], 'porte', r['gate_err_m'], 'innov', r['innov_max'])
