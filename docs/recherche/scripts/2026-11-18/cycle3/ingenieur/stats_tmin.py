"""[Ingenieur c3] stats exploratoires : definitions de stats_k.py (cycle1/experimentateur), SANS le cumul confirmatoire.
python stats_tmin.py X.jsonl [REF.jsonl]  -> resume X ; si REF : appariement (X joue 'A', REF joue 'K' : ecart d'ergols = REF - X)."""
import sys, json, numpy as np
sys.path.insert(0, '/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/experimentateur')
import stats_k as S
X, d = S.load(sys.argv[1]); print('[contig]', S.contig(X, d, 960)); S.summ(sys.argv[1].split('/')[-1], X)
rs = [X[i] for i in sorted(X)]
if rs and 'gap_exec_max' in rs[0]:
    ge = [r['gap_exec_max'] for r in rs]; gp = [r['gap_plan_max'] for r in rs]; th = [r['thr_exec_min'] for r in rs]
    print('   relaxation : max_j (sigma-||T||)/T_max sur commandes EXECUTEES = %.2e (n_exec_gap>1e-3 total %d) ; max sur tous les sous-problemes resolus = %.3f ; ||T||/T_max execute min %.4f'
          % (max(ge), sum(r['n_exec_gap'] for r in rs), max(gp), min(th)))
    print('   nu_max : mediane %.1e max %.1e ; n>1e-6 : %d' % (np.median([r['nu_max'] for r in rs]), max(r['nu_max'] for r in rs), sum(r['nu_max'] > 1e-6 for r in rs)))
if len(sys.argv) > 2:
    R, dr = S.load(sys.argv[2]); print('[contig REF]', S.contig(R, dr, 960)); S.summ('REF ' + sys.argv[2].split('/')[-1], R); S.paired(X, R)
