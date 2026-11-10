"""constraint_params doit accepter une descente plus longue que m0 / (alpha T_max) (~6 h),
p. ex. coast de plusieurs heures depuis l'apoapse avec T_min = 0."""
import numpy as np

from autonomy.steps import constraint_params
from simulation.descent import EnceladusDescent, Lander


def test_constraint_params_long_coast():
    model = EnceladusDescent(lander=Lander(T_min=0.0), length_unit=1e3)
    ld = model.lander
    t = np.linspace(0.0, 23000.0, 11)            # > m0 / (alpha T_max) = 21 770 s
    p = constraint_params(model, t)
    assert np.all(np.isfinite(p['z0']))
    assert np.all(p['z0'] >= np.log(ld.m_dry) - 1e-12)   # profil de reference borne par m_dry
    assert np.all(p['mu1'] == 0.0)                         # T_min = 0
    assert np.all(np.isfinite(p['mu2']))
