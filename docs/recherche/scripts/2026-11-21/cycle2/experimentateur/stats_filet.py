"""[Experimentateur c2] Tests simples filet / non-filet (L2 A'') : regressions logistiques 1-2 variables, Fisher entre series, recoupement bras A."""
import csv, numpy as np
from scipy.stats import fisher_exact, mannwhitneyu
from scipy.optimize import minimize
def L(lab): return list(csv.DictReader(open(f'feat_{lab}.csv')))
def g(R,k): return np.array([float(r[k]) if r.get(k) not in (None,'','nan') else np.nan for r in R])
R = L('L2'); y = g(R,'filet')
def logit(X, y):
    X = np.c_[np.ones(len(y)), X]; mu, sd = X[:,1:].mean(0), X[:,1:].std(0); Z = X.copy(); Z[:,1:] = (X[:,1:]-mu)/sd
    nll = lambda b: np.sum(np.logaddexp(0, Z@b) - y*(Z@b))
    r = minimize(nll, np.zeros(Z.shape[1]), method='BFGS'); H = r.hess_inv; se = np.sqrt(np.diag(H))
    ll0 = -nll(np.r_[np.log(y.mean()/(1-y.mean())), np.zeros(Z.shape[1]-1)])
    return r.x, se, -r.fun, ll0
print('== Regressions logistiques (variables standardisees ; coef/se ; LR = 2(ll-ll0)) ; 9 evenements : a lire comme descriptif')
for ks in (['bz_ug'], ['b_ug'], ['absdelta'], ['delta'], ['dhp_err_16'], ['dhp_err_20'], ['bz_ug','absdelta'], ['bz_ug','dhp_err_20'], ['dhp_err_20','absdelta'], ['bh_ug','bz_ug'], ['e_ign_v'], ['d0_v_ms']):
    X = np.c_[[g(R,k) for k in ks]].T; b, se, ll, ll0 = logit(X, y)
    print(f"{'+'.join(ks):>24} : " + ' '.join(f'{k}={b[i+1]:+.2f}({se[i+1]:.2f})' for i,k in enumerate(ks)) + f'  LR={2*(ll-ll0):.1f}')
print('== MW |delta| (L2) :', mannwhitneyu(g(R,'absdelta')[y==1], g(R,'absdelta')[y==0]))
d = g(R,'delta'); print('filets par strate |delta| : <0.5%% %d/%d ; >=0.5%% %d/%d' % (y[np.abs(d)<0.005].sum(), (np.abs(d)<0.005).sum(), y[np.abs(d)>=0.005].sum(), (np.abs(d)>=0.005).sum()))
print('filets par signe : delta>0 %d/%d ; delta<0 %d/%d' % (y[d>0].sum(), (d>0).sum(), y[d<0].sum(), (d<0).sum()))
bz = g(R,'bz_ug')
for th in (0, 50, 100):
    print(f'bz>{th} : {int(y[bz>th].sum())}/{(bz>th).sum()} ; bz<={th} : {int(y[bz<=th].sum())}/{(bz<=th).sum()}', fisher_exact([[y[bz>th].sum(), (bz>th).sum()-y[bz>th].sum()],[y[bz<=th].sum(), (bz<=th).sum()-y[bz<=th].sum()]]))
print('== Fisher entre series (filets / n)')
ser = {k: (int(np.nansum(g(L(k),'filet'))), len(L(k))) for k in ['L2','S2','P1','P5','E1','E2','STRESS']}
print(ser)
sb31 = [ser[k] for k in ['P1','P5','E1','E2']]; f31 = sum(a for a,_ in sb31); n31 = sum(b for _,b in sb31)
for nm, (a, n) in [('S2 (100 ug, delta=0, dmf=0)', ser['S2']), ('sb31 A\'\' delta!=0 (P1+P5+E1+E2)', (f31, n31)), ('S2 + sb31', (ser['S2'][0]+f31, ser['S2'][1]+n31))]:
    print(f'L2 9/102 vs {nm} {a}/{n} :', fisher_exact([[9, 93], [a, n-a]]))
A = {int(r['i']): r for r in L('A')}; LL = {int(r['i']): r for r in R}
FL = [i for i in LL if LL[i]['filet']=='1']
print('== Bras A sur les graines filet de A\'\' :', [(i, 'filetA' if A[i]['filet']=='1' else '-', A[i]['ok']) for i in FL if i in A])
FA_B = [i for i in A if A[i]['filet']=='1' and abs(float(A[i]['delta']))<0.005]
print('Bras A filets a |delta|<0.5% :', [(i, A[i]['delta'], round(float(A[i]['bz_ug'])), 'filetA2' if LL[i]['filet']=='1' else '-') for i in FA_B])
both = [i for i in A if i in LL]; a2 = np.array([LL[i]['filet']=='1' for i in both]); aa = np.array([A[i]['filet']=='1' for i in both])
print('table A2 filet x A filet (1100-1199):', [[int((a2&aa).sum()), int((a2&~aa).sum())],[int((~a2&aa).sum()), int((~a2&~aa).sum())]])
for lab in ['S2','STRESS','P1']:
    S = L(lab); print(lab, 'filets/nu28>1e-3 :', [(r['i'], r['filet'], r['nu_28'][:7], r['dhp_err_16'][:7], round(float(r['bz_ug']))) for r in S if r['filet']=='1' or float(r['nu_28'] or 0) > 1e-3])
