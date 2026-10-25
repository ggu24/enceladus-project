"""Tests du port Python du cas Ryugu (autonomy/ryugu, autonomy/scvx)."""
import numpy as np
import pytest
from scipy.special import elliprf, elliprj

from autonomy.ryugu.dynamics import acaf_to_hill, hill_to_acaf
from autonomy.ryugu.ellipsoid_gravity import carlson_rf, carlson_rj, egm
from autonomy.ryugu.params import RYUGU


def test_carlson_matches_scipy_for_ryugu_geometry():
    a2 = RYUGU.axes ** 2
    for lam in np.linspace(0.0, 5.0, 50):
        x, y, z = lam + a2
        assert carlson_rf(x, y, z) == pytest.approx(elliprf(x, y, z), rel=1e-14)
        for p in (x, y, z):
            assert carlson_rj(x, y, z, p) == pytest.approx(elliprj(x, y, z, p), rel=1e-14)


@pytest.mark.parametrize("r", [[1.2, 0.9, -0.4], [0.45, 0.1, 0.05], [-0.29419, 0.26999, -0.15132]])
def test_egm_gravity_is_gradient_of_potential(r):
    r, h = np.array(r), 1e-6
    a, b, c, mu = RYUGU.Ba, RYUGU.Bb, RYUGU.Bc, RYUGU.mu
    g, G, _ = egm(r, a, b, c, mu)
    g_fd = [(egm(r + h * e, a, b, c, mu)[2] - egm(r - h * e, a, b, c, mu)[2]) / (2 * h)
            for e in np.eye(3)]
    assert np.allclose(g, g_fd, rtol=1e-7, atol=0)
    outside = (r ** 2 / RYUGU.axes ** 2).sum() > 1
    if outside:     # a l'interieur, le gradient de Baresi est faux (reproduit expres)
        G_fd = np.array([(egm(r + h * e, a, b, c, mu)[0] - egm(r - h * e, a, b, c, mu)[0]) / (2 * h)
                         for e in np.eye(3)]).T
        assert np.allclose(G, G_fd, rtol=1e-6, atol=1e-16)


def test_egm_far_field_is_point_mass():
    r = np.array([300.0, -200.0, 100.0])
    g, _, U = egm(r, RYUGU.Ba, RYUGU.Bb, RYUGU.Bc, RYUGU.mu)
    n = np.linalg.norm(r)
    assert U == pytest.approx(RYUGU.mu / n, rel=1e-6)
    assert np.allclose(g, -RYUGU.mu * r / n ** 3, rtol=1e-6)


def test_frames_inverse():
    M = hill_to_acaf(1234.0, 0.3, RYUGU.omg) @ acaf_to_hill(1234.0, 0.3, RYUGU.omg)
    assert np.allclose(M, np.eye(6), atol=1e-15)


@pytest.fixture(scope="module")
def ryugu_case():
    from autonomy.ryugu.landing import build_problem
    return build_problem()


def test_time_grid(ryugu_case):
    p = ryugu_case[0]
    assert len(p.tspan) == 80 and p.idx_wp == 18
    assert p.tspan[p.idx_wp] == 10800.0 and p.tspan[-1] == 12000.0


def test_discretization_is_exact_on_reference(ryugu_case):
    from autonomy.scvx.discretization import _integrate, discretize_impulsive, RTOL, ATOL, METHOD
    p, model, X0, U0 = ryugu_case
    for k in [0, 17, 18, 60]:
        # on discretise le seul intervalle k (numerote 0 dans l'appel, d'ou l'enveloppe)
        f_k = lambda t, x, _, k=k: model.f(t, x, k)
        j_k = lambda t, x, _, k=k: model.jac(t, x, k)
        Ad, zd = discretize_impulsive(f_k, j_k, p.tspan[k:k + 2], X0[k:k + 2], U0[k:k + 2], p.B)
        xk = X0[k] + p.B @ U0[k]
        x1 = _integrate(lambda t, y: model.f(t, y, k), p.tspan[k], p.tspan[k + 1], xk,
                        RTOL, ATOL, METHOD).y[:, -1]
        assert np.linalg.norm(Ad[0] @ xk + zd[0] - x1) < 1e-12


@pytest.mark.slow
def test_full_landing_reproduces_octave_reference():
    """Le port retrouve landing.m execute sous Octave (cf. autonomy/READ.md, section Validation)."""
    from autonomy.ryugu.compare_reference import compare, load_reference
    ref = load_reference()
    res, out, diff = compare(ref, verbose=False)
    assert res.converged and res.n_iter == ref["n_iter"]
    assert diff["same_tcm_nodes"]
    assert diff["du_max_m_s"] < 1e-5                    # ΔV par noeud, a 10 µm/s pres
    assert out["dv_total_m_s"] == pytest.approx(float(ref["dv_total_m_s"]), abs=1e-5)
    assert out["contact_speed_m_s"] <= 0.1 + 1e-6
