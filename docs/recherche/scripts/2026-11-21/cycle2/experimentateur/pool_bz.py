"""[Experimentateur c2] Filets selon la composante verticale du biais VRAI (bz, ug, rejouee du flux rn) dans chaque serie A'' (+ bras A)."""
import csv, json, numpy as np
from scipy.stats import fisher_exact
S = '/home/claude/enceladus-project/docs/recherche/scripts/'
eu = {json.loads(l)['i']: json.loads(l).get('eu_ug') for l in open(S + '2026-11-20/cycle3/experimentateur/fus/STRESS.jsonl')}
tot = np.zeros((2, 2), int)
for lab, sbug in [('L2', 100), ('S2', 100), ('P1', 30.6), ('P5', 30.6), ('E1', 30.6), ('E2', 30.6), ('STRESS', 30.6), ('A', 100)]:
    R = list(csv.DictReader(open(f'feat_{lab}.csv'))); y = np.array([r['filet'] == '1' for r in R]); bz = np.array([float(r['bz_ug']) for r in R])
    hi = bz > 50
    print(f'{lab:>6} sb={sbug:5.1f} ug : bz>50 : {y[hi].sum()}/{hi.sum()} ; bz<=50 : {y[~hi].sum()}/{(~hi).sum()} ; bz>0 : {y[bz>0].sum()}/{(bz>0).sum()} ; bz filets {[round(v) for v in bz[y]]}'
          + (f" ; eu filets {[round(eu[int(r['i'])]) for r in R if r['filet']=='1']}" if lab == 'STRESS' else ''))
    if lab not in ('A',): tot += [[y[hi].sum(), hi.sum() - y[hi].sum()], [y[~hi].sum(), (~hi).sum() - y[~hi].sum()]]
    if lab == 'L2': L2t = np.array([[y[hi].sum(), hi.sum() - y[hi].sum()], [y[~hi].sum(), (~hi).sum() - y[~hi].sum()]])
print('A\'\' toutes series : [[filet,non] bz>50 ; [filet,non] bz<=50] =', tot.tolist(), fisher_exact(tot))
o = tot - L2t; print('Hors confirmatoire (20 nov.) :', o.tolist(), fisher_exact(o))
