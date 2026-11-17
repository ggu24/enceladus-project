"""Q51 : le ciblage du periapse (autonomy/targeting.py) leve une erreur au lieu de renvoyer un nominal faux."""
import numpy as np
import pytest

import autonomy.apoapsis_scvx as A
from autonomy.targeting import TargetingError, check_target, target_homot

HP = 2.0   # km, altitude du periapse visee (chaine sequentielle, h_p = 2 km)


def _start(orb):
    x0 = A.start_state(orb, 'apo'); tp, _ = A.time_to_periapsis(x0, 9 * 3600)
    return x0, tp


def test_check_target_thresholds():
    assert check_target(4.5e-6) == 4.5e-6
    for bad in (1641.2, np.nan, np.inf):
        with pytest.raises(TargetingError):
            check_target(bad)
    with pytest.raises(TargetingError):
        check_target(0.0, rv=1.0)


def test_forced_nonconvergence_raises():
    """Une iteration de Newton par pas d'homotopie ne suffit pas : l'erreur (~10 km) doit lever TargetingError."""
    x0, tp = _start('NRHO L2')
    dv, T, err, rv = target_homot(A.model, x0, HP, tp, itmax=1)
    assert err > 1e3
    with pytest.raises(TargetingError):
        check_target(err, rv)


def test_homotopy_halo_p3_branch():
    """Halo P3 L1 : branche a 6,417 m/s (13 nov. et cycle 3 du 16 nov.), erreur au periapse < 1 m."""
    x0, tp = _start('Halo P3 L1')
    dv, T, err, rv = target_homot(A.model, x0, HP, tp)
    check_target(err, rv)
    assert np.linalg.norm(dv) * A.L == pytest.approx(6.417, abs=1e-3)


@pytest.mark.slow
def test_newton_direct_p3_silent_failure_is_caught():
    """Le Newton direct (seq.target, 2026-11-13/cycle4) s'arrete a 59 iterations sur P3 avec ~1,6 km d'erreur : detecte."""
    import importlib.util, pathlib
    p = pathlib.Path(__file__).parents[1] / 'docs/recherche/scripts/2026-11-17/cycle1/ingenieur/seq.py'
    spec = importlib.util.spec_from_file_location('seq_q51', p); seq = importlib.util.module_from_spec(spec); spec.loader.exec_module(seq)
    x0, tp = _start('Halo P3 L1')
    dv, T, err, it, _ = seq.target(x0, HP, tp)
    assert err > 1e3
    with pytest.raises(TargetingError):
        check_target(err)
