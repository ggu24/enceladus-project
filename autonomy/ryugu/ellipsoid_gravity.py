"""Gravite d'un ellipsoide homogene : port de EGM.m / EllipsoidGravityModel.m (N. Baresi, 2013).

Le potentiel s'ecrit avec les integrales elliptiques de Carlson R_F et R_J :

    U(r) = -mu/2 * ( sum_i R_J(A, B, C, A_i) x_i^2 - 3 R_F(A, B, C) ),   A_i = a_i^2 + lambda

ou lambda est la plus grande racine de sum_i x_i^2 / (a_i^2 + lambda) = 1 (lambda = 0 a
l'interieur de l'ellipsoide). Convention de signe de Baresi : U = +mu/r loin du corps, g = grad U.

Port fidele (y compris deux ecarts du MATLAB, voir [MATLAB] plus bas). Compile avec numba.
"""
import numpy as np
from numba import njit


# Integrales de Carlson (Numerical Recipes 3e ed., version de Baresi) --------------------------

@njit(cache=True)
def carlson_rc(x, y):
    """R_C(x, y), integrale degeneree."""
    C1, C2, C3, C4 = 0.3, 1.0 / 7.0, 0.375, 9.0 / 22.0
    ERRTOL = 0.0012
    if y > 0.0:
        xt, yt, w = x, y, 1.0
    else:
        xt, yt = x - y, -y
        w = np.sqrt(x) / np.sqrt(xt)
    s, ave = 0.0, 1.0
    for _ in range(100):
        alamb = 2.0 * np.sqrt(xt) * np.sqrt(yt) + yt
        xt = 0.25 * (xt + alamb)
        yt = 0.25 * (yt + alamb)
        ave = (xt + yt + yt) / 3.0
        s = (yt - ave) / ave
        # [MATLAB] Rc.m teste `s <= ERRTOL` sans valeur absolue (NR teste |s|) : si s < 0 la
        # boucle s'arrete des la 1re iteration. Reproduit tel quel ; effet negligeable pour un
        # corps quasi spherique comme Ryugu (s ~ 0).
        if s <= ERRTOL:
            break
    return w * (1.0 + s * s * (C1 + s * (C2 + s * (C3 + s * C4)))) / np.sqrt(ave)


@njit(cache=True)
def carlson_rf(x, y, z):
    """R_F(x, y, z), integrale de 1re espece."""
    C1, C2, C3, C4 = 1.0 / 24.0, 0.1, 3.0 / 44.0, 1.0 / 14.0
    ERRTOL = 0.0025
    xt, yt, zt = x, y, z
    delx = dely = delz = 0.0
    ave = 1.0
    for _ in range(100):
        sx, sy, sz = np.sqrt(xt), np.sqrt(yt), np.sqrt(zt)
        alamb = sx * (sy + sz) + sy * sz
        xt = 0.25 * (xt + alamb)
        yt = 0.25 * (yt + alamb)
        zt = 0.25 * (zt + alamb)
        ave = (xt + yt + zt) / 3.0
        delx, dely, delz = (ave - xt) / ave, (ave - yt) / ave, (ave - zt) / ave
        if max(abs(delx), abs(dely), abs(delz)) <= ERRTOL:
            break
    e2 = delx * dely - delz * delz
    e3 = delx * dely * delz
    return (1.0 + (C1 * e2 - C2 - C3 * e3) * e2 + C4 * e3) / np.sqrt(ave)


@njit(cache=True)
def carlson_rj(x, y, z, p):
    """R_J(x, y, z, p), integrale de 3e espece (p > 0)."""
    C1, C2, C3, C4 = 3.0 / 14.0, 1.0 / 3.0, 3.0 / 22.0, 3.0 / 26.0
    C5, C6, C7, C8 = 0.75 * C3, 1.5 * C4, 0.5 * C2, C3 + C3
    ERRTOL = 0.0015
    acc, fac = 0.0, 1.0
    xt, yt, zt, pt = x, y, z, p
    delx = dely = delz = delp = 0.0
    ave = 1.0
    for _ in range(100):
        sx, sy, sz = np.sqrt(xt), np.sqrt(yt), np.sqrt(zt)
        alamb = sx * (sy + sz) + sy * sz
        alpha = (pt * (sx + sy + sz) + sx * sy * sz) ** 2
        beta = pt * (pt + alamb) ** 2
        acc += fac * carlson_rc(alpha, beta)
        fac *= 0.25
        xt = 0.25 * (xt + alamb)
        yt = 0.25 * (yt + alamb)
        zt = 0.25 * (zt + alamb)
        pt = 0.25 * (pt + alamb)
        ave = 0.2 * (xt + yt + zt + pt + pt)
        delx, dely = (ave - xt) / ave, (ave - yt) / ave
        delz, delp = (ave - zt) / ave, (ave - pt) / ave
        if max(abs(delx), abs(dely), abs(delz), abs(delp)) <= ERRTOL:
            break
    ea = delx * (dely + delz) + dely * delz
    eb = delx * dely * delz
    ec = delp * delp
    ed = ea - 3.0 * ec
    ee = eb + 2.0 * delp * (ea - ec)
    return 3.0 * acc + fac * (1.0 + ed * (-C1 + C5 * ed - C6 * ee)
                              + eb * (C7 + delp * (-C8 + delp * C4))
                              + delp * ea * (C2 - delp * C3) - C2 * delp * ec) / (ave * np.sqrt(ave))


# Modele de gravite ----------------------------------------------------------------------------

@njit(cache=True)
def _lambda_ext(x, y, z, a, b, c):
    """Plus grande racine de x^2/(a^2+l) + y^2/(b^2+l) + z^2/(c^2+l) = 1 (point exterieur).

    Baresi passe par `roots` sur le polynome cubique equivalent ; ici Newton, qui converge de
    facon monotone depuis l0 = r^2 - min(a,b,c)^2 (la fonction est convexe decroissante).
    Meme racine a la precision machine pres.
    """
    a2, b2, c2 = a * a, b * b, c * c
    lam = x * x + y * y + z * z - min(a2, b2, c2)
    for _ in range(100):
        ga, gb, gc = x * x / (a2 + lam), y * y / (b2 + lam), z * z / (c2 + lam)
        g = ga + gb + gc - 1.0
        dg = -(ga / (a2 + lam) + gb / (b2 + lam) + gc / (c2 + lam))
        step = g / dg
        lam -= step
        if abs(step) <= 4e-16 * (abs(lam) + c2):
            break
    return lam


@njit(cache=True)
def egm(r, a, b, c, mu):
    """Gravite g (3,), gradient de gravite G (3x3) et potentiel U au point r.

    a, b, c : demi-axes de l'ellipsoide ; mu : parametre gravitationnel.
    """
    x, y, z = r[0], r[1], r[2]
    phi = x * x / (a * a) + y * y / (b * b) + z * z / (c * c) - 1.0
    lam = 0.0 if phi <= 0.0 else _lambda_ext(x, y, z, a, b, c)

    ra, rb, rc = lam + a * a, lam + b * b, lam + c * c
    rj_a = carlson_rj(ra, rb, rc, ra)
    rj_b = carlson_rj(ra, rb, rc, rb)
    rj_c = carlson_rj(ra, rb, rc, rc)
    U = -mu / 2.0 * (rj_a * x * x + rj_b * y * y + rj_c * z * z - 3.0 * carlson_rf(ra, rb, rc))

    ax, ay, az = -mu * rj_a, -mu * rj_b, -mu * rj_c
    g = np.array([ax * x, ay * y, az * z])

    # [MATLAB] les termes en 3*mu*x_i*x_j/(...) viennent de d(lambda)/dx. A l'interieur de
    # l'ellipsoide (lambda = 0 constant) ils devraient disparaitre, mais Baresi les garde.
    # Reproduit tel quel : ca ne touche que la jacobienne (pas la dynamique non lineaire).
    dl = np.sqrt(ra * rb * rc)
    ph = (x / ra) ** 2 + (y / rb) ** 2 + (z / rc) ** 2
    k = 3.0 * mu / (dl * ph)
    G = np.empty((3, 3))
    G[0, 0] = ax + k * x * x / (ra * ra)
    G[1, 1] = ay + k * y * y / (rb * rb)
    G[2, 2] = az + k * z * z / (rc * rc)
    G[0, 1] = G[1, 0] = k * x * y / (ra * rb)
    G[0, 2] = G[2, 0] = k * x * z / (ra * rc)
    G[1, 2] = G[2, 1] = k * y * z / (rb * rc)
    return g, G, U
