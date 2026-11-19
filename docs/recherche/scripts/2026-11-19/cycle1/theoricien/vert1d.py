"""Theoricien 19 nov. cycle 1 : filtre lineaire 1-D vertical (sous-bloc z de l'EKF 12 etats de mc_final.py).
Etats e=[z, vz, b_acc_z, b_carte_z] ; mesures aux noeuds j=1..39 (pas 45 s) : altimetre (h<20 km, sigma 1+0.01h), TRN-z (h<30 km, sigma max(20,0.005h)),
porte au noeud 40. Reponse moyenne (lineaire, gains independants du biais) de l'erreur d'estime e = estime - vrai a :
 (i) biais d'altimetre b_a ; (ii) facteur d'echelle s (biais = s*h) ; (iii) acceleration non modelisee a_u (deficit de poussee vu ou non par l'IMU).
Parametres = defauts de run_nav.sh (htrn=30, ptrn=0.005) et de mc_final.py (halt=20, palt=0.01, qa, qb, qm, sb, ebsz=60, ser0n, sev0n)."""
import numpy as np, sys
from scipy.linalg import expm
dt=45.0; N=40; MU=7.211e9; R=252.1e3
# profil h(j) : trace graine 960 cas iv (NAV_iv.jsonl, trace) aux noeuds 4..38 ; porte 50 m ; j=0 extrapole
jj=np.array([4,8,12,16,20,24,28,32,36,38,40]); hh=np.array([26432.2,16736.6,10499.1,6997.3,5078.6,3875.3,2831.8,1744.9,664.1,259.7,50.0])
def h(j):
    j=np.clip(j,0,40)
    if j<4: return hh[0]*(hh[0]/hh[1])**((4-j)/4)
    return float(np.interp(j,jj,hh))
QA,QB,QM,SB,EBSZ,SER,SEV=2.5e-7,1e-12,1e-6,3e-4,60.0,491.1,0.2291
Gzz=2*MU/R**3
F=np.zeros((4,4)); F[0,1]=1; F[1,0]=Gzz; F[1,2]=-1
Phi=expm(F*dt)
n=4; Qc=np.diag([0,QA,QB,QM]); Mv=np.zeros((8,8)); Mv[:4,:4]=-F; Mv[:4,4:]=Qc; Mv[4:,4:]=F.T
E=expm(Mv*dt); Qd=E[4:,4:].T@E[:4,4:]
Gam=np.array([0.5*dt**2,dt,0,0])
def run(ba=0.0,s=0.0,au=lambda j:0.0,palt=0.01,halt=20e3,trn=True,lose_alt_below=None):
    P=np.diag([SER**2,SEV**2,SB**2,EBSZ**2]); e=np.zeros(4); out=[]
    for j in range(N):
        if j>0:
            Hs=[];Rs=[];bs=[]
            hj=h(j)
            if hj<halt and not (lose_alt_below is not None and hj<lose_alt_below):
                sa=1+palt*hj; Hs.append([1,0,0,0]); Rs.append(sa**2); bs.append(ba+s*hj)
            if trn and hj<30e3:
                st=max(20,0.005*hj); Hs.append([1,0,0,1]); Rs.append(st**2); bs.append(0.0)
            if Hs:
                H=np.array(Hs,float); Rm=np.diag(Rs); K=P@H.T@np.linalg.inv(H@P@H.T+Rm)
                e=e+K@(np.array(bs)-H@e); I_=np.eye(4)-K@H; P=I_@P@I_.T+K@Rm@K.T
            out.append((j,hj,e.copy(),np.sqrt(np.diag(P))))
        e=Phi@e-Gam*au(j); P=Phi@P@Phi.T+Qd
    out.append((N,h(N),e.copy(),np.sqrt(np.diag(P))))
    return out
if __name__=='__main__':
    o=run(); print('sigma porte (z m, vz m/s, bz carte m):',o[-1][3][[0,1,3]].round(3))
    print('sigma z aux noeuds 36,38,39:',[ (x[0],round(x[3][0],2)) for x in o if x[0] in (36,38,39)])
    for ba in (1.0,):
        o=run(ba=ba); print('b_a=1 m : e_z porte=%.4f m, e_vz=%.5f m/s, e_bcz=%.4f m'%(o[-1][2][0],o[-1][2][1],o[-1][2][3]))
        print('   trajet e_z(j):',[(x[0],round(x[2][0],3)) for x in o[::4]])
    o=run(s=0.01); print('s=1%% : e_z porte=%.3f m, e_vz=%.4f m/s, e_bcz=%.3f'%(o[-1][2][0],o[-1][2][1],o[-1][2][3]))
    o=run(s=0.01); print('   trajet:',[(x[0],round(x[2][0],2),round(x[2][1],4)) for x in o[::4]])
    o=run(trn=False,ba=1.0); print('sans TRN-z, b_a=1 : e_z porte=%.4f'%o[-1][2][0])
    for hl in (5000,1000,300):
        o=run(lose_alt_below=hl); print('perte altimetre sous %d m : sigma z porte=%.2f m, sigma vz=%.4f'%(hl,o[-1][3][0],o[-1][3][1]))
    for a in (0.02*0.113,0.02*0.17):
        for lab,f in (('dernieres 400 s',lambda j:a if j>=31 else 0.0),('tout le freinage',lambda j:a)):
            o=run(au=f); print('a_u=%.2e (%s) : e_z porte=%.2f m, e_vz=%.4f m/s ; noeud 38 : e_z=%.2f e_vz=%.4f'%(a,lab,o[-1][2][0],o[-1][2][1],o[-3][2][0],o[-3][2][1]))
