"""Verifie les formules de simulation/perturbations.py contre SEMpy et contre la propagation."""
import numpy as np
import pytest


@pytest.fixture(scope='module')
def ctx():
    from simulation.saturn_enceladus import saturn_enceladus_cr3bp
    from simulation import perturbations as pt
    cr3bp = saturn_enceladus_cr3bp()
    return cr3bp, pt, pt.SystemParams.from_cr3bp(cr3bp)


def test_surface_ratio(ctx):
    _, pt, p = ctx
    assert abs(p.g0 * 1e3 - 0.11347) < 1e-4                          # m/s^2
    assert abs(pt.tidal_ratio(p, p.R) - 0.012440) < 1e-5              # axe
    assert abs(pt.tidal_ratio(p, p.R, k=1) - 0.006220) < 1e-5         # pole
    assert abs(2 * (p.R / p.hill_length) ** 3 - pt.tidal_ratio(p, p.R)) < 1e-9


def test_linear_tide_error_is_l3(ctx):
    """Ecart maree exacte / lineaire sur l'axe = terme l=3, soit (3/2) r/a en relatif."""
    _, pt, p = ctx
    rel = pt.tidal_ratio_exact_axis(p, p.R) / pt.tidal_ratio(p, p.R) - 1.0
    assert abs(rel / (1.5 * p.R / p.a) - 1.0) < 0.01


def test_hill_radius_vs_sempy_libration_points(ctx):
    cr3bp, pt, p = ctx
    r_hill = pt.hill_radius(p)
    for libp in (cr3bp.l1, cr3bp.l2):
        assert abs(libp.gamma_i * cr3bp.L / r_hill - 1.0) < 2e-3


def test_hill_is_cr3bp_near_enceladus(ctx):
    """Pres d'Encelade, Hill et CR3BP different de O(r/a) fois la maree."""
    _, pt, p = ctx
    s = np.array([1e-3, 5e-4, -7e-4, 1e-2, -2e-2, 3e-3])     # ~ 300 km d'Encelade
    r = np.linalg.norm(s[:3])
    tide = 2.0 * r                                             # 2 n^2 r en unites CR3BP
    diff = np.linalg.norm(pt.eom_cr3bp(0, s, p.mu)[3:] - pt.eom_hill(0, s, p.mu)[3:])
    assert diff < 3.0 * r * tide


@pytest.mark.parametrize('h', [30.0, 250.0])
@pytest.mark.parametrize('start, k', [('axe', 2), ('pole', 1)])
def test_error_collapses_in_dynamical_time(ctx, h, start, k):
    """A t = 0,1 t_dyn : (Delta r / r0) / eps(k=2) = (k/4) (t/t_dyn)^2, quelle que soit l'altitude."""
    _, pt, p = ctx
    r0 = p.R + h
    if start == 'axe':                       # orbite circulaire polaire partant de l'axe Saturne
        s0 = np.array([r0 / p.a, 0.0, 0.0, 0.0, -r0 / p.a, np.sqrt(p.mu * p.a / r0)])
    else:                                    # repos au-dessus du pole Sud
        s0 = np.array([0.0, 0.0, -r0 / p.a, 0.0, 0.0, 0.0])
    t_end = 0.1 * pt.t_dyn(p, r0)
    _, err = pt.model_error(s0, np.array([0.0, 0.5 * t_end, t_end]) * p.n, p.mu, p.R / p.a,
                            models=('2body',))
    normalized = err['2body'][-1] * p.a / r0 / pt.tidal_ratio(p, r0, k=2)
    assert abs(normalized / (k / 4 * 0.1 ** 2) - 1.0) < 0.02


def test_short_arc_drift_matches_formula(ctx):
    """Chute libre au pole : ecart 2 corps / CR3BP a 60 s = 1/2 n^2 r t^2 (k = 1) a 1 % pres."""
    _, pt, p = ctx
    r0 = p.R + 30.0
    s0 = np.array([0.0, 0.0, -r0 / p.a, 0.0, 0.0, 0.0])
    t_grid = np.array([0.0, 30.0, 60.0]) * p.n
    _, err = pt.model_error(s0, t_grid, p.mu, p.R / p.a)
    drift_km = err['2body'][-1] * p.a
    assert abs(drift_km / pt.drift_position(p, r0, 60.0, k=1) - 1.0) < 0.01
