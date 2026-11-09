"""Dynamique du cas Ryugu : 2 corps dans le repere ACAF + SRP, jacobienne, changements de repere.

Ports de `ode_acaf2bp.m`, `ode_acaf2bp_dis.m` (partie jacobienne), `srp_cannonball.m`,
`hill2acafRotMat.m` et `acaf2hillRotMat.m`.

ACAF = Asteroid-Centered Asteroid-Fixed : repere lie a l'asteroide, qui tourne a omg autour de z.
Hill : repere centre sur l'asteroide, axe x oppose au Soleil (orbite heliocentrique supposee
circulaire et non inclinee, axe de rotation de l'asteroide parallele a z_Hill).
"""
import numpy as np
from numba import njit

from autonomy.ryugu.ellipsoid_gravity import egm
from autonomy.ryugu.params import G1_SRP


# Accelerations --------------------------------------------------------------------------------

@njit(cache=True)
def srp_cannonball(rsc, rs, area_to_mass, cs, cd):
    """Acceleration de pression de radiation solaire (modele cannonball, sans ombre) [km/s^2].

    rsc : position du s/c [km] ; rs : position du Soleil [km] (meme repere) ;
    area_to_mass : surface/masse [m^2/kg] ; cs, cd : coefficients de reflexion speculaire/diffuse.
    """
    R = (rsc - rs) * 1e3                       # s/c par rapport au Soleil [m]
    nR = np.sqrt(R[0] ** 2 + R[1] ** 2 + R[2] ** 2)
    u_hat = -R / nR                            # direction s/c -> Soleil
    cr = 1.0 + cs + 2.0 / 3.0 * cd
    a_srp = -cr * (G1_SRP * 1e3) / nR ** 2 * area_to_mass * u_hat   # [m/s^2]
    return a_srp * 1e-3


@njit(cache=True)
def f_acaf(x, rs, omg, a, b, c, mu, area_to_mass, cs, cd):
    """Derivee de l'etat x = [r, v] (km, km/s) en ACAF : gravite d'ellipsoide + SRP + rotation."""
    r, v = x[:3], x[3:]
    g, _, _ = egm(r, a, b, c, mu)
    a_srp = srp_cannonball(r, rs, area_to_mass, cs, cd)
    # -2 w x v - w x (w x r) avec w = omg z
    acc = np.array([2.0 * omg * v[1] + omg * omg * r[0],
                    -2.0 * omg * v[0] + omg * omg * r[1],
                    0.0]) + g + a_srp
    out = np.empty(6)
    out[:3] = v
    out[3:] = acc
    return out


@njit(cache=True)
def jac_acaf(r, omg, a, b, c, mu):
    """Jacobienne df/dx evaluee en r (gradient de SRP neglige, comme dans ode_acaf2bp_dis.m)."""
    _, G, _ = egm(r, a, b, c, mu)
    A = np.zeros((6, 6))
    A[0, 3] = A[1, 4] = A[2, 5] = 1.0
    A[3:, :3] = G
    A[3, 0] += omg * omg
    A[4, 1] += omg * omg
    A[3, 4] = 2.0 * omg
    A[4, 3] = -2.0 * omg
    return A


# Reperes --------------------------------------------------------------------------------------

def _rot_hill_to_acaf(t, phi0, omg):
    """C(t) et dC/dt pour passer de Hill a ACAF (positions)."""
    phi = omg * t + phi0
    C = np.array([[np.cos(phi), np.sin(phi), 0.0],
                  [-np.sin(phi), np.cos(phi), 0.0],
                  [0.0, 0.0, 1.0]])
    omg_skew = np.array([[0.0, -omg, 0.0], [omg, 0.0, 0.0], [0.0, 0.0, 0.0]])
    return C, -omg_skew @ C


def hill_to_acaf(t, phi0, omg):
    """Matrice 6x6 Hill -> ACAF : [r; v]_acaf = M @ [r; v]_hill (hill2acafRotMat.m)."""
    C, C_dot = _rot_hill_to_acaf(t, phi0, omg)
    return np.block([[C, np.zeros((3, 3))], [C_dot, C]])


def acaf_to_hill(t, phi0, omg):
    """Matrice 6x6 ACAF -> Hill (inverse exacte de hill_to_acaf).

    [MATLAB] acaf2hillRotMat.m renvoie la *transposee* de la matrice 6x6, qui n'est pas son
    inverse (le bloc de couplage dC/dt passe dans la ligne des positions). Dans landing.m, seul
    le bloc 3x3 (correct) sert a quelque chose ; la conversion 6x6 (X_opt_hill) n'est pas utilisee.
    Ici on prend l'inverse exacte.
    """
    C, C_dot = _rot_hill_to_acaf(t, phi0, omg)
    return np.block([[C.T, np.zeros((3, 3))], [-C.T @ C_dot @ C.T, C.T]])


def sun_vector_acaf(t, a_helio, omg):
    """Vecteur asteroide -> Soleil en ACAF [km] (Soleil en -x a t = 0, rotation propre seule)."""
    th = -omg * t                                   # rotz(-theta) de landing.m
    return np.array([np.cos(th), np.sin(th), 0.0]) * (-a_helio)


# Modele pour le SCvx --------------------------------------------------------------------------

class RyuguModel:
    """Dynamique Ryugu au format attendu par autonomy.scvx : f(t, x, k) et jac(t, x, k).

    k est l'indice de l'intervalle [t_k, t_k+1] : la direction du Soleil est prise constante sur
    chaque intervalle, egale a sa valeur au noeud k (comme rs_acaf(:,i) dans landing.m).
    """

    def __init__(self, ast, sc, sun_vectors):
        self.ast, self.sc = ast, sc
        self.sun_vectors = np.asarray(sun_vectors, dtype=float)    # (N, 3)
        self._p = (ast.omg, ast.Ba, ast.Bb, ast.Bc, ast.mu)

    def f(self, t, x, k):
        return f_acaf(x, self.sun_vectors[k], *self._p, self.sc.B, self.sc.Cs, self.sc.Cd)

    def jac(self, t, x, k):
        return jac_acaf(x[:3], *self._p)
