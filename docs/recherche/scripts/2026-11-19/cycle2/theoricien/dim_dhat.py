# Theoricien cycle 2 (19 nov. 2026) : dimensionnement du filtre de delta_hat (modele scalaire du code dhat.diff)
import numpy as np, json, sys
QA=2.5e-7; DT=45.0; SIGA=np.sqrt(QA/DT)          # mc_final_vert2.py:31,45
abar=500.0/2950.0                                 # m/s^2, T_max/m moyen (SUPPOSE m moyen 2950 kg)
sw=SIGA/abar                                      # bruit blanc sur l'observation de delta, par noeud
sb_emp=None
# biais residuel b-b_hat projete : estime sur les traces dh du cycle 1 (DHAT_1000_1004.jsonl), 6 derniers echantillons
f='/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/dhat/DHAT_1000_1004.jsonl'
L=[json.loads(l) for l in open(f)]
late=np.array([np.mean(d['dh_trace'][-6:]) for d in L]); eps=0.02-late
print('SIGA m/s2 %.3e  abar %.4f  sigma_w(obs) %.2e'%(SIGA,abar,sw))
print('traces: eps tardif par graine', np.round(eps,5), 'moy %.1e ect %.1e'%(eps.mean(),eps.std(ddof=1)))
for g in [1.0,0.7,0.5,0.3,0.2]:
    sss=sw*np.sqrt(g/(2-g)); n5=np.log(0.05)/np.log(1-g) if g<1 else 1
    print('g=%.1f  ect blanc regime %.2e  noeuds pour 5%% du transitoire %.1f  deficit transitoire Dv=abar*DT*delta/g a delta=2%%: %.3f m/s'%(g,sss,n5,abar*DT*0.02/g))
# filtre a gain 1/k plancher gmin
rng=np.random.default_rng(0)
def sim(delta,g0,gmin,clip,n=35,M=20000,sbias=4e-4):
    eb=sbias*rng.standard_normal(M); d=np.zeros(M); out=[]; dv=np.zeros(M)
    for k in range(1,n+1):
        dv+= (delta-d)*abar*DT            # deficit de Dv non compense (commande u/(1-dh) avec dh courant)
        obs=delta-eb+sw*rng.standard_normal(M)
        g=max(1.0/k,gmin) if g0=='rls' else g0
        d=d+g*(obs-d)
        if clip: d=np.clip(d,clip[0],clip[1])
        out.append(d.copy())
    out=np.array(out); return out, dv
for delta in [0.0,0.02]:
  for (g0,gmin,clip) in [(0.5,0.5,(0,0.2)),(0.5,0.5,(-0.05,0.1)),('rls',0.3,(-0.05,0.1))]:
    o,dv=sim(delta,g0,gmin,clip)
    e=delta-o[-1]
    print('delta=%.2f g=%s gmin=%.1f clip=%s : E[dh]=%.2e ect(eps)=%.2e  deficit Dv cumule (inclut biais) med %.3f m/s p95 %.3f'%(delta,g0,gmin,clip,o[-1].mean(),e.std(),np.median(dv),np.percentile(np.abs(dv),95)))
