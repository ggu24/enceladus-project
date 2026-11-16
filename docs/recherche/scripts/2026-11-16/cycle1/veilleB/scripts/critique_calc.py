import sys; sys.path.insert(0, "scripts")
from mc_plans import cdf, nmin, wilson_lo, cp_lo
from math import sqrt, log
for s,n,lab in [(73,80,"Rev L2 site vrai"),(80,80,"Rev L2 repere carte"),(59,59,"Rev controle"),(18,20,"Rev L1 vrai"),(20,20,"Rev L1 carte"),(40,40,"Theo V1/beta*")]:
    print(f"{lab:22s} {s}/{n}: Wilson95_lo={wilson_lo(s,n):.3f}  demontre a 10% CR (CP unilateral) >= {cp_lo(s,n):.3f}")
for ps in (0.95,0.99,0.9973,0.99865):
    print("P_succ",ps,"N_min k=0,1,2:",[nmin(1-ps,k) for k in range(3)])
# Rayleigh quantiles of horizontal map bias, sigma 40 m per axis
for q in (0.95,0.99,0.9973): print("biais horiz quantile",q, round(40*sqrt(-2*log(1-q)),1),"m")
# P25 1D vs beta* at node 36
g=0.1135
for N0 in (1.47,1.57):
    an=(N0-1)*g; h=650; v=sqrt(2*an*h)
    for dr,dv in ((36.4,0.110),(40.9,0.121)):
        dheq=v*dv/an; b1=(1-1/N0)*dr/h; b2=(1-1/N0)*(dr+dheq)/h
        print(f"N0={N0} h={h}: v_arc={v:.2f} dr={dr} -> beta_pos={100*b1:.2f}%  +dv {dv}: dh_eq={dheq:.1f} m beta_tot={100*b2:.2f}%")
    print(f"N0={N0}: beta*=0.81% at 650 m covers dh = {0.0081*h/(1-1/N0):.1f} m")
