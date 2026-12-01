"""Waypoint + segment vertical (design.waypoint), en déterministe (aucune dispersion).

1. Avant / après : SCvx avec l'ancienne arrivée (section arrivee), puis jusqu'au waypoint ; itérations comparées.
2. Plan au nœud N : vitesse horizontale ~ 0, vitesse verticale ~ -v_d, position = waypoint.
3. Rejeu de la commande nominale dans la dynamique non linéaire : arrivée au waypoint, avec quelle vitesse ?
   Trois intégrateurs : DOP853 1e-11/1e-11 (actuel), DOP853 1e-12/1e-14, Radau 1e-12/1e-14.
4. Masse finale >= m_dry + m_vert (ergols du segment vertical).
5. Segment vertical analytique : durée, ergols, masse au contact, v_contact (<= 1 m/s ?).
6. Profil de poussée sur les derniers intervalles (sature-t-il ?).
7. Figure waypoint.png : hauteur, vitesses, masse sur les derniers intervalles, comparées aux cibles au nœud N ;
   profil d'arrivée et élévation vue du waypoint, avec le cône au waypoint (design.waypoint.cone).
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_waypoint.test_auto_waypoint  [config]
Config : test_auto_waypoint.yaml, à côté. Sauvegarde : plan.npz et resume.json, à côté ;
le tracer : python -m autonomy.figures.plan autonomy/tests/test_auto_waypoint
"""
import json
import os
import sys
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.scvx import scvx, sauve
from autonomy.guidage.discretisation import rejeu
from autonomy.guidage.sous_probleme import cones, cones_respectes
from autonomy.guidage.segment_vertical import segment_vertical, dv_vertical

m = config.modele()
L, la = m.L, m.lander
xi, t = etat_allumage(m)
N = len(t) - 1
wp = config.DESIGN['waypoint']
if not wp['actif']:
    sys.exit('design.waypoint.actif est false dans la config : rien à tester')
ok = lambda c: 'OK' if c else 'NON'

# 1. avant (ancienne arrivée) / après (waypoint)
wp['actif'] = False
xa = config.x_but() * 1e3
s0 = scvx(m, xi, t, verbose=False)
wp['actif'] = True
print('WAYPOINT : h_w = %g m, v_d = %g m/s, h_c = %g m (repère du site, e_z = verticale du site)\n'
      % (wp['h_w_m'], wp['v_d_ms'], wp['h_c_m']))
s = scvx(m, xi, t)
X, W = s['X'], s['W']
ergols = lambda S: np.exp(xi[6]) - np.exp(S['X'][-1, 6])
print('\n1. AVANT / APRÈS                       statut          itérations   ergols du freinage')
print('   ancienne arrivée (%s m, %s m/s)  %-15s %5d %14.2f kg' % (np.round(xa[:3], 1), np.round(xa[3:], 2), s0['statut'],
                                                                 s0['iterations'], ergols(s0)))
print('   waypoint                              %-15s %5d %14.2f kg' % (s['statut'], s['iterations'], ergols(s)))

# 2. plan au nœud N
xb = config.x_but()
vh = np.linalg.norm(X[N, 3:5]) * L
vz = X[N, 5] * L
er = np.linalg.norm(X[N, :3] - xb[:3]) * L
print('\n2. PLAN AU NŒUD N : vitesse horizontale %.2e m/s %s | vitesse verticale %.6f m/s (visée %.6f) %s | '
      'écart au waypoint %.2e m %s' % (vh, ok(vh < 1e-3), vz, -wp['v_d_ms'], ok(abs(vz + wp['v_d_ms']) < 1e-3), er,
                                         ok(er < 1e-3)))

# 3. rejeu dans la vraie dynamique (+ sauvegarde pour figures/plan.py)
out = config.resultats(__file__)
Xr = sauve(out, m, t, xi, s)
er_r = np.linalg.norm(Xr[N, :3] - xb[:3]) * L
vh_r, vz_r = np.linalg.norm(Xr[N, 3:5]) * L, Xr[N, 5] * L
print('3. REJEU (dynamique non linéaire) : écart au waypoint %.3g m %s | vitesse horizontale %.3g m/s | '
      'verticale %.4f m/s (visée %.4f) %s'
      % (er_r, ok(er_r < 1.0), vh_r, vz_r, -wp['v_d_ms'], ok(vh_r < 0.01 and abs(vz_r + wp['v_d_ms']) < 0.01)))

print('   précision de l\'intégrateur du rejeu (même commande, depuis x_i ; la discrétisation du SCvx ne change pas) :')
print('     intégrateur                      écart position    écart vitesse   (au waypoint)')
for meth, rt, at in (('DOP853', 1e-11, 1e-11), ('DOP853', 1e-12, 1e-14), ('Radau', 1e-12, 1e-14)):
    Xi = rejeu(m, t, xi, W, rtol=rt, atol=at, method=meth)
    print('     %-6s rtol %.0e atol %.0e %s %12.3e m %12.3e m/s'
          % (meth, rt, at, '(actuel)' if (meth, rt, at) == ('DOP853', 1e-11, 1e-11) else '        ',
             np.linalg.norm(Xi[N, :3] - xb[:3]) * L, np.linalg.norm(Xi[N, 3:6] - xb[3:]) * L))

# 4. masse finale
m_N = np.exp(X[N, 6])
sv = segment_vertical(m, m_N)
m_vert = sv['ergols_kg']
print('4. MASSE AU WAYPOINT : m_N = %.3f kg >= m_dry + m_vert = %.1f + %.3f = %.3f kg ? %s (marge %.3f kg)'
      % (m_N, la.m_dry, m_vert, la.m_dry + m_vert, ok(m_N >= la.m_dry + m_vert - 1e-6), m_N - la.m_dry - m_vert))

# 5. segment vertical
print('5. SEGMENT VERTICAL (g_E = %.4f m/s², dv = %.2f m/s) : descente %g -> %g m en %.1f s, ergols %.3f kg, '
      'poussée %.1f -> %.1f N (%.0f %% de T_max)'
      % (sv['g_E'], dv_vertical(m), wp['h_w_m'], wp['h_c_m'], sv['duree_s'], sv['ergols_kg'], sv['T_debut_N'],
         sv['T_fin_N'], 100 * sv['T_debut_N'] / la.T_max))
print('   %s masse au contact %.3f kg (%.3f kg au-dessus de m_dry) | v_contact = sqrt(v_d² + 2 g_E h_c) = %.3f m/s '
      '<= 1 m/s ? %s%s'
      % ('chute libre %.2f s ;' % sv['chute_s'] if wp['h_c_m'] > 0 else 'pas de coupure (moteur jusqu\'au contact) ;',
         sv['masse_contact_kg'], sv['marge_seche_kg'], sv['v_contact_ms'], ok(sv['v_contact_ok']),
         '' if sv['v_contact_ok'] else ' (avec v_d = %g m/s : h_c <= %.2f m)' % (wp['v_d_ms'], sv['h_c_max_m'])))

# 6. profil de poussée des derniers intervalles
Tn = np.exp(X[:-1, 6]) * np.linalg.norm(W[:, :3], axis=1) * L
T_plan = (1 - config.SCVX['marge_poussee']) * la.T_max
print('6. POUSSÉE DES DERNIERS INTERVALLES (borne du plan %.1f N = (1 - %g) T_max)' % (T_plan, config.SCVX['marge_poussee']))
print('    k   t depuis allumage   |T| (N)   % T_max   vertical (N)')
for k in range(max(0, N - 8), N):
    print('   %2d %12.0f s %12.2f %8.1f %% %12.2f %s' % (k, t[k] - t[0], Tn[k], 100 * Tn[k] / la.T_max,
                                                    np.exp(X[k, 6]) * W[k, 2] * L,
                                                    '<- borne' if Tn[k] > 0.999 * T_plan else ''))
print('   au plafond sur %d intervalles sur %d au total' % ((Tn > 0.999 * T_plan).sum(), N))

# 6 bis. cône au waypoint
cw = next((c for c in cones(N) if c['nom'] == 'waypoint'), None)
if cw is None:
    print('6 bis. CÔNE AU WAYPOINT : inactif (design.waypoint.cone.actif)')
else:
    print('6 bis. CÔNE AU WAYPOINT (sommet à %g m, %g°, nœuds %d..%d) : élévation vue du waypoint >= %g° ?'
          % (wp['h_w_m'], cw['angle_deg'], cw['ks'][0], N - 1, cw['angle_deg']))
    print('    k   distance horizontale   hauteur - h_w   élévation   violation (rejeu)')
    for k in cw['ks']:
        dh, dz = np.linalg.norm(Xr[k, :2]) * L, (Xr[k, 2] - cw['z0']) * L
        print('   %2d %16.1f m %14.1f m %10.2f° %12.3g m %s' % (k, dh, dz, np.degrees(np.arctan2(dz, dh)),
                                                          max(0.0, cw['tg'] * dh - dz), ok(cw['tg'] * dh - dz < cw['tol_m'])))
    print('   le SCvx %s le cône (tolérance %g m)' % ('respecte' if cones_respectes(X, L) else 'NE respecte PAS', cw['tol_m']))

# 7. figure : arrivée au waypoint, contraintes au nœud N
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from autonomy.guidage.discretisation import pas_dense
from autonomy.guidage.segment_vertical import z_min_final
BLEU, ORANGE, ENCRE, GRIS, GRILLE = '#2a78d6', '#eb6834', '#0b0b0b', '#8a8984', '#e6e5e0'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE, 'xtick.color': GRIS,
                     'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})
k0 = max(0, N - 8)                                                   # les 8 derniers intervalles
td, Xd = [], []
for k in range(k0, N):                                               # rejeu dense entre les nœuds
    te = np.linspace(t[k], t[k + 1], 60)
    td.append(te); Xd.append(pas_dense(m, Xr[k], W[k], t[k], t[k + 1], te))
td, Xd = np.concatenate(td) - t[N], np.vstack(Xd)
tn = t[k0:] - t[N]
cible_m = np.exp(z_min_final(m))
panneaux = [  # (titre, plan aux nœuds, rejeu dense, cible au nœud N, unité, format)
    ('hauteur au-dessus du site (z)', X[k0:, 2] * L, Xd[:, 2] * L, wp['h_w_m'], 'm', '%.4g'),
    ('vitesse verticale v_z', X[k0:, 5] * L, Xd[:, 5] * L, -wp['v_d_ms'], 'm/s', '%.6g'),
    ('vitesse horizontale ||(v_x, v_y)||', np.linalg.norm(X[k0:, 3:5], axis=1) * L,
     np.linalg.norm(Xd[:, 3:5], axis=1) * L, 0.0, 'm/s', '%.2e'),
    ('masse (cible : borne basse m_dry + m_vert)', np.exp(X[k0:, 6]), np.exp(Xd[:, 6]), cible_m, 'kg', '%.6g')]
fig, axs = plt.subplots(2, 3, figsize=(17, 7))
ax = axs[:, :2]
for a in ax[0]:
    a.sharex(ax[1, 0])
for a, (titre, yp, yd, c, u, fmt) in zip(ax.flat, panneaux):
    a.plot(td, yd, '-', color=ORANGE, lw=1.6, label='rejeu (dynamique non linéaire)')
    a.plot(tn, yp, 'o', color=BLEU, ms=5, mec='white', mew=0.8, zorder=3, label='plan aux nœuds')
    a.axhline(c, color=GRIS, lw=0.9, ls='--', label='cible au nœud N')
    a.plot(0, c, 'D', color=ENCRE, ms=6, zorder=4)
    fin = yd[-1]
    ok_ = fin >= c - 1e-6 if u == 'kg' else abs(fin - c) < (1e-2 if u == 'm/s' else 1.0)
    haut = yd[-1] > yd[0]                                            # la courbe monte : texte en haut à gauche
    a.text(0.02, 0.95 if haut else 0.05, ('nœud N, rejeu : ' + fmt + ' %s\ncible : %s' + fmt + ' %s  %s')
           % (fin, u, '>= ' if u == 'kg' else '', c, u, ok(ok_)), transform=a.transAxes, va='top' if haut else 'bottom',
           color=ENCRE, fontsize=8.5, bbox=dict(fc='white', ec=GRILLE, pad=4))
    a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
    a.set_title(titre, loc='left', fontsize=9, color=ENCRE)
    a.set_ylabel(u)
for a in ax[1]:
    a.set_xlabel('temps avant le waypoint t - t_N (s)')
ax[0, 0].legend(loc='upper right', frameon=False, fontsize=8)
# profil d'arrivée dans le plan vertical, avec le cône au waypoint
dh_d, z_d = np.linalg.norm(Xd[:, :2], axis=1) * L, Xd[:, 2] * L
dh_n, z_n = np.linalg.norm(X[k0:, :2], axis=1) * L, X[k0:, 2] * L
a = axs[0, 2]
a.plot(-dh_d, z_d, '-', color=ORANGE, lw=1.6)
a.plot(-dh_n, z_n, 'o', color=BLEU, ms=5, mec='white', mew=0.8, zorder=3)
a.plot(0, wp['h_w_m'], '*', color=ENCRE, ms=12, zorder=4, label='waypoint')
a.plot(0, 0, '^', color=ENCRE, ms=8, label='site')
if cw is not None:
    xc = np.array([-dh_d.max() * 1.05, 0.0])
    a.fill_between(xc, wp['h_w_m'] - xc * cw['tg'], z_d.max() * 1.05, color=GRILLE, alpha=0.6, lw=0,
                   label='cône au waypoint (%g°, autorisé)' % cw['angle_deg'])
    a.plot(xc, wp['h_w_m'] - xc * cw['tg'], '-.', color=ENCRE, lw=1)
    a.plot(-dh_n[cw['ks'] - k0], z_n[cw['ks'] - k0], 'o', color=BLEU, ms=8, mfc='none', mew=1.2,
           label='nœuds contraints')
a.set_title('profil d\'arrivée (axes isométriques)', loc='left', fontsize=9, color=ENCRE)
a.set_xlabel('distance horizontale au site (m, arrivée par la gauche)'); a.set_ylabel('hauteur au-dessus du site (m)')
a.set_aspect('equal', adjustable='datalim'); a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
a.legend(loc='upper right', frameon=False, fontsize=8)
# élévation vue du waypoint
a = axs[1, 2]
sel = td < -1e-9
a.plot(td[sel], np.degrees(np.arctan2(z_d[sel] - wp['h_w_m'], dh_d[sel])), '-', color=ORANGE, lw=1.6)
a.plot(tn[:-1], np.degrees(np.arctan2(z_n[:-1] - wp['h_w_m'], dh_n[:-1])), 'o', color=BLEU, ms=5, mec='white',
       mew=0.8, zorder=3)
if cw is not None:
    a.axhline(cw['angle_deg'], color=ENCRE, lw=1, ls='-.')
    a.axvspan(t[cw['ks'][0]] - t[N], 0, color=GRILLE, alpha=0.6, lw=0, label='nœuds contraints')
    a.legend(loc='upper left', frameon=False, fontsize=8)
a.set_title('élévation vue du waypoint (doit rester >= angle du cône)', loc='left', fontsize=9, color=ENCRE)
a.set_xlabel('temps avant le waypoint t - t_N (s)'); a.set_ylabel('°')
a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
fig.suptitle('Arrivée au waypoint (h_w = %g m, v_d = %g m/s%s) : contraintes finales du SCvx sur les %d derniers '
             'intervalles' % (wp['h_w_m'], wp['v_d_ms'], ', cône %g°' % cw['angle_deg'] if cw else '', N - k0),
             fontsize=10, color=ENCRE, x=0.01, ha='left')
fig.tight_layout()
fig.savefig(os.path.join(out, 'waypoint.png'), dpi=150)
plt.close(fig)
print('7. FIGURE : %s' % os.path.relpath(os.path.join(out, 'waypoint.png')))

# grandeurs du waypoint ajoutées au resume.json écrit par sauve (pour les balayages)
f = os.path.join(out, 'resume.json')
with open(f, encoding='utf-8') as fh:
    r = json.load(fh)
r.update(iterations_avant=s0['iterations'], ergols_avant_kg=ergols(s0), waypoint_vh_ms=vh_r, waypoint_vz_ms=vz_r,
         waypoint_ecart_m=er_r, m_vert_kg=m_vert, marge_masse_kg=m_N - la.m_dry - m_vert,
         v_contact_ms=sv['v_contact_ms'], duree_verticale_s=sv['duree_s'])
config.ecrit_resume(out, r)
