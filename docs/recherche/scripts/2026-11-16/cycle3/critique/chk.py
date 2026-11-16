import json,sys,numpy as np
from scipy.stats import beta as B, binom
def L(p):
    D={}
    for l in open(p):
        r=json.loads(l)
        if r['i'] in D: print('DUP',p,r['i'])
        D[r['i']]=r
    return D
R='/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/'
S=L(R+'cycle3/reviewer/BS3_L2.jsonl');V=L(R+'cycle3/reviewer/V13_L2.jsonl')
ids=sorted(set(S)&set(V));print(len(S),len(V),len(ids),ids[0],ids[-1], set(range(120,190))==set(ids))
# pairing of exogenous draws
for k in ['d0_r_m','d0_v_ms','bmap_h_m','bmap_z_m']:
    print(k,'max|diff|',max(abs(S[i][k]-V[i][k]) for i in ids))
def wil(k,n,z=1.959964):
    p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return round(100*(c-h),1),round(100*(c+h),1)
def cpu(k,n,c=.9): return 1 if k==n else B.ppf(c,k+1,n-k)
def cpl(k,n,c=.9): return 0 if k==0 else B.ppf(1-c,k,n-k+1)
def mcn(b,c):
    m=b+c
    return 1.0 if m==0 else min(1,2*binom.cdf(min(b,c),m,.5))
def okm(r):
    t=r['td'];return t['landed'] and r['hmin_cont_m']>0 and abs(t['vz'])<=1.5 and t['vh']<=.5 and r['rh_map_m']<100 and r['fuel']<=274
def n36(r):
    for t in r.get('trace',[]):
        if t['j']==36: return (t['nu'] if t['nu'] is not None else 1)>1e-3
    return False
def n38(r):
    for t in r.get('trace',[]):
        if t['j']==38: return (t['nu'] if t['nu'] is not None else 1)>1e-3
    return False
for nm,D in (('BS',S),('V1',V)):
    n=len(ids);kt=sum(D[i]['ok'] and D[i]['hmin_cont_m']>10 for i in ids);km=sum(okm(D[i]) and D[i]['hmin_cont_m']>10 for i in ids)
    kl=sum(D[i]['hmin_cont_m']<10 for i in ids);cr=[i for i in ids if (not D[i]['td']['landed']) or D[i]['hmin_cont_m']<=0]
    h=[D[i]['hmin_cont_m'] for i in ids];f=[D[i]['fuel'] for i in ids]
    print(nm,'vrai',kt,wil(kt,n),round(100*cpl(kt,n),1),'carte',km,wil(km,n),round(100*cpl(km,n),1),'h<10',kl,round(100*cpu(kl,n),2),'crash',cr,'hmin',round(min(h),2),'n36',sum(n36(D[i]) for i in ids),'n38',[i for i in ids if n38(D[i])],'fuel med/max',round(np.median(f),1),round(max(f),1))
    print('  rh_map>100 or other map fails', [(i,round(D[i]['rh_map_m'],1),D[i]['td']['rh']) for i in ids if not okm(D[i])])
    print('  ok but hmin<=10', [i for i in ids if D[i]['ok'] and D[i]['hmin_cont_m']<=10])
b=sum(n36(S[i]) and not n36(V[i]) for i in ids);c=sum(n36(V[i]) and not n36(S[i]) for i in ids);print('n36 disc',c,b,mcn(b,c))
print('n36 BS ids',[i for i in ids if n36(S[i])],'V1 ids',[i for i in ids if n36(V[i])])
print('V1 n36&n38',[i for i in ids if n36(V[i]) and n38(V[i])],'V1 n38 only',[i for i in ids if n38(V[i]) and not n36(V[i])])
for i in [i for i in ids if n36(V[i])]:
    tr={t['j']:t for t in V[i]['trace']}
    print(i,'V1 nu36 %.1e nu38 %s hmin %.1f'%(tr[36]['nu'] or 1, ('%.1e'%tr[38]['nu']) if 38 in tr and tr[38]['nu'] is not None else tr.get(38,{}).get('nu'),V[i]['hmin_cont_m']), 'evz36',tr[36].get('evz'),'ez36',tr[36].get('ez_m'))
d=np.array([S[i]['fuel']-V[i]['fuel'] for i in ids]);print('dfuel',d.mean(),d.std(ddof=1)/np.sqrt(len(d)))
# exact p if all discordant crashes 2/0
print('p 2/0',mcn(0,2),'p 5/0',mcn(0,5),'p 12/0',mcn(0,12))
# H&B
for n in (230,):print('230 zero: R90',(0.1)**(1/230))
import math;print('n0 for 99%@90',math.ceil(math.log(.1)/math.log(.99)),'n for 99%@95',math.ceil(math.log(.05)/math.log(.99)), 'n 1 fail 99/90', next(n for n in range(200,600) if B.ppf(.1,n-1,2)>=.99))
