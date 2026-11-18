import json,numpy as np
from scipy.stats import t as T
D='/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/ingenieur/'
def prim(r):
    td=r['td']; return 'exc' not in r and bool(td['landed']) and abs(td['vz'])<=1.5 and td['vh']<=0.5 and r['hmin_cont_m']>10 and r['rh_map_m']<100 and r['fuel']<=274
O=[json.loads(l) for l in open(D+'ORACLE_930_959.jsonl')]
A={json.loads(l)['i']:json.loads(l) for l in open(D+'A/A_930_959.jsonl')}
# oracle structure
nd1fail=0; slopes=[]; zeromarg=[]; recov=[]
for r in O:
    ds=sorted((x['d'],x['P']) for x in r['runs'])
    fails=[d for d,p in ds if not p]
    succ=[d for d,p in ds if p]
    if r['d_oracle']%2==0 and r['d_oracle']>0: nd1fail+=1
    slopes.append((r['oracle']['fuel']-r['K']['fuel'])/max(r['d_oracle'],1e-9))
    recov.append(r['oracle']['marge_recov_s'])
    # nonmonotone within scanned
    if any(p for d,p in ds if d>min(fails or [1e9])): print('NONMONO',r['i'],ds)
print('oracle best even (d-1 failed):',nd1fail,'/30; d_oracle',sorted(r['d_oracle'] for r in O))
print('pente kg/s moy %.2f med %.2f min %.2f max %.2f'%(np.mean(slopes),np.median(slopes),min(slopes),max(slopes)))
print('marge reprise oracle',sorted(x for x in recov if x is not None)[:6], 'None:',sum(x is None for x in recov))
print('oracle hmin min',min(r['oracle']['hmin_cont_m'] for r in O),'rh_map max',max(r['oracle']['rh_map_m'] for r in O),'vz max',max(abs(r['oracle']['vz']) for r in O),'vh max',max(r['oracle']['vh'] for r in O))
print('K rh_map max',max(r['K']['rh_map_m'] for r in O),'K hmin min',min(r['K']['hmin_cont_m'] for r in O))
# failure modes at first fail
modes={}
for r in O:
    f=[x for x in r['runs'] if not x['P']]
    for x in f:
        key=('vz' if x['vz'] is None or x['vz']!=x['vz'] or abs(x['vz'])>1.5 else '')+('vh' if x['vh'] is None or x['vh']!=x['vh'] or x['vh']>0.5 else '')+('h' if x['hmin_cont_m']<=10 else '')+('rh' if x['rh_map_m']>=100 else '')+('fuel' if x['fuel']>274 else '')
        modes[key]=modes.get(key,0)+1
print('modes echec oracle',modes)
# paired correlation
ka=[r['K']['fuel']-A[r['i']]['fuel'] for r in O]; oa=[r['oracle']['fuel']-A[r['i']]['fuel'] for r in O]; ko=[r['oracle']['fuel']-r['K']['fuel'] for r in O]
print('check sum: KA %.2f = KO %.2f + OA %.2f'%(np.mean(ka),-np.mean(ko),np.mean(oa)))
print('corr(d_oracle, K-oracle)=%.2f'%np.corrcoef([r['d_oracle'] for r in O],ko)[0,1])
def ic(x):
    x=np.array(x);n=len(x);h=T.ppf(.95,n-1)*x.std(ddof=1)/np.sqrt(n);return '%.2f [%.2f;%.2f] n=%d'%(x.mean(),x.mean()-h,x.mean()+h,n)
print('A prim',sum(prim(a) for a in A.values()),'A fuel',ic([a['fuel'] for a in A.values()]))
K={r['i']:r['K']['fuel'] for r in O}
for th in ('0.86','0.87','0.89','0.90'):
    R=[json.loads(l) for l in open(D+'KT_%s_930_959.jsonl'%th)]
    p=[r for r in R if prim(r)]
    fl=[(r['i'],r['why']) for r in R if not prim(r)]
    cp=sum(r['td']['landed'] and abs(r['td']['vz'])<=1.5 and r['td']['vh']<=0.5 for r in R if 'exc' not in r)
    from scipy.stats import beta as B
    k=len(p);n=len(R)
    lo=B.ppf(0.05,k,n-k+1) if k>0 else 0
    print(th,'n',n,'prim',k,'CP90 lower %.3f'%lo,'fuel succ moy %.2f'%np.mean([r['fuel'] for r in p]),'tign %.1f'%np.mean([r['cfg']['t_ign_s'] for r in R]),'fails',fl,'Kfige paired',ic([r['fuel']-K[r['i']] for r in p]))
from scipy.stats import beta as B
print('CP90 lower 30/30 %.3f, 28/30 %.3f'%(B.ppf(0.05,30,1),B.ppf(0.05,28,3)))
