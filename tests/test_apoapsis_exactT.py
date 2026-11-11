"""zoh_holdT (autonomy/apoapsis_scvx.py) : linearisation exacte au 1er ordre du pas a poussee tenue.

Journal docs/recherche/journal/2026-11-11.md, cycle 1 : l'ancien modele (jacobienne de hold='u' + correction
affine d'ordre 0) donnait une erreur de modele en O(Delta) ; zoh_holdT doit donner une erreur en O(Delta^2).
"""
import numpy as np

from autonomy import apoapsis_scvx as A


def _setup():
    x0 = A.start_state("NRHO L2", "peri")
    m0 = np.exp(x0[6])
    # pleine poussee retrograde sur 45 s (un intervalle de freinage typique), sigma = ||u||
    v = x0[3:6] / np.linalg.norm(x0[3:6])
    u = -v * A.ld.T_max / m0 / A.L * 0.8        # accel de poussee [km/s^2] (length_unit = 1 km)
    w = np.r_[u, np.linalg.norm(u)]
    t = np.array([0.0, 45.0])
    return x0, w, t


def test_zoh_holdT_exact_at_reference():
    x0, w, t = _setup()
    Ad, Bd, cd = A.zoh_holdT(t, x0[None, :], w[None, :])
    x1 = A.one_step_TG(x0, w, t[0], t[1])
    assert np.allclose(Ad[0] @ x0 + Bd[0] @ w + cd[0], x1, rtol=0, atol=1e-9)


def test_zoh_holdT_second_order_error():
    x0, w, t = _setup()
    Ad, Bd, cd = A.zoh_holdT(t, x0[None, :], w[None, :])
    rng = np.random.default_rng(0)
    dx = rng.standard_normal(7) * np.r_[np.ones(3), np.full(3, 1e-3), 1e-2]
    dw = rng.standard_normal(4) * 1e-2 * np.abs(w).max()
    errs = []
    for eps in (1e-1, 1e-2):
        lin = Ad[0] @ (x0 + eps * dx) + Bd[0] @ (w + eps * dw) + cd[0]
        nl = A.one_step_TG(x0 + eps * dx, w + eps * dw, t[0], t[1])
        errs.append(np.linalg.norm(lin - nl))
    # erreur en O(eps^2) : divisee par ~100 quand eps est divise par 10 (O(eps) donnerait ~10)
    assert errs[0] / errs[1] > 50
