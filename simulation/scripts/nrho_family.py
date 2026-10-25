"""Famille halo L2 -> NRHO Saturne–Encelade par continuation pseudo-arclength (PALC) avec SEMpy.

Part d'un petit halo L2 (approx. de Richardson 3e ordre), descend jusqu'a RP_MIN km de periapse.
Retourne la liste `fam` d'objets Halo (state0, T, m2_apsis, eigvals, ...).
"""
import time
from copy import deepcopy
import numpy as np
from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from src.orbits.halo import Halo
from src.diffcorr.diff_corr_3d import DiffCorr3D

RP_MIN = 20.0   # km, altitude de periapse minimale
cr3bp = saturn_enceladus_cr3bp()
tu_h = cr3bp.T / (2 * np.pi) / 3600.0

t0 = time.perf_counter()
h = Halo(cr3bp, cr3bp.l2, Halo.Family.northern, Azdim=30.0)   # periapse au-dessus du pole Sud
h.computation(fix_dim=Halo.DiffCorrFixDim.z0)
h.computation(fix_dim=Halo.DiffCorrFixDim.min_norm)          # initialise le vecteur nul pour la PALC
dc = DiffCorr3D(cr3bp.mu, max_internal_steps=4_000_000)
ds, fam = 1e-3, [deepcopy(h)]
while ds > 1e-7 and h.m2_apsis['periapsis_altitude_dim'] > RP_MIN:
    for j in range(3):
        h.state0[2 * j] += ds * h.continuation['null_vec'][j, 0]
    h.T12 += ds * h.continuation['null_vec'][3, 0]
    try:
        h.state0, h.T12, h.T, h.continuation['g_vec'], h.continuation['null_vec'] = \
            dc.diff_corr_3d_cont(h.state0, h.T12, ds, h.continuation['g_vec'], h.continuation['null_vec'])
        h.postprocess()
        ok = h.m2_apsis['apoapsis_radius'] < 0.05
    except Exception:
        ok = False
    if ok:
        fam.append(deepcopy(h))
    else:                       # pas rate : on repart de la derniere bonne orbite, pas / 2
        h = deepcopy(fam[-1]); ds *= 0.5

print(f"{len(fam)} orbites en {time.perf_counter() - t0:.0f} s")
for f in fam[::max(1, len(fam) // 8)]:
    lam = np.abs(f.eigvals).max()
    print(f"rp_alt={f.m2_apsis['periapsis_altitude_dim']:7.1f} km  T={f.T * tu_h:6.2f} h  "
          f"Az={f.Azdim:6.0f} km  nu={0.5 * (lam + 1 / lam):8.2f}")
