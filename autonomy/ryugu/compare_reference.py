"""Compare le port Python a une execution de landing.m (MATLAB+MOSEK ou Octave+shims).

    python -m autonomy.ryugu.compare_reference                      # reference Octave du repo
    python -m autonomy.ryugu.compare_reference matlab_result.mat    # ton propre run MATLAB

Le .mat doit contenir au moins U_msk_opt ; dV_total, X_msk_opt, X_opt_acaf, Xf, i_scvx et Ntcm
sont utilises s'ils sont presents. Dans MATLAB, apres landing.m :
    save('matlab_result.mat','U_msk_opt','X_msk_opt','dV_total','i_scvx','X_opt_acaf','Xf','Ntcm')
"""
import sys
from pathlib import Path

import numpy as np

from autonomy.ryugu.landing import build_problem, postprocess
from autonomy.scvx.impulsive_landing import SCvxOptions, solve_impulsive_landing

REF = Path(__file__).parent / "octave_reference" / "reference_octave.npz"


def load_reference(path=None):
    if path is None:
        d = np.load(REF)
        return {k: d[k] for k in d.files}
    import scipy.io as sio
    m = sio.loadmat(path, squeeze_me=True)
    ref = dict(U=np.atleast_2d(m["U_msk_opt"]).T)
    if "X_msk_opt" in m:
        ref["X"] = np.atleast_2d(m["X_msk_opt"]).T
    if "dV_total" in m:
        ref["dv_total_m_s"] = float(m["dV_total"]) * 1e3
    if "X_opt_acaf" in m and "Xf" in m:
        ref["landing_error_m"] = np.linalg.norm(m["X_opt_acaf"][:3, -1] - m["Xf"][:3]) * 1e3
    for k_mat, k in (("i_scvx", "n_iter"), ("Ntcm", "n_tcm")):
        if k_mat in m:
            ref[k] = int(m[k_mat])
    return ref


def compare(ref, verbose=True):
    p, model, X0, U0 = build_problem()
    res = solve_impulsive_landing(p, model.f, model.jac, X0, U0, SCvxOptions(verbose=False))
    out = postprocess(p, model, res)
    U_ref, U_py = ref["U"], res.U
    nz_ref = np.flatnonzero(np.linalg.norm(U_ref, axis=1))
    nz_py = np.flatnonzero(np.linalg.norm(U_py, axis=1))
    diff = dict(
        du_max_m_s=np.linalg.norm(U_ref - U_py, axis=1).max() * 1e3,
        dr_max_m=(np.linalg.norm(ref["X"][:, :3] - res.X[:, :3], axis=1).max() * 1e3
                  if "X" in ref else np.nan),
        same_tcm_nodes=np.array_equal(nz_ref, nz_py),
    )
    if verbose:
        row = lambda name, a, b, fmt: print(f"{name:26s}{format(a, fmt):>16s}{format(b, fmt):>12s}")
        print(f"{'':26s}{'reference':>16s}{'Python':>12s}")
        row("iterations SCvx", ref.get("n_iter", np.nan), res.n_iter, ".0f")
        row("ΔV total [m/s]", ref.get("dv_total_m_s", np.nan), out["dv_total_m_s"], ".6f")
        row("erreur atterrissage [m]", ref.get("landing_error_m", np.nan), out["landing_error_m"], ".4f")
        row("nb de TCM", len(nz_ref), out["n_tcm"], ".0f")
        print(f"memes noeuds de TCM : {diff['same_tcm_nodes']}  ({nz_py.tolist()})")
        print(f"max_k ||u_ref - u_py|| = {diff['du_max_m_s']:.2e} m/s")
        print(f"max_k ||r_ref - r_py|| = {diff['dr_max_m']:.2e} m   (solution du SOCP)")
    return res, out, diff


if __name__ == "__main__":
    compare(load_reference(sys.argv[1] if len(sys.argv) > 1 else None))
