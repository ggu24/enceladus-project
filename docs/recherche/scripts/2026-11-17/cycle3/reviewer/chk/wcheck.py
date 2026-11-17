# Reviewer cycle 3 : poids de nu requis (exactitude l1 vs porte molle) avec les vraies matrices ZOH, compare a nu_weights (c=1.5)
import pickle, numpy as np, sys
sys.argv=['x']
import seq
A=seq.A; Sx=seq.Sx; C=seq.model.C
nom=pickle.load(open('nominal_NRHO_L2.pkl','rb')); t=np.asarray(nom['t'],float); X=nom['X']; W=nom['W']
print('t0,tN,N',t[0],t[-1],len(t)-1)
Ad,Bd,cd=A.zoh_holdT(t,X,W); N=len(t)-1
WG=0.1; Cb=np.zeros((6,6)); Cb[:3,:3]=C; Cb[3:,3:]=C
for j in (0,4,16,28,36,38):
  out=[]
  for k in range(j,N):
    Phi=np.eye(7)
    for q in range(k+1,N): Phi=Ad[q]@Phi
    M=(np.diag(1/Sx[:6])@Cb@Phi[:6,:]@np.diag(Sx))   # nu_k (normalise) -> ecart terminal normalise, repere site
    col=np.abs(M).sum(axis=0)        # gain l1 par composante de nu
    req=WG*col.max(); tau=t[-1]-t[k+1]; dbl=WG*(tau*0.1+1); given=max(1,1.5*dbl)
    out.append((k,tau,req,dbl,given))
  worst=max(out,key=lambda o:o[2]/o[4])
  print('j=%d  k=%d tau=%.0f  requis=%.2f  double-integ=%.2f  nu_weights=%.2f  ratio requis/donne=%.2f'%((j,)+worst[:4]+(worst[4],worst[2]/worst[4])))
  print('   max requis/double-integ sur k : %.3f'%max(o[2]/o[3] for o in out))
