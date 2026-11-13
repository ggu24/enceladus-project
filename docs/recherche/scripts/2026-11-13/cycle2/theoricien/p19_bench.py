"""Banc P19 a l'echelle (Theoricien, cycle 2). Hypotheses : hypotheses.md (meme dossier).
Usage : python p19_bench.py LANDER DENS IFOV H0 N SEED [dc pf sig]
  LANDER in {L4, ENCORE, L4lo, L4hi} ; DENS = facteur sur 1000 obstacles (1 ou 0.25) ; IFOV (rad) ; H0 (m) ; N essais MC.
Sortie : JSON (une ligne par politique et eps) sur stdout + fichier res_<tag>.json.
"""
import sys, json, time, numpy as np
from scipy.signal import fftconvolve

G = 0.1135; VD = 2.5; HT = 20.0           # g, vitesse de descente imposee, hauteur de fin de divert
LANDERS = dict(L4=0.6, L4lo=0.45, L4hi=0.8, ENCORE=0.12, ENCOREeff=0.065)  # ENCOREeff : portee LCvx reelle avec freinage vertical (lcvx_check)
MASS = dict(L4=700., L4lo=700., L4hi=700., ENCORE=3000., ENCOREeff=3000.); ISP = dict(L4=300., L4lo=300., L4hi=300., ENCORE=370., ENCOREeff=370.)
L = 125.0; DX = 0.5; NG = int(L / DX); XS = (np.arange(NG) + 0.5) * DX - L / 2
XX, YY = np.meshgrid(XS, XS, indexing='ij')
RL = 2.0; HALF_FOV = np.deg2rad(5.5)
BINS = [(0.5, 1.5, 1.0), (1.5, 4.0, 2.75), (4.0, 10.0, 7.0)]   # (smin, smax, taille representative)
EPS = [0.0, 0.005, 0.01, 0.02, 0.05]   # 0.0 = regle 'risque minimal atteignable' (ergols ~gratuits, cf. lcvx_check)
RCAND = 60.0

def disk(r):
    n = int(np.ceil(r / DX)); u = np.arange(-n, n + 1) * DX
    return (u[:, None] ** 2 + u[None] ** 2 <= r * r).astype(float)

def p_res(s, delta, dc):   # proba de manquer un obstacle de taille s avec pixel au sol delta
    z = (delta * 0.5 / s - dc) / (0.2 * dc)
    return 1.0 / (1.0 + np.exp(-np.clip(z, -50, 50)))

def reach(T, a):            # distance repos-a-repos atteignable en T
    return a * max(T, 0) ** 2 / 4

def dv_move(d, T, a):       # dv minimal bang-croisiere-bang
    if d <= 1e-9: return 0.0
    disc = T * T - 4 * d / a
    if disc < 0: return np.inf
    t1 = (T - np.sqrt(disc)) / 2
    return 2 * a * t1

class Trial:
    def __init__(self, rng, dens, ifov, dc, pf, sig, kmar=2.0):
        n = rng.poisson(1000 * dens)
        C = rng.uniform(-L / 2, L / 2, (n, 2)); s = rng.uniform(0.2, 10.0, n)
        k = s >= 0.5; self.C, self.s = C[k], s[k]
        self.undet = rng.random(len(self.s)) < pf
        self.det = np.zeros(len(self.s), bool)
        self.kmar = kmar; self.rng = rng; self.ifov = ifov; self.dc = dc; self.pf = pf; self.sig = sig
        self.lam = [1000 * dens * (b[1] - b[0]) / 9.8 / L ** 2 for b in BINS]
        self.qr = [np.ones((NG, NG)) for _ in BINS]   # produit des p_res (sans plancher)
        self.ker_u = [disk(RL + b[2] / 2 + kmar * sig) for b in BINS]
        self.exc = np.zeros((NG, NG), bool)
    def paint(self, idx):   # exclusion exacte : disque de rayon RL + s/2 + 2 sig autour de chaque obstacle detecte
        for i in idx:
            r = RL + self.s[i] / 2 + self.kmar * self.sig; c = self.C[i]
            i0 = max(int((c[0] - r + L / 2) / DX), 0); i1 = min(int((c[0] + r + L / 2) / DX) + 1, NG)
            j0 = max(int((c[1] - r + L / 2) / DX), 0); j1 = min(int((c[1] + r + L / 2) / DX) + 1, NG)
            if i1 <= i0 or j1 <= j0: continue
            sub = (XX[i0:i1, j0:j1] - c[0]) ** 2 + (YY[i0:i1, j0:j1] - c[1]) ** 2 < r * r
            self.exc[i0:i1, j0:j1] |= sub
    def copy_state(self):
        return (self.det.copy(), [q.copy() for q in self.qr], self.exc.copy())
    def set_state(self, st):
        self.det = st[0].copy(); self.qr = [q.copy() for q in st[1]]; self.exc = st[2].copy()
    def survey(self, h, pos, target=None):
        pos = np.asarray(pos, float)
        if target is None: u = np.array([1.0, 0.0]); th = 0.0
        else:
            dvec = np.asarray(target) - pos; dd = np.linalg.norm(dvec)
            u = dvec / dd if dd > 1e-6 else np.array([1.0, 0.0]); th = np.arctan2(dd, h)
        rho = h / np.cos(th); w = 2 * rho * np.tan(HALF_FOV)
        gc = pos + h * np.tan(th) * u
        delta = self.ifov * h / np.cos(th) ** 2
        # coordonnees dans le repere de l'empreinte
        dxg, dyg = XX - gc[0], YY - gc[1]
        a_ = dxg * u[0] + dyg * u[1]; b_ = -dxg * u[1] + dyg * u[0]
        inside = (np.abs(a_) <= w / 2 / np.cos(th)) & (np.abs(b_) <= w / 2)
        for i, b in enumerate(BINS):
            self.qr[i][inside] *= p_res(b[2], delta, self.dc)
        dc_ = self.C - gc; ao = dc_ @ u; bo = dc_ @ np.array([-u[1], u[0]])
        ins = (np.abs(ao) <= w / 2 / np.cos(th)) & (np.abs(bo) <= w / 2)
        pm = p_res(self.s, delta, self.dc)
        hit = ins & (~self.undet) & (self.rng.random(len(self.s)) > pm)
        self.paint(np.where(hit & ~self.det)[0]); self.det |= hit
        return th, delta
    def risk_map(self):
        lin = np.zeros((NG, NG))
        for i, b in enumerate(BINS):
            q = self.pf + (1 - self.pf) * self.qr[i]
            lin += self.lam[i] * fftconvolve(q, self.ker_u[i], mode='same') * DX * DX
        R = 1 - np.exp(-np.maximum(lin, 0)); R[self.exc] = 1.0
        R[np.hypot(XX, YY) > RCAND] = 1.0
        return R
    def success(self, c, n=64):
        P = c + self.sig * self.rng.standard_normal((n, 2))
        if len(self.s) == 0: return 1.0
        d = np.linalg.norm(P[:, None] - self.C[None], axis=2) - self.s[None] / 2
        return float((d.min(1) > RL).mean())

def choose(R, pos, h, a, eps):
    T = (h - HT) / VD; dist = np.hypot(XX - pos[0], YY - pos[1])
    ok = dist <= reach(T, a)
    adm = ok & (R <= eps)
    if eps == 0.0:
        j = np.argmin(np.where(ok, R + 1e-6 * dist, np.inf)); cert = True
    elif adm.any():
        j = np.argmin(np.where(adm, dist, np.inf)); cert = True
    else:
        j = np.argmin(np.where(ok, R, np.inf)); cert = False
    c = np.array([XX.flat[j], YY.flat[j]])
    return c, dv_move(dist.flat[j], T, a), cert, R.flat[j]

def two_sites(R, a, h_from, h2):
    """A, B : les deux sites de risque mini (separes >= 10 m) parmi ceux du disque des candidats."""
    Rm = R.copy(); jA = np.argmin(Rm); A = np.array([XX.flat[jA], YY.flat[jA]])
    Rm[np.hypot(XX - A[0], YY - A[1]) < 10] = 2.0
    jB = np.argmin(Rm); B = np.array([XX.flat[jB], YY.flat[jB]])
    return A, B

def run(lander, dens, ifov, h0, N, seed, dc=0.15, pf=1e-3, sig=0.5, kmar=2.0):
    a = LANDERS[lander]; m = MASS[lander]; isp = ISP[lander]
    HG = [f * h0 for f in (1.0, 0.7, 0.5, 0.35, 0.2, 0.12)]
    MODES = ['nadir0', 'mid', 'tiltAB', 'overA']
    # cles de plan : ('splice',) ; (mode, i2, ic) avec HG[i2] = 2e releve, HG[ic] = engagement (ic >= i2)
    res = {}
    def add(key, e, succ, dv, cert):
        r = res.setdefault((key, e), [0., 0., 0., 0]); r[0] += succ; r[1] += dv; r[2] += cert; r[3] += 1
    t0 = time.time()
    for it in range(N):
        rng = np.random.default_rng([seed, it])
        tr = Trial(rng, dens, ifov, dc, pf, sig, kmar)
        tr.survey(h0, (0, 0)); st0 = tr.copy_state()
        R0 = tr.risk_map()
        # --- SPLICE a l'echelle : nadir a x=0 a h0*{1,.85,.7,.55,.35}, engagement a .35 h0
        for f in (0.85, 0.7, 0.55, 0.35): tr.survey(f * h0, (0, 0))
        R = tr.risk_map()
        for e in EPS:
            c, dv, cert, _ = choose(R, (0, 0), 0.35 * h0, a, e); add(('splice',), e, tr.success(c), dv, cert)
        for mode in MODES:
            for i2 in range(1, len(HG)):
                tr.set_state(st0)
                h2 = HG[i2]; T1 = (h0 - h2) / VD
                A, B = two_sites(R0, a, h0, h2); mid = (A + B) / 2
                if mode == 'nadir0': pos = np.zeros(2)
                elif mode in ('mid', 'tiltAB'): pos = mid
                else: pos = A
                d = np.linalg.norm(pos)
                if d > reach(T1, a):   # on va aussi loin que possible dans la direction voulue
                    pos = pos / d * reach(T1, a) * 0.999; d = np.linalg.norm(pos)
                dv0 = dv_move(d, T1, a)
                for ic in range(i2, len(HG)):
                    h = HG[ic]
                    if mode == 'tiltAB':
                        tr.survey(h, pos, A); tr.survey(h, pos, B)
                    else:
                        tr.survey(h, pos)
                    R = tr.risk_map()
                    for e in EPS:
                        c, dv, cert, _ = choose(R, pos, h, a, e)
                        add((mode, i2, ic), e, tr.success(c), dv0 + dv, cert)
        if it == 0: sys.stderr.write(f'1 essai : {time.time() - t0:.1f} s\n')
    out = []
    for (key, e), r in res.items():
        out.append(dict(plan='/'.join(map(str, key)), eps=e, succ=r[0] / r[3], dv=r[1] / r[3],
                        fuel_kg=m * (r[1] / r[3]) / (isp * 9.80665), cert=r[2] / r[3], n=r[3]))
    return out, HG

if __name__ == '__main__':
    lander, dens, ifov, h0, N, seed = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    kw = {}
    if len(sys.argv) > 7: kw['dc'] = float(sys.argv[7])
    if len(sys.argv) > 8: kw['pf'] = float(sys.argv[8])
    if len(sys.argv) > 9: kw['sig'] = float(sys.argv[9])
    if len(sys.argv) > 10: kw['kmar'] = float(sys.argv[10])
    out, HG = run(lander, dens, ifov, h0, N, seed, **kw)
    tag = f"{lander}_d{dens}_i{ifov}_h{int(h0)}_s{seed}" + ''.join(f"_{k}{v}" for k, v in kw.items())
    json.dump(dict(HG=HG, out=out, argv=sys.argv[1:]), open(f'res_{tag}.json', 'w'), indent=0)
    print(tag)
