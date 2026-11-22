"""Analyse du run d'instrumentation (champ 'tinstr' ecrit par code_instr, tinstr=1). Temps MURAUX sur 1 coeur (l'autre au repos).
Usage : python3 -I ana_temps.py <TI_A3.jsonl> [--test]
Sorties : par replanification (toutes graines confondues) mediane / p95 / p99 / max de trep_s (iterations RTI/SCvx + nurel) et de trep_g_s (garde-fou compris) ;
allumage t_ign_s (SCvx it0 + garde-fou) ; temps contre k ; pire appel (graine, noeud) ; taille du sous-probleme canonicalise (variables, contraintes, cones)."""
import json, sys
import numpy as np
R = [json.loads(l) for l in open(sys.argv[1])]; R = [r for r in R if 'tinstr' in r]
if '--test' in sys.argv: print('DONNEES FACTICES')
q = lambda a, p: float(np.percentile(a, p))
def row(nm, a):
    a = np.asarray(a, float); print('  %-42s n=%4d  med %.3f  p95 %.3f  p99 %.3f  max %.3f s' % (nm, len(a), np.median(a), q(a, 95), q(a, 99), a.max()))
tr = [x for r in R for x in r['tinstr']['trep_s']]; tg = [(r['i'], j, x) for r in R for j, x in r['tinstr']['trep_g_s']]
print('%d tirages instrumentes, %d replanifications' % (len(R), len(tr)))
row('replanification (sans garde-fou)', tr); row('replanification (garde-fou compris)', [x for _, _, x in tg]); row('allumage (SCvx it0 + garde-fou)', [r['tinstr']['t_ign_s'] for r in R])
w = max(tg, key=lambda e: e[2]); print('  pire replanification : graine %d noeud %d : %.3f s' % w)
wi = max(R, key=lambda r: r['tinstr']['t_ign_s']); print('  pire allumage : graine %d : %.3f s (it0 = %s)' % (wi['i'], wi['tinstr']['t_ign_s'], wi['tinstr']['it0']))
ks = [(k, x) for r in R if r['tinstr'].get('k') for k, x in zip(r['tinstr']['k'], r['tinstr']['trep_s'])]
if ks:
    for k in sorted(set(k for k, _ in ks)):
        xs = [x for kk, x in ks if kk == k]; print('    k=%2d : n=%3d  med %.3f  max %.3f s  (par sous-probleme %.3f s)' % (k, len(xs), np.median(xs), max(xs), np.median(xs) / k))
    k_, x_ = np.array(ks, float).T; a, b = np.polyfit(k_, x_, 1); print('  regression t = %.3f + %.3f k (s)' % (b, a))
sz = [r['tinstr']['sz'] for r in R if r['tinstr'].get('sz')]
if sz: print('  taille du 1er sous-probleme (N=%d) apres canonicalisation CVXPY : %s ; size_metrics %s ; canonicalisation seule %.3f s' % (sz[0]['N_sub'], {k: sz[0][k] for k in ('n_var', 'n_con', 'nnz_A', 'n_eq', 'n_lin', 'n_soc', 'soc_sizes')}, sz[0]['size_metrics'], np.median([s['t_canon_s'] for s in sz])))
print('  garde-fou declenche (n_bad>0) : %d tirages' % sum(1 for r in R if r['tinstr'].get('guard_bad', 0) > 0))
