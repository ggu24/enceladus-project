"""Exemple : LCvx (structure de ta classe LCvx) branche sur les pas Encelade de `autonomy.steps`.

Seule la ligne de dynamique change par rapport au LCvx en gravite uniforme :
    rk1, vk1, zk1 = steps.dynamics(k, r[:, k], v[:, k], z[k], u[:, k], s[k])
et les precalculs (z0, z_max, mu1, mu2, ...) viennent de `steps.params`.

Lancer : python -m autonomy.lcvx_example
"""
import cvxpy as cp
import numpy as np

from autonomy.steps import lcvx_steps
from simulation.descent import EnceladusDescent


def solve_lcvx(steps, r0, v0, gamma_gs_deg=4.0, solver=cp.CLARABEL, verbose=False):
    """Descente a temps fixe, arrivee au repos au site (r = 0), masse finale maximale."""
    p, N = steps.params, steps.N
    r, v = cp.Variable((3, N + 1)), cp.Variable((3, N + 1))
    z, u, s = cp.Variable(N + 1), cp.Variable((3, N)), cp.Variable(N)
    tan_gs = np.tan(np.deg2rad(gamma_gs_deg))

    cons = [r[:, 0] == r0, v[:, 0] == v0, z[0] == p['z_init']]
    for k in range(N):
        rk1, vk1, zk1 = steps.dynamics(k, r[:, k], v[:, k], z[k], u[:, k], s[k])
        cons += [r[:, k + 1] == rk1, v[:, k + 1] == vk1, z[k + 1] == zk1]
        cons += [cp.norm(u[:, k]) <= s[k]]
        dz = z[k] - p['z0'][k]
        cons += [s[k] >= p['mu1'][k] * (1 - dz + 0.5 * cp.square(dz)),
                 s[k] <= p['mu2'][k] * (1 - dz)]
    for k in range(N + 1):
        cons += [z[k] >= p['z0'][k], z[k] <= p['z_max'][k]]
        cons += [r[2, k] >= tan_gs * cp.norm(r[0:2, k])]
    cons += [r[:, N] == 0, v[:, N] == 0, z[N] >= p['z_dry']]

    prob = cp.Problem(cp.Maximize(z[N]), cons)
    prob.solve(solver=solver, verbose=verbose)
    if prob.status not in ('optimal', 'optimal_inaccurate'):
        return dict(status=prob.status)
    m = np.exp(z.value)
    return dict(status=prob.status, t=steps.t, r=r.value, v=v.value, z=z.value, m=m,
                u=u.value, sigma=s.value, T_norm=np.linalg.norm(u.value, axis=0) * m[:-1] * p['length_unit'],
                W=np.vstack([u.value, s.value]).T)


if __name__ == '__main__':
    r0, v0, tf, N = np.array([1500.0, -800.0, 2000.0]), np.array([-10.0, 5.0, -5.0]), 300.0, 60
    truth = EnceladusDescent()                                    # maree exacte, J2, rotation
    print(f"Site : pole Sud, g = {np.linalg.norm(truth.accel(np.zeros(3), np.zeros(3))):.5f} m/s^2, "
          f"direction de Saturne (repere du site) = {np.round(truth.saturn_direction(), 3)}")
    cases = {
        'gravite uniforme (LCvx de depart)': EnceladusDescent(saturn='none', gravity='uniform', rotation=False),
        'Encelade complet (Hill, J2, rotation)': EnceladusDescent(saturn='hill'),
    }
    for name, model in cases.items():
        steps = lcvx_steps(model, tf, N)
        sol = solve_lcvx(steps, r0, v0)
        if 'm' not in sol:
            print(f"{name} : {sol['status']}"); continue
        x0 = truth.state(r0, v0, truth.lander.m0)
        X_u = truth.propagate(x0, steps.t, sol['W'], hold='u')
        X_T = truth.propagate(x0, steps.t, sol['W'], hold='T')
        lossless = np.max(np.abs(np.linalg.norm(sol['u'], axis=0) - sol['sigma']))
        print(f"\n{name} : {sol['status']}, carburant {sol['m'][0] - sol['m'][-1]:.2f} kg, "
              f"poussee {sol['T_norm'].min():.0f}-{sol['T_norm'].max():.0f} N, max|‖u‖-σ| = {lossless:.1e}")
        print(f"   rejoue dans la vraie dynamique : arrivee a {np.linalg.norm(X_u[-1, :3]):.2f} m du site "
              f"(u tenu), {np.linalg.norm(X_T[-1, :3]):.2f} m (T tenu) ; "
              f"vitesse {np.linalg.norm(X_u[-1, 3:6]):.3f} m/s")
