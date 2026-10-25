"""Recalcule les 4 orbites de la Table 5 de Boone avec SEMpy et compare."""
import sys, time
import numpy as np
from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from src.orbits.halo import Halo

cr3bp = saturn_enceladus_cr3bp()
tu_h = cr3bp.T / (2 * np.pi) / 3600.0
print(f"mu={cr3bp.mu:.6e}  L1 a {cr3bp.l1.gamma_i*cr3bp.L:.1f} km, L2 a {cr3bp.l2.gamma_i*cr3bp.L:.1f} km d'Encelade")

# x0, z0, vy0, tau, (periode h, periapse km, nu) publies -- Table 5 de Boone
boone = {
    'NRHO L1':      (0.999939102017, -0.001183305369, -0.016861277284, 2.282108846114, 12.0, 30.4, 1.0, 'l1'),
    'NRHO L2':      (1.000064575407, -0.001183305369,  0.016851760881, 2.287781993612, 12.0, 30.4, 1.0, 'l2'),
    'Halo P3 L1':   (0.997367566463,  0.004768373628,  0.005703664094, 6.856114820633, 36.0, 31.2, 1.7, 'l1'),
    'Butterfly':    (0.997939485517,  0.003723544485, -0.000852214992, 3.593492349525, 18.9, 30.0, 6.6, 'l2'),
}
for name, (x0, z0, vy0, tau, T_pub, rp_pub, nu_pub, lp) in boone.items():
    s0 = np.array([x0, 0.0, z0, 0.0, vy0, 0.0])
    o = Halo(cr3bp, getattr(cr3bp, lp), Halo.Family.northern, state0=s0)
    o.T12 = tau / 2.0
    t0 = time.perf_counter()
    try:
        o.computation(fix_dim=Halo.DiffCorrFixDim.min_norm)
    except Exception as e:
        print(f"{name:11s} ECHEC : {e}"); continue
    dx = np.abs(o.state0 - s0).max() * cr3bp.L
    lam = np.abs(o.eigvals)
    nu_boone = 0.5 * (lam.max() + 1 / lam.max())
    print(f"{name:11s} T={o.T*tu_h:6.2f} h (pub {T_pub})  rp_alt={o.m2_apsis['periapsis_altitude_dim']:6.1f} km (pub {rp_pub})"
          f"  nu={nu_boone:5.2f} (pub {nu_pub})  |dstate0|max={dx:.2e} km  dtau={abs(o.T-tau):.1e}  [{time.perf_counter()-t0:.1f}s]")
