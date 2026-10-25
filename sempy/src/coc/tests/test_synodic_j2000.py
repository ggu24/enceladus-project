"""
Unit-tests for change of coordinates in `synodic_j2000.py`.

"""

import unittest
from os import path

import numpy as np
from spiceypy import str2et

from src.coc.synodic_j2000 import synodic_to_j2000, j2000_to_synodic
from src.init.cr3bp import Cr3bp
from src.init.load_kernels import load_kernels
from src.init.primary import Primary
from src.orbits.nrho import NRHO

load_kernels()


class TestSynodicJ2000(unittest.TestCase):

    def test_synodic_j2000_earth(self):
        """Test coordinate transformation from Earth-Moon synodic to Earth-centered inertial frames. """

        # reference data
        dirname = path.dirname(__file__)
        data = np.loadtxt(path.join(dirname, 'data', 'synodic_j2000_earth.txt'))

        t_syn = np.ascontiguousarray(data[:, 0])
        x_syn = np.ascontiguousarray(data[:, 1:7])
        t_j2000 = np.ascontiguousarray(data[:, 7])
        x_j2000 = np.ascontiguousarray(data[:, 8:])

        # CR3BP system
        cr3bp = Cr3bp(Primary.EARTH, Primary.MOON)

        # FIXME remove re-assigment of cr3bp.T when fixed in CR3BP class
        cr3bp.T = 2 * np.pi * np.sqrt(cr3bp.m2.a ** 3 / (cr3bp.m1.GM + cr3bp.m2.GM))
        t_c = cr3bp.T / 2 / np.pi

        # test synodic -> J2000
        t_j2000_2, x_j2000_2 = synodic_to_j2000(t_syn, x_syn, t_j2000[0] * t_c, cr3bp, obs=cr3bp.m1,
                                                adim=True, bary_from_spice=False)

        np.testing.assert_allclose(t_j2000_2, t_j2000, rtol=0.0, atol=3e-13)
        np.testing.assert_allclose(x_j2000_2, x_j2000, rtol=0.0, atol=1e-15)

        # test J2000 -> synodic
        t_syn_2, x_syn_2 = j2000_to_synodic(t_j2000, x_j2000, t_j2000[0] * t_c, cr3bp, obs=cr3bp.m1,
                                            adim=True, bary_from_spice=False)
        np.testing.assert_allclose(t_syn_2, t_syn, rtol=0.0, atol=1e-15)
        np.testing.assert_allclose(x_syn_2, x_syn, rtol=0.0, atol=1e-15)

    def test_synodic_j2000_moon(self):
        """Test coordinate transformation from Earth-Moon synodic to Moon-centered inertial frames. """

        # reference data
        dirname = path.dirname(__file__)
        data = np.loadtxt(path.join(dirname, 'data', 'synodic_j2000_moon.txt'))

        t_syn = np.ascontiguousarray(data[:, 0])
        x_syn = np.ascontiguousarray(data[:, 1:7])
        t_j2000 = np.ascontiguousarray(data[:, 7])
        x_j2000 = np.ascontiguousarray(data[:, 8:])

        # CR3BP system
        cr3bp = Cr3bp(Primary.EARTH, Primary.MOON)
        # FIXME remove re-assigment of cr3bp.T when fixed in CR3BP class
        cr3bp.T = 2 * np.pi * np.sqrt(cr3bp.m2.a ** 3 / (cr3bp.m1.GM + cr3bp.m2.GM))
        t_c = cr3bp.T / 2 / np.pi

        # test synodic -> J2000
        t_j2000_2, x_j2000_2 = synodic_to_j2000(t_syn, x_syn, t_j2000[0] * t_c, cr3bp, obs=cr3bp.m2,
                                                adim=True, bary_from_spice=False)
        np.testing.assert_allclose(t_j2000_2, t_j2000, rtol=0.0, atol=3e-13)
        np.testing.assert_allclose(x_j2000_2, x_j2000, rtol=0.0, atol=1e-15)

        # test J2000 -> synodic
        t_syn_2, x_syn_2 = j2000_to_synodic(t_j2000, x_j2000, t_j2000[0] * t_c, cr3bp, obs=cr3bp.m2,
                                            adim=True, bary_from_spice=False)
        np.testing.assert_allclose(t_syn_2, t_syn, rtol=0.0, atol=1e-15)
        np.testing.assert_allclose(x_syn_2, x_syn, rtol=0.0, atol=1e-15)

    def test_roundtrip(self):
        """Test roundtrip conversion synodic --> J2000 --> synodic. """

        cr3bp = Cr3bp(Primary.EARTH, Primary.MOON)
        nrho = NRHO(cr3bp, cr3bp.l2, NRHO.Family.southern, Rpdim=5930)
        nrho.interpolation()

        t_patch, state_patch = nrho.sampling(10, 50)

        et0 = str2et('2020 JUN 18 12:00:00.000')
        t_patch_j2000, state_patch_j2000 = synodic_to_j2000(t_patch, state_patch, et0, cr3bp,
                                                            cr3bp.m1,
                                                            adim=True, bary_from_spice=False)
        t_syn_round, state_syn_round = j2000_to_synodic(t_patch_j2000, state_patch_j2000, et0,
                                                        cr3bp, obs=cr3bp.m1, adim=True,
                                                        bary_from_spice=False)

        np.testing.assert_allclose(t_syn_round, t_patch, atol=1e-15)
        np.testing.assert_allclose(state_syn_round, state_patch, atol=1e-15)


if __name__ == '__main__':
    unittest.main()
