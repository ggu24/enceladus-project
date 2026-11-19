"""Cas exacts du PLAN de l'Experimentateur : (v) asc=0.01 abias=5 ; (vi) aloss=2000 ; (viii) aout=38."""
import numpy as np, vert1d as V
H=np.load('href.npy')
o=V.run(ba=5.0,s=0.01); ez,evz=o[-1][2][0],o[-1][2][1]
print('(v) e_z porte=%+.2f m e_vz=%+.4f m/s ; bcz err=%+.2f ; contact vz prevu=%.3f ; frac hmin<10 (ref decalee)=%.3f, hmin med=%.1f min=%.1f'%(ez,evz,o[-1][2][3],-1-evz,np.mean(H-ez<10),np.median(H-ez),(H-ez).min()))
print('    NEES_z porte ~ (e_z/2.72)^2 =',round((ez/2.72)**2,1),' NEES_vz ~',round((evz/0.024)**2,1))
o=V.run(lose_alt_below=2000); sz,svz=o[-1][3][0],o[-1][3][1]
rng=np.random.default_rng(0); sim=np.concatenate([H-sz*rng.standard_normal(len(H)) for _ in range(2000)])
print('(vi) sigma_z porte=%.2f m sigma_vz=%.4f ; frac hmin<10 simulee=%.4f ; q05 hmin=%.1f'%(sz,svz,np.mean(sim<10),np.quantile(sim,0.05)))
for d in (0.02,0.03):
    print('dthr=%.2f : arc ouvert 38->porte 90 s, a_z~0.14 : dvz=%.3f m/s dz=%.1f m ; Isp eff : +%.1f kg'%(d,d*0.14*90,0.5*d*0.14*90**2,d/(1-d)*222))
