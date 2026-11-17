"""Analyse tache (d) : classement artefact / vraie infaisabilite, reproduction, McNemar exact."""
import json, sys
from math import comb
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-16/cycle3/reviewer/'
C2 = '/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/theoricien/CERT_V1_158_161.jsonl'
D = sys.argv[1]
ref = {f: {json.loads(l)['i']: json.loads(l) for l in open(R + f)} for f in ['V13_L2.jsonl', 'BS3_L2.jsonl']}
def load(p): return {json.loads(l)['i']: json.loads(l) for l in open(p)}
cert = {'V13_L2.jsonl': {**load(C2), **load(D + '/CERT_V116.jsonl')}, 'BS3_L2.jsonl': load(D + '/CERT_BS16.jsonl')}
def nu36(d): return [t['nu'] for t in d['trace'] if t['j'] == 36][0]
cls = {}
for f in ref:
    print('==', f)
    hi = sorted(i for i, d in ref[f].items() if nu36(d) > 1e-3)
    for i in hi:
        c = cert[f][i]; r = ref[f][i]; j36 = [x for x in c['cert'] if x['j'] == 36][0]; j38 = [x for x in c['cert'] if x['j'] == 38][0]
        rep = abs(c['fuel'] - r['fuel']) < 0.011 and abs(c['hmin_cont_m'] - r['hmin_cont_m']) < 0.011
        art = j36['E'] in ('optimal', 'optimal_inaccurate')
        cls[(f, i)] = 'artefact' if art else 'vraie'
        print('%3d ok=%s fuel %.2f/%.2f hmin %.2f/%.2f repro=%s | nu36 trace %.2e cert %.2e nu_v_site %s | E36=%s C36=%s m36=%s rho36=%.4f | E38=%s nu38=%.1e -> %s' % (
            i, r['ok'], c['fuel'], r['fuel'], c['hmin_cont_m'], r['hmin_cont_m'], rep, nu36(r), j36['nu_final'], j36.get('nu_v_site_ms'), j36['E'], j36['C'],
            None if j36['m'] is None else round(j36['m'], 4), j36['rho'], j38['E'], j38['nu_final'], cls[(f, i)]))
seeds = sorted(set(ref['V13_L2.jsonl']) & set(ref['BS3_L2.jsonl']))
def tru(f, i): return cls.get((f, i)) == 'vraie'
def arti(f, i): return cls.get((f, i)) == 'artefact'
for name, fn in [('vraie infaisabilite (E36 infaisable)', tru), ('artefact (nu36>1e-3, E36 faisable)', arti), ('nu36>1e-3 brut', lambda f, i: (f, i) in cls)]:
    a = [i for i in seeds if fn('V13_L2.jsonl', i)]; b = [i for i in seeds if fn('BS3_L2.jsonl', i)]
    n10 = len([i for i in seeds if fn('V13_L2.jsonl', i) and not fn('BS3_L2.jsonl', i)]); n01 = len([i for i in seeds if fn('BS3_L2.jsonl', i) and not fn('V13_L2.jsonl', i)])
    n = n10 + n01; k = min(n10, n01)
    p1 = sum(comb(n, x) for x in range(0, k + 1)) / 2 ** n if n else 1.0
    print('%s : V1 %d/%d %s ; V1+beta* %d/%d %s ; discordants V1 seul %d, beta* seul %d ; McNemar exact unilateral p=%.4f, bilateral p=%.4f' % (name, len(a), len(seeds), a, len(b), len(seeds), b, n10, n01, p1, min(1, 2 * p1)))
