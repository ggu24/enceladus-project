"""Test de (Hlambda) sans simulation : sous-problemes du replanificateur reconstruits depuis le nominal NRHO L2 (cache du v3, copie),
resolus AVEC nu (code d'origine, lam=1e3, penalite l1 lam*sum|nu|, nu entre dans la dynamique comme Sx*nu) puis SANS nu ;
on lit le multiplicateur y des contraintes de dynamique et la condition de penalite exacte lam >= max_i |Sx_i y_i| (stationnarite en nu).
Usage (racine du depot) : nice -n 19 python <hl>/test_hlambda.py"""
import sys, os, json, time
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['x', 'orb=NRHO L2', 'soft=1', 'br=0.030', 'bv=0.0005', 'wg=0.1', 'hsub=1', 'beta=0.02995', 'nomcache=' + H + '/code/nominal_NRHO_L2.pkl']
sys.path.insert(0, H + '/code')
import mc_term_TR as M
nom = M.nominal(); t, X, W = np.asarray(nom['t']), nom['X'], nom['W']
B = json.load(open('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code/bstar.json'))
rng = np.random.default_rng(0)
print('nominal : borne de seq.brake = T_max SANS reserve (seq.py l. 69), cible = site au repos ; le sous-probleme a la reserve et la porte molle -> on reconverge d abord')
M.NONU[0] = 0; M.TF[0] = 1.0 - B['0']; t0 = time.time(); Xc, Wc, itc, nuc = M.scvx(t, X[0], X, W, iters=30)
print('SCvx a l allumage (TF=%.4f) : %d iterations, |nu|inf=%.2e, %.1f s' % (M.TF[0], itc, nuc, time.time() - t0)); X, W = Xc, Wc
def case(nm, j, dr_m, dv_ms, dtf, Delta=0.5):
    x0 = X[j].copy(); e = rng.standard_normal(6); e /= np.linalg.norm(e[:3]) or 1
    x0[:3] += dr_m / 1e3 * e[:3] / np.linalg.norm(e[:3]); x0[3:6] += dv_ms / 1e3 * e[3:6] / np.linalg.norm(e[3:6])   # km, km/s
    M.TF[0] = 1.0 - B[str(j)] - dtf
    out = {}
    for nonu in (0, 1):
        M.NONU[0] = nonu; t0 = time.time(); st, Xn, Wn, nuv, pv = M.sub(t[j:], x0, X[j:], W[j:], Delta); p, DYN, cons = M.LASTP[0]
        if nonu == 0: out['avec_nu'] = dict(st=st, nu=nuv, J=pv, t=round(time.time() - t0, 2))
        else:
            ys = [np.abs(c.dual_value * M.Sx).max() for c in DYN if c.dual_value is not None] if st in ('optimal', 'optimal_inaccurate') else []
            out['sans_nu'] = dict(st=st, J=pv, ymax=float(max(ys)) if ys else None, t=round(time.time() - t0, 2))
            if ys: comp = np.max([np.abs(c.dual_value * M.Sx) for c in DYN], axis=0); print('      max|Sx*y| par composante (r1 r2 r3 v1 v2 v3 z) :', ' '.join('%.3g' % v for v in comp))
    a, s = out['avec_nu'], out['sans_nu']
    print('%-34s j=%2d TF=%.4f | avec nu : %s, |nu|inf=%.2e, J=%.4f | sans nu : %s, J=%s, max|Sx*y|=%s -> %s' % (nm, j, M.TF[0], a['st'], a['nu'] if a['nu'] == a['nu'] else -1, a['J'] if a['J'] is not None else float('nan'),
          s['st'], '%.4f' % s['J'] if s['J'] is not None else None, '%.3g' % s['ymax'] if s['ymax'] is not None else None,
          ('lam=1e3 > max|y| (Hlambda VRAIE ici)' if s['ymax'] < 1e3 else 'lam <= max|y| (Hlambda FAUSSE ici)') if s['ymax'] is not None else 'sans nu INFAISABLE : (Hlambda) sans objet'))
case('allumage, etat nominal', 0, 0, 0, 0)
case('allumage, erreur 300 m / 0,3 m/s', 0, 300, 0.3, 0)
case('noeud 16, 100 m / 0,1 m/s', 16, 100, 0.1, 0)
case('noeud 28, 50 m / 0,05 m/s', 28, 50, 0.05, 0)
case('noeud 28, 50 m / 0,05 m/s, delta 2 %', 28, 50, 0.05, 0.02)
case('noeud 36, 20 m / 0,02 m/s', 36, 20, 0.02, 0)
case('noeud 36, 20 m / 0,02 m/s, delta 2 %', 36, 20, 0.02, 0.02)
