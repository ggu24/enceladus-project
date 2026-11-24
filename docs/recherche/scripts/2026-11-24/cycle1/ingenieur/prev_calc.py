"""Prevision Q104 (avant tout lancement) : pour chaque graine filet du bras A'' (pilote fbv, 23 nov.), deficit vertical sous saturation
d = uz_cmd - uz_reel (fbtrace, lignes u_umax>=0.999) et distance verticale parcourue sous saturation D ; |vz|_pred^2 = vz_A2^2 - 2 d_moy D."""
import json, sys, numpy as np
R=[json.loads(l) for f in sys.argv[1:] for l in open(f)]
for r in sorted(R, key=lambda r:r['i']):
    if r.get('fb38') is None: continue
    c=r['fbtrace']['cols']; X=np.array([[float(v) for v in row[:15]] for row in r['fbtrace']['rows']]); k={n:j for j,n in enumerate(c)}
    sat=X[:,k['u_umax']]>=0.999; d=(X[:,k['uz_cmd']]-X[:,k['uz_reel']]); 
    # distance verticale sous saturation (somme |vz| dt)
    dt=np.diff(X[:,k['t']],append=X[-1,k['t']]); D=float(np.sum(np.abs(X[:,k['vz']])*dt*sat)); dm=float(np.sum(d*dt*sat)/max(np.sum(dt*sat),1e-9))
    vz=r['td']['vz'] if r['td']['landed'] else float('nan'); vp=np.sqrt(max(vz**2-2*dm*D,0))
    print('%d ok=%s why=%s dh_final=%.4f vzA2=%.3f vh=%.3f fuel=%.2f | sat %d pas, deficit moy %.5f m/s2, D=%.0f m -> |vz|pred=%.3f %s'%(r['i'],r['ok'],r['why'],r['dh_final'],vz,r['td']['vh'],r['fuel'],sat.sum(),dm,D,vp,'OK?' if vp<=1.5 and r['why'] in (['vz'],[]) else ''))
