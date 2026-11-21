"""Critique croisee c1 : (1) 6 etats (prior b_v 300 ug sur 3 axes) vs 4 etats (axial seul) sous verite axiale : sigma de position avant/apres TRN, saut a l'arrivee de la TRN.
(2) facteur d'echelle axial s_az : etat 14 ajoute ; nav : dv' = ... - s_az ||a|| u_hat ; canal poussee : y = (delta - s_az)||u|| (1er ordre). Rang."""
import io, contextlib, numpy as np
from scipy.linalg import expm
with contextlib.redirect_stdout(io.StringIO()):
    import obs6 as O
ug = O.ug
# (1)
for lab, kw in [('6 etats, prior b_v 300 ug x3', dict(bang=True, sbv=300)), ('4 etats (axial 300, transverse 0)', dict(bang=True, sbv=300, sbvt=1e-3))]:
    out = O.run(**kw)
    sr = lambda j: np.sqrt(np.trace(out[j][:2, :2]))      # sigma horizontal
    print(f'{lab:36s} sigma_r horiz. j20 {sr(20):6.1f} m, j24 {sr(24):6.1f} m, j25 {sr(25):6.1f} m, j28 {sr(28):5.1f} m, j38 {sr(38):5.1f} m | s(delta) j24 {100*np.sqrt(out[24][12,12]):.3f} %')
# (2) facteur d'echelle : modele a 14 etats
def run_s(nav=True, thr=True, prior=False):
    NX = 14; R0, u0 = O.frame(4); Inf = np.zeros((NX, NX)); Ph_t = np.eye(NX)
    for j in O.J:
        Rj, uj = O.frame(j) if j >= 4 else (R0, u0); a = O.AB[j]; Hs = []; Rs = []
        if nav and O.hh[j] < 20e3: h = np.zeros(NX); h[2] = 1; Hs.append(h); Rs.append((1 + 0.01 * O.hh[j]) ** 2)
        if nav and O.hh[j] < 5e3:
            for k in range(3): h = np.zeros(NX); h[k] = 1; Hs.append(h); Rs.append(400.0)
        if thr and a > 0:
            h = np.zeros(NX); h[6:9] = -uj; h[9:12] = -(Rj.T @ uj); h[12] = a; h[13] = -a * (1 - 0.02); Hs.append(h); Rs.append(O.SIGA ** 2)
        if Hs:
            H = np.array(Hs); Inf += Ph_t.T @ H.T @ np.diag(1 / np.array(Rs)) @ H @ Ph_t
        F = np.zeros((NX, NX)); F[:3, 3:6] = np.eye(3); F[3:6, :3] = O.G; F[3:6, 6:9] = -np.eye(3); F[3:6, 9:12] = -Rj; F[3:6, 13] = -a * (1 - 0.02) * uj
        Ph_t = expm(F * O.dt) @ Ph_t
    keep = [0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13]   # modele 'code' + s_az : b_s, b_par, delta, s_az
    I2 = Inf[np.ix_(keep, keep)]; D = np.sqrt(np.maximum(np.diag(I2), 1e-300)); s = np.linalg.svd(I2 / np.outer(D, D), compute_uv=False)
    r = int(np.sum(s > 1e-9 * s[0])); C = np.linalg.pinv(I2)
    return r, len(keep), s[-1] / s[0]
for lab, kw in [('nav + canal poussee', {}), ('canal poussee seul', dict(nav=False)), ('nav seule', dict(thr=False))]:
    r, n, c = run_s(**kw); print(f's_az : {lab:22s} rang {r}/{n} (val. sing. min/max {c:.1e})')
