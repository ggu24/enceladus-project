"""CCSOC, étape A : pilotage de covariance autour du nominal (waypoint + cône), comparé au LQR.

0. Nominal SCvx, gains LQR, Monte Carlo LQR (dispersion initiale seule) -> S_f (ccsoc.sigma_f : par défaut la
   covariance du LQR propagée dans le même modèle linéaire, x (1 + marge)^2).
1. SDP CCSOC -> gains K ; statut et résidus du solveur.
a) Relaxation : ||S_{k+1} - W_k - (A + BK) S_k (A + BK)'|| relatif, nœud par nœud, et le pire nœud.
b) Sans aucune erreur : le vol avec les gains CCSOC redonne le nominal exactement.
c) Monte Carlo CCSOC (mêmes tirages, même bruit W_k injecté) : écarts-types au point visé, empiriques vs prédits
   par propagation exacte S_{k+1} = (A + BK) S_k (A + BK)' + W_k avec les gains K (pas les S_k du SDP) ;
   figure ccsoc.png : écarts-types nœud par nœud, prédits et empiriques, CCSOC et LQR.
d) CCSOC vs LQR : effort de correction (sum ||dT||, Delta v) et dispersion au point visé, saturation.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_ccsoc.test_auto_ccsoc  [config]
Config : test_auto_ccsoc.yaml, à côté. Sauvegarde : ccsoc.npz et resume.json, à côté.
"""
import os
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.scvx import scvx, exige_converge, grandeurs_plan
from autonomy.guidage.lqr import gains, modele_ecart
from autonomy.guidage.ccsoc import ccsoc, sigma0, sigma_f, propage, bruit_processus
from autonomy.guidage.discretisation import rejeu
from autonomy.analyse.monte_carlo import monte_carlo

m = config.modele()
L = m.L
xi, t = etat_allumage(m)
N = len(t) - 1
mc = config.MONTE_CARLO
xb = config.x_but()
AXES = ['x (m)', 'y (m)', 'z (m)', 'vx (m/s)', 'vy (m/s)', 'vz (m/s)']

# 0. nominal, LQR, Monte Carlo LQR de référence
s = exige_converge(scvx(m, xi, t, verbose=False), m, xi)
X, W = s['X'], s['W']
Tn = np.exp(X[:-1, 6]) * np.linalg.norm(W[:, :3], axis=1) * L
T_plan = (1 - config.SCVX['marge_poussee']) * m.lander.T_max
print('NOMINAL : %s en %d itérations, ergols %.2f kg ; poussée plafonnée à %.1f N (marge %g), au plafond sur %d '
      'intervalles sur %d ; %.1f N de réserve pour les corrections'
      % (s['statut'], s['iterations'], np.exp(xi[6]) - np.exp(X[-1, 6]), T_plan, config.SCVX['marge_poussee'],
         (Tn > 0.999 * T_plan).sum(), N, m.lander.T_max - T_plan))
print('dispersion : %s ; %d tirages, graine %d' % (', '.join('%s %g' % kv for kv in mc['sigma'].items() if kv[1] > 0),
                                                   mc['n_tirages'], mc['graine']))
K_lqr, _ = gains(m, t, X, W)
A, B = modele_ecart(m, t, X, W)
Wp = bruit_processus(N)
tic = time.time()
rl = monte_carlo(m, t, xi, X, W, K=K_lqr, etat_final=True, bruit_etat=Wp)
el = rl['x_final'][:, :6] - xb
cov_lqr = np.cov(el.T)
print('Monte Carlo LQR : %d vols en %.0f s (dispersion initiale + bruit de processus W_k injecté après chaque pas)'
      % (len(el), time.time() - tic))

# 1. SDP
S0 = sigma0(m, xi)
S_lqr = propage(A, B, -K_lqr, S0, Wp)                     # LQR dans le même modèle linéaire (même W)
Sf = sigma_f(cov_lqr_mc=cov_lqr, cov_lqr_prop=S_lqr[-1][:6, :6])
print('S_f (%s, marge %g) : écarts-types %s'
      % (config.CCSOC['sigma_f']['mode'], config.CCSOC['sigma_f']['marge'],
         ', '.join('%s %.3g' % (a, v) for a, v in zip(AXES, np.sqrt(np.diag(Sf)) * L))))
print('plancher dû au seul bruit W_{N-1} : écart-type %.3g m, %.3g m/s par axe'
      % (np.sqrt(Wp[-1][0, 0]) * L, np.sqrt(Wp[-1][3, 3]) * L))
r = ccsoc(m, t, X, W, S0, Sf, Wp=Wp, A=A, B=B, K_ref=-K_lqr)
K = r['K']

# a) relaxation
rx = r['relaxation']
print('\na) RELAXATION : écart relatif ||S_{k+1} - W_k - (A+BK) S_k (A+BK)\'|| / ||S_{k+1}|| par nœud')
for k0 in range(0, N, 10):
    print('   ' + '  '.join('%2d:%8.1e' % (k, rx[k]) for k in range(k0, min(k0 + 10, N))))
print('   pire nœud : %d (%.2e) ; médiane %.1e ; précision du solveur : %s'
      % (rx.argmax(), rx.max(), np.median(rx), ', '.join('%s %.1e' % kv for kv in r['residus'].items())))
print('   %s' % ('relaxation serrée (à la précision du solveur près)' if rx.max() < 1e-4 else
                 'relaxation NON serrée sur certains nœuds : là, la vraie covariance est plus petite que S_k du SDP '
                 '(conservatif) ; la prédiction du test c utilise la propagation exacte'))

# b) sans erreur
zero = {k: 0.0 for k in mc['sigma']}
r0 = monte_carlo(m, t, xi, X, W, n=1, sigma=zero, K=-K, etat_final=True)
Xn = rejeu(m, t, xi, W)
print('\nb) SANS ERREUR : correction max %.2e N | état final - rejeu du nominal : %.2e m, %.2e m/s | écart au point '
      'visé %.2e m' % (r0['correction_max_N'][0], np.linalg.norm(r0['x_final'][0, :3] - Xn[-1, :3]) * L,
                       np.linalg.norm(r0['x_final'][0, 3:6] - Xn[-1, 3:6]) * L, r0['ecart_m'][0]))

# c) Monte Carlo CCSOC, mêmes tirages
tic = time.time()
rc = monte_carlo(m, t, xi, X, W, K=-K, etat_final=True, bruit_etat=Wp)
ec = rc['x_final'][:, :6] - xb
print('\nc) Monte Carlo CCSOC : %d vols en %.0f s (mêmes tirages que le LQR)' % (len(ec), time.time() - tic))
Sp = propage(A, B, K, S0, Wp)[-1][:6, :6]
Sp_lqr = S_lqr[-1][:6, :6]
sd = lambda C: np.sqrt(np.diag(C)) * L
print('   écarts-types au point visé     S_f     CCSOC prédit   CCSOC MC   écart MC/prédit   LQR prédit    LQR MC')
for i, a in enumerate(AXES):
    print('   %-10s %21.4g %14.4g %10.4g %13.1f %% %12.4g %10.4g'
          % (a, sd(Sf)[i], sd(Sp)[i], sd(np.cov(ec.T))[i], 100 * (sd(np.cov(ec.T))[i] / sd(Sp)[i] - 1),
             sd(Sp_lqr)[i], sd(cov_lqr)[i]))
print('   moyenne de l\'écart final (biais, non prédit par le modèle linéaire) : CCSOC %s m, %s m/s | LQR %s m, %s m/s'
      % (np.round(ec[:, :3].mean(0) * L, 3), np.round(ec[:, 3:].mean(0) * L, 4),
         np.round(el[:, :3].mean(0) * L, 3), np.round(el[:, 3:].mean(0) * L, 4)))
print('   S_N <= S_f ? prédit CCSOC : valeur propre min de S_f - S_N = %.2e (>= 0 attendu, unités du modèle)'
      % np.linalg.eigvalsh(Sf - Sp).min())

# d) CCSOC vs LQR
print('\nd) CCSOC vs LQR (mêmes %d tirages)        CCSOC moy.  CCSOC 99e     LQR moy.    LQR 99e' % len(ec))
lignes = [('effort sum ||dT_k||', 'N', 'correction_somme_N'), ('effort en Delta v', 'm/s', 'correction_dv_ms'),
          ('correction max', 'N', 'correction_max_N'), ('saturation (part des nœuds)', '-', 'saturation'),
          ('écart au point visé', 'm', 'ecart_m'), ('erreur de vitesse', 'm/s', 'erreur_vitesse_ms'),
          ('ergols restants', 'kg', 'ergols_restants_kg')]
for nom, u, k in lignes:
    print('   %-28s %4s %11.4g %10.4g %12.4g %10.4g' % (nom, u, rc[k].mean(), np.percentile(rc[k], 99),
                                                       rl[k].mean(), np.percentile(rl[k], 99)))
print('   vols saturés au moins une fois : CCSOC %d, LQR %d ; succès CCSOC %.1f %%, LQR %.1f %%'
      % ((rc['saturation'] > 0).sum(), (rl['saturation'] > 0).sum(), 100 * rc['succes'].mean(),
         100 * rl['succes'].mean()))
print('   E sum ||dT||^2 : coût du SDP %.4g N^2 ; Monte Carlo CCSOC %.4g N^2, LQR %.4g N^2'
      % (r['cout'], rc['correction_somme2_N2'].mean(), rl['correction_somme2_N2'].mean()))

# figure : écarts-types nœud par nœud, prédits (propagation exacte) et empiriques
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLEU, ORANGE, ENCRE, GRIS, GRILLE = '#2a78d6', '#eb6834', '#0b0b0b', '#8a8984', '#e6e5e0'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE, 'xtick.color': GRIS,
                     'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})
tm = (t - t[0]) / 60
S_cs = propage(A, B, K, S0, Wp)
fig, ax = plt.subplots(2, 2, figsize=(13, 7.5), sharex=True)
for j, (bloc, u, titre) in enumerate([(slice(0, 3), 'm', 'position'), (slice(3, 6), 'm/s', 'vitesse')]):
    for nom, S_, R_, col in (('CCSOC', S_cs, rc, BLEU), ('LQR', S_lqr, rl, ORANGE)):
        pred = np.sqrt(np.trace(S_[:, bloc, bloc], axis1=1, axis2=2)) * L     # sqrt(somme des variances des 3 axes)
        dX = R_['X_vol'][:, :, bloc] - X[None, :, bloc]
        emp = np.sqrt(np.var(dX, axis=0).sum(axis=1)) * L
        ax[0, j].semilogy(tm, pred, '-', color=col, lw=2, label='%s prédit' % nom)
        ax[0, j].semilogy(tm, emp, 'o', color=col, ms=3.5, mec='white', mew=0.5, label='%s Monte Carlo' % nom)
        ax[1, j].plot(tm, 100 * (emp / pred - 1), '-o', color=col, ms=3, lw=1.2, label=nom)
    ax[0, j].set_title('écart-type 3D de l\'écart au nominal, %s (%s)' % (titre, u), loc='left', fontsize=9)
    ax[1, j].set_title('Monte Carlo / prédit - 1 (%%), %s' % titre, loc='left', fontsize=9)
    ax[1, j].axhline(0, color=GRIS, lw=0.8); ax[1, j].set_xlabel('temps depuis l\'allumage (min)')
    for a in ax[:, j]:
        a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
ax[0, 0].legend(frameon=False, fontsize=8); ax[1, 0].legend(frameon=False, fontsize=8)
fig.suptitle('CCSOC vs LQR : dispersion prédite par le modèle linéaire (propagation exacte avec les gains) et '
             'Monte Carlo (%d vols, dispersion initiale + bruit W_k)' % len(ec), fontsize=10, color=ENCRE, x=0.01,
             ha='left')
fig.tight_layout()
out = config.resultats(__file__)
fig.savefig(os.path.join(out, 'ccsoc.png'), dpi=150)
plt.close(fig)

# sauvegarde
out = config.resultats(__file__)
np.savez(os.path.join(out, 'ccsoc.npz'), t=t, X=X, W=W, K=K, K_lqr=K_lqr, S_sdp=r['S'], S0=S0, Sf=Sf,
         S_prop=propage(A, B, K, S0, Wp), S_prop_lqr=S_lqr,
         relaxation=rx, x_final_ccsoc=rc['x_final'], x_final_lqr=rl['x_final'], x_but=xb, L=L,
         effort_ccsoc_N=rc['correction_somme_N'], effort_lqr_N=rl['correction_somme_N'],
         dv_ccsoc_ms=rc['correction_dv_ms'], dv_lqr_ms=rl['correction_dv_ms'])
config.ecrit_resume(out, dict(grandeurs_plan(m, t, xi, s), sdp_statut=r['statut'], sdp_duree_s=r['duree_s'],
                              relaxation_max=rx.max(), effort_ccsoc_N=rc['correction_somme_N'].mean(),
                              effort_lqr_N=rl['correction_somme_N'].mean(), dv_ccsoc_ms=rc['correction_dv_ms'].mean(),
                              dv_lqr_ms=rl['correction_dv_ms'].mean(), ecart_p99_ccsoc_m=np.percentile(rc['ecart_m'], 99),
                              ecart_p99_lqr_m=np.percentile(rl['ecart_m'], 99),
                              saturation_ccsoc=rc['saturation'].mean(), saturation_lqr=rl['saturation'].mean()))
print('\nrésultats : %s/ccsoc.npz et resume.json' % os.path.relpath(out))
