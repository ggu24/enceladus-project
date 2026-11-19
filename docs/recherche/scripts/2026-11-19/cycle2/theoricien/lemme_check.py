# Theoricien cycle 2 : chiffres du lemme P25-dhat (consommation de liberation par la variation de dhat, sauts dus a eps_tilde)
import numpy as np, json
abar=0.1695; DT=45.0; sw=4.40e-4; alpha=1/(370*9.81)
bst=json.load(open('/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/experimentateur/final/bstar.json'))
J=[0,4,8,12,16,20,24,28,32,36,38]; N=40
rng=np.random.default_rng(1); M=40000
for gname,gf in [('g=0.5',lambda k:0.5),('RLS gmin=0.3',lambda k:max(1/k,0.3)),('RLS gmin=0.1',lambda k:max(1/k,0.1))]:
    # filtre en regime sur la partie blanche (biais constant : s'annule dans les increments) ; demarrage au noeud 9
    d=np.zeros(M); H={}
    for node in range(9,40):
        k=node-8; d=d+gf(k)*(0.0+sw*rng.standard_normal(M)-d); H[node]=d.copy()   # dh - (delta - e_u/|u|) : partie blanche
    H[8]=np.zeros(M)
    print(gname)
    for a,b in zip(J[2:-1],J[3:]):
        ddh=H[b]-H[a]; rj=bst[str(a)]-bst[str(b)]; Tj=(N-b)*DT; Dj=(b-a)*DT
        eps_t=np.abs(H[b-1]).std() if b>9 else 0
        # saut d'erreur residuelle blanche sur l'intervalle (double integrateur) : dv = eps*abar*Dj, dr=0.5*eps*abar*Dj^2
        dv3=3*eps_t*abar*Dj; dr3=0.5*3*eps_t*abar*Dj**2
        print('  j=%2d r_j=%.4f T=%4.0fs  q99.7|ddh|=%.2e  conso=(1-beta)|ddh|/r_j=%s  saut 3sig: dv=%.1e m/s dr=%.2f m (boite 0,5 m/s ; 30 m)'%(b,rj,Tj,np.percentile(np.abs(ddh),99.7),('%.2f'%((1-bst[str(b)])*np.percentile(np.abs(ddh),99.7)/rj)) if rj>0 else 'r_j=0',dv3,dr3))
