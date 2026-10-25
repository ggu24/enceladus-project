"""Verifie que les imports marchent et que SEMpy retrouve la NRHO L2 de Boone (ASR 2026, Table 5)."""
import numpy as np


def test_imports():
    import autonomy  # noqa: F401
    import simulation  # noqa: F401
    import src.init.constants  # noqa: F401  (SEMpy)


def test_boone_nrho_l2():
    from simulation.saturn_enceladus import saturn_enceladus_cr3bp
    from src.orbits.halo import Halo

    cr3bp = saturn_enceladus_cr3bp()
    tau = 2.287781993612
    s0 = np.array([1.000064575407, 0.0, -0.001183305369, 0.0, 0.016851760881, 0.0])
    orbit = Halo(cr3bp, cr3bp.l2, Halo.Family.northern, state0=s0)
    orbit.T12 = tau / 2.0
    orbit.computation(fix_dim=Halo.DiffCorrFixDim.min_norm)

    period_h = orbit.T * cr3bp.T / (2 * np.pi) / 3600.0
    assert abs(period_h - 12.0) < 0.05
    assert abs(orbit.m2_apsis['periapsis_altitude_dim'] - 30.4) < 0.1
