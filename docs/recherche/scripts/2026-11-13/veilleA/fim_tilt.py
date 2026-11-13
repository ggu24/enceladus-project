# Jouet : information de position (FIM, mesures de relevement unitaires, bruit isotrope sigma)
# fournie par des amers connus au sol, vue par une camera liee au corps dont l'axe = -direction de poussee.
# Lander a altitude h, camera inclinee d'un angle theta par rapport au nadir (tilt du vehicule).
# Formule FIM d'un relevement b=(l-p)/d : J = (I - b b^T)/(sigma^2 d^2)  (cf. qin2026 Prop. 1, cas isotrope)
import numpy as np, sys
rng=np.random.default_rng(0)
L=rng.uniform(-3000,3000,(4000,2)); L=np.c_[L,np.zeros(len(L))]   # amers sur sol plat, densite uniforme
sig=1e-3  # rad (~1 mrad)
fov=np.deg2rad(30)  # demi-angle
def info(h,theta,az_feature_mask=None):
    p=np.array([0,0,h]); c=np.array([np.sin(theta),0,-np.cos(theta)])  # axe camera
    J=np.zeros((3,3)); n=0
    for l in L:
        v=l-p; d=np.linalg.norm(v); b=v/d
        if np.arccos(np.clip(b@c,-1,1))>fov: continue
        if az_feature_mask is not None and not az_feature_mask(l,p): continue
        J+=(np.eye(3)-np.outer(b,b))/(sig**2*d**2); n+=1
    if n<3: return n,np.inf,np.inf
    C=np.linalg.inv(J); return n,0.5*np.log(np.linalg.det(C)), np.sqrt(C[2,2])
for h in (2000,500,100):
    print(f"h={h} m")
    for th in (0,10,20,30,40,50,60):
        n,ld,sz=info(h,np.deg2rad(th))
        print(f"  tilt={th:2d} deg  amers vus={n:4d}  0.5 log det Sigma={ld:7.2f}  sigma_h={sz:8.3f} m")
