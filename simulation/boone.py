"""Les 4 orbites de reference de Boone (ASR 2026, Table 5), recorrigees avec SEMpy.

Partage entre scripts : `from simulation.boone import boone_orbits`.
"""
import numpy as np
from src.orbits.halo import Halo

# x0, z0, vy0, tau (periode adimensionnee), point de Lagrange -- Table 5 de Boone
BOONE_TABLE5 = {
    'NRHO L1':    (0.999939102017, -0.001183305369, -0.016861277284, 2.282108846114, 'l1'),
    'NRHO L2':    (1.000064575407, -0.001183305369,  0.016851760881, 2.287781993612, 'l2'),
    'Halo P3 L1': (0.997367566463,  0.004768373628,  0.005703664094, 6.856114820633, 'l1'),
    'Butterfly':  (0.997939485517,  0.003723544485, -0.000852214992, 3.593492349525, 'l2'),
}


def boone_orbits(cr3bp, names=None):
    """Renvoie {nom: Halo} apres correction differentielle SEMpy (state_vec, m2_apsis, ...)."""
    out = {}
    for name in names or BOONE_TABLE5:
        x0, z0, vy0, tau, lp = BOONE_TABLE5[name]
        orbit = Halo(cr3bp, getattr(cr3bp, lp), Halo.Family.northern,
                     state0=np.array([x0, 0.0, z0, 0.0, vy0, 0.0]))
        orbit.T12 = tau / 2.0
        orbit.computation(fix_dim=Halo.DiffCorrFixDim.min_norm)
        out[name] = orbit
    return out


def periapsis_state(orbit):
    """Etat synodique (barycentrique, 6 composantes) au periapse d'Encelade."""
    r2 = orbit.state_vec[:, :3] - np.asarray(orbit.cr3bp.m2_pos)
    return orbit.state_vec[np.argmin(np.linalg.norm(r2, axis=1)), :6].copy()
