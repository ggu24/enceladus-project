"""Figures et tableau d'un plan du SCvx (plan.npz écrit par les tests de autonomy/tests/).

Trois trajectoires : le plan X du SOCP (dynamique linéarisée + nu), son rejeu (les mêmes poussées dans la vraie
dynamique) et la référence Xb autour de laquelle on a linéarisé. Tant que nu != 0, plan et rejeu diffèrent : le plan
n'est pas réalisable. Ils coïncident quand le SCvx a convergé (nu = 0).

Deux erreurs de la vraie dynamique par rapport au plan :
  cumulée  : rejeu complet depuis x_i (Xr) - plan X           -> où on finit vraiment
  d'un pas : pas_exact depuis X[k] (Xp[k]) - X[k+1]           -> où, et de combien, le plan triche à chaque pas

Repère du site : x = e1 (sud ; au pôle : vers Saturne), y = e2 (est), z = e3 (verticale DU SITE, pas celle du lander).

Lancer depuis la racine du repo :  python -m autonomy.figures.plan  autonomy/tests/test_auto_<nom>
Écrit dans ce dossier : trajectoire.png, erreur.png, poussee.png, direction.png, etat.png, valeurs.csv
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BLEU, ORANGE, AQUA = '#2a78d6', '#eb6834', '#1baf7a'   # palette de référence, slots 1-3 (validés CVD)
ENCRE, GRIS, GRILLE = '#0b0b0b', '#8a8984', '#e6e5e0'


def fichier_resultat(nom):
    """Argument de la ligne de commande : un dossier de test (autonomy/tests/test_auto_<nom>) ou le .npz."""
    import glob
    if len(sys.argv) < 2:
        dispo = sorted(os.path.relpath(os.path.dirname(p)) for p in
                       glob.glob(os.path.join(os.path.dirname(__file__), '..', 'tests', '**', nom),
                                 recursive=True))
        sys.exit('donner un dossier de résultats, ex. python -m autonomy.figures.%s %s\ndisponibles : %s'
                 % (os.path.splitext(os.path.basename(__file__))[0], dispo[0] if dispo else '...', ', '.join(dispo)))
    a = sys.argv[1]
    return os.path.join(a, nom) if os.path.isdir(a) else a
AXES = [('x (e1, sud)', BLEU, '-'), ('y (e2, est)', ORANGE, '--'), ('z (e3, verticale du site)', AQUA, '-.')]

f = fichier_resultat('plan.npz')
d = np.load(f)
t, X, W, nu, Xb, Xr, Xp = d['t'], d['X'], d['W'], d['nu'], d['Xb'], d['Xr'], d['Xp']
L, R, r_site, C, SX = float(d['L']), float(d['R']), d['r_site'], d['C'], d['SX']
T_max, m_dry = float(d['T_max']), float(d['m_dry'])
N = len(W)
out = os.path.dirname(os.path.abspath(f))
os.makedirs(out, exist_ok=True)


def altitude(X):
    """Altitude vraie (km) : distance au centre d'Encelade moins R (r3 n'est pas l'altitude, la surface est courbe)."""
    return np.linalg.norm(r_site + X[:, :3] @ C.T, axis=1) - R


def verticale(X):
    """Verticale locale en chaque point, dans le repère du site."""
    rho = r_site + X[:, :3] @ C.T
    return (rho / np.linalg.norm(rho, axis=1, keepdims=True)) @ C


# ---- grandeurs dérivées --------------------------------------------------------------------------------------------
m_k = np.exp(X[:-1, 6])
Tvec = m_k[:, None] * W[:, :3] * L                              # poussée tenue sur [t_k, t_k+1] : T_k = m_k u_k (N)
Tn = np.linalg.norm(Tvec, axis=1)
Tdir = Tvec / np.maximum(Tn, 1e-12)[:, None]                    # direction unitaire (cosinus directeurs)
cos_v = np.einsum('ij,ij->i', Tdir, verticale(X[:-1]))
ang_vert = np.degrees(np.arccos(np.clip(cos_v, -1, 1)))         # 0° = pousse vers le haut local
v_k = X[:-1, 3:6]
cos_r = np.einsum('ij,ij->i', Tdir, -v_k) / np.maximum(np.linalg.norm(v_k, axis=1), 1e-12)
ang_retro = np.degrees(np.arccos(np.clip(cos_r, -1, 1)))        # 0° = pousse à l'opposé de la vitesse
nu_inf = np.abs(nu).max(axis=1)                                 # réduit : 1 = 1 km (position) ou 100 m/s (vitesse)
nu_phys = nu * SX                                               # km et km/s

err_r = (Xr[:, :3] - X[:, :3])                                  # erreur cumulée (km)
err_v = (Xr[:, 3:6] - X[:, 3:6]) * L                      # (m/s)
pas_r = np.linalg.norm(Xp[:, :3] - X[1:, :3], axis=1) * L  # erreur d'un pas (m)
pas_v = np.linalg.norm(Xp[:, 3:6] - X[1:, 3:6], axis=1) * L  # (m/s)
h, hr = altitude(X), altitude(Xr)
tm = (t - t[0]) / 60                                            # min depuis l'allumage
tc = 0.5 * (tm[:-1] + tm[1:])                                   # milieu des intervalles (commandes)

# ---- tableau nœud par nœud -----------------------------------------------------------------------------------------
cols = ['k', 't_s', 'r1_km', 'r2_km', 'r3_km', 'altitude_km', 'v1_ms', 'v2_ms', 'v3_ms', 'vitesse_ms', 'masse_kg',
        'T1_N', 'T2_N', 'T3_N', 'T_N', 'dir1', 'dir2', 'dir3', 'angle_verticale_deg', 'angle_retrograde_deg',
        'nu_r_m', 'nu_v_ms', 'nu_z', 'rejeu_altitude_km', 'rejeu_vitesse_ms',
        'erreur_cumulee_r_km', 'erreur_cumulee_v_ms', 'erreur_un_pas_r_m', 'erreur_un_pas_v_ms']
rows = []
for k in range(N + 1):
    cmd = (list(Tvec[k]) + [Tn[k]] + list(Tdir[k]) + [ang_vert[k], ang_retro[k],
           np.linalg.norm(nu_phys[k, :3]) * 1e3, np.linalg.norm(nu_phys[k, 3:6]) * 1e3, nu_phys[k, 6]]
           ) if k < N else [np.nan] * 12
    pas = [pas_r[k - 1], pas_v[k - 1]] if k >= 1 else [0.0, 0.0]   # erreur du pas qui ARRIVE au nœud k
    rows.append([k, t[k], *X[k, :3], h[k], *(X[k, 3:6] * L), np.linalg.norm(X[k, 3:6]) * L,
                 np.exp(X[k, 6]), *cmd, hr[k], np.linalg.norm(Xr[k, 3:6]) * L,
                 np.linalg.norm(err_r[k]), np.linalg.norm(err_v[k]), *pas])
rows = np.array(rows, float)
np.savetxt(os.path.join(out, 'valeurs.csv'), rows, delimiter=',', header=','.join(cols), comments='', fmt='%.6g')

print(' k      t   altitude vitesse   masse    T_x     T_y     T_z  |  err. cumulée     err. d\'un pas')
print('        s      km      m/s      kg       N       N       N  |    km     m/s       m      m/s')
for row in rows:
    c = dict(zip(cols, row))
    cmd = '%7.1f %7.1f %7.1f' % (c['T1_N'], c['T2_N'], c['T3_N']) if int(c['k']) < N else ' ' * 23
    print('%2d %7.0f %7.2f %7.1f %7.1f %s  | %6.2f %7.1f  %7.2f %7.2f'
          % (c['k'], c['t_s'], c['altitude_km'], c['vitesse_ms'], c['masse_kg'], cmd, c['erreur_cumulee_r_km'],
             c['erreur_cumulee_v_ms'], c['erreur_un_pas_r_m'], c['erreur_un_pas_v_ms']))
print('\nnu = 0 ? max |nu| réduit = %.3g (nœud %d) : %s' % (nu_inf.max(), nu_inf.argmax(),
      'oui, plan réalisable' if nu_inf.max() < 1e-6 else 'NON, le plan utilise encore la commande virtuelle'))
print('ERREUR FINALE (vraie dynamique - plan) : %.2f km en position, %.1f m/s en vitesse ; altitude du rejeu %.2f km'
      % (np.linalg.norm(err_r[-1]), np.linalg.norm(err_v[-1]), hr[-1]))
print('ergols du plan %.1f kg' % (np.exp(X[0, 6]) - np.exp(X[-1, 6])))

# ---- style ---------------------------------------------------------------------------------------------------------
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE, 'xtick.color': GRIS,
                     'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})
# le rejeu est tracé en DERNIER (tirets + marqueurs aux nœuds) : quand le plan est réalisable, il le recouvre
STYLES = [(Xb, ':', GRIS, 1.2, 'référence Xb'), (X, '-', BLEU, 3, 'plan X (SOCP)'),
          (Xr, '--', ORANGE, 1.6, 'rejeu (vraie dynamique), marqueurs aux nœuds')]
TX = 'temps depuis l\'allumage (min)'


def habille(a, titre, ylab, xlab=None):
    a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
    a.set_title(titre, fontsize=9, loc='left', color=ENCRE)
    a.set_ylabel(ylab)
    if xlab:
        a.set_xlabel(xlab)


def note_fin(a, x, y, txt, ha='right'):
    a.annotate(txt, (x, y), xytext=(-6 if ha == 'right' else 6, 6), textcoords='offset points', ha=ha, color=ENCRE,
               fontsize=9)


def sauve(fig, nom):
    fig.tight_layout()
    fig.savefig(os.path.join(out, nom), dpi=150)
    plt.close(fig)


# ---- 1. trajectoire --------------------------------------------------------------------------------------------------
fig, a = plt.subplots(figsize=(11, 6))
th = np.linspace(-np.pi, np.pi, 721)
a.fill(R * np.sin(th), R * np.cos(th) - R, color=GRILLE, zorder=0)
for Y, ls, col, lw, lab in STYLES:
    a.plot(Y[:, 1], Y[:, 2], ls, color=col, lw=lw, label=lab, marker='o' if col == ORANGE else None, ms=3.5)
ech = 8.0 / max(Tn.max(), 1e-12)                                # 8 km de flèche pour T_max, une sur deux
a.quiver(X[:-1:2, 1], X[:-1:2, 2], Tvec[::2, 1] * ech, Tvec[::2, 2] * ech, angles='xy', scale_units='xy', scale=1,
         color=BLEU, width=0.003, alpha=0.85, zorder=4)
a.plot(X[0, 1], X[0, 2], 'o', color=BLEU, ms=8, mec='white', mew=1.5, zorder=5)
a.annotate('allumage', (X[0, 1], X[0, 2]), xytext=(8, -12), textcoords='offset points', color=ENCRE)
a.plot(0, 0, '^', color=ENCRE, ms=8, zorder=5)
a.annotate('site', (0, 0), xytext=(-24, 8), textcoords='offset points', color=ENCRE)
a.plot(Xr[-1, 1], Xr[-1, 2], 'X', color=ORANGE, ms=9, mec='white', zorder=5)
a.annotate('fin du rejeu : %.1f km du plan' % np.linalg.norm(err_r[-1]), (Xr[-1, 1], Xr[-1, 2]),
           xytext=(8, -14), textcoords='offset points', color=ENCRE)
lo, hi = min(Xb[:, 1].min(), Xr[:, 1].min(), X[:, 1].min()) - 15, max(Xr[:, 1].max(), X[:, 1].max(), 0) + 15
a.set_xlim(lo, hi); a.set_ylim(min(X[:, 2].min(), Xr[:, 2].min()) - 5, max(X[:, 2].max(), 0) + 12)
a.legend(loc='upper left', frameon=False)
habille(a, 'Trajectoire dans le plan (y, z) du site, axes NON isométriques ; flèches : poussée T_k une sur deux '
        '(longueur ∝ |T|) ; |x| ≤ %.0f km' % np.abs(X[:, 0]).max(), 'z : verticale du site (km)', 'y : est (km)')
sauve(fig, 'trajectoire.png')

# ---- 2. erreur de la vraie dynamique par rapport au plan --------------------------------------------------------------
fig, ax = plt.subplots(2, 2, figsize=(13, 7.5), sharex=True)
for j, (lab, col, ls) in enumerate(AXES):
    ax[0, 0].plot(tm, err_r[:, j], ls, color=col, lw=1.5, label=lab)
    ax[1, 0].plot(tm, err_v[:, j], ls, color=col, lw=1.5, label=lab)
en = np.linalg.norm(err_r, axis=1); evn = np.linalg.norm(err_v, axis=1)
ax[0, 0].plot(tm, en, color=ENCRE, lw=2.2, label='norme')
ax[1, 0].plot(tm, evn, color=ENCRE, lw=2.2, label='norme')
note_fin(ax[0, 0], tm[-1], en[-1], 'fin : %.3g km' % en[-1])
note_fin(ax[1, 0], tm[-1], evn[-1], 'fin : %.3g m/s' % evn[-1])
for a in ax[:, 0]:
    a.axhline(0, color=GRIS, lw=0.8)
ax[0, 0].legend(loc='upper left', frameon=False, fontsize=8)
habille(ax[0, 0], '(a) Erreur cumulée en position : rejeu − plan', 'km')
habille(ax[1, 0], '(b) Erreur cumulée en vitesse : rejeu − plan', 'm/s', TX)
ax[0, 1].semilogy(tm[1:], np.where(pas_r > 0, pas_r, np.nan), 'o-', color=BLEU, lw=1.5, ms=4)   # 0 exact : masqué
ax[1, 1].semilogy(tm[1:], np.where(pas_v > 0, pas_v, np.nan), 'o-', color=BLEU, lw=1.5, ms=4)
k = int(pas_r.argmax()); note_fin(ax[0, 1], tm[k + 1], pas_r[k], 'max %.3g m (pas %d→%d)' % (pas_r[k], k, k + 1), ha='left')
k = int(pas_v.argmax()); note_fin(ax[1, 1], tm[k + 1], pas_v[k], 'max %.3g m/s (pas %d→%d)' % (pas_v[k], k, k + 1), ha='left')
habille(ax[0, 1], '(c) Erreur d\'un pas en position : vraie dynamique depuis X[k] − X[k+1]', 'm')
habille(ax[1, 1], '(d) Erreur d\'un pas en vitesse', 'm/s', TX)
fig.suptitle('Vraie dynamique vs plan du SOCP. Cumulée : où on finit vraiment. D\'un pas : où le plan triche '
             '(ν + erreur de linéarisation).', fontsize=10, color=ENCRE, x=0.01, ha='left')
sauve(fig, 'erreur.png')

# ---- 3. poussée selon x, y, z du site -------------------------------------------------------------------------------
fig, ax = plt.subplots(4, 1, figsize=(11, 9), sharex=True)
for j, (lab, col, ls) in enumerate(AXES):
    a = ax[j]
    a.step(tm[:-1], Tvec[:, j], where='post', color=col, lw=2)
    for s in (-1, 1):
        a.axhline(s * T_max, color=GRIS, lw=0.8, ls='--')
    a.axhline(0, color=GRIS, lw=0.8)
    a.set_ylim(-1.15 * T_max, 1.15 * T_max)
    habille(a, 'T selon %s' % lab, 'N')
ax[3].step(tm[:-1], Tn, where='post', color=ENCRE, lw=2)
ax[3].axhline(T_max, color=GRIS, lw=0.8, ls='--')
ax[3].annotate('T_max = %.0f N' % T_max, (tm[0], T_max), xytext=(2, -12), textcoords='offset points', color=ENCRE)
ax[3].set_ylim(0, 1.15 * T_max)
habille(ax[3], '|T|', 'N', TX)
fig.suptitle('Poussée T_k = m_k u_k, tenue sur chaque intervalle, composantes dans le repère du site (tirets : ±T_max)',
             fontsize=10, color=ENCRE, x=0.01, ha='left')
sauve(fig, 'poussee.png')

# ---- 4. direction de la poussée ----------------------------------------------------------------------------------------
fig, ax = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
for j, (lab, col, ls) in enumerate(AXES):
    ax[0].plot(tc, Tdir[:, j], ls, marker='o', ms=3.5, color=col, lw=1.8, label=lab)
ax[0].axhline(0, color=GRIS, lw=0.8)
ax[0].set_ylim(-1.05, 1.4); ax[0].set_yticks([-1, -0.5, 0, 0.5, 1])
ax[0].legend(loc='upper center', frameon=False, fontsize=8, ncol=3)
habille(ax[0], '(a) Direction T/|T| : composantes dans le repère du site (+1 = tout selon +axe)', '')
ax[1].plot(tc, ang_retro, 'o-', color=BLEU, lw=1.8, ms=3.5, label='angle avec −v (0° = freinage pur)')
ax[1].plot(tc, ang_vert, 's--', color=ORANGE, lw=1.8, ms=3.5,
           label='angle avec la verticale locale du lander (0° = vers le haut)')
ax[1].set_ylim(0, 215); ax[1].set_yticks([0, 45, 90, 135, 180])
ax[1].legend(loc='upper center', frameon=False, fontsize=8, ncol=2)
habille(ax[1], '(b) Direction relative à la vitesse et à la verticale locale', '°', TX)
sauve(fig, 'direction.png')

# ---- 5. état et commande virtuelle --------------------------------------------------------------------------------------
fig, ax = plt.subplots(2, 2, figsize=(13, 7.5), sharex=True)
for i, (a, titre, fn, ylab) in enumerate([(ax[0, 0], '(a) Altitude vraie', altitude, 'km'),
                                         (ax[0, 1], '(b) Vitesse', lambda Y: np.linalg.norm(Y[:, 3:6], axis=1) * L, 'm/s'),
                                         (ax[1, 0], '(c) Masse', lambda Y: np.exp(Y[:, 6]), 'kg')]):
    for Y, ls, col, lw, lab in STYLES:
        a.plot(tm, fn(Y), ls, color=col, lw=lw, label=lab, marker='o' if col == ORANGE else None, ms=3.5)
    habille(a, titre, ylab, TX if i == 2 else None)
ax[0, 0].axhline(0, color=ENCRE, lw=0.8); ax[0, 0].legend(loc='upper right', frameon=False, fontsize=8)
ax[1, 0].axhline(m_dry, color=ENCRE, lw=0.8, ls='--')
ax[1, 0].annotate('masse sèche', (tm[0], m_dry), xytext=(2, 4), textcoords='offset points', color=ENCRE)
ax[1, 1].semilogy(tc, np.maximum(nu_inf, 1e-12), 'o-', color=BLEU, lw=1.8, ms=4)
habille(ax[1, 1], '(d) Commande virtuelle |ν_k|∞, doit → 0 (réduit : 1 = 1 km ou 100 m/s)', '', TX)
sauve(fig, 'etat.png')

# ---- 6. arrivée au point visé, en continu (si le fichier contient le rejeu dense : tests guidage/) ------------------
if 'td' in d:
    td, Xd, kd = d['td'], d['Xd'], d['kd'].astype(int)
    rb = d['x_but'][:3] if 'x_but' in d else np.zeros(3)             # point visé (km), le site par défaut
    hb = rb[2] * L                                                   # m, hauteur du point visé au-dessus du site
    dist = np.linalg.norm(Xd[:, :3] - rb, axis=1) * L               # m, distance au point visé
    h_site = np.linalg.norm(r_site) - R                              # km, altitude du site au-dessus de la sphère R
    ha = (altitude(Xd) - h_site) * L                                 # m, hauteur au-dessus du niveau du site
    nv = verticale(Xd)
    v = Xd[:, 3:6] * L                                               # m/s
    v_desc = -np.einsum('ij,ij->i', v, nv)                           # vitesse de descente (> 0 : vers le sol)
    v_hor = np.linalg.norm(v + v_desc[:, None] * nv, axis=1)
    gamma = np.degrees(np.arctan2(v_desc, v_hor))                    # pente d'arrivée : 0° rasant, 90° vertical
    Td = Tvec[kd]                                                    # poussée tenue sur l'intervalle (N)
    Tdn = np.linalg.norm(Td, axis=1)
    ang_T = np.degrees(np.arccos(np.clip(np.einsum('ij,ij->i', Td, nv) / np.maximum(Tdn, 1e-12), -1, 1)))
    rh0 = (Xd[0, :2] - rb[:2]) / np.linalg.norm(Xd[0, :2] - rb[:2])  # direction horizontale d'arrivée
    xh = -((Xd[:, :2] - rb[:2]) @ rh0) * L                           # m, le lander arrive par la gauche vers 0
    ok = dist > 1e-3
    beta = np.degrees(np.arctan2(Xd[:, 2], np.linalg.norm(Xd[:, :2], axis=1)))  # élévation vue du site (ce que contraint le cône)
    cone = float(d['cone_deg']) if 'cone_deg' in d else np.nan
    cone_wp = float(d['cone_wp_deg']) if 'cone_wp_deg' in d else np.nan     # cône de sommet le point visé

    def point(D):
        return int(np.argmin(np.where(ok, np.abs(dist - D), np.inf)))

    print('\nARRIVÉE (rejeu en continu) :')
    print('  distance   hauteur    descente   horizontal   pente γ   élévation β   poussée   ∠ poussée/verticale')
    for D in (500, 100, 20, 2, 0.5):
        i = point(D)
        if abs(dist[i] - D) < 0.1 * D:
            print('  %7.1f m  %7.2f m  %6.3f m/s  %7.3f m/s  %6.1f°     %6.1f°    %6.1f N  %6.1f°'
                  % (dist[i], ha[i], v_desc[i], v_hor[i], gamma[i], beta[i], Tdn[i], ang_T[i]))

    fig, ax = plt.subplots(2, 2, figsize=(13, 8.5))
    for a, lim, titre in [(ax[0, 0], None, '(a) Fin du vol : les %d derniers intervalles (%.0f s), axes isométriques'
                                           % (len(np.unique(kd)), td[-1] - td[0])),
                          (ax[0, 1], 2.5, '(b) Zoom : les 2,5 derniers mètres, axes isométriques')]:
        sel = ok if lim is None else ok & (dist <= lim)
        x0, x1 = xh[sel].min(), 0.0
        y0 = min(ha[sel].min(), 0.0) if lim is None else ha[sel].min()   # vue d'ensemble : jusqu'au sol
        y1 = ha[sel].max()
        mx, my = 0.08 * (x1 - x0), 0.15 * max(y1 - y0, 1e-3)
        a.axhspan(-1e4, 0, color=GRILLE, zorder=0)
        if np.isfinite(cone):
            xc = np.array([x0 - mx, 0.0])
            a.plot(xc, -xc * np.tan(np.radians(cone)), '-.', color=ENCRE, lw=1, label='cône à %.0f°' % cone)
        if np.isfinite(cone_wp):
            xc = np.array([x0 - mx, 0.0])
            a.plot(xc, hb - xc * np.tan(np.radians(cone_wp)), ':', color=ENCRE, lw=1.2,
                   label='cône au point visé à %.0f°' % cone_wp)
        a.plot(xh[sel], ha[sel], color=ORANGE, lw=2, label='rejeu (vraie dynamique)')
        a.plot(0, 0, '^', color=ENCRE, ms=9, zorder=5)
        if hb > 0:
            a.plot(0, hb, '*', color=ENCRE, ms=12, zorder=6, label='point visé (%.0f m)' % hb)
        span = max(np.ptp(xh[sel]), np.ptp(ha[sel]))
        for D in ((500, 100) if lim is None else (2, 1, 0.5)):
            i = point(D)
            a.plot(xh[i], ha[i], 'o', color=BLEU, ms=6, zorder=5)
            a.annotate('%g m %s : γ = %.0f°' % (D, 'du point visé' if hb > 0 else 'du site', gamma[i]), (xh[i], ha[i]), xytext=(10, -2),
                       textcoords='offset points', color=ENCRE, fontsize=8, ha='left')
        idx = np.where(sel)[0][::max(1, sel.sum() // 10)]
        e = 0.12 * span
        a.quiver(xh[idx], ha[idx], -(Td[idx, :2] @ rh0) / Tdn[idx] * e, np.einsum('ij,ij->i', Td[idx], nv[idx]) / Tdn[idx] * e,
                 angles='xy', scale_units='xy', scale=1, color=BLEU, width=0.004, alpha=0.8, label='direction de la poussée')
        a.set_xlim(x0 - mx, x1 + mx); a.set_ylim(y0 - my, y1 + 3 * my); a.set_aspect('equal', adjustable='box')
        habille(a, titre, 'hauteur au-dessus du site (m)', 'distance horizontale au point visé (m)')
        a.legend(loc='upper right', frameon=False, fontsize=8)
    for a, ys, titre, ylab in [(ax[1, 0], [(gamma, '-', BLEU, 'pente de la vitesse γ (0° rasant, 90° vertical)'),
                                           (ang_T, '--', ORANGE, 'poussée / verticale locale (0° = vers le haut)'),
                                           (beta, '-.', AQUA, 'élévation vue du site β (contrainte du cône)')],
                                '(c) Angles d\'arrivée', '°'),
                               (ax[1, 1], [(v_desc, '-', BLEU, 'descente (vers le sol)'),
                                           (v_hor, '--', ORANGE, 'horizontale')], '(d) Vitesse', 'm/s')]:
        for y, ls, col, lab in ys:
            a.semilogx(dist[ok], y[ok], ls, color=col, lw=2, label=lab)
        a.invert_xaxis(); a.axvline(2, color=GRIS, lw=0.8, ls=':')
        a.legend(loc='upper left', frameon=False, fontsize=8, ncol=2 if len(ys) > 2 else 1)
        habille(a, titre, ylab, 'distance au point visé (m, échelle log ; le temps va vers la droite)')
    ax[1, 0].set_ylim(0, 105); ax[1, 0].set_yticks([0, 15, 30, 45, 60, 75, 90])
    if np.isfinite(cone):
        ax[1, 0].axhline(cone, color=ENCRE, lw=1, ls='-.')
        ax[1, 0].annotate('cône %.0f°' % cone, (dist[ok][0], cone), xytext=(4, 4), textcoords='offset points',
                          color=ENCRE, fontsize=8)
    i = point(2)
    fig.suptitle(('Arrivée au point visé (%.0f m au-dessus du site)' % hb if hb > 0 else 'Arrivée au site') +
                 ' : à 2 m, pente γ = %.1f°, %.2f m/s de descente, %.2f m/s horizontale, poussée %.0f N '
                 'à %.0f° de la verticale' % (gamma[i], v_desc[i], v_hor[i], Tdn[i], ang_T[i]),
                 fontsize=10, color=ENCRE, x=0.01, ha='left')
    sauve(fig, 'arrivee.png')

# ---- 6. convergence de la boucle SCvx (si le fichier vient des tests guidage/) ----------------------------------------
if 'hist' in d:
    H = dict(zip([str(k) for k in d['hist_cles']], d['hist'].T))
    it, ok = H['it'], H['accepte'] > 0.5
    fig, ax = plt.subplots(2, 2, figsize=(13, 7.5), sharex=True)
    for a, cle, titre, ylab in [(ax[0, 0], 'nu_max', '(a) Commande virtuelle |ν|max', 'réduit'),
                                (ax[0, 1], 'defaut_r_m', '(b) Défaut max de la vraie dynamique en position (un pas)', 'm'),
                                (ax[1, 0], 'defaut_v_ms', '(c) Défaut max en vitesse (un pas)', 'm/s'),
                                (ax[1, 1], 'dX', '(d) Changement du plan |X − Xb|/sx', 'réduit')]:
        a.semilogy(it, np.maximum(H[cle], 1e-14), '-', color=GRIS, lw=1)
        a.semilogy(it[ok], np.maximum(H[cle][ok], 1e-14), 'o', color=BLEU, ms=6, label='accepté')
        if (~ok).any():
            a.semilogy(it[~ok], np.maximum(H[cle][~ok], 1e-14), 'x', color=ORANGE, ms=8, mew=2, label='rejeté')
        habille(a, titre, ylab, 'itération' if a in ax[1] else None)
    ax[0, 0].legend(loc='upper right', frameon=False)
    fig.suptitle('Convergence de la boucle SCvx : %s en %d itérations' % (str(d['statut']), len(it)),
                 fontsize=10, color=ENCRE, x=0.01, ha='left')
    sauve(fig, 'convergence.png')

print('figures et tableau : %s/ (trajectoire, erreur, poussee, direction, etat .png ; valeurs.csv)' % out)
