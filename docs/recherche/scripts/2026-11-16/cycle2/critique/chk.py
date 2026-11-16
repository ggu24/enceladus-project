import json, numpy as np
from scipy.stats import binomtest, wilcoxon
S='/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/'
ld=lambda p:{d['i']:d for d in map(json.loads,open(S+p))}
V=ld('cycle1/reviewer/V1map_L2.jsonl'); B=ld('cycle2/reviewer/BS_L2.jsonl'); N=ld('cycle2/reviewer/N38_L2.jsonl'); P=ld('cycle2/theoricien/V1map_P3.jsonl')
def wil(k,n,z=1.96):
    p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return f'[{100*(c-h):.1f};{100*(c+h):.1f}]'
crit=lambda r:r['ok'] and r['hmin_cont_m']>10
cmap=lambda r:r['td']['landed'] and r['hmin_cont_m']>10 and abs(r['td']['vz'])<=1.5 and r['td']['vh']<=0.5 and r['rh_map_m']<100 and r['fuel']<=274
for nm,D in [('V1',V),('BS',B),('N38',N),('P3',P),('V1_40-59',{i:V[i] for i in P})]:
    ids=sorted(D);n=len(ids);h=np.array([D[i]['hmin_cont_m'] for i in ids]);f=np.array([D[i]['fuel'] for i in ids])
    k=sum(crit(D[i]) for i in ids);km=sum(cmap(D[i]) for i in ids)
    print(nm,f'n={n} ids {ids[0]}-{ids[-1]} dup={n!=len(set(ids))} crit {k} {wil(k,n)} carte {km} {wil(km,n)} hmin min {h.min():.2f} p5 {np.percentile(h,5):.2f} <=10 {[i for i in ids if D[i]["hmin_cont_m"]<=10]} fuel med/p95/max {np.median(f):.1f}/{np.percentile(f,95):.1f}/{f.max():.1f} crash {[i for i in ids if D[i]["hmin_cont_m"]<=0 or not D[i]["td"]["landed"]]} fails {[(i,D[i]["why"]) for i in ids if not crit(D[i])]}')
def pair(A,Bd,lab,fn=crit):
    c=sorted(set(A)&set(Bd));g=[i for i in c if fn(Bd[i]) and not fn(A[i])];l=[i for i in c if fn(A[i]) and not fn(Bd[i])]
    p=binomtest(len(g),len(g)+len(l),.5).pvalue if g or l else 1
    dh=np.array([Bd[i]['hmin_cont_m']-A[i]['hmin_cont_m'] for i in c]); w=wilcoxon(dh).pvalue
    df=np.array([Bd[i]['fuel']-A[i]['fuel'] for i in c])
    print(lab,f'n={len(c)} gagne {g} perd {l} McNemar p={p:.4f} | Wilcoxon dh p={w:.2e} med dh {np.median(dh):+.2f} | dfuel moy {df.mean():+.2f} IC [{df.mean()-1.96*df.std(ddof=1)/np.sqrt(len(c)):+.2f};{df.mean()+1.96*df.std(ddof=1)/np.sqrt(len(c)):+.2f}]')
pair(V,B,'BS vs V1');pair(V,B,'BS vs V1 carte',cmap);pair(V,N,'N38 vs V1');pair(V,N,'N38 vs V1 carte',cmap);pair(B,N,'N38 vs BS');pair(V,P,'P3 vs L2');pair(V,P,'P3 vs L2 carte',cmap)
# sensibilite du seuil
for th in [0,5,10,20,30]:
    c=sorted(V); g=sum((B[i]['hmin_cont_m']>th)and not(V[i]['hmin_cont_m']>th) for i in c); l=sum((V[i]['hmin_cont_m']>th)and not(B[i]['hmin_cont_m']>th) for i in c)
    print('seuil',th,'BS gagne',g,'perd',l,'p',round(binomtest(g,g+l,.5).pvalue,4) if g+l else 1)
print('P3 fuel sorted top5',sorted(round(P[i]['fuel'],1) for i in P)[-5:],'fuel_brk max',max(P[i]['fuel_brk'] for i in P))
print('P3 fuel - fuel_plan0 med', np.median([P[i]['fuel']-P[i]['fuel_plan0'] for i in P]), 'L2', np.median([V[i]['fuel']-V[i]['fuel_plan0'] for i in P]))
print('P3 margin 274-max',274-max(P[i]['fuel'] for i in P),'std',np.std([P[i]['fuel'] for i in P],ddof=1),'mean',np.mean([P[i]['fuel'] for i in P]))
print('nu36 counts', {nm:sum(any((t['nu'] is None or t['nu']>1e-3) and t['j']==36 for t in D[i]['trace']) for i in D) for nm,D in [('V1',V),('BS',B),('N38',N)]})
print('N38 crash details',[(i,N[i]['hmin_cont_m'],N[i]['fuel'],N[i]['why']) for i in N if N[i]['hmin_cont_m']<=0])
