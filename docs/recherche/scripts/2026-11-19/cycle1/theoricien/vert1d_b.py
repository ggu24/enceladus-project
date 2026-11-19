"""Suite de vert1d.py : (a) deficit non vu par l'IMU (dimu=0) avec le profil nominal de poussee verticale a_z(j) (nominal_NRHO_L2.pkl, m/s^2) ;
(b) aberrant +10 sigma au noeud j0 (pas de rejet) ; (c) biais + perte."""
import numpy as np, vert1d as V
az=[-0.0303,-0.0281,-0.0244,0,0,0,0,0,-0.001,-0.0043,-0.0006,0.0032,0.0072,0.0113,0.0156,0.0201,0.0246,0.0294,0.0342,0.0392,0.0443,0.0495,0.0548,0.0602,0.0657,0.0712,0.0768,0.0824,0.0879,0.0935,0.0990,0.1045,0.1099,0.1152,0.1204,0.1254,0.1303,0.1349,0.1394,0.1437]
for d in (0.02,):
    o=V.run(au=lambda j:-d*az[min(j,39)])   # a_u = vrai - modele, axe haut : deficit -> -delta*a_z
    print('dimu=0 delta=%.2f : porte e_z=%+.2f m, e_vz=%+.4f m/s ; n36 e_z=%+.2f ; n38 e_z=%+.2f e_vz=%+.4f'%(d,o[-1][2][0],o[-1][2][1],o[35][2][0],o[37][2][0],o[37][2][1]))
    print('   e_bacc_z porte=%.2e (vrai %.2e en fin)'%(o[-1][2][2], d*az[39]))
def outlier(j0,k=10):
    P=None
    import numpy as np
    # biais sur la seule mesure altimetre du noeud j0 : reponse lineaire
    sa=1+0.01*V.h(j0)
    class B: pass
    e=np.zeros(4); Pm=np.diag([V.SER**2,V.SEV**2,V.SB**2,V.EBSZ**2])
    for j in range(V.N):
        if j>0:
            Hs=[];Rs=[];bs=[]; hj=V.h(j)
            if hj<20e3: s_=1+0.01*hj; Hs.append([1,0,0,0]); Rs.append(s_**2); bs.append(k*s_ if j==j0 else 0.0)
            if hj<30e3: st=max(20,0.005*hj); Hs.append([1,0,0,1]); Rs.append(st**2); bs.append(0.0)
            if not Hs: e=V.Phi@e; Pm=V.Phi@Pm@V.Phi.T+V.Qd; continue
            H=np.array(Hs,float); R=np.diag(Rs); K=Pm@H.T@np.linalg.inv(H@Pm@H.T+R); e=e+K@(np.array(bs)-H@e); I_=np.eye(4)-K@H; Pm=I_@Pm@I_.T+K@R@K.T
        e=V.Phi@e; Pm=V.Phi@Pm@V.Phi.T+V.Qd
    return e, sa
for j0 in (20,30,36,38,39):
    e,sa=outlier(j0); print('aberrant +10 sigma au noeud %d (h=%.0f m, sigma=%.1f m) : porte e_z=%+.2f m, e_vz=%+.4f m/s'%(j0,V.h(j0),sa,e[0],e[1]))
for ba in (10,20,30):
    for hl in (1000,300):
        o=V.run(ba=ba,lose_alt_below=hl); print('b_a=%d + perte sous %d m : e_z porte=%.2f'%(ba,hl,o[-1][2][0]))
