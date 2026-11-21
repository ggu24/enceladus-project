"""Descente propulsee autour d'Encelade, ecrite dans le repere du site d'atterrissage.

Variables du LCvx (Acikmese & Ploen 2007) :
    etat     x = [r (3), v (3), z]    r, v dans le repere du site, z = ln m
    commande w = [u (3), sigma]       u = T / m, sigma = Gamma / m  (||u|| <= sigma)
    dynamique   r' = v,   v' = a(r, v) + u,   z' = -alpha sigma,   alpha = 1 / (Isp g0)

a(r, v) = gravite d'Encelade (+ J2) + maree de Saturne + Coriolis + centrifuge. Encelade est en
rotation synchrone : le repere synodique (xi, eta, zeta) de `simulation/perturbations.py`
(xi oppose a Saturne, eta le long de la vitesse orbitale, zeta normal au plan) est le repere
lie a la surface, et le site y est fixe.

Repere du site (r = 0 au site) : e1 = sud, e2 = est, e3 = verticale locale (SEZ). Au pole Sud,
ou sud et est ne sont pas definis : e1 = vers Saturne (-xi), e2 = +eta, e3 = haut (-zeta).

Unites : SI (m, s, kg, N) par defaut. `length_unit` (ex. 1e3) exprime r, v, u, sigma en km,
km/s, km/s^2 pour le conditionnement du solveur ; masses et temps restent en kg et s.
"""
from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp

from simulation import perturbations as pt
from simulation.config import P
from simulation.saturn_enceladus import saturn_enceladus_cr3bp

# valeurs dans simulation/config/parametres.yaml
G0 = P['g0']          # gravite standard terrestre, uniquement pour convertir l'Isp [m/s^2]
J2_BOONE = P['j2']    # J2 d'Encelade (Boone, Table 1), rayon de reference R


@dataclass(frozen=True)
class Lander:
    """Lander ENCORE (TUM). Les valeurs marquees HYPOTHESE sont a confirmer."""
    m0: float = P['lander']['m0']          # masse humide [kg]
    m_dry: float = P['lander']['m_dry']    # m0 - contenu des reservoirs tampons (H2 39 kg + O2 235 kg) [kg]
    isp: float = P['lander']['isp']        # [s], valeur conservatrice d'ENCORE
    T_max: float = P['lander']['t_max']    # rho2 [N] (T/W = 1,5 a m0)
    T_min: float = P['lander']['t_min']    # rho1 [N], HYPOTHESE : 30 % de T_max reste une hypothese pour l'instant, est ce qu'on peut couper les moteurs pendant la descente ?

    @property
    def alpha(self):
        """1 / (Isp g0) [s/m]."""
        return 1.0 / (self.isp * G0) # alpha vient avec G0 puisque la convention prend en gravite terrestre 


@dataclass(frozen=True)
class LandingSite:
    """Site sur la sphere de rayon R. Longitude comptee depuis la direction anti-Saturne (+xi),
    positive vers +eta (hemisphere avant). C'est en fait la position du site dans le repre synodique, et on s'en sert ensuite pour calculer la site frame, notre matrice C""" 
    lat_deg: float = P['site']['lat_deg']
    lon_deg: float = P['site']['lon_deg']
    altitude: float = P['site']['altitude']    # [m] au-dessus de la sphere de rayon R


def site_frame(site):
    """Position du site (vecteur unitaire, synodique) et matrice C (colonnes e1, e2, e3)."""
    lat, lon = np.deg2rad(site.lat_deg), np.deg2rad(site.lon_deg)
    e3 = np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)]) # expression de e3 par rapport a la latitude et la longitude
    zeta = np.array([0.0, 0.0, 1.0])
    east = np.cross(zeta, e3)
    if np.linalg.norm(east) < 1e-9: # pole : convention ci-dessus
        e2 = np.array([0.0, 1.0, 0.0])
    else:
        e2 = east / np.linalg.norm(east)
    e1 = np.cross(e2, e3)
    return e3, np.column_stack([e1, e2, e3])


class EnceladusDescent:
    """Dynamique de descente dans le repere du site.

    saturn : 'exact' (maree complete, = CR3BP pres d'Encelade), 'hill' (maree lineaire
             n^2 (2 xi, -eta, -zeta)) ou 'none' (2 corps, rotation gardee).
    gravity : 'central' (point-masse + J2) ou 'uniform' (g constant, celui du site).
    rotation : Coriolis + centrifuge, forces d'inertie du repere du site, qui tourne a n avec la
               surface (False pour les tests).
    """

    IX_R, IX_V, IX_Z = slice(0, 3), slice(3, 6), 6
    NX, NW = 7, 4

    def __init__(self, site=LandingSite(), lander=Lander(), saturn='exact', J2=J2_BOONE,
                 gravity='central', rotation=True, length_unit=1.0, cr3bp=None):
        if saturn not in ('exact', 'hill', 'none') or gravity not in ('central', 'uniform'):
            raise ValueError("saturn in {'exact','hill','none'}, gravity in {'central','uniform'}")
        
        p = pt.SystemParams.from_cr3bp(cr3bp or saturn_enceladus_cr3bp()) # Les parametres du systeme sont definis par le CR3BP Encelade-Saturne

        self.site, self.lander = site, lander # chargement des parametres du site et du lander

        self.saturn, self.J2, self.gravity, self.rotation = saturn, J2, gravity, rotation # stockage des parametres de la simulation

        self.L = float(length_unit)

        # constantes en SI toutes ces valeurs viennent du CR3BP Encelade-Saturne, sauf J2 qui est une valeur empirique
        self.n = p.n # Valeur de n  
        self.Gm, self.GM = p.Gm * 1e9, p.GM * 1e9 # [m^3/s^2]
        self.R, self.a = p.R * 1e3, p.a * 1e3 # [m]
        self.mu = p.mu
        u_site, self.C = site_frame(site)

        self.r_site = (self.R + site.altitude) * u_site    # [m], synodique, position du site
        self.omega = np.array([0.0, 0.0, self.n]) if rotation else np.zeros(3) # vitesse angulaire de la rotation synchrone, repere synodique
        self.D = np.array([-self.a, 0.0, 0.0])            # Encelade -> Saturne (synodique)
        self.g_site = self._gravity_syn(self.r_site)       # pour gravity='uniform'

    # ---- accelerations en synodique (SI) ------------------------------------------------------
    # Cette fonction calcule l'acceleration due a la gravite d'Encelade. On peut inclure aussi J2. Gravite qui contient bien sur uniquement la gravite d'Encelade, pas de maree de Saturne.
    def _gravity_syn(self, r):
        """Point-masse + J2 (axe zeta) [m/s^2]."""
        rn = np.linalg.norm(r)
        g = -self.Gm * r / rn ** 3 # gravite en un certain point
        if self.J2:
            k = -1.5 * self.J2 * self.Gm * self.R ** 2 / rn ** 5
            s2 = (r[2] / rn) ** 2
            g = g + k * np.array([r[0] * (1 - 5 * s2), r[1] * (1 - 5 * s2), r[2] * (3 - 5 * s2)])
        return g

    # Cette fonction calcule le gradient de la gravite d'Encelade. On peut inclure aussi J2
    def _gravity_gradient_syn(self, r):
        rn = np.linalg.norm(r)
        r_hat = r / rn
        G = self.Gm * (3 * np.outer(r_hat, r_hat) - np.eye(3)) / rn ** 3
        if self.J2:                                        # J2 : differences finies centrees
            h = 1.0
            J = np.empty((3, 3))
            for j in range(3):
                e = np.zeros(3); e[j] = h
                J[:, j] = (self._gravity_syn(r + e) - self._gravity_syn(r - e)) / (2 * h)
            G = J
        return G

    # Cette fonction calcule l'acceleration due a la maree de Saturne. On peut choisir entre le modele exact, le modele de Hill ou pas de maree du tout
    def _tide_syn(self, r):
        if self.saturn == 'none':
            return np.zeros(3)
        if self.saturn == 'hill':
            return self.n ** 2 * np.array([2 * r[0], -r[1], -r[2]])
        d = self.D - r
        return self.GM * (d / np.linalg.norm(d) ** 3 - self.D / self.a ** 3)

    
    # Cette fonction calcule le gradient de la maree de Saturne. On peut choisir entre le modele exact, le modele de Hill ou pas de maree du tout
    def _tide_gradient_syn(self, r):
        if self.saturn == 'none':
            return np.zeros((3, 3))
        if self.saturn == 'hill':
            return self.n ** 2 * np.diag([2.0, -1.0, -1.0])
        d = self.D - r
        dn = np.linalg.norm(d)
        d_hat = d / dn
        return self.GM * (3 * np.outer(d_hat, d_hat) - np.eye(3)) / dn ** 3

    # ---- dynamique dans le repere du site (unites de longueur L) -----------------------------
    # Fonction qui calcule l'acceleration hors pousse, et qui permet de faire le lien entre le repere du site et le repere synodique
    def accel(self, r, v):
        """a(r, v) hors poussee, en L/s^2 (r en L, v en L/s, repere du site)."""
        r_syn = self.r_site + self.C @ (self.L * np.asarray(r, float))
        v_syn = self.C @ (self.L * np.asarray(v, float))
        g = self.g_site if self.gravity == 'uniform' else self._gravity_syn(r_syn)
        a = g + self._tide_syn(r_syn)
        if self.rotation:
            a = a - 2 * np.cross(self.omega, v_syn) - np.cross(self.omega, np.cross(self.omega, r_syn))
        return self.C.T @ a / self.L


    # Cette fonction donne les derivees de l'etat x par rapport au temps, en tenant compte de la commande w. Elle est utilisee pour la propagation de l'etat du lander
    def f(self, x, w):
        """dx/dt pour x = [r, v, z], w = [u, sigma]."""
        x, w = np.asarray(x, float), np.asarray(w, float)
        out = np.empty(self.NX)
        out[self.IX_R] = x[self.IX_V]
        out[self.IX_V] = self.accel(x[self.IX_R], x[self.IX_V]) + w[:3]
        out[self.IX_Z] = -self.lander.alpha * self.L * w[3]
        return out

    
    def jac_x(self, x):
        """df/dx (7, 7)."""
        r_syn = self.r_site + self.C @ (self.L * np.asarray(x, float)[self.IX_R])
        G = self._tide_gradient_syn(r_syn)
        if self.gravity == 'central':
            G = G + self._gravity_gradient_syn(r_syn)
        A = np.zeros((self.NX, self.NX))
        A[self.IX_R, self.IX_V] = np.eye(3)
        if self.rotation:
            W = np.array([[0, -self.omega[2], self.omega[1]],
                          [self.omega[2], 0, -self.omega[0]],
                          [-self.omega[1], self.omega[0], 0]])
            G = G - W @ W                                  # centrifuge : -w x (w x r)
            A[self.IX_V, self.IX_V] = self.C.T @ (-2 * W) @ self.C # Force de coriolis : -2 w x v
        A[self.IX_V, self.IX_R] = self.C.T @ G @ self.C # somme gravite + maree + coriolis + centrifuge
        return A

    def B(self):
        """df/dw (7, 4), constante."""
        B = np.zeros((self.NX, self.NW))
        B[self.IX_V, :3] = np.eye(3)
        B[self.IX_Z, 3] = -self.lander.alpha * self.L
        return B

    def linearize(self, x_lin):
        """Modele affine x' = A x + B w + c, exact en x_lin (pour un LCvx a dynamique LTI)."""
        A, B = self.jac_x(x_lin), self.B()
        c = self.f(x_lin, np.zeros(self.NW)) - A @ np.asarray(x_lin, float)
        return A, B, c

    # ---- utilitaires ---------------------------------------------------------------------------
    def state(self, r, v, m):
        """Etat x = [r, v, ln m]."""
        return np.concatenate([np.asarray(r, float), np.asarray(v, float), [np.log(m)]])

    def x_site(self, m=None):
        """Etat au site, au repos (point de linearisation par defaut)."""
        return self.state(np.zeros(3), np.zeros(3), self.lander.m0 if m is None else m)

    def saturn_direction(self):
        """Direction de Saturne dans le repere du site (unitaire)."""
        return self.C.T @ (self.D / self.a)

    def from_cr3bp(self, s_cr3bp, m=None):
        """Etat CR3BP (SEMpy, Boone : synodique, origine barycentre, unites a et 1/n)
        -> etat x = [r, v, ln m] dans le repere du site (unites L, L/s).

        1. translation vers Encelade : xi = x - (1 - mu), puis x a (positions), x a n (vitesses) ;
        2. repere du site : r = C^T (r_Encelade - R_S), v = C^T v_Encelade.
        Les deux etapes sont constantes dans le temps (rotation synchrone d'Encelade).
        """
        s = np.asarray(s_cr3bp, float)
        r_syn = np.array([s[0] - (1.0 - self.mu), s[1], s[2]]) * self.a
        v_syn = s[3:6] * self.a * self.n
        r = self.C.T @ (r_syn - self.r_site) / self.L
        v = self.C.T @ v_syn / self.L
        return self.state(r, v, self.lander.m0 if m is None else m)

    def to_cr3bp(self, x):
        """Inverse de `from_cr3bp` : etat du site -> etat CR3BP adimensionne (6 composantes)."""
        x = np.asarray(x, float)
        r_syn = self.r_site + self.C @ (self.L * x[self.IX_R])
        v_syn = self.C @ (self.L * x[self.IX_V])
        return np.r_[r_syn[0] / self.a + 1.0 - self.mu, r_syn[1:] / self.a, v_syn / (self.a * self.n)]

    def propagate(self, x0, t, W, hold='u', rtol=1e-11, atol=1e-11, n_dense=0):
        """Propagation non lineaire avec commande tenue par intervalle [t_k, t_k+1].

        W : (N, 4) commandes [u, sigma]. hold='u' tient u = T/m (comme le LCvx discret),
        hold='T' tient la poussee T = m_k u_k (ce que fait un vrai moteur).
        Renvoie X aux noeuds (N+1, 7) et, si n_dense > 0, (t_dense, X_dense).
        """
        X = np.empty((len(t), self.NX))
        X[0] = x = np.asarray(x0, float)
        td, Xd = [t[:1]], [X[:1]]
        for k in range(len(t) - 1):
            wk = np.asarray(W[k], float)
            if hold == 'u':
                rhs = lambda s, y, wk=wk: self.f(y, wk)
            elif hold == 'T':
                Tk = np.exp(x[self.IX_Z]) * wk[:3]
                rhs = lambda s, y, Tk=Tk: self.f(y, np.r_[Tk / np.exp(y[6]), np.linalg.norm(Tk) / np.exp(y[6])])
            else:
                raise ValueError("hold in {'u', 'T'}")
            t_eval = np.linspace(t[k], t[k + 1], n_dense + 1)[1:] if n_dense else None
            sol = solve_ivp(rhs, (t[k], t[k + 1]), x, method='DOP853', rtol=rtol, atol=atol, t_eval=t_eval)
            x = sol.y[:, -1]
            X[k + 1] = x
            if n_dense:
                td.append(sol.t); Xd.append(sol.y.T)
        return (X, np.concatenate(td), np.vstack(Xd)) if n_dense else X
