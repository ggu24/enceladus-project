"""Cas Ryugu / Hayabusa2 : port de `landing.m` (T. Ishizuka), pour valider le SCvx Python.

Lancer :  python -m autonomy.ryugu.landing            (affiche le resume, enregistre les figures)
          python -m autonomy.ryugu.landing --no-plot

Scenario : depart a ~1.9 km, approche de 3 h jusqu'a un waypoint a 200 m a la verticale du site,
puis descente finale de 20 min dans un cone de glide slope jusqu'au contact (<= 10 cm/s).
"""
import argparse
from pathlib import Path

import numpy as np

from autonomy.ryugu.dynamics import RyuguModel, acaf_to_hill, hill_to_acaf, sun_vector_acaf
from autonomy.ryugu.params import HAYABUSA2, RYUGU
from autonomy.scvx.discretization import propagate_ballistic, propagate_impulsive
from autonomy.scvx.impulsive_landing import (ImpulsiveLandingProblem, SCvxOptions,
                                             solve_impulsive_landing)

# user inputs (landing.m) ----------------------------------------------------------------------
T_APPROACH = 3.0            # duree de la phase d'approche [h]
T_DESCENT = 20.0            # duree de la descente finale, du waypoint au contact [min]
DT1 = 10 * 60.0             # pas de temps avant la grille fine [s]
DT_FINAL = 5.0              # duree couverte par la grille fine, a la fin [min]
DT2 = 10.0                  # pas de temps de la grille fine [s]
VF_MAX = 0.1 * 1e-3         # vitesse max au contact [km/s]
ALT_WP1 = 0.2               # altitude du waypoint au-dessus du site [km]
DR_KOZ = 0.2                # marge de la KOZ autour de l'ellipsoide [km]
R_APPROACH = 0.6            # rayon de la sphere d'approche [km]
PHI_GSC = 10.0              # demi-angle du cone de glide slope [deg]
N_SCVX = 100                # nb max d'iterations SCvx
# non utilises dans landing.m : phase_d = 60 deg, sph_land = [220; -20] deg, R_freefall = 8.5 m

# etat de depart et site d'atterrissage, en Hill (codes en dur dans landing.m)
X_DEPART_HILL = np.array([0.011772567828941, 0.983357846145417, 1.678006156350105,
                          0.000000263918329, -0.000094799746837, 0.000069258870126])
R_LAND_HILL = np.array([-0.29419, 0.26999, -0.15132])


def time_grid(t_approach=T_APPROACH, t_descent=T_DESCENT, dt1=DT1, dt_final=DT_FINAL, dt2=DT2):
    """Grille de landing.m : pas dt1, puis dt2 sur les dt_final dernieres minutes."""
    tof = t_approach * 3600 + t_descent * 60
    m1 = int(np.floor((tof - dt_final * 60) / dt1))
    t1 = np.linspace(0.0, m1 * dt1, m1 + 1)
    m2 = int(np.floor((tof - t1[-1]) / dt2))
    t2 = np.linspace(t1[-1] + dt2, tof, m2)
    tspan = np.concatenate([t1, t2])
    t_wp = tof - t_descent * 60
    idx = np.flatnonzero(np.isclose(tspan, t_wp, rtol=0.0, atol=1e-9))
    if idx.size != 1:   # landing.m plante dans ce cas (find renvoie [])
        raise ValueError(f"t_wp = {t_wp} s ne tombe pas sur un noeud de la grille")
    return tspan, int(idx[0])


def build_problem(ast=RYUGU, sc=HAYABUSA2):
    """Construit le probleme, le modele et la reference initiale exactement comme landing.m."""
    tspan, idx_wp = time_grid()
    tof = tspan[-1]
    x0 = hill_to_acaf(0.0, 0.0, ast.omg) @ X_DEPART_HILL
    # NB : le site est donne a vitesse nulle en Hill, d'ou une vitesse non nulle en ACAF ; seule
    # la position est utilisee comme contrainte (la vitesse au contact est bornee a part).
    xf = hill_to_acaf(tof, 0.0, ast.omg) @ np.concatenate([R_LAND_HILL, np.zeros(3)])
    v_gsc = xf[:3] / np.linalg.norm(xf[:3])         # axe du cone = direction radiale du site
    x_wp = np.concatenate([xf[:3] + ALT_WP1 * v_gsc, np.zeros(3)])

    p = ImpulsiveLandingProblem(
        tspan=tspan, x0=x0, xf=xf, idx_wp=idx_wp, x_wp=x_wp,
        wp_tol_r=1e-2, wp_tol_v=1e-5,                # 10 m, 1 cm/s
        dv_min=sc.dVmin * 1e-3, dv_max=sc.dVmax * 1e-3,
        koz_axes=ast.axes + DR_KOZ, r_approach=R_APPROACH,
        gsc_axis=v_gsc, gsc_half_angle=PHI_GSC, vf_max=VF_MAX, w1=1e1, w2=0.0)

    sun = np.array([sun_vector_acaf(t, ast.a, ast.omg) for t in tspan])
    model = RyuguModel(ast, sc, sun)

    # [MATLAB] la trajectoire initiale (controle nul) utilise rs_acaf(:,i) avec i = Nt, reste de
    # la boucle precedente : direction du Soleil du dernier noeud sur toute la propagation.
    X_ref0 = propagate_ballistic(model.f, tspan, x0, k=len(tspan) - 1)
    U_ref0 = np.full((len(tspan), 3), p.dv_min)
    return p, model, X_ref0, U_ref0


def postprocess(p, model, res, n_dense=20):
    """Resultats affiches par landing.m + verifs des contraintes sur la trajectoire non lineaire."""
    X_n, T_d, X_d = propagate_impulsive(model.f, p.tspan, p.x0, res.U, p.B, n_dense=n_dense)
    u_norm = np.linalg.norm(res.U, axis=1)
    idx_tcm = np.flatnonzero(u_norm)
    rf = p.xf[:3]

    # glide slope apres le waypoint (sur la trajectoire dense)
    sel = T_d >= p.tspan[p.idx_wp] - 1e-9
    d = X_d[sel, :3] - rf
    nd = np.linalg.norm(d, axis=1)
    ok = nd > 1e-3          # hors dernier metre (au contact, la "distance" = erreur d'atterrissage)
    gsc_angle = np.degrees(np.arccos(np.clip(d[ok] @ p.gsc_axis / nd[ok], -1, 1)))

    W = np.diag(1.0 / p.koz_axes ** 2)
    sel_koz = T_d <= p.tspan[p.idx_wp - 2] + 1e-9   # noeuds ou la KOZ est imposee
    koz_level = np.einsum("ij,jk,ik->i", X_d[sel_koz, :3], W, X_d[sel_koz, :3])

    return dict(
        tof_h=p.tspan[-1] / 3600,
        landing_error_m=np.linalg.norm(X_n[-1, :3] - rf) * 1e3,
        contact_speed_m_s=np.linalg.norm(X_n[-1, 3:]) * 1e3,
        wp_error_m=np.linalg.norm(X_n[p.idx_wp, :3] - p.x_wp[:3]) * 1e3,
        dv_total_m_s=u_norm[idx_tcm].sum() * 1e3,
        dv_l1_m_s=np.abs(res.U).sum() * 1e3,
        n_tcm=len(idx_tcm), t_tcm=p.tspan[idx_tcm], u_tcm=res.U[idx_tcm],
        gsc_max_angle_deg=gsc_angle.max() if gsc_angle.size else np.nan,
        koz_min_level=koz_level.min(),               # >= 1 : hors de la KOZ
        T_dense=T_d, X_dense=X_d, X_nodes=X_n,
    )


def print_summary(res, out):
    print("------------- Landing Phase --------------")
    print(f"Total TOF              : {out['tof_h']:4.2f} [h]")
    print(f"Final descent duration : {T_DESCENT:4.2f} [min]")
    print(f"Landing Error          : {out['landing_error_m']:6.4f} [m]")
    print(f"Total Delta V          : {out['dv_total_m_s']:6.4f} [m/s]")
    print("------------------------------------------")
    print(f"SCvx : {'converge' if res.converged else 'NON converge'}, {res.n_iter} iterations, "
          f"{res.runtime:.1f} s")
    print(f"Nb de TCM : {out['n_tcm']} | ΔV L1 : {out['dv_l1_m_s']:.4f} m/s | "
          f"vitesse au contact : {out['contact_speed_m_s']:.4f} m/s | "
          f"erreur au waypoint : {out['wp_error_m']:.3f} m")
    print(f"Angle max / axe du cone apres le waypoint (hors dernier metre) : "
          f"{out['gsc_max_angle_deg']:.2f} deg (limite {PHI_GSC} deg, imposee aux noeuds seulement)")
    print(f"KOZ : min de r^T W r = {out['koz_min_level']:.4f} (>= 1 hors KOZ)")


def plot(p, out, ast=RYUGU, save_dir=None):
    import matplotlib
    if save_dir is not None:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    X_d = out["X_dense"]
    fig = plt.figure(figsize=(11, 5))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    u, v = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
    ax.plot_surface(ast.Ba * np.cos(u) * np.sin(v), ast.Bb * np.sin(u) * np.sin(v),
                    ast.Bc * np.cos(v), color="w", edgecolor=(0.7, 0.7, 0.7), lw=0.3, alpha=1)
    ax.plot(*X_d[:, :3].T, lw=1)
    ax.plot(*p.x_wp[:3], "r.", ms=10, label="waypoint")
    ax.plot(*p.x0[:3], "b.", ms=10, label="depart")
    ax.set(xlabel="x [km]", ylabel="y [km]", zlabel="z [km]", title="Repere ACAF",
           xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2))
    ax.set_box_aspect((1, 1, 1))
    ax.legend()

    ax2 = fig.add_subplot(1, 2, 2)
    T_d = out["T_dense"]
    alt = np.linalg.norm(X_d[:, :3] - p.xf[:3], axis=1) * 1e3
    ax2.semilogy(T_d / 60, np.maximum(alt, 1e-3), label="distance au site [m]")
    ax2.semilogy(T_d / 60, np.linalg.norm(X_d[:, 3:], axis=1) * 1e3, label="vitesse [m/s]")
    for t in out["t_tcm"]:
        ax2.axvline(t / 60, color="k", lw=0.3, alpha=0.4)
    ax2.axvline(p.tspan[p.idx_wp] / 60, color="r", lw=1, label="waypoint")
    ax2.set(xlabel="t [min]", title="Distance au site, vitesse (traits fins = TCM)")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend()
    fig.tight_layout()
    if save_dir is not None:
        save_dir = Path(save_dir)
        save_dir.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_dir / "ryugu_landing.png", dpi=150)
    else:
        plt.show()
    return fig


def run(opts=None, do_plot=True, save_dir=None):
    p, model, X_ref0, U_ref0 = build_problem()
    opts = opts or SCvxOptions(max_iter=N_SCVX)
    res = solve_impulsive_landing(p, model.f, model.jac, X_ref0, U_ref0, opts)
    out = postprocess(p, model, res)
    print()
    print_summary(res, out)
    # trajectoire en Hill (X_opt_hill de landing.m, avec la bonne matrice inverse)
    out["X_dense_hill"] = np.array([acaf_to_hill(t, 0.0, RYUGU.omg) @ x
                                    for t, x in zip(out["T_dense"], out["X_dense"])])
    if do_plot:
        plot(p, out, save_dir=save_dir)
    return p, res, out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save-dir", default=None, help="enregistre la figure au lieu de l'afficher")
    ap.add_argument("--save-npz", default=None, help="enregistre U, X et les resultats (.npz)")
    a = ap.parse_args()
    p, res, out = run(do_plot=not a.no_plot, save_dir=a.save_dir)
    if a.save_npz:
        np.savez(a.save_npz, tspan=p.tspan, U=res.U, X=res.X, X_nonlin=res.X_nonlin,
                 **{k: v for k, v in out.items() if np.isscalar(v)})
