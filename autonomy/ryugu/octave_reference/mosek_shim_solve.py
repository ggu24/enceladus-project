"""Resout un probleme au format mosekopt (lineaire + cones affines) avec CVXPY/Clarabel.

    min c'x  s.c.  blc <= a x <= buc,  blx <= x <= bux,  (f x + g)[bloc] dans Q^d pour chaque cone

Usage : python3 mosek_shim_solve.py in.mat out.mat
"""
import sys

import cvxpy as cp
import numpy as np
import scipy.io as sio
import scipy.sparse as sp


def main(fin, fout):
    d = sio.loadmat(fin)
    c = np.asarray(d["c"], float).ravel()
    A = sp.csr_matrix(d["a"])
    blc, buc = (np.asarray(d[k], float).ravel() for k in ("blc", "buc"))
    blx, bux = (np.asarray(d[k], float).ravel() for k in ("blx", "bux"))
    F = sp.csr_matrix(d["f"])
    g = np.asarray(d["g"], float).ravel()
    cones = np.asarray(d["cones"], float).ravel().astype(int)

    n = c.size
    x = cp.Variable(n)
    cons = []
    m = np.isfinite(blx)
    cons.append(x[m] >= blx[m])
    m = np.isfinite(bux)
    cons.append(x[m] <= bux[m])
    eq = np.isfinite(blc) & np.isfinite(buc) & (blc == buc)
    if eq.any():
        cons.append(A[eq] @ x == blc[eq])
    lo = np.isfinite(blc) & ~eq
    if lo.any():
        cons.append(A[lo] @ x >= blc[lo])
    up = np.isfinite(buc) & ~eq
    if up.any():
        cons.append(A[up] @ x <= buc[up])

    row = 0
    blocks = []
    for typ, dim in zip(cones[0::2], cones[1::2]):
        assert typ == 0, "seuls les cones quadratiques (MSK_CT_QUAD) sont geres"
        blocks.append((row, dim))
        row += dim
    assert row == F.shape[0]
    # cones de dim 2 (|u| <= s) : equivalent lineaire, plus robuste que des SOC de dim 2
    two = [r0 for r0, dim in blocks if dim == 2]
    if two:
        r0 = np.array(two)
        T, Uu = F[r0], F[r0 + 1]
        cons += [T @ x + g[r0] >= Uu @ x + g[r0 + 1], T @ x + g[r0] >= -(Uu @ x + g[r0 + 1])]
    for r0, dim in blocks:
        if dim > 2:
            cons.append(cp.SOC(F[r0] @ x + g[r0], F[r0 + 1:r0 + dim] @ x + g[r0 + 1:r0 + dim]))

    prob = cp.Problem(cp.Minimize(c @ x), cons)
    try:
        prob.solve(solver="CLARABEL", tol_gap_abs=1e-12, tol_gap_rel=1e-10, tol_feas=1e-12,
                   max_iter=500)
        status = prob.status
    except cp.SolverError as e:
        status = f"solver_error: {e}"
    ok = status in ("optimal", "optimal_inaccurate")
    xx = x.value if ok else np.zeros(n)

    if ok:
        # emulation du presolve de MOSEK : |u| <= s avec s fixe a 0 => u = 0 exactement
        fixed0 = np.zeros(n, bool)
        fixed0 |= np.isfinite(blx) & (blx == 0) & (bux == 0)
        Asing = A[eq]
        nnz = np.diff(Asing.indptr)
        for i in np.flatnonzero((nnz == 1) & (blc[eq] == 0)):
            fixed0[Asing.indices[Asing.indptr[i]]] = True
        for r0, dim in blocks:
            if dim != 2 or g[r0] != 0 or g[r0 + 1] != 0:
                continue
            rt, ru = F[r0], F[r0 + 1]
            if rt.nnz == 1 and ru.nnz == 1 and fixed0[rt.indices[0]]:
                xx[ru.indices[0]] = 0.0

    sio.savemat(fout, dict(xx=xx.reshape(-1, 1),
                           prosta="PRIMAL_AND_DUAL_FEASIBLE" if ok else f"SHIM_{status.upper()}",
                           pobjval=float(c @ xx)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
