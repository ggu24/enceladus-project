"""[Ingenieur 21 nov. nuit c1] Tests unitaires courts du patch bframe=2 (sans SEMpy, sans tirage MC).
On extrait par AST les fonctions Phi_Q, rb_update, bsite du code PATCHE (et Phi_Q du code d'ORIGINE) et on les execute avec des
globales minimales (gravite ponctuelle d'Encelade, C = I, L = 1, unites SI dans le repere du site).
T0 : bframe=0 -> Phi_Q patche == Phi_Q d'origine (NX = 9 et 12) a 0 pres.
T1 : jacobienne par differences finies de l'acceleration mecanisee a(bh, bvh) = a_mes - bsite(bh) (formule du code, l. wm) par rapport
     a (b_s, b_v) == bloc F[3:6, 6:9] et F[3:6, IBV:IBV+3] de Phi_Q (bframe=2), pour une poussee inclinee de 50 deg.
T2 : Phi de Phi_Q == integration numerique (solve_ivp) de dx/dt = F x sur dt = 45 s ; Qd symetrique, semi-definie positive.
T3 : jacobienne par differences finies de bsite par rapport aux etats == bloc de Tb_ (transformation de covariance du NEES).
T4 : filtre jouet (comme cycle3/ingenieur/tests/test_bframe.py) : verite = b_s (fixe site) + RB b_v (fixe poussee), poussee qui tourne
     de 0 a 60 deg (noeuds 10-29), mesure de position 5 m toutes les 45 s ; erreur relative du biais TOTAL vu dans le site,
     filtres bframe=0, 1, 2 ; trois cas : (i) 300 ug le long de la poussee, (ii) 300 ug fixe dans le site, (iii) les deux.
Usage : python3 -I test_bframe2.py <code patche> <code d'origine>"""
import ast, sys, json, numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp


def extract(path, names):
    src = open(path).read(); tree = ast.parse(src)
    return '\n\n'.join(ast.get_source_segment(src, n) for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names)


class Model: r_site = np.array([0.0, 0.0, -252.1e3])
class LD: T_max = 500.0
g0 = 9.80665e-6


def env(code, bframe, ebias):
    nx = 12 if ebias else 9
    G = dict(np=np, expm=expm, model=Model, C=np.eye(3), L=1.0, MU=7.211e9, NX=nx, EBIAS=ebias, QA=2.5e-7, QB=1e-12, QM=1e-6,
             BFRAME=bframe, RB=[np.eye(3)], IBV=nx, QBV=1e-12, ld=LD, ON=[0.0])
    nbv = {2: 3, 4: 1}.get(bframe, 0); G.update(NBV=nbv, NX=nx + nbv, BVH=[np.zeros(nbv)])
    exec(code, G); return G


P_NEW, P_OLD = sys.argv[1], sys.argv[2]
cn = extract(P_NEW, {'Phi_Q', 'rb_update', 'bsite', 'bvmat'}); co = extract(P_OLD, {'Phi_Q'})
res = {}
# T0
xh = np.r_[10.0, -20.0, 5.0, 0.1, 0.2, -0.3, np.log(3000.0)]
for eb in (0, 1):
    a = env(cn, 0, eb); b = env(co, 0, eb)
    Pa, Qa = a['Phi_Q'](xh, 45.0); Pb, Qb = b['Phi_Q'](xh, 45.0)
    res['T0_ebias%d_maxdiff' % eb] = float(max(np.abs(Pa - Pb).max(), np.abs(Qa - Qb).max()))
# T1-T3 (ebias=1 : indices des etats de carte conserves), pour bframe=2 et bframe=4
for BF in (2, 4):
    S_ = 'bf%d_' % BF
    E = env(cn, BF, 1); th = np.radians(50)
    e3 = np.array([np.sin(th), 0.0, np.cos(th)]); w = np.r_[0.6 * 500.0 / 3000.0 * e3, 0.0]; E['rb_update'](w, xh)
    RB = E['RB'][0]; res[S_ + 'T_RB_orthonorme'] = float(np.abs(RB.T @ RB - np.eye(3)).max()); res[S_ + 'T_RB_e3'] = float(np.abs(RB[:, 2] - e3).max())
    Phi, Qd = E['Phi_Q'](xh, 45.0); NX = E['NX']; IBV = E['IBV']
    nb = E['NBV']; assert IBV == 12 and NX == 12 + nb; Bm = RB if BF == 2 else RB[:, 2:3]; S_ = 'bf%d_' % BF
    F = np.zeros((NX, NX)); F[:3, 3:6] = np.eye(3)
    p = Model.r_site + xh[:3]; r = np.linalg.norm(p); u = p / r; Gm = 7.211e9 / r ** 3 * (3 * np.outer(u, u) - np.eye(3)); F[3:6, :3] = Gm
    ames = np.array([0.01, 0.02, 0.05]); bt = np.array([1e-4, -2e-4, 3e-4])
    def acc(bh, bv):   # acceleration mecanisee (repere site, C = I, L = 1) : a_mes + (b - bsite(bh)), b vrai fixe
        E['BVH'][0] = bv; return ames + (bt - E['bsite'](bh))
    h = 1e-6; J = np.zeros((3, 3 + nb))
    for k in range(3 + nb):
        d = np.zeros(3 + nb); d[k] = h
        J[:, k] = (acc(d[:3], d[3:]) - acc(-d[:3], -d[3:])) / (2 * h)
    F[3:6, 6:9] = J[:, :3]; F[3:6, IBV:IBV + nb] = J[:, 3:]
    res[S_ + 'T1_J_bs_vs_-I'] = float(np.abs(J[:, :3] + np.eye(3)).max()); res[S_ + 'T1_J_bv_vs_-Bm'] = float(np.abs(J[:, 3:] + Bm).max())
    res[S_ + 'T1_Phi_vs_expm(F_FD dt)'] = float(np.abs(Phi - expm(F * 45.0)).max())
    sol = solve_ivp(lambda t, y: (F @ y.reshape(NX, NX)).ravel(), (0, 45.0), np.eye(NX).ravel(), rtol=1e-11, atol=1e-13)
    res[S_ + 'T2_Phi_vs_ivp'] = float(np.abs(Phi - sol.y[:, -1].reshape(NX, NX)).max())
    res[S_ + 'T2_Qd_sym'] = float(np.abs(Qd - Qd.T).max()); res[S_ + 'T2_Qd_eigmin_rel'] = float(np.linalg.eigvalsh(Qd).min() / np.linalg.eigvalsh(Qd).max())
    res[S_ + 'T2_Qd_bv_bloc_vs_QBV_dt'] = float(Qd[IBV, IBV] / (1e-12 * 45.0))
    Tb = np.eye(NX)[:IBV]; Tb[6:9, IBV:IBV + nb] = Bm
    def tot(x): E['BVH'][0] = x[IBV:IBV + nb]; return np.r_[x[:6], E['bsite'](x[6:9]), x[9:12]]
    Jt = np.zeros((IBV, NX)); x0 = np.zeros(NX)
    for k in range(NX):
        d = np.zeros(NX); d[k] = h; Jt[:, k] = (tot(x0 + d) - tot(x0 - d)) / (2 * h)
    res[S_ + 'T3_Tb_vs_FD'] = float(np.abs(Jt - Tb).max())
    E['BVH'][0] = np.zeros(nb)
    if BF == 4:   # poussee nulle : ON = 0, colonne F de b_par nulle, bsite = b_s
        E['rb_update'](np.zeros(4), xh); Phi0, _ = E['Phi_Q'](xh, 45.0); E['BVH'][0] = np.ones(1)
        res[S_ + 'T5_moteur_eteint_Fcol'] = float(np.abs(Phi0[3:6, IBV]).max()); res[S_ + 'T5_bsite_eteint'] = float(np.abs(E['bsite'](np.zeros(3))).max())




# T4 filtre jouet
def toy(bf, bs_t, bv_t, seed=7):
    Et = env(cn, 2, 0); Ef = env(cn, bf, 0); rng = np.random.default_rng(seed); nxf = Ef['NX']
    z = np.r_[rng.normal(0, 50, 3), rng.normal(0, 0.3, 3), bs_t, bv_t]
    xf = np.zeros(nxf); s0 = 300 * g0; P = np.diag([50.0 ** 2] * 3 + [0.3 ** 2] * 3 + [s0 ** 2] * (nxf - 6))
    H = np.zeros((3, nxf)); H[:, :3] = np.eye(3); Hz = np.zeros((3, 12)); Hz[:, :3] = np.eye(3); err = []
    for k in range(40):
        a = 0.0 if k < 10 else np.radians(60) * min(1.0, (k - 10) / 20.0)
        w = np.r_[0.5 * 500.0 / 3000.0 * np.array([np.sin(a), 0.0, np.cos(a)]), 0.0]
        Et['rb_update'](w, xh); Ef['rb_update'](w, xh)
        Pt, Qt = Et['Phi_Q'](xh, 45.0); z = Pt @ z; z[:6] += np.linalg.cholesky(Qt[:6, :6] + 1e-18 * np.eye(6)) @ rng.standard_normal(6)
        Pf, Qf = Ef['Phi_Q'](xh, 45.0); xf = Pf @ xf; P = Pf @ P @ Pf.T + Qf
        y = z[:3] + 5.0 * rng.standard_normal(3); S = H @ P @ H.T + 25 * np.eye(3); K = P @ H.T @ np.linalg.inv(S)
        xf = xf + K @ (y - H @ xf); IK = np.eye(nxf) - K @ H; P = IK @ P @ IK.T + K @ (25 * np.eye(3)) @ K.T
        R = Et['RB'][0]; btrue = z[6:9] + R @ z[9:12]
        if bf == 2: bhat = xf[6:9] + R @ xf[9:12]
        elif bf == 4: bhat = xf[6:9] + R[:, 2] * xf[9]
        elif bf == 1: bhat = R @ xf[6:9]
        else: bhat = xf[6:9]
        err.append(float(np.linalg.norm(btrue - bhat) / (300 * g0)))
    return dict(pre_5_9=round(max(err[5:10]), 3), max_30_39=round(max(err[30:]), 3), final=round(err[-1], 3))


cases = {'(i) 300 ug poussee': (np.zeros(3), np.array([0, 0, 300 * g0])), '(ii) 300 ug site': (np.array([300 * g0, 0, 0]) / np.sqrt(1), np.zeros(3)),
         '(iii) les deux': (np.array([0, 0, 300 * g0]), np.array([0, 0, 300 * g0]))}
T4 = {c: {'bframe=%d' % bf: toy(bf, *v) for bf in (0, 1, 2, 4)} for c, v in cases.items()}
print(json.dumps(res, indent=1)); print(json.dumps(T4, indent=1))
ok = res['T0_ebias0_maxdiff'] == 0 and res['T0_ebias1_maxdiff'] == 0 and res['bf4_T5_moteur_eteint_Fcol'] == 0 and res['bf4_T5_bsite_eteint'] == 0
for S_ in ('bf2_', 'bf4_'):
    ok = ok and (res[S_ + 'T1_J_bs_vs_-I'] < 1e-8 and res[S_ + 'T1_J_bv_vs_-Bm'] < 1e-8 and res[S_ + 'T1_Phi_vs_expm(F_FD dt)'] < 1e-7
                 and res[S_ + 'T2_Phi_vs_ivp'] < 1e-6 and res[S_ + 'T2_Qd_sym'] == 0 and res[S_ + 'T3_Tb_vs_FD'] < 1e-8)
print('UNITAIRES', 'PASS' if ok else 'FAIL')
