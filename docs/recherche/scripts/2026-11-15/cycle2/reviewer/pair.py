import json,sys
from scipy.stats import binomtest
S='/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/reviewer/'
A={json.loads(l)['i']:json.loads(l)['ok'] for l in open(S+sys.argv[1])}
B={json.loads(l)['i']:json.loads(l)['ok'] for l in open(S+sys.argv[2])}
c=[i for i in A if i in B]; b=sum(A[i] and not B[i] for i in c); d=sum(B[i] and not A[i] for i in c)
print(sys.argv[1],sum(A[i] for i in c),'/',len(c),'vs',sys.argv[2],sum(B[i] for i in c),'; A ok/B ko',b,'; B ok/A ko',d,'; p=%.4f'%(binomtest(min(b,d),b+d,.5).pvalue if b+d else 1))
