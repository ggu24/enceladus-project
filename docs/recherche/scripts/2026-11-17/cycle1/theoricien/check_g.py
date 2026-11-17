"""Verifs : (1) g_j centre >= m_j exact (double integrateur 3-D, cvxpy, sans Parameter) ; (2) m_j vs statistique du 15 ; (3) convexite du g centre (point milieu, 1-D)."""
import numpy as np, cvxpy as cp
rng = np.random.default_rng(1); T = 180.0; wr, wv = 30.0, 0.5
def soft(x, w): return np.sign(x) * np.maximum(np.abs(x) - w, 0)
def g_c(dr, dv):
    dvp = soft(dv, wv); s = np.maximum(np.abs(dr + T * (dv - dvp / 2)) - wr, 0)
    return np.linalg.norm(T * np.abs(dvp) + 4 * s) / T**2
def g_15(dr, dv): return np.linalg.norm(4 * np.maximum(np.abs(dr) - wr, 0) + 3 * T * np.abs(dv)) / T**2
def m_ex(dr, dv):
    d, e, t = cp.Variable(3), cp.Variable(3), cp.Variable()
    p = dr + T * dv - d; q = T * dv - T * e
    cp.Problem(cp.Minimize(t), [cp.norm(q - 4 * p) <= t, cp.norm(4 * p - 3 * q) <= t, cp.abs(d) <= wr, cp.abs(e) <= wv]).solve(solver='CLARABEL')
    return max(float(t.value), 0) / T**2
viol, rc, r15 = 0, [], []
for _ in range(300):
    dr = rng.standard_normal(3) * 17 * rng.choice([1, 3]); dv = rng.standard_normal(3) * 0.05 * rng.choice([1, 5])
    m = m_ex(dr, dv); gc = g_c(dr, dv); g5 = g_15(dr, dv)
    viol += gc < m - 1e-7
    if gc > 1e-9: rc.append(m / gc)
    if g5 > 1e-9: r15.append(m / g5)
print(f"(1) g_centre < m_exact : {viol}/300 ; m/g_centre (cas g>0, n={len(rc)}) median {np.median(rc):.3f} min {np.min(rc):.3f} max {np.max(rc):.3f}")
print(f"(2) m/g_15 (n={len(r15)}) median {np.median(r15):.3f} max {np.max(r15):.3f}")
bad = 0
for _ in range(20000):
    x = (rng.standard_normal(1) * 40, rng.standard_normal(1) * 0.8); y = (rng.standard_normal(1) * 40, rng.standard_normal(1) * 0.8)
    mid = g_c((x[0] + y[0]) / 2, (x[1] + y[1]) / 2); bad += mid > (g_c(*x) + g_c(*y)) / 2 + 1e-12
print(f"(3) violations du point milieu (g centre, 1-D) : {bad}/20000")
