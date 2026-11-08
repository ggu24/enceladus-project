"""Verifie les pas de dynamique (autonomy/steps.py) sur le modele de descente Encelade."""
import numpy as np
import pytest

from autonomy.steps import lcvx_steps, scvx_steps
from simulation.descent import EnceladusDescent

R0, V0 = np.array([1500.0, -800.0, 2000.0]), np.array([-10.0, 5.0, -5.0])


@pytest.mark.parametrize('length_unit', [1.0, 1e3])
def test_cr3bp_conversion(length_unit):
    """NRHO L2 de Boone (Table 5, au periapse) -> repere du pole Sud, et aller-retour."""
    from simulation.descent import LandingSite
    s0 = np.array([1.000064575407, 0.0, -0.001183305369, 0.0, 0.016851760881, 0.0])
    model = EnceladusDescent(length_unit=length_unit)
    x = model.from_cr3bp(s0)
    np.testing.assert_allclose(x[:3] * length_unit, [-15440.1, 0.0, 30000.0], atol=1.0)
    np.testing.assert_allclose(x[3:6] * length_unit, [0.0, 212.56, 0.0], atol=0.05)
    np.testing.assert_allclose(model.to_cr3bp(x), s0, rtol=0, atol=1e-13)
    other = EnceladusDescent(site=LandingSite(lat_deg=-75.0, lon_deg=30.0), length_unit=length_unit)
    np.testing.assert_allclose(other.to_cr3bp(other.from_cr3bp(s0)), s0, rtol=0, atol=1e-13)


def test_uniform_gravity_matches_lcvx_step():
    """Sans Saturne, sans rotation, gravite uniforme : on retrouve le pas de LCvx.dynamics."""
    model = EnceladusDescent(saturn='none', gravity='uniform', rotation=False)
    steps = lcvx_steps(model, tf=300.0, N=60)
    dt, g, alpha = steps.dt[0], steps.params['g_site'], model.lander.alpha
    rk, vk, zk = R0, V0, np.log(3000.0)
    uk, sk = np.array([0.01, -0.02, 0.12]), 0.13
    rk1, vk1, zk1 = steps.dynamics(5, rk, vk, zk, uk, sk)
    np.testing.assert_allclose(vk1, vk + dt * (uk + g), rtol=1e-12)
    np.testing.assert_allclose(rk1, rk + dt * vk + 0.5 * dt ** 2 * (uk + g), rtol=1e-12)
    assert abs(zk1 - (zk - alpha * dt * sk)) < 1e-12
    assert np.allclose(g, [0.0, 0.0, -np.linalg.norm(g)])          # verticale du site


def test_lti_step_is_exact_for_linear_dynamics():
    """Gravite uniforme + maree de Hill + rotation : tout est lineaire, le pas doit etre exact."""
    model = EnceladusDescent(saturn='hill', gravity='uniform', rotation=True)
    steps = lcvx_steps(model, tf=300.0, N=60)
    x0, w = model.state(R0, V0, 3000.0), np.array([0.01, -0.02, 0.12, 0.13])
    X = model.propagate(x0, steps.t[:2], [w])
    np.testing.assert_allclose(steps.step(0, x0, w), X[1], rtol=0, atol=1e-7)


def test_ltv_step_exact_on_reference_and_first_order_around():
    model = EnceladusDescent()                                    # maree exacte, J2, rotation
    t = np.linspace(0.0, 300.0, 11)
    W_ref = np.tile([0.0, 0.0, 0.12, 0.12], (10, 1))
    X_ref = model.propagate(model.state(R0, V0, 3000.0), t, W_ref)
    steps = scvx_steps(model, t, X_ref, W_ref)
    for k in (0, 5, 9):
        np.testing.assert_allclose(steps.step(k, X_ref[k], W_ref[k]), X_ref[k + 1], rtol=0, atol=1e-6)
    dx = np.r_[50.0, -30.0, 20.0, 0.5, -0.2, 0.1, 0.0]           # ecart de 60 m, 0,5 m/s
    X_pert = model.propagate(X_ref[0] + dx, t[:2], W_ref[:1])
    err_lin = np.linalg.norm(steps.step(0, X_ref[0] + dx, W_ref[0]) - X_pert[1])
    err_frozen = np.linalg.norm(X_ref[1] + dx[:7] - X_pert[1])
    assert err_lin < 1e-3 * err_frozen


def test_process_noise_covariance():
    model = EnceladusDescent()
    q = 1e-8                                                      # [m^2/s^3]
    steps = lcvx_steps(model, tf=300.0, N=60, accel_psd=q)
    W, dt = steps.W[0], steps.dt[0]
    assert np.all(np.linalg.eigvalsh(W) >= -1e-18)
    np.testing.assert_allclose(np.diag(W)[3:6], q * dt, rtol=1e-3)        # vitesse : q dt
    np.testing.assert_allclose(np.diag(W)[0:3], q * dt ** 3 / 3, rtol=1e-3)  # position : q dt^3/3
    P = steps.propagate_covariance(np.zeros((7, 7)))
    assert P.shape == (61, 7, 7) and np.trace(P[-1]) > np.trace(P[1])


@pytest.mark.parametrize('length_unit', [1.0, 1e3])
def test_lcvx_example_lands_in_true_dynamics(length_unit):
    """LCvx sur les pas Encelade, rejoue dans la dynamique complete : arrivee a < 1 m du site."""
    from autonomy.lcvx_example import solve_lcvx
    model = EnceladusDescent(saturn='hill', length_unit=length_unit)
    truth = EnceladusDescent(length_unit=length_unit)
    steps = lcvx_steps(model, tf=300.0, N=60)
    sol = solve_lcvx(steps, R0 / length_unit, V0 / length_unit)
    assert sol['status'] == 'optimal'
    assert np.max(np.abs(np.linalg.norm(sol['u'], axis=0) - sol['sigma'])) < 1e-3 / length_unit
    X = truth.propagate(truth.state(R0 / length_unit, V0 / length_unit, 3000.0), steps.t, sol['W'])
    assert np.linalg.norm(X[-1, :3]) * length_unit < 1.0
