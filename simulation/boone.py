"""Les 4 orbites de reference de Boone (ASR 2026, Table 5), recorrigees avec SEMpy.

Partage entre scripts : `from simulation.boone import boone_orbits`.
"""
import numpy as np
from src.orbits.halo import Halo
from simulation.config import P

# x0, z0, vy0, tau (periode adimensionnee), point de Lagrange -- Table 5 de Boone
# valeurs dans simulation/config/parametres.yaml (section orbites_boone)
BOONE_TABLE5 = {nom: tuple(v) for nom, v in P['orbites_boone'].items()}


def boone_orbits(cr3bp, names=None, table=None):
    """Renvoie {nom: Halo} apres correction differentielle SEMpy (state_vec, m2_apsis, ...).
    table : {nom: (x0, z0, vy0, tau, point)}, BOONE_TABLE5 par defaut."""
    table = BOONE_TABLE5 if table is None else table
    out = {}
    for name in names or table:
        x0, z0, vy0, tau, lp = table[name]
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
