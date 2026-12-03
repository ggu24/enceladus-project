"""Bloc 3 : la boucle SCvx (région de confiance + commande virtuelle).

À chaque itération, autour de la référence (Xb, Wb) :
  1. linéariser la vraie dynamique (discretisation.discretise, bloc 1) ;
  2. résoudre le SOCP (sous_probleme.sous_probleme, bloc 2) -> plan (X, W, nu) et coût prédit L ;
  3. évaluer le plan dans la VRAIE dynamique : coût réel J(X, W), avec les défauts d'un pas
         D_k = pas_exact(X_k, W_k) - X_{k+1}     (ce que nu compensait) ;
  4. rho = (J(Xb, Wb) - J(X, W)) / (J(Xb, Wb) - L)   gain réel / gain prévu par le modèle linéaire :
         rho < rho_rejet           -> plan rejeté (la linéarisation a menti), Delta / facteur
         rho >= rho_rejet          -> plan accepté, il devient la référence
         rho > rho_bon             -> en plus, Delta x facteur
  5. arrêt « convergé » sur un plan accepté quand  max|D_r| < tol_defaut_r,  max|D_v| < tol_defaut_v,
     max|D_m| < tol_defaut_m (masse : sinon nu « offre » des ergols),  que le plan
     n'a presque plus bougé (max |X - Xb| / sx < tol_dx) et, si cone.actif, que la violation du cône < cone.tol_m.
     Sinon arrêt sur itmax ou Delta < delta_min.

J a les mêmes unités que le coût du SOCP (-poids (z_N - z_0) + lambda * somme |nu|) : nu ~ D / sx, d'où rho comparable.
Paramètres : autonomy/config/autonomy.yaml, section boucle (et scvx pour lambda, sx).
"""
import time
import numpy as np
from autonomy import config
from autonomy.guidage.discretisation import discretise, pas_exact, rejeu
from autonomy.guidage.reference import reference_initiale
from autonomy.guidage.sous_probleme import sous_probleme, verifier_solution, violation_cone, cones_respectes


def defauts(m, t, X, W):
    """D (N, 7) : vraie dynamique sur un pas depuis X[k] avec W[k], moins X[k+1] (unités du modèle : km, km/s, ln m)."""
    return np.array([pas_exact(m, X[k], W[k], t[k], t[k + 1]) - X[k + 1] for k in range(len(W))])


def cout_reel(X, D, x_init, marges=None, sx=None):
    """J(X, W) : ergols + lambda * (défauts de la vraie dynamique, réduits par sx, + violation du cône en km),
    comme le coût du SOCP avec nu et la marge du cône."""
    sx = np.broadcast_to(np.asarray(config.SCVX['sx'] if sx is None else sx, float), X.shape)[1:]
    lam = float(config.SCVX['lambda'])
    return (-float(config.SCVX['poids_ergols']) * (X[-1, 6] - x_init[6])
            + lam * np.abs(D / sx).sum() + lam * violation_cone(X, marges).sum())


def scvx(m, xi, t, Xb=None, Wb=None, h_plancher=0.0, x_but=None, verbose=True, itmax=None, tol_dx=None,
         marges=None, sx=None, tol_rejeu=None, stagnation=None):
    """Boucle SCvx depuis x_i sur la grille t. Référence initiale : reference_initiale si Xb, Wb ne sont pas donnés.

    Renvoie un dict : statut ('convergé', 'itmax atteint', 'Delta effondré'), X, W, nu (dernier plan accepté),
    Xb0, Wb0 (référence initiale), D (défauts du plan final), iterations, historique (une ligne par itération).
    itmax, tol_dx : écrasent boucle.itmax et boucle.tol_dx (replanification en vol).
    marges : dict(b_cone (N+1,) km, b_T (N,) N) : marges par nœud sur le cône au waypoint et la poussée (CCSOC
    étape B ; b_T remplace scvx.marge_poussee).
    sx : échelles d'état (7,) ou par nœud (N+1, 7) (défaut scvx.sx) : réduction de nu, de la région de confiance,
    des défauts dans J et de tol_dx.
    tol_rejeu : (m, m/s) : critère d'arrêt en plus : le rejeu de bout en bout de W depuis xi arrive à moins de ça du
    point visé (sinon on continue d'itérer). L'historique note aussi le nœud où |X - Xb| / sx est maximal et si la
    région de confiance y est active.
    stagnation : (n, seuil) : arrêt aussi quand, sur les n dernières itérations, le coût réel J du plan accepté a
    baissé de moins de seuil en relatif, si les défauts sont sous boucle.tol_defaut_*, les cônes respectés et (avec
    tol_rejeu) le rejeu de bout en bout OK : statut 'convergé (stagnation)'.
    """
    bo, L = config.BOUCLE, m.L
    sx = np.broadcast_to(np.asarray(config.SCVX['sx'] if sx is None else sx, float), (len(t), 7))
    xbut = config.x_but() if x_but is None else np.asarray(x_but, float)
    if Xb is None or Wb is None:
        Xb, Wb = reference_initiale(m, xi, t)
    Xb0, Wb0 = Xb.copy(), Wb.copy()
    D = defauts(m, t, Xb, Wb)
    J = cout_reel(Xb, D, xi, marges, sx)
    Delta, nu = float(bo['delta_0']), np.zeros((len(Wb), 7))
    lin = None                                     # (A, B, c) de la référence courante, gardé si le plan est rejeté
    hist, statut = [], 'itmax atteint'
    J_it = []                                      # coût du plan de référence après chaque itération
    if verbose:
        print(' it  accepté      J            L          rho     Delta    |nu|max   défaut r   défaut v    |dX|    ergols'
              '   cône')
        print('                                                                       m         m/s     réduit    kg'
              '      m')
    for it in range(int(itmax or bo['itmax'])):
        tic = time.time()
        if lin is None:
            lin = discretise(m, t, Xb, Wb)
        r = verifier_solution(sous_probleme(m, xi, Xb, Wb, *lin, Delta, h_plancher=h_plancher, x_but=x_but,
                                            marges=marges, sx=sx))
        X, W, Lp = r['X'], r['W'], r['cout_predit']
        Dn = defauts(m, t, X, W)
        Jn = cout_reel(X, Dn, xi, marges, sx)
        prevu, reel = J - Lp, J - Jn
        rho = reel / prevu if abs(prevu) > 1e-12 * max(1.0, abs(J)) else 1.0
        E = np.abs((X - Xb) / sx)
        dX = float(E.max())
        k_dX = int(np.unravel_index(E.argmax(), E.shape)[0])           # nœud où le plan a le plus bougé
        dr, dv = np.linalg.norm(Dn[:, :3], axis=1).max() * L, np.linalg.norm(Dn[:, 3:6], axis=1).max() * L
        dm = float(np.abs(Dn[:, 6] * np.exp(X[1:, 6])).max())             # kg : défaut sur la masse
        accepte = rho >= bo['rho_rejet']
        cone_m = float(violation_cone(X, marges).max(initial=0.0) * L)      # violation du cône (m)
        hist.append(dict(it=it, accepte=accepte, J=Jn, L=Lp, rho=rho, Delta=Delta, nu_max=r['nu_max'],
                         defaut_r_m=dr, defaut_v_ms=dv, dX=dX, ergols_kg=np.exp(xi[6]) - np.exp(X[-1, 6]),
                         cone_m=cone_m, defaut_m_kg=dm, noeud_dX=k_dX, delta_actif=dX >= 0.999 * Delta,
                         rejeu_m=np.nan, rejeu_ms=np.nan, duree_s=time.time() - tic))
        if verbose:
            h = hist[-1]
            print('%3d  %-5s %12.4f %12.4f %8.3f %8.3g %10.2e %10.3g %10.3g %9.2e %7.2f %8.3g'
                  % (it, 'oui' if accepte else 'NON', h['J'], h['L'], rho, Delta, h['nu_max'], dr, dv, dX,
                     h['ergols_kg'], cone_m))
        if not accepte:
            J_it.append(J)
            Delta /= bo['facteur_delta']
            if Delta < bo['delta_min']:
                statut = 'Delta effondré'
                break
            continue
        Xb, Wb, J, D, nu, lin = X, W, Jn, Dn, r['nu'], None      # le plan devient la référence
        J_it.append(J)
        if rho > bo['rho_bon']:
            Delta = min(Delta * bo['facteur_delta'], bo['delta_max'])
        realisable = (dr < bo['tol_defaut_r'] and dv < bo['tol_defaut_v'] and dm < bo['tol_defaut_m']
                      and cones_respectes(X, L, marges))
        stagne = (stagnation is not None and len(J_it) > stagnation[0]
                  and (J_it[-1 - stagnation[0]] - J) / abs(J) < stagnation[1])
        if realisable and (dX < (tol_dx or bo['tol_dx']) or stagne):
            if tol_rejeu is not None:                          # rejeu de bout en bout
                Xr = rejeu(m, t, xi, W)
                hist[-1].update(rejeu_m=np.linalg.norm(Xr[-1, :3] - xbut[:3]) * L,
                                rejeu_ms=np.linalg.norm(Xr[-1, 3:6] - xbut[3:6]) * L)
                if verbose:
                    print('     rejeu de bout en bout : %.3g m, %.3g m/s du point visé'
                          % (hist[-1]['rejeu_m'], hist[-1]['rejeu_ms']))
                if not (hist[-1]['rejeu_m'] < tol_rejeu[0] and hist[-1]['rejeu_ms'] < tol_rejeu[1]):
                    continue
            statut = 'convergé' if dX < (tol_dx or bo['tol_dx']) else 'convergé (stagnation)'
            break
    return dict(statut=statut, X=Xb, W=Wb, nu=nu, D=D, Xb0=Xb0, Wb0=Wb0, iterations=len(hist), historique=hist)


class PlanNonConvergeError(RuntimeError):
    """Le plan nominal n'a pas convergé : le voler (Monte Carlo, LQR) n'aurait pas de sens."""


def exige_converge(s, m, xi):
    """Lève PlanNonConvergeError (avec ce qui cloche) si la boucle SCvx n'a pas convergé. Renvoie s sinon."""
    if s['statut'] == 'convergé':
        return s
    h = s['historique'][-1]
    marge = np.exp(s['X'][-1, 6]) - m.lander.m_dry
    raise PlanNonConvergeError(
        'plan nominal non convergé (%s, %d itérations) : |nu|max %.2e, défauts %.3g m, %.3g m/s, %.3g kg, '
        'marge d\'ergols %.2f kg. %s'
        % (s['statut'], s['iterations'], np.abs(s['nu']).max(), h['defaut_r_m'], h['defaut_v_ms'], h['defaut_m_kg'],
           marge, 'Ergols épuisés : réduire scvx.marge_poussee (ou allonger mission.t_b).' if marge < 0.01 else
           'Augmenter boucle.itmax ou regarder la convergence (python -m autonomy.tests.test_auto_scvx.test_auto_scvx).'))


def grandeurs_plan(m, t, xi, s):
    """Grandeurs clés d'un plan SCvx (pour resume.json et les balayages) : statut, ergols, poussée..."""
    X, W, L = s['X'], s['W'], m.L
    Tn = np.exp(X[:-1, 6]) * np.linalg.norm(W[:, :3], axis=1) * L
    T_plan = (1 - config.SCVX['marge_poussee']) * m.lander.T_max
    h = s['historique'][-1]
    return dict(statut=s['statut'], iterations=s['iterations'], ergols_kg=np.exp(xi[6]) - np.exp(X[-1, 6]),
                marge_ergols_kg=np.exp(X[-1, 6]) - m.lander.m_dry, poussee_max_N=Tn.max(),
                duree_a_T_max_s=float(np.diff(t)[Tn > 0.999 * T_plan].sum()), nu_max=float(np.abs(s['nu']).max()),
                defaut_r_m=h['defaut_r_m'], defaut_v_ms=h['defaut_v_ms'], duree_calcul_s=sum(hi['duree_s'] for hi in s['historique']))


def sauve(dossier, m, t, xi, s):
    """Rejeu du plan final depuis x_i, rejeu dense de l'arrivée, sauvegarde dans <dossier>/plan.npz
    (format lu par figure_plan.py). Renvoie le rejeu Xr (N+1, 7)."""
    import os
    from autonomy.guidage.discretisation import rejeu, pas_dense
    from autonomy.guidage.sous_probleme import noeuds_cone, cones
    X, W, N, L = s['X'], s['W'], len(t) - 1, m.L
    Xr = rejeu(m, t, xi, W)
    Xp = np.array([pas_exact(m, X[k], W[k], t[k], t[k + 1]) for k in range(N)])
    # arrivée en continu : les 3 derniers intervalles du rejeu, échantillonnés finement (et de plus en plus près de t_N)
    td, Xd, kd = [], [], []
    for k in range(N - 3, N):
        te = np.linspace(t[k], t[k + 1], 300)
        if k == N - 1:
            te = np.unique(np.r_[te, t[k + 1] - np.logspace(-3, np.log10(t[k + 1] - t[k]), 300)])
        td.append(te); Xd.append(pas_dense(m, Xr[k], W[k], t[k], t[k + 1], te)); kd.append(np.full(len(te), k))
    H = s['historique']
    ks = noeuds_cone(N)
    cw = next((c for c in cones(N) if c['nom'] == 'waypoint'), None)
    os.makedirs(dossier, exist_ok=True)
    np.savez(os.path.join(dossier, 'plan.npz'), t=t, X=X, W=W, nu=s['nu'], Xb=s['Xb0'], Wb=s['Wb0'], Xr=Xr, Xp=Xp,
             xi=xi, SX=np.asarray(config.SCVX['sx'], float), L=L, T_max=m.lander.T_max, m_dry=m.lander.m_dry,
             R=m.R / L, r_site=m.r_site / L, C=m.C, statut=s['statut'], x_but=config.x_but(),
             td=np.concatenate(td), Xd=np.vstack(Xd), kd=np.concatenate(kd),
             cone_deg=config.CONE['angle_deg'] if len(ks) else np.nan, cone_k0=ks[0] if len(ks) else -1,
             cone_wp_deg=cw['angle_deg'] if cw else np.nan, cone_wp_k0=cw['ks'][0] if cw else -1,
             cone_wp_z=cw['z0'] if cw else np.nan,
             hist_cles=np.array(list(H[0])), hist=np.array([[float(h[k]) for k in H[0]] for h in H]))
    xb = config.x_but()
    config.ecrit_resume(dossier, dict(grandeurs_plan(m, t, xi, s),
                                      erreur_rejeu_r_m=np.linalg.norm(Xr[-1, :3] - xb[:3]) * L,
                                      erreur_rejeu_v_ms=np.linalg.norm(Xr[-1, 3:6] - xb[3:]) * L))
    print('plan sauvegardé : %s/plan.npz ; figures : python -m autonomy.figures.plan %s'
          % (os.path.relpath(dossier), os.path.relpath(dossier)))
    return Xr
