import json, numpy as np
from scipy.stats import beta
def cp(k,n): return (beta.ppf(0.05,k,n-k+1) if k>0 else 0.0, beta.ppf(0.95,k+1,n-k) if k<n else 1.0)
R=json.load(open('CERT_NPZ.json'))
for dd,f in (('0','CERT_A2P_d0.jsonl'),('2','CERT_A2P_d2.jsonl')):
    for l in open('/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/theoricien/work/'+f):
        o=json.loads(l)
        for r in o['cert']:
            if r['j']>=28: R.append(dict(d=dd,i=o['i'],j=r['j'],mode=r.get('mode','rti'),m=r['m'],C=r['C'],rho=r['rho']))
for dd,lab in (('0','delta=0'),('2','delta=2 %')):
    print('==',lab)
    tk=tn=tc=0; ns=0
    for j in (28,32,36,38):
        rr=[r for r in R if r['d']==dd and r['j']==j and r['mode']!='scvx' and r.get('m') is not None]
        sc=sum(1 for r in R if r['d']==dd and r['j']==j and (r['mode']=='scvx' or r.get('m') is None)); ns+=sc
        k=sum(r['m']<=r['rho']+1e-12 for r in rr); c=sum(r['C']=='optimal' for r in rr); n=len(rr)
        lo,hi=cp(k,n); print(' j=%d  test L %d/%d = %.1f %% [%.1f ; %.1f]  C exact %d/%d  (scvx/sans m : %d)  m med %.4f  rho med %.4f'%(j,k,n,100*k/n,100*lo,100*hi,c,n,sc,np.median([r['m'] for r in rr]),np.median([r['rho'] for r in rr])))
        tk+=k; tn+=n; tc+=c
    lo,hi=cp(tk,tn); print(' 28-38 : test L %d/%d = %.1f %% [%.1f ; %.1f] ; C exact %d/%d = %.1f %% ; exclus %d'%(tk,tn,100*tk/tn,100*lo,100*hi,tc,tn,100*tc/tn,ns))
# m apparie d0 vs d2
A={(r['i'],r['j']):r['m'] for r in R if r['d']=='0' and r.get('m') is not None}; B={(r['i'],r['j']):r['m'] for r in R if r['d']=='2' and r.get('m') is not None}
dif=[abs(A[k]-B[k]) for k in A if k in B]; print('|m(d2)-m(d0)| apparie : n=%d med %.1e  p90 %.1e max %.1e'%(len(dif),np.median(dif),np.percentile(dif,90),max(dif)))
