# Theoricien c2 : test de la prediction du corollaire B / prop. C sur les tirages R1 deja faits (A', delta=2 %) :
# groupe 1 = dhat deja non nul au plan j=4 (estime pendant la 1re poussee, remodelage du balistique possible) ; groupe 0 = dhat=0 a j=4.
import json, numpy as np, sys
f=sys.argv[1]; G={0:[],1:[]}
for l in open(f):
    d=json.loads(l); g=int(d['dh_plan'][0][0]==4 and d['dh_plan'][0][1]>0); G[g].append(d)
for g in (1,0):
    L=G[g]
    if not L: continue
    nu=np.array([d['nu_max'] for d in L]); ok=sum(d['ok'] for d in L); fb=sum(bool(d.get('fb38')) for d in L)
    print('groupe %d (dhat(j=4)%s0) : n=%d ok(site, champ ok)=%d filet=%d nu_max med %.1e max %.1e graines %s'%(g,'>' if g else '=',len(L),ok,fb,np.median(nu),nu.max(),[d['i'] for d in L]))
