"""CR3BP Saturne–Encelade pour SEMpy (branche main), sans modifier SEMpy.

SEMpy ne connait pas ENCELADUS (Primary est un Enum ferme) : on construit
l'objet Cr3bp a la main avec les parametres du papier Boone (ASR 2026, Table 1).
"""
from types import SimpleNamespace
import numpy as np

from src.init.cr3bp import Cr3bp
import src.init.defaults as dft
from simulation.config import P

# valeurs dans simulation/config/parametres.yaml (section cr3bp)
MU = P['cr3bp']['mu']           # = GM_602 / (GM_699 + GM_602) dans gm_de431.tpc
LU = P['cr3bp']['lu']           # km
TU = P['cr3bp']['tu']           # s  (= sqrt(LU^3 / GM_tot))
R_SATURN, R_ENCELADUS = P['cr3bp']['r_saturne'], P['cr3bp']['r_encelade']  # km


def saturn_enceladus_cr3bp(mu=MU, lu=LU, tu=TU, r1=R_SATURN, r2=R_ENCELADUS):
    gm_tot = lu ** 3 / tu ** 2
    c = Cr3bp.__new__(Cr3bp)
    c.m1 = SimpleNamespace(name='SATURN', Req=r1, Rm=r1, GM=(1 - mu) * gm_tot, naif_id=699)
    c.m2 = SimpleNamespace(name='ENCELADUS', Req=r2, Rm=r2, GM=mu * gm_tot, naif_id=602)
    c.mu, c.L = mu, lu
    c.T = 2.0 * np.pi * tu      # convention SEMpy : T = periode orbitale de m2 (TU = T / 2pi)
    c.R1, c.R2 = r1, r2
    c.rh = (mu / 3.0) ** (1.0 / 3.0)
    for i in range(1, 6):
        setattr(c, f'l{i}', Cr3bp.Libp(i, dft.libp_precision, c.rh, mu))
    c.m1_pos, c.m2_pos = c.primary_pos()
    c.d_man = 1.0 / lu          # 1 km pour les manifolds (100 km par defaut = trop pour Encelade)
    c.name = 'SATURN+ENCELADUS'
    return c
