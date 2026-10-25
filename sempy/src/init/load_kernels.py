"""
Load the SPICE kernels defined in the meta-kernel `kernel.tm`.

"""

import os
import warnings
from spiceypy import furnsh, ktotal

DIRNAME = os.path.dirname(__file__)
KERNELS_ROOT = os.path.join(DIRNAME, 'kernels')
KERNELS_TO_LOAD = (
    'lsk/naif0012.tls',
    'pck/pck00010.tpc',
    'pck/gm_de431.tpc',
    'spk/de430.bsp',
)  # kernels for N-body ephemeris model with point masses
KERNELS_TO_LOAD_MOON_POT = (
    'fk/moon_080317.tf',
    'lsk/naif0012.tls',
    'pck/pck00010.tpc',
    'pck/moon_pa_de421_1900-2050.bpc',
    'pck/gm_de431.tpc',
    'spk/de421.bsp',
)  # kernels for N-body ephemeris model with point masses and Moon gravitational potential


def load_kernels():
    """Load SPICE kernels. """
    if ktotal('all') == 0:
        for k in KERNELS_TO_LOAD:
            k_path = os.path.join(KERNELS_ROOT, k)
            if not os.path.isfile(k_path):
                # [enceladus-project] de430.bsp (114 Mo) n'est pas versionne : lancer ./setup.sh.
                # Le CR3BP n'en a pas besoin, seul le modele d'ephemerides s'en sert.
                warnings.warn(f"Kernel SPICE absent, ignore : {k_path} (lancer ./setup.sh)")
                continue
            furnsh(k_path)


def load_kernels_moon_pot():
    """Load SPICE kernels. """
    if ktotal('all') == 0:
        for k in KERNELS_TO_LOAD_MOON_POT:
            furnsh(os.path.join(KERNELS_ROOT, k))
