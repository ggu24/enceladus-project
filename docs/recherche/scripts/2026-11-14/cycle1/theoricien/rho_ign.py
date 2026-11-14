"""Distance au centre d'Encelade rho et vitesse a l'allumage, par orbite/h_p/t_lead (pour la loi d'echelle sigma ~ rho*sigma_theta)."""
import sys, os, json, numpy as np; sys.path.insert(0, '/home/claude/enceladus-project'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seq_tf_libre as S
R = S.A.model.R / S.A.L; c = np.r_[0, 0, -R]
for name in sys.argv[1:]:
    ch = S.Chain(name)
    for hp in (2.0, 5.0):
        x1, info = ch.deorbit(hp)
        for tl in (600., 990., 1500., 2500., 4000.):
            xi = ch.state_at(x1, info['T_peri'] - tl); rho = np.linalg.norm(xi[:3] - c)
            ur = (xi[:3] - c) / rho
            print(json.dumps(dict(orbit=name, hp=hp, t_lead=tl, rho_km=round(rho, 2), alt_km=round(rho - R, 2), v_ms=round(np.linalg.norm(xi[3:6]) * 1e3, 2),
                                  vr_ms=round(ur @ xi[3:6] * 1e3, 2), dv_deorb_ms=info['dv_deorb_ms'])), flush=True)
