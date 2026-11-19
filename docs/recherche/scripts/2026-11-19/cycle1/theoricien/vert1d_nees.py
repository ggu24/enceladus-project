"""NEES vertical (4 etats) du a abias=5 + asc=0.01, sans bruit (critique P5)."""
import numpy as np, vert1d as V
P=np.diag([V.SER**2,V.SEV**2,V.SB**2,V.EBSZ**2]); e=np.zeros(4)
for j in range(V.N):
    if j>0:
        Hs=[];Rs=[];bs=[];hj=V.h(j)
        if hj<20e3: sa=1+0.01*hj; Hs.append([1,0,0,0]);Rs.append(sa**2);bs.append(5+0.01*hj)
        if hj<30e3: st=max(20,0.005*hj); Hs.append([1,0,0,1]);Rs.append(st**2);bs.append(0)
        if Hs:
            H=np.array(Hs,float);R=np.diag(Rs);K=P@H.T@np.linalg.inv(H@P@H.T+R);e=e+K@(np.array(bs)-H@e);I=np.eye(4)-K@H;P=I@P@I.T+K@R@K.T
    e=V.Phi@e;P=V.Phi@P@V.Phi.T+V.Qd
print('e porte [z,vz,bacc,bcz]',e.round(4)); print('NEES biais seul (4 etats)', round(float(e@np.linalg.solve(P,e)),1),' + attendu 4 -> ~',round(float(e@np.linalg.solve(P,e))+4,1))
print('erreur z+bcz =',round(e[0]+e[3],2),'sigma(z+bcz)=',round(float(np.sqrt(P[0,0]+P[3,3]+2*P[0,3])),2), ' sigma bcz', round(float(np.sqrt(P[3,3])),2))
