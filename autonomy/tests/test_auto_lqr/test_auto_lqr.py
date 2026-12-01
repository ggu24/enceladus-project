"""Robustesse 2 : Monte Carlo avec suivi du plan par LQR, comparé à la boucle ouverte sur les MÊMES tirages.

1. Plan nominal (SCvx + cône) et gains LQR (Riccati discrète, autonomy/guidage/lqr.py, poids Q, QN, R de config.lqr).
2. Vérification : sans aucune erreur, le LQR ne corrige rien (le plan nominal est suivi tel quel).
3. Monte Carlo, toutes les erreurs : boucle ouverte et LQR côte à côte (même graine = mêmes réalités).
4. Une erreur à la fois, boucle ouverte et LQR.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_lqr.test_auto_lqr  [config]
Config : test_auto_lqr.yaml, à côté. Sauvegarde : monte_carlo.npz, à côté ;
le tracer : python -m autonomy.figures.monte_carlo autonomy/tests/test_auto_lqr
"""
import os
import sys
import time
import numpy as np
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)
from autonomy.guidage.etat_initial import etat_allumage
from autonomy.guidage.scvx import scvx, exige_converge, grandeurs_plan
from autonomy.guidage.lqr import gains, poids
from autonomy.analyse.monte_carlo import monte_carlo, une_erreur_a_la_fois, ERREURS, ERREURS_MESURE, resume

m = config.modele()
xi, t = etat_allumage(m)
mc, lq = config.MONTE_CARLO, config.LQR
N = len(t) - 1

# 1. plan nominal et gains
s = exige_converge(scvx(m, xi, t, verbose=False), m, xi)
X, W = s['X'], s['W']
print('plan nominal : %s en %d itérations, ergols %.2f kg (marge %.2f kg), cône %s'
      % (s['statut'], s['iterations'], np.exp(xi[6]) - np.exp(X[-1, 6]), np.exp(X[-1, 6]) - m.lander.m_dry,
         'à %.0f°' % config.CONE['angle_deg'] if config.CONE['actif'] else 'inactif'))
tic = time.time()
K, P0 = gains(m, t, X, W)
Q, QN, R = poids()
print('LQR (mode %s%s) : gains calculés en %.2f s' % (lq['mode'], ', rho = %g' % lq['rho'] if lq['mode'] == 'diag' else '',
                                                    time.time() - tic))
print('  diag Q  :', np.round(np.diag(Q), 6), '\n  diag QN :', np.round(np.diag(QN), 6), '\n  diag R  :', np.diag(R))
Tplan = np.linalg.norm(np.exp(X[:-1, 6])[:, None] * W[:, :3], axis=1) * m.L
Tplaf = (1 - config.SCVX['marge_poussee']) * m.lander.T_max
print('  plan plafonné à %.1f N (marge de poussée %.0f %% de T_max = %.0f N) : au plafond sur %d intervalles sur %d ;'
      ' le LQR dispose de %.1f N de plus' % (Tplaf, 100 * config.SCVX['marge_poussee'], m.lander.T_max,
                                             (Tplan > 0.999 * Tplaf).sum(), N, m.lander.T_max - Tplaf))

rp = config.REPLANIF
NOM = 'LQR + replanif.' if rp['actif'] else 'LQR'
if rp['actif']:
    print('REPLANIFICATION : SCvx relancé depuis l\'état mesuré tous les %d nœuds (jusqu\'à %d intervalles de la fin, '
          'itmax %d, plan irréalisable : %s), suivi %s entre deux' % (rp['tous_les'], rp['noeuds_min'], rp['itmax'],
                                                                     rp['irrealisable'], rp['suivi']))

# 2. sans erreur, le LQR ne doit rien changer
zero = {k: 0.0 for k in mc['sigma']}
r0 = monte_carlo(m, t, xi, X, W, n=1, sigma=zero, K=K)
print('sans erreur : écart %.2e m, correction max %.2e N (doivent être ~0)' % (r0['ecart_m'][0], r0['correction_max_N'][0]))

# 3. Monte Carlo : boucle ouverte et LQR sur les mêmes tirages
tic = time.time()
ro = monte_carlo(m, t, xi, X, W)
rl = monte_carlo(m, t, xi, X, W, K=K)
n = len(rl['succes'])
print('\n%d vols x 2 en %.0f s (graine %d)' % (n, time.time() - tic, mc['graine']))
if rp['actif']:
    print('replanifications : %d par vol, %.1f %% irréalisables, %.2f s en moyenne'
          % (rl['replanifications'].mean(), 100 * rl['replan_irrealisables'].sum() / max(rl['replanifications'].sum(), 1),
             rl['replan_duree_moy_s'].mean()))
print('  mesure à t_N                    boucle ouverte                     %s' % NOM)
print('                              médiane    99e pct    max       médiane    99e pct    max')
for k, u in [('ecart_m', 'm'), ('hauteur_m', 'm'), ('vitesse_ms', 'm/s'), ('erreur_vitesse_ms', 'm/s'), ('descente_ms', 'm/s'),
             ('horizontale_ms', 'm/s'), ('ergols_restants_kg', 'kg'), ('hauteur_min_m', 'm'),
             ('correction_max_N', 'N'), ('saturation', '-')]:
    a, b = ro[k], rl[k]
    print('  %-20s %3s %9.2f %10.2f %8.2f  %10.2f %10.2f %8.2f' % (k, u, np.median(a), np.percentile(a, 99), a.max(),
          np.median(b), np.percentile(b, 99), b.max()))
c = mc['succes']
for nom, r in (('boucle ouverte', ro), (NOM, rl)):
    p = r['succes'].mean()
    print('SUCCÈS %-15s %5.1f %% ± %.1f %%  (échecs : écart %d | vitesse %d | ergols %d | sous le sol %d)'
          % (nom, 100 * p, 100 * np.sqrt(max(p * (1 - p), 1e-12) / n), (r['ecart_m'] > c['ecart_m']).sum(),
             (r['erreur_vitesse_ms'] > c['vitesse_ms']).sum(), (r['ergols_restants_kg'] < 0).sum(), (r['hauteur_min_m'] < 0).sum()))

# 4. une erreur à la fois
so = une_erreur_a_la_fois(m, t, xi, X, W)
sl = une_erreur_a_la_fois(m, t, xi, X, W, K=K)
if sl:
    print('\nUNE ERREUR À LA FOIS (%d vols chacune) : écart au site à t_N, 99e percentile' % mc['n_par_erreur'])
    print('  erreur (1 sigma)                  boucle ouverte        %s    succès' % NOM)
    for nom in sorted(sl, key=lambda k: -np.percentile(sl[k]['ecart_m'], 99)):
        o = '%10.1f m' % np.percentile(so[nom]['ecart_m'], 99) if nom in so else '    (non lue)'
        print('  %-18s %-10g %s %10.1f m %8.0f %%' % (nom, mc['sigma'][nom], o, np.percentile(sl[nom]['ecart_m'], 99),
                                                     100 * sl[nom]['succes'].mean()))

# sauvegarde (format de figures/monte_carlo.py, avec la boucle ouverte en référence)
cles = [k for k in rl if k != 'tirages']
noms = list(sl)
out = config.resultats(__file__)
np.savez(os.path.join(out, 'monte_carlo.npz'), cles=np.array(cles), mesures=np.array([rl[k] for k in cles], float),
         ref_mesures=np.array([ro[k] for k in cles], float), titre=NOM, ref_titre='boucle ouverte',
         seul_noms=np.array(noms), seul=np.array([[sl[k][c_] for c_ in cles] for k in noms], float),
         ref_seul=np.array([[so[k][c_] if k in so else np.full(mc['n_par_erreur'], np.nan) for c_ in cles]
                            for k in noms], float),
         sigma=np.array([mc['sigma'][k] for k in ERREURS + ERREURS_MESURE]), erreurs=np.array(ERREURS + ERREURS_MESURE),
         ecart_max_m=c['ecart_m'], vitesse_max_ms=c['vitesse_ms'], graine=mc['graine'], K=K,
         # tirages de chaque vol (les mêmes pour la boucle ouverte et le LQR) et durée du freinage
         biais=np.array([e['biais'] for e in rl['tirages']]), dm_kg=np.array([e['dm'] for e in rl['tirages']]),
         e_isp=np.array([e['e_isp'] for e in rl['tirages']]),
         pointage_deg=np.degrees([np.linalg.norm(e['pointage']) for e in rl['tirages']]), duree_s=t[-1] - t[0],
         T_max=m.lander.T_max)
config.ecrit_resume(out, dict(grandeurs_plan(m, t, xi, s), **resume(rl), **resume(ro, '_bo')))
print('\nrésultats sauvegardés : %s/monte_carlo.npz ; figures : python -m autonomy.figures.monte_carlo %s'
      % (os.path.relpath(out), os.path.relpath(out)))
