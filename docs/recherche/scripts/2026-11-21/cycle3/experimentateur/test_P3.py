"""Test hors echantillon P3 selon PLAN_TEST_P3.md (sha b9a329e2...)."""
import csv, numpy as np
from scipy.stats import fisher_exact, mannwhitneyu
R = list(csv.DictReader(open('feat_P3.csv'))); f = lambda r, k: float(r[k]) if r.get(k) not in (None, '', 'nan') else np.nan
y = np.array([r['filet'] == '1' for r in R]); ok = np.array([r['ok'] == '1' for r in R])
bz = np.array([f(r, 'bz_ug') for r in R]); e16 = np.array([f(r, 'dhp_err_16') for r in R])
n24 = np.array([f(r, 'nu_24') for r in R]); n28 = np.array([f(r, 'nu_28') for r in R])
print(f'n={len(R)} filets={y.sum()} echecs(ok=0 parmi filets)={(y & ~ok).sum()}')
for nm, x in [('P-a bz>0', bz > 0), ('P-b bz>50', bz > 50), ('P-c e16<-0.004', e16 < -0.004), ('P-d nu24&nu28>1e-3', (n24 > 1e-3) & (n28 > 1e-3))]:
    t = [[int((x & y).sum()), int((x & ~y).sum())], [int((~x & y).sum()), int((~x & ~y).sum())]]
    print(f'{nm:>20} : avec {t[0][0]}/{x.sum()} ; sans {t[1][0]}/{(~x).sum()} ; Fisher unilateral p = {fisher_exact(t, alternative="greater")[1]:.2e}')
print('MW bz (filets >) p = %.2e ; MW e16 (filets <) p = %.2e' % (mannwhitneyu(bz[y], bz[~y], alternative='greater')[1], mannwhitneyu(e16[y], e16[~y], alternative='less')[1]))
print('forme forte : filets avec bz>0 = %d/%d' % ((bz[y] > 0).sum(), y.sum()))
print('filets : i, delta, bz, bh, e16, nu24, nu28, ok')
for r in R:
    if r['filet'] == '1': print(' ', r['i'], r['delta'], round(f(r, 'bz_ug')), round(f(r, 'bh_ug')), '%.4f' % f(r, 'dhp_err_16'), '%.1e %.1e' % (f(r, 'nu_24'), f(r, 'nu_28')), r['ok'])
