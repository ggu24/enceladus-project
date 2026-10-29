"""Maree de Saturne vs gravite d'Encelade : formules analytiques et modeles dynamiques compares.

Branche sur `simulation.saturn_enceladus` : toutes les constantes viennent de l'objet `Cr3bp`
(parametres de Boone, ASR 2026, Table 1). Derivations et discussion :
`docs/maree-saturne-modele-dynamique.md`, dont on garde les notations :

    M, m        masses de Saturne et d'Encelade, mu = m / (M + m)
    a           distance Saturne-Encelade [km]
    n           moyen mouvement d'Encelade [rad/s]  (1/n = TU)
    R           rayon d'Encelade [km]
    r, h        distance au centre d'Encelade et altitude h = r - R [km]
    k           2 sur l'axe Saturne-Encelade, 1 dans le plan perpendiculaire (pole Sud)
    eps         ratio maree / gravite d'Encelade
    t           duree d'un arc [s]
    Delta r     ecart de position entre deux modeles [km]

Modeles dynamiques (unites CR3BP : longueur a, temps 1/n, donc n = 1 et Gm = mu), en
coordonnees synodiques centrees sur Encelade (xi, eta, zeta) = (x - (1 - mu), y, z) :
    'cr3bp'  CR3BP exact (equations de SEMpy, juste translatees)
    'hill'   probleme de Hill : 2 corps + maree lineaire n^2 (2 xi, -eta, -zeta)
    '2body'  2 corps dans le repere lie a Encelade (rotation synchrone) : Coriolis et
             centrifuge gardees, maree de Saturne supprimee
"""
from dataclasses import dataclass

import numpy as np

from src.dynamics.cr3bp_dynamics_jit import eqm_6_synodic
from src.propagation.propagator import Propagator
from simulation.saturn_enceladus import saturn_enceladus_cr3bp


# --------------------------------------------------------------------------------------------
# Parametres
# --------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class SystemParams:
    """Constantes dimensionnelles du systeme, derivees de l'objet Cr3bp."""
    mu: float       # [-]
    a: float        # [km]
    n: float        # [rad/s]
    GM: float       # Saturne [km^3/s^2]
    Gm: float       # Encelade [km^3/s^2]
    R: float        # rayon d'Encelade [km]

    @classmethod
    def from_cr3bp(cls, cr3bp=None):
        cr3bp = saturn_enceladus_cr3bp() if cr3bp is None else cr3bp
        return cls(mu=cr3bp.mu, a=cr3bp.L, n=2.0 * np.pi / cr3bp.T,
                   GM=cr3bp.m1.GM, Gm=cr3bp.m2.GM, R=cr3bp.R2)

    @property
    def g0(self):
        """Gravite de surface d'Encelade [km/s^2]."""
        return self.Gm / self.R ** 2

    @property
    def hill_length(self):
        """Longueur de Hill L_H = (Gm / n^2)^(1/3) = a mu^(1/3) (a 1e-7 pres) [km]."""
        return (self.Gm / self.n ** 2) ** (1.0 / 3.0)


# --------------------------------------------------------------------------------------------
# Maree et ratio
# --------------------------------------------------------------------------------------------
def tidal_acc_exact(p, r_vec, D_hat):
    """Maree exacte GM [ (D - r)/|D - r|^3 - D/a^3 ] [km/s^2]. r_vec : (..., 3) en km."""
    D = p.a * np.asarray(D_hat, dtype=float)
    dr = D - np.asarray(r_vec, dtype=float)
    return p.GM * (dr / np.linalg.norm(dr, axis=-1, keepdims=True) ** 3 - D / p.a ** 3)


def tidal_acc_linear(p, r_vec, D_hat):
    """Maree lineaire (GM/a^3) (3 s D_hat - r), s = D_hat . r [km/s^2]."""
    r_vec = np.asarray(r_vec, dtype=float)
    D_hat = np.asarray(D_hat, dtype=float)
    s = r_vec @ D_hat
    return p.GM / p.a ** 3 * (3.0 * s[..., None] * D_hat - r_vec)


def tidal_ratio(p, r, k=2):
    """Ratio lineaire eps = k n^2 r^3 / Gm (k=2 axe, k=1 perpendiculaire)."""
    return k * p.n ** 2 * np.asarray(r, dtype=float) ** 3 / p.Gm


def tidal_ratio_exact_axis(p, r, toward_saturn=True):
    """Ratio exact sur l'axe : |GM [1/(a -+ r)^2 - 1/a^2]| / (Gm / r^2)."""
    r = np.asarray(r, dtype=float)
    d = p.a - r if toward_saturn else p.a + r
    return np.abs(p.GM * (1.0 / d ** 2 - 1.0 / p.a ** 2)) / (p.Gm / r ** 2)


def radius_for_ratio(p, eps, k=2):
    """Rayon r_eps ou le ratio lineaire vaut eps : (eps Gm / (k n^2))^(1/3) [km]."""
    return (eps * p.Gm / (k * p.n ** 2)) ** (1.0 / 3.0)


def j2_radial_ratio_pole(p, r, J2):
    """Correction radiale relative du J2 d'Encelade au pole : 3 J2 (R/r)^2."""
    return 3.0 * J2 * (p.R / np.asarray(r, dtype=float)) ** 2


# --------------------------------------------------------------------------------------------
# Spheres classiques (rayons depuis le centre d'Encelade, km)
# --------------------------------------------------------------------------------------------
def hill_radius(p):
    """r_H = a (mu/3)^(1/3) : distance de L1/L2 dans le probleme de Hill."""
    return p.a * (p.mu / 3.0) ** (1.0 / 3.0)


def laplace_soi(p):
    """r_SOI = a mu^(2/5) (patched conics)."""
    return p.a * p.mu ** 0.4


def chebotarev_radius(p):
    """r_C = a sqrt(mu) : attractions brutes egales."""
    return p.a * np.sqrt(p.mu)


# --------------------------------------------------------------------------------------------
# Critere de duree
# --------------------------------------------------------------------------------------------
def t_dyn(p, r):
    """Temps dynamique d'Encelade sqrt(r^3 / Gm) [s] (periode circulaire / 2 pi)."""
    return np.sqrt(np.asarray(r, dtype=float) ** 3 / p.Gm)


def drift_position(p, r, t, k=2):
    """Delta r = 1/2 k n^2 r t^2 [km], valable pour t << t_dyn et t << 1/n."""
    return 0.5 * k * p.n ** 2 * r * np.asarray(t, dtype=float) ** 2


def drift_velocity(p, r, t, k=2):
    """Delta v = k n^2 r t [km/s]."""
    return k * p.n ** 2 * r * np.asarray(t, dtype=float)


def t_max(p, r, tol, k=2):
    """Duree max ou l'on peut ignorer Saturne pour une tolerance de position tol [km] -> [s]."""
    return np.sqrt(2.0 * tol / (k * p.n ** 2 * r))


def kozai_timescale(p, r):
    """Ordre de grandeur Lidov-Kozai tau_LK ~ n_orb / n^2, n_orb = 1 / t_dyn [s]."""
    return 1.0 / (t_dyn(p, r) * p.n ** 2)


# --------------------------------------------------------------------------------------------
# Modeles dynamiques compares (unites CR3BP, coordonnees centrees sur Encelade)
# --------------------------------------------------------------------------------------------
def eom_cr3bp(t, s, mu):
    """CR3BP exact : equations de SEMpy evaluees en x = xi + 1 - mu."""
    s_bary = np.array(s, dtype=float)
    s_bary[0] += 1.0 - mu
    return eqm_6_synodic(t, s_bary, mu)


def eom_hill(t, s, mu):
    """Probleme de Hill : xi'' - 2 eta' = 3 xi - mu xi/r^3, eta'' + 2 xi' = -mu eta/r^3,
    zeta'' = -zeta - mu zeta/r^3."""
    xi, eta, zeta, vxi, veta, vzeta = s
    mu_r3 = mu / (xi * xi + eta * eta + zeta * zeta) ** 1.5
    return np.array([vxi, veta, vzeta,
                     2.0 * veta + 3.0 * xi - mu_r3 * xi,
                     -2.0 * vxi - mu_r3 * eta,
                     -zeta - mu_r3 * zeta])


def eom_2body(t, s, mu):
    """2 corps dans le repere lie a Encelade : Coriolis + centrifuge, sans maree."""
    xi, eta, zeta, vxi, veta, vzeta = s
    mu_r3 = mu / (xi * xi + eta * eta + zeta * zeta) ** 1.5
    return np.array([vxi, veta, vzeta,
                     2.0 * veta + xi - mu_r3 * xi,
                     -2.0 * vxi + eta - mu_r3 * eta,
                     -mu_r3 * zeta])


MODELS = {'cr3bp': eom_cr3bp, 'hill': eom_hill, '2body': eom_2body}


class EnceladusCenteredPropagator(Propagator):
    """Propagateur SEMpy (interface `propagate`) pour un des modeles de `MODELS`.

    Etats en unites CR3BP, coordonnees synodiques centrees sur Encelade."""

    def __init__(self, model, mu, rtol=1e-13, atol=1e-15, method='DOP853', time_steps=None):
        Propagator.__init__(self, method=method, rtol=rtol, atol=atol, time_steps=time_steps)
        eom = MODELS[model]
        self.odes = lambda t, s: eom(t, s, mu)
        self.model = model


def impact_event(R_adim):
    """Evenement terminal : le vaisseau touche la sphere de rayon R (adimensionne)."""
    def hit(_, s):
        return np.sqrt(s[0] ** 2 + s[1] ** 2 + s[2] ** 2) - R_adim
    hit.terminal = True
    hit.direction = -1
    return hit


def barycentric_to_enceladus(state, mu):
    """Etat synodique CR3BP (origine barycentre) -> origine Encelade (meme repere, memes unites)."""
    s = np.array(state, dtype=float)
    s[..., 0] -= 1.0 - mu
    return s


def model_error(s0, t_grid, mu, R_adim, models=('2body', 'hill'), reference='cr3bp'):
    """Propage s0 avec chaque modele et renvoie ||r_model - r_reference|| (adim.) sur t_grid.

    Coupe a l'impact (evenement sur le modele de reference) ; renvoie (t, {modele: erreur}).
    """
    event = impact_event(R_adim)
    t_ref, s_ref, _, _ = EnceladusCenteredPropagator(reference, mu).propagate(t_grid, s0, event)
    out = {}
    for model in models:
        t_m, s_m, _, _ = EnceladusCenteredPropagator(model, mu).propagate(t_ref, s0, event)
        n_pts = min(len(t_m), len(t_ref))
        out[model] = np.linalg.norm(s_m[:n_pts, :3] - s_ref[:n_pts, :3], axis=1)
    n_pts = min(len(v) for v in out.values())
    return t_ref[:n_pts], {m: v[:n_pts] for m, v in out.items()}
