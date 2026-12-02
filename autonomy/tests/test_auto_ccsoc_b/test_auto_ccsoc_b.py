"""CCSOC, étape B : contraintes en probabilité (cône au waypoint, poussée) et boucle sur les marges du nominal.

0. Nominal à marge uniforme (scvx.marge_poussee), LQR, bruit de Gates dans W_k, S_f (LQR propagé, fixe) ;
   CCSOC étape A sur ce nominal ; marges initiales tirées de l'étape A.
a) Boucle SCvx(b) -> SDP -> b : tableau par itération.
b) Relaxation du SDP final (pire nœud).
c) Monte Carlo (Gates + dispersion initiale) : violations du cône par nœud vs eps_c et au total vs eps_cone_total
   (+ probabilité gaussienne implicite Phi(-m / sigma_emp)) ; saturations par nœud vs eps_u ; intervalles de
   confiance binomiaux (Clopper-Pearson 95 %). 2e passe de calibration : eps_cone_total = 0.1, eps_poussee = 0.05.
d) Mêmes tirages : LQR (marge uniforme), CCSOC étape A, CCSOC étape B.
e) Figures : ccsoc_b.png (écarts-types prédits vs Monte Carlo, marges b_c,k et b_T,k), calibration.png.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_ccsoc_b.test_auto_ccsoc_b  [config]
"""
import os
import sys
import time
import numpy as np
from scipy.stats import norm, beta
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.scvx import scvx, exige_converge, grandeurs_plan
from autonomy.guidage.lqr import gains, modele_ecart
from autonomy.guidage.ccsoc import (ccsoc, sigma0, sigma_f, propage, bruit_processus, bruit_total, donnees_proba,
                                    ecarts_types, boucle_marges)
from autonomy.analyse.monte_carlo import monte_carlo

m = config.modele()
L, Tmax = m.L, m.lander.T_max
xi, t = etat_allumage(m)
N = len(t) - 1
mc, cs = config.MONTE_CARLO, config.CCSOC
xb = config.x_but()
gs = (cs['gates']['sigma_a'], np.radians(cs['gates']['sigma_p_deg'])) if cs['gates']['actif'] else None


def ic(k, n, a=0.05):
    """Intervalle de confiance binomial de Clopper-Pearson (k succès sur n)."""
    return (beta.ppf(a / 2, k, n - k + 1) if k > 0 else 0.0, beta.ppf(1 - a / 2, k + 1, n - k) if k < n else 1.0)


# 0. nominal à marge uniforme, LQR, S_f, étape A, marges initiales
s5 = exige_converge(scvx(m, xi, t, verbose=False), m, xi)
X5, W5 = s5['X'], s5['W']
K_lqr = gains(m, t, X5, W5)[0]
A5, B5 = modele_ecart(m, t, X5, W5)
Wp5 = bruit_total(m, X5, W5, B5)
S0 = sigma0(m, xi)
S_lqr = propage(A5, B5, -K_lqr, S0, Wp5)
Sf = sigma_f(cov_lqr_prop=S_lqr[-1][:6, :6])
print('NOMINAL (marge uniforme %g) : %s, %d itérations, masse finale %.3f kg' % (config.SCVX['marge_poussee'],
      s5['statut'], s5['iterations'], np.exp(X5[-1, 6])))
print('Gates : %s ; S_f = LQR propagé x (1 + %g)^2, fixe pendant la boucle' %
      ('sigma_a %g, sigma_p %g°' % (cs['gates']['sigma_a'], cs['gates']['sigma_p_deg']) if gs else 'inactif',
       cs['sigma_f']['marge']))
rA = ccsoc(m, t, X5, W5, S0, Sf, Wp=Wp5, A=A5, B=B5, K_ref=-K_lqr, verbose=False)
pr5 = donnees_proba(m, X5, W5)
eA = ecarts_types(pr5, propage(A5, B5, rA['K'], S0, Wp5), rA['K'], L)
b_c0 = np.zeros(N + 1)
b_c0[pr5['ks']] = eA['besoin_c'] * 1e3
b_T0 = np.maximum(cs['marges']['poussee_min_frac'] * Tmax, eA['besoin_T'])
print('CCSOC étape A (sans contraintes en probabilité) : %s ; marges initiales : b_c max %.3f m, b_T max %.2f N'
      % (rA['statut'], b_c0.max(), b_T0.max()))
print('quantiles : q_c = %.3f (eps_c = %.2e par nœud, %d nœuds), q_u = %.3f, chi = %.3f (eps_u = %g)'
      % (pr5['q_c'], pr5['eps_c'], len(pr5['ks']), pr5['q_u'], pr5['chi'], pr5['eps_u']))


def etape_b(titre):
    print('\n%s : BOUCLE SUR LES MARGES (eps_cone_total %g, eps_poussee %g)' % (titre, cs['eps_cone_total'],
                                                                            cs['eps_poussee']))
    return boucle_marges(m, xi, t, S0, Sf, b_c0, b_T0)


# a) boucle sur les marges
tic = time.time()
Bf = etape_b('a)')
sB, rB, prB = Bf['s'], Bf['r'], Bf['pr']
XB, WB, KB = sB['X'], sB['W'], rB['K']
print('   (%.0f s) ; marge réelle de poussée T_max - ||T_k|| sur les nœuds les plus chargés : min %.3f N (b_T %.3f N)'
      % (time.time() - tic, prB['T_lim'].min(), Bf['b_T'][prB['T_lim'].argmin()]))
eB_prop = ecarts_types(prB, propage(rB['A'], rB['B'], KB, S0, rB['Wp']), KB, L)
print('   besoin final, SDP vs propagation exacte : cône max %.3f / %.3f m ; poussée max %.3f / %.3f N'
      % (prB['q_c'] * np.sqrt(max(prB['a'][i] @ rB['S'][k] @ prB['a'][i] for i, k in enumerate(prB['ks']))) * 1e3,
         eB_prop['besoin_c'].max() * 1e3, Bf['b_T'].max() / cs['marges']['facteur'], eB_prop['besoin_T'].max()))

# b) relaxation
rx = rB['relaxation']
print('\nb) RELAXATION (SDP final) : pire nœud %d (%.2e), médiane %.1e ; nœuds serrés (< 1e-4) : %d sur %d'
      % (rx.argmax(), rx.max(), np.median(rx), (rx < 1e-4).sum(), N))

# Monte Carlo : 3 lois, mêmes tirages, Gates + dispersion initiale + régularisation
Wreg = bruit_processus(N)
kw = dict(etat_final=True, bruit_etat=Wreg, gates_sigma=gs)
tic = time.time()
R = {'LQR': monte_carlo(m, t, xi, X5, W5, K=K_lqr, **kw),
     'CCSOC A': monte_carlo(m, t, xi, X5, W5, K=-rA['K'], **kw),
     'CCSOC B': monte_carlo(m, t, xi, XB, WB, K=-KB, **kw)}
NOM = {'LQR': X5, 'CCSOC A': X5, 'CCSOC B': XB}
n = len(R['LQR']['ecart_m'])
print('\nMonte Carlo : 3 lois x %d vols en %.0f s' % (n, time.time() - tic))
ks = prB['ks']
cw_tg, cw_z0 = prB['tg'], prB['z0']


def g_cone(Xv):
    """g(r) = tan(a) ||r_h|| - (r_3 - h_w) (m) aux nœuds de la fenêtre, (n, len(ks))."""
    return (cw_tg * np.linalg.norm(Xv[:, ks, :2], axis=2) - (Xv[:, ks, 2] - cw_z0)) * L


def calibration(r, pr, Xn, sig_pred, titre):
    """Fréquences observées vs demandées (cône par nœud et au total, saturation par nœud), avec IC 95 %."""
    g = g_cone(r['X_vol'])
    viol = g > 0
    marge = pr['marge'] * L
    print('   %s : cône au waypoint (fenêtre %d..%d)' % (titre, ks[0], ks[-1]))
    print('     nœud  marge nominale  sigma prédit  sigma MC   P implicite Phi(-m/sigma_MC)   violations   [IC 95 %%]'
          '        eps_c')
    for i, k in enumerate(ks):
        kv = viol[:, i].sum()
        lo, hi = ic(kv, n)
        sgm = g[:, i].std()
        print('     %3d %12.3f m %11.3f m %9.3f m %16.2e %16d/%d  [%.1e, %.1e] %10.2e'
              % (k, marge[i], sig_pred[i] * L, sgm, norm.cdf(-marge[i] / sgm) if sgm > 0 else 0.0, kv, n, lo, hi,
                 pr['eps_c']))
    kv = viol.any(axis=1).sum()
    lo, hi = ic(kv, n)
    print('     au moins une violation sur la fenêtre : %d/%d = %.2e  [IC %.1e, %.1e]  vs eps_cone_total %g  %s'
          % (kv, n, kv / n, lo, hi, cs['eps_cone_total'], 'compatible' if lo <= cs['eps_cone_total'] else 'DÉPASSÉ'))
    sat = r['sat_noeuds']
    fr = sat.mean(axis=0)
    trop = [k for k in range(N) if ic(int(sat[:, k].sum()), n)[0] > pr['eps_u']]
    print('   %s : saturation par nœud (eps_u = %g) ; nœuds où la borne basse de l\'IC dépasse eps_u : %s'
          % (titre, pr['eps_u'], trop if trop else 'aucun'))
    for k0 in range(0, N, 10):
        print('     ' + '  '.join('%2d:%5.3f' % (k, fr[k]) for k in range(k0, min(k0 + 10, N))))
    print('     moyenne sur les nœuds %.4f vs eps_u %g ; vols saturés au moins une fois %d/%d'
          % (fr.mean(), pr['eps_u'], (sat.sum(axis=1) > 0).sum(), n))
    return dict(viol_noeud=viol.mean(axis=0), viol_total=viol.any(axis=1).mean(), sat_noeud=fr)


print('\nc) CALIBRATION DES CONTRAINTES EN PROBABILITÉ (CCSOC B)')
cal1 = calibration(R['CCSOC B'], prB, XB, eB_prop['sigma_c'], 'passe 1')

# 2e passe : eps plus grands, pour que les fréquences soient mesurables avec 500 vols
eps0 = (cs['eps_cone_total'], cs['eps_poussee'])
cs['eps_cone_total'], cs['eps_poussee'] = 0.1, 0.05
B2 = etape_b('c) passe 2')
r2 = B2['r']
R2 = monte_carlo(m, t, xi, B2['s']['X'], B2['s']['W'], K=-r2['K'], **kw)
e2 = ecarts_types(B2['pr'], propage(r2['A'], r2['B'], r2['K'], S0, r2['Wp']), r2['K'], L)
cal2 = calibration(R2, B2['pr'], B2['s']['X'], e2['sigma_c'], 'passe 2')
cs['eps_cone_total'], cs['eps_poussee'] = eps0

# d) comparaison
print('\nd) COMPARAISON (mêmes %d tirages, Gates)          LQR       CCSOC A     CCSOC B' % n)
lois = list(R)
gv = {l: g_cone(R[l]['X_vol']) for l in lois}
lignes = [
    ('vols violant le cône (fenêtre)', '%', lambda l: 100 * (gv[l] > 0).any(axis=1).mean()),
    ('violations cône, pire nœud', '%', lambda l: 100 * (gv[l] > 0).mean(axis=0).max()),
    ('taux de saturation (nœuds)', '%', lambda l: 100 * R[l]['sat_noeuds'].mean()),
    ('vols saturés au moins une fois', '%', lambda l: 100 * (R[l]['sat_noeuds'].sum(axis=1) > 0).mean()),
    ('écart au point visé, médiane', 'm', lambda l: np.median(R[l]['ecart_m'])),
    ('écart au point visé, 99e pct', 'm', lambda l: np.percentile(R[l]['ecart_m'], 99)),
    ('erreur de vitesse, 99e pct', 'm/s', lambda l: np.percentile(R[l]['erreur_vitesse_ms'], 99)),
    ('effort sum ||dT_k||, moyenne', 'N', lambda l: R[l]['correction_somme_N'].mean()),
    ('effort en Delta v, moyenne', 'm/s', lambda l: R[l]['correction_dv_ms'].mean()),
    ('ergols restants, 1er pct', 'kg', lambda l: np.percentile(R[l]['ergols_restants_kg'], 1)),
    ('masse finale du nominal', 'kg', lambda l: np.exp(NOM[l][-1, 6])),
]
for nom, u, f in lignes:
    print('   %-32s %4s %11.4g %11.4g %11.4g' % (nom, u, *(f(l) for l in lois)))
print('   coût des marges de l\'étape B : %.3f kg d\'ergols de plus au nominal que la marge uniforme'
      % (np.exp(X5[-1, 6]) - np.exp(XB[-1, 6])))

# e) figures
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLEU, ORANGE, AQUA, ENCRE, GRIS, GRILLE = '#2a78d6', '#eb6834', '#1baf7a', '#0b0b0b', '#8a8984', '#e6e5e0'
COUL = {'LQR': ORANGE, 'CCSOC A': AQUA, 'CCSOC B': BLEU}
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRIS, 'axes.labelcolor': ENCRE, 'xtick.color': GRIS,
                     'ytick.color': GRIS, 'axes.spines.top': False, 'axes.spines.right': False})
tm = (t - t[0]) / 60
SP = {'LQR': S_lqr, 'CCSOC A': propage(A5, B5, rA['K'], S0, Wp5), 'CCSOC B': propage(rB['A'], rB['B'], KB, S0, rB['Wp'])}
fig, ax = plt.subplots(2, 2, figsize=(14, 8))
for j, (bloc, u, titre) in enumerate([(slice(0, 3), 'm', 'position'), (slice(3, 6), 'm/s', 'vitesse')]):
    a = ax[0, j]
    for l in lois:
        pred = np.sqrt(np.trace(SP[l][:, bloc, bloc], axis1=1, axis2=2)) * L
        emp = np.sqrt(np.var(R[l]['X_vol'][:, :, bloc] - NOM[l][None, :, bloc], axis=0).sum(axis=1)) * L
        a.semilogy(tm, pred, '-', color=COUL[l], lw=2, label='%s prédit' % l)
        a.semilogy(tm, emp, 'o', color=COUL[l], ms=3, mec='white', mew=0.4, label='%s Monte Carlo' % l)
    a.set_title('écart-type 3D de l\'écart au nominal, %s (%s)' % (titre, u), loc='left', fontsize=9)
    a.set_xlabel('temps depuis l\'allumage (min)')
ax[0, 0].legend(frameon=False, fontsize=7.5, ncol=2)
a = ax[1, 0]
a.plot(tm[ks], Bf['b_c'][ks], 'o-', color=BLEU, lw=2, label='marge b_c,k du nominal B')
a.plot(tm[ks], prB['marge'] * L, 's--', color=ENCRE, ms=4, lw=1, label='marge réelle -g(r_k) du nominal B')
a.plot(tm[ks], prB['q_c'] * eB_prop['sigma_c'] * L, '^:', color=AQUA, ms=5, lw=1.2,
       label='q_c sigma (propagation exacte)')
a.set_title('cône au waypoint : marges (m)', loc='left', fontsize=9); a.set_xlabel('temps depuis l\'allumage (min)')
a.legend(frameon=False, fontsize=8)
a = ax[1, 1]
a.step(tm[:-1], Bf['b_T'], where='post', color=BLEU, lw=2, label='marge b_T,k du nominal B')
a.step(tm[:-1], prB['T_lim'], where='post', color=ENCRE, lw=1, ls='--', label='T_max - ||T_k|| (nominal B)')
a.axhline(cs['marges']['poussee_min_frac'] * Tmax, color=ORANGE, lw=1, ls=':', label='marge uniforme (LQR, A)')
a.set_title('poussée : marges (N)', loc='left', fontsize=9); a.set_xlabel('temps depuis l\'allumage (min)')
a.set_ylim(0, max(2 * Bf['b_T'].max(), 1.5 * cs['marges']['poussee_min_frac'] * Tmax))
a.legend(frameon=False, fontsize=8)
for a in ax.flat:
    a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
fig.suptitle('CCSOC étape B : dispersion prédite vs Monte Carlo (%d vols, Gates), et marges du nominal' % n,
             fontsize=10, color=ENCRE, x=0.01, ha='left')
fig.tight_layout()
out = config.resultats(__file__)
fig.savefig(os.path.join(out, 'ccsoc_b.png'), dpi=150)
plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(14, 4.5))
for cal, pr, eps_c, eps_u, col, lab in ((cal1, prB, prB['eps_c'], prB['eps_u'], BLEU, 'passe 1'),
                                        (cal2, B2['pr'], B2['pr']['eps_c'], B2['pr']['eps_u'], ORANGE, 'passe 2')):
    for a, fr, eps, kk in ((ax[0], cal['viol_noeud'], eps_c, ks), (ax[1], cal['sat_noeud'], eps_u, np.arange(N))):
        lo, hi = np.array([ic(int(round(f * n)), n) for f in fr]).T
        a.errorbar(kk + (0.15 if lab == 'passe 2' else -0.15), fr, yerr=[fr - lo, hi - fr], fmt='o', color=col, ms=4,
                   capsize=2, lw=1, label='%s observé (IC 95 %%)' % lab)
        a.axhline(eps, color=col, lw=1, ls='--', label='%s demandé (%.2g)' % (lab, eps))
ax[0].set_title('cône : fréquence de violation par nœud', loc='left', fontsize=9)
ax[1].set_title('poussée : fréquence de saturation par nœud', loc='left', fontsize=9)
for a in ax:
    a.set_yscale('symlog', linthresh=1e-3); a.set_ylim(bottom=0); a.set_xlabel('nœud k')
    a.legend(frameon=False, fontsize=8)
    a.grid(color=GRILLE, lw=0.6); a.set_axisbelow(True)
fig.tight_layout()
fig.savefig(os.path.join(out, 'calibration.png'), dpi=150)
plt.close(fig)

np.savez(os.path.join(out, 'ccsoc_b.npz'), t=t, X5=X5, XB=XB, WB=WB, K_B=KB, K_A=rA['K'], K_lqr=K_lqr, b_c=Bf['b_c'],
         b_T=Bf['b_T'], ks=ks, S_B=rB['S'], Y_B=rB['Y'], Sf=Sf, relaxation=rx,
         historique=np.array([[h[k] for k in ('it', 'b_c_max', 'b_T_max', 'masse_finale', 'cout', 'db_c', 'db_T')]
                              for h in Bf['historique']], float))
config.ecrit_resume(out, dict(grandeurs_plan(m, t, xi, sB), iterations_marges=len(Bf['historique']),
                              marges_convergees=float(Bf['converge']), b_c_max_m=Bf['b_c'].max(), b_T_max_N=Bf['b_T'].max(),
                              cout_marges_kg=np.exp(X5[-1, 6]) - np.exp(XB[-1, 6]),
                              viol_cone_total_B=cal1['viol_total'], sat_moy_B=cal1['sat_noeud'].mean(),
                              viol_cone_total_calib=cal2['viol_total'], sat_moy_calib=cal2['sat_noeud'].mean(),
                              **{'effort_N_' + l.replace(' ', '_'): R[l]['correction_somme_N'].mean() for l in lois}))
print('\ne) figures : %s/ccsoc_b.png, calibration.png ; résultats : ccsoc_b.npz, resume.json' % os.path.relpath(out))
