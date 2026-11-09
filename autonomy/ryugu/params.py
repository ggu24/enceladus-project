"""Parametres du cas Ryugu / Hayabusa2.

Port de `para_general.m`, `para_ast.m` ('ryugu') et `para_sc.m` ('Hayabusa2') du code MATLAB
de T. Ishizuka. Seuls les champs utilises par `landing.m` sont gardes.
Unites : km, s, kg (sauf mention contraire).
"""
from dataclasses import dataclass
import numpy as np

# para_general.m ------------------------------------------------------------------------------
G = 6.6743e-20              # constante gravitationnelle [km^3/(kg s^2)]
MU_SUN = 132712e6           # parametre gravitationnel du Soleil [km^3/s^2]
AU = 1.495978707e8          # unite astronomique [km]
G1_SRP = 1.02e14            # constante de flux solaire [kg km/s^2] (cf. srp_cannonball.m)


@dataclass(frozen=True)
class Asteroid:
    """para_ast.m, cas 'ryugu'."""
    a: float = 1.1896 * AU                  # demi-grand axe heliocentrique [km]
    M: float = 4.5e11                       # masse [kg]
    mu: float = 30e-9                       # parametre gravitationnel [km^3/s^2]
    rho: float = 1.19e3                     # densite [kg/m^3]
    T_rot: float = 7.631                    # periode de rotation [h]
    Ba: float = 0.4465                      # demi-axes de l'ellipsoide [km]
    Bb: float = 0.4397
    Bc: float = 0.4339

    @property
    def omg(self):
        """Vitesse angulaire de rotation propre [rad/s]."""
        return 2.0 * np.pi / (self.T_rot * 3600.0)

    @property
    def R(self):
        """Rayon moyen (sphere de meme masse et densite) [km]."""
        return np.cbrt(3.0 * self.M / (4.0 * np.pi * self.rho)) * 1e-3

    @property
    def axes(self):
        return np.array([self.Ba, self.Bb, self.Bc])


@dataclass(frozen=True)
class Spacecraft:
    """para_sc.m, cas 'Hayabusa2' (champs utiles a landing.m)."""
    M: float = 558.14                       # masse [kg] (constante : pas de consommation)
    A: float = 13.276                       # surface effective [m^2]
    Cs: float = 0.3121                      # coefficient de reflexion speculaire [-]
    Cd: float = 0.0                         # coefficient de reflexion diffuse [-]
    T: float = 20.0                         # poussee d'un propulseur [N]
    dtmin: float = 0.01                     # largeur d'impulsion min [s]
    dtmax: float = 60.0                     # largeur d'impulsion max [s]
    NTmin: int = 2                          # nb min de propulseurs par axe [-]
    NTmax: int = 4                          # nb max de propulseurs par axe [-]

    @property
    def B(self):
        """Rapport surface/masse [m^2/kg]."""
        return self.A / self.M

    @property
    def dVmin(self):
        """Delta-V min par axe [m/s] (impulsion min = T * dtmin * NTmin)."""
        return self.T * self.dtmin * self.NTmin / self.M

    @property
    def dVmax(self):
        """Delta-V max par axe [m/s] (impulsion max = T * dtmax * NTmax)."""
        return self.T * self.dtmax * self.NTmax / self.M


RYUGU = Asteroid()
HAYABUSA2 = Spacecraft()
