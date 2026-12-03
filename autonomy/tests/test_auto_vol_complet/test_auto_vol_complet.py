"""Vol complet : un seul SCvx de la NRHO (1 h avant l'apoapse) au waypoint, depuis plusieurs références initiales.

Pour chaque instant de désorbitation tau de vol_complet.references_s (par rapport à l'apoapse) :
1. chaîne partant de tau : impulsion reciblée par cibler (même h_p), vol balistique jusqu'à l'allumage (le même
   qu'aujourd'hui), SCvx du freinage ; elle est faisable si son freinage converge ;
2. SCvx du vol complet parti de cette chaîne (désorbitation en poussée finie sur [tau, tau + 120 s]) : statut,
   itérations, rejeu de bout en bout depuis le départ ;
3. ergols : au plus la chaîne partant de tau + 10 g (si elle est faisable), et au plus la chaîne partant de
   l'apoapse + 10 g (faisable pour tous : vol libre sur la NRHO jusqu'à l'apoapse, puis la chaîne actuelle) ;
4. désorbitation trouvée (instant, Delta v), poussées et vols libres.
Comparaison des références ; figure vol_complet.png. Les 3 SCvx tournent en parallèle.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_vol_complet.test_auto_vol_complet  [config]
"""
import multiprocessing
import os
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.vol_complet import vol_complet, chaine
from autonomy.guidage.discretisation import rejeu

if not config.VOL_COMPLET['actif']:
    sys.exit('vol_complet.actif est false dans la config : rien à tester')
m = config.modele()
L, la = m.L, m.lander
xb = config.x_but()
vc = config.VOL_COMPLET
TOL = 0.010                                                         # kg
SEUIL = 0.5                                                         # N : en dessous, vol libre
TAUS = [float(x) for x in vc['references_s']]


def un(tau):
    tic = time.time()
    r = vol_complet(m, tau, verbose=False)
    r['duree_s'] = time.time() - tic
    return r


tic = time.time()
with multiprocessing.get_context('fork').Pool(len(TAUS)) as pool:
    R = dict(zip(TAUS, pool.map(un, TAUS)))
print('%d SCvx du vol complet en %.0f s (en parallèle)' % (len(TAUS), time.time() - tic))
ch0 = R[0.0]['ch'] if 0.0 in R else chaine(m, 0.0)
e_ch0 = ch0['ergols']
r0 = next(iter(R.values()))
t, ia = r0['t'], r0['i_all']
N = len(t) - 1
dt = np.diff(t)
print('grille : %d intervalles (fenêtre [%.0f, %.0f] s au pas de %.0f s, vol libre ~%.0f s, approche %.0f s, freinage '
      '%d x %.0f s) ; allumage t_i = %.0f s (nœud %d), fin %.0f s'
      % (N, vc['grille']['debut_s'], vc['grille']['fenetre_fin_s'], vc['grille']['pas_fenetre_s'],
         vc['grille']['pas_libre_s'], vc['grille']['pas_approche_s'], N - ia, dt[-1], t[ia], ia, t[-1]))


def poussees(X, W):
    """Liste des poussées continues : (k0, k1, t0, t1, poussée moy., max, kg, dv)."""
    T = np.exp(X[:-1, 6]) * np.linalg.norm(W[:, :3], axis=1) * L
    out, k = [], 0
    while k < N:
        j = k
        while j + 1 < N and (T[j + 1] >= SEUIL) == (T[k] >= SEUIL):
            j += 1
        if T[k] >= SEUIL:
            out.append((k, j, t[k], t[j + 1], np.average(T[k:j + 1], weights=dt[k:j + 1]), T[k:j + 1].max(),
                        np.exp(X[k, 6]) - np.exp(X[j + 1, 6]), np.log(np.exp(X[k, 6]) / np.exp(X[j + 1, 6])) / la.alpha))
        k = j + 1
    return T, out


lignes = {}
for tau in TAUS:
    r = R[tau]
    s, ch = r['s'], r['ch']
    X, W = s['X'], s['W']
    cs = ch['s']
    faisable = cs['statut'] == 'convergé'
    print('\n=== RÉFÉRENCE : désorbitation à t = %+.0f s (%+.0f min de l\'apoapse) ===' % (tau, tau / 60))
    print('1. chaîne partant de tau : dv %.3f m/s, périapse visé à t = %.0f s (t_lead effectif %.0f s, aujourd\'hui %.0f s) ;'
          ' freinage SCvx %s (|nu|max %.1e) ; ergols %.4f kg  ->  %s'
          % (np.linalg.norm(ch['dv']) * L, ch['periapse'], ch['periapse'] - t[ia], config.T_LEAD, cs['statut'],
             np.abs(cs['nu']).max(), ch['ergols'], 'faisable' if faisable else
             'NON faisable (freinage non convergé avec l\'allumage fixé)'))
    H = s['historique']
    kb = [h['noeud_dX'] for h in H]
    print('2. vol complet : %s en %d itérations (%.0f s ; acceptées %d) ; région de confiance au nœud d\'allumage %d fois, '
          'dans la fenêtre %d fois' % (s['statut'], s['iterations'], r['duree_s'], sum(h['accepte'] for h in H),
                                       sum(k == ia for k in kb), sum(k < np.searchsorted(t, vc['grille']['fenetre_fin_s']) for k in kb)))
    Xr = rejeu(m, t, r['x_depart'], W)
    er, ev = np.linalg.norm(Xr[-1, :3] - xb[:3]) * L, np.linalg.norm(Xr[-1, 3:6] - xb[3:]) * L
    print('   rejeu de bout en bout depuis t_0 : %.3g m, %.3g m/s du waypoint  %s'
          % (er, ev, 'OK' if er < vc['tol_rejeu_m'] and ev < vc['tol_rejeu_ms'] else 'NON'))
    e = la.m0 - np.exp(X[-1, 6])
    d_tau, d0 = e - ch['ergols'], e - e_ch0
    print('3. ergols %.4f kg : vs chaîne partant de tau %+.1f g  %s ; vs chaîne partant de l\'apoapse %+.1f g  %s'
          % (e, 1e3 * d_tau, ('OK' if d_tau <= TOL else 'NON : bug ou minimum local') if faisable else
             '(chaîne non faisable : sans objet)', 1e3 * d0, 'OK' if d0 <= TOL else 'NON : bug ou minimum local'))
    T, P = poussees(X, W)
    tf = vc['grille']['fenetre_fin_s']
    print('4. poussées (|T| >= %.1f N ; le reste est en vol libre) :' % SEUIL)
    for k0, k1, t0, t1, Tm, Tx, kg, dv in P:
        zone = 'fenêtre' if t1 <= tf + 1 else 'freinage' if k0 >= ia else 'approche' if t0 >= t[ia] - vc['grille']['approche_s'] else 'vol libre'
        print('   [%8.0f, %8.0f] s (%5.0f s, %-9s) moy. %6.1f N, max %6.1f N, %.3f kg, dv %7.3f m/s'
              % (t0, t1, t1 - t0, zone, Tm, Tx, kg, dv))
    des = [p for p in P if p[3] <= tf + 1]
    if des:
        tw = sum((p[2] + p[3]) / 2 * p[7] for p in des) / sum(p[7] for p in des)
        dvd = sum(p[7] for p in des)
    else:
        tw, dvd = np.nan, 0.0
    lignes[tau] = dict(ergols=e, d_tau=d_tau if faisable else np.nan, d0=d0, statut=s['statut'], it=s['iterations'],
                       t_des=tw, dv_des=dvd, n_burns=len(P), rejeu=er, T=T, H=H, chaine=ch['ergols'],
                       chaine_ok=faisable)

print('\n=== COMPARAISON DES RÉFÉRENCES ===')
print('   référence (désorb. chaîne)   ergols (kg)   vs chaîne(tau)   vs chaîne(apoapse)   désorb. trouvée : instant   dv      '
      'poussées   statut')
for tau in TAUS:
    l = lignes[tau]
    print('   %+7.0f s %20.4f %13s %15.1f g %18.0f s %9.3f m/s %5d   %s (%d it)'
          % (tau, l['ergols'], '%+.1f g' % (1e3 * l['d_tau']) if np.isfinite(l['d_tau']) else 'sans objet',
             1e3 * l['d0'], l['t_des'], l['dv_des'], l['n_burns'], l['statut'], l['it']))
eb = min(lignes[tau]['ergols'] for tau in TAUS)
print('   meilleur : %.4f kg ; écart entre références : %.1f g (minima locaux distincts si > quelques g)'
      % (eb, 1e3 * (max(lignes[tau]['ergols'] for tau in TAUS) - eb)))

# figure
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
COUL = ['#2a78d6', '#eb6834', '#1baf7a']
ENCRE, GRIS, GRILLE = '#0b0b0b', '#8a8984', '#e6e5e0'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE, 'xtick.color': GRIS,
                     'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(2, 2, figsize=(14, 7.5))
for c, tau in zip(COUL, TAUS):
    l = lignes[tau]
    lab = 'référence %+.0f min : %.3f kg' % (tau / 60, l['ergols'])
    ax[0, 0].step(t[:-1] / 60, l['T'], where='post', color=c, lw=1.8, label=lab)
    ax[0, 0].axvline(tau / 60, color=c, lw=0.8, ls=':')
    ax[0, 1].step((t[:-1] - t[ia]) / 60, l['T'], where='post', color=c, lw=1.8, label=lab)
    it = np.arange(len(l['H']))
    ax[1, 0].semilogy(it, [h['Delta'] for h in l['H']], 'o-', color=c, ms=2.5, lw=1, label=lab)
    acc = np.array([h['accepte'] for h in l['H']])
    ax[1, 1].plot(it[acc], [h['rho'] for h, a in zip(l['H'], acc) if a], 'o', color=c, ms=3, label=lab)
ax[0, 0].set_xlim(vc['grille']['debut_s'] / 60, vc['grille']['fenetre_fin_s'] / 60)
ax[0, 0].set_title('poussée (N), fenêtre de désorbitation (pointillés : désorbitation de la référence)', loc='left',
                   fontsize=9)
ax[0, 0].set_xlabel('t - t_apoapse (min)')
ax[0, 1].set_xlim(-vc['grille']['approche_s'] / 60, (t[-1] - t[ia]) / 60)
ax[0, 1].axvspan(-vc['grille']['approche_s'] / 60, 0, color=GRILLE, alpha=0.6, lw=0)
ax[0, 1].set_title('poussée (N), approche (grisé) et freinage', loc='left', fontsize=9)
ax[0, 1].set_xlabel('t - t_allumage (min)')
ax[1, 0].set_title('Delta', loc='left', fontsize=9); ax[1, 0].set_xlabel('itération')
ax[1, 1].axhline(0.1, color=GRIS, ls='--', lw=0.8); ax[1, 1].axhline(0.7, color=GRIS, ls=':', lw=0.8)
ax[1, 1].set_title('rho des pas acceptés', loc='left', fontsize=9); ax[1, 1].set_xlabel('itération')
for a in ax.flat:
    a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True); a.legend(frameon=False, fontsize=8)
fig.suptitle('Vol complet depuis la NRHO (t_0 = %+.0f min), %d références initiales ; chaîne partant de l\'apoapse : '
             '%.3f kg' % (vc['grille']['debut_s'] / 60, len(TAUS), e_ch0), fontsize=10, color=ENCRE, x=0.01, ha='left')
fig.tight_layout()
out = config.resultats(__file__)
fig.savefig(os.path.join(out, 'vol_complet.png'), dpi=150)
plt.close(fig)
np.savez(os.path.join(out, 'vol_complet.npz'), t=t, i_allumage=ia, taus=TAUS,
         **{'X_%+.0f' % tau: R[tau]['s']['X'] for tau in TAUS}, **{'W_%+.0f' % tau: R[tau]['s']['W'] for tau in TAUS},
         **{'Delta_%+.0f' % tau: [h['Delta'] for h in lignes[tau]['H']] for tau in TAUS},
         **{'rho_%+.0f' % tau: [h['rho'] for h in lignes[tau]['H']] for tau in TAUS})
config.ecrit_resume(out, dict(ergols_chaine_apoapse_kg=e_ch0, ergols_meilleur_kg=eb,
                              **{'ergols_%+.0f_kg' % tau: lignes[tau]['ergols'] for tau in TAUS},
                              **{'desorb_t_%+.0f_s' % tau: lignes[tau]['t_des'] for tau in TAUS},
                              **{'desorb_dv_%+.0f_ms' % tau: lignes[tau]['dv_des'] for tau in TAUS}))
print('\nfigure : %s/vol_complet.png ; résultats : vol_complet.npz, resume.json' % os.path.relpath(out))
