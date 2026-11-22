"""Temps de calcul du guidage embarque (manque n. 4 du papier), 22 nov. 2026 (Ingenieur, cycle 1). Lecture seule des jsonl existants.
Usage : nice -n 19 python3 -I temps_calcul.py <sortie.txt> fichier1.jsonl[=etiquette] fichier2.jsonl[=etiquette] ... [--bench]
Champs lus (code fige mc_final_vert2.py l. 386-487) :
  t_replan_med_s : MEDIANE, sur les replanifications d'un tirage, du temps MURAL (time.time) d'une replanification
                   (iterations RTI/SCvx + nurel ; hors garde-fou, hors EKF) ; le code n'enregistre pas les temps individuels ;
  trace[].k      : nombre de sous-problemes convexes resolus a chaque replanification (iterations RTI, ou SCvx si saut de borne, + nurel) ;
  it0            : iterations SCvx a l'allumage ; n_rti : total des sous-problemes des replanifications ; n_scvx_replan ;
  gd.n_bad       : plans refuses par le garde-fou (iterations supplementaires NON comptees dans k ni dans t_replan) ;
  cpu            : temps MURAL de toute la simulation de la descente (allumage -> pose : SCvx, EKF, propagation dense, phase terminale).
Les temps sont MURAUX, sur 2 coeurs charges (2 processus nice 10 en parallele), Python + CVXPY (reconstruction et canonicalisation du
probleme a CHAQUE sous-probleme, mc_term_TR.py l. 90-132) + CLARABEL : ils majorent largement le temps du seul solveur.
--bench : mesure (quelques secondes) la part canonicalisation CVXPY / solveur CLARABEL sur un SOCP SYNTHETIQUE de meme taille
          (N=40 noeuds, 7 etats, 4 commandes, cone par noeud, region de confiance, commande virtuelle l1) ; ce n'est PAS le sous-probleme du code."""
import json, sys, os, time
import numpy as np

OUT = sys.argv[1]; ARGS = [a for a in sys.argv[2:] if not a.startswith('--')]; BENCH = '--bench' in sys.argv
L = []
def P(s=''): L.append(s); print(s)
def q(a, p): return float(np.percentile(a, p)) if len(a) else float('nan')
def row(nm, a, fmt='%.3f'):
    a = np.asarray(a, float); a = a[np.isfinite(a)]
    if not len(a): P('  %-44s n=0' % nm); return
    P(('  %-44s n=%4d  med ' + fmt + '  p95 ' + fmt + '  max ' + fmt + '  min ' + fmt) % (nm, len(a), np.median(a), q(a, 95), a.max(), a.min()))

ALL = dict(tr=[], k=[], kall=[], nrep=[], it0=[], nsub=[], cpu=[], tps=[], nbad=[], kmax=[])
P('Temps de calcul du guidage (temps muraux, 2 coeurs charges ; voir en-tete du script)')
for a in ARGS:
    f, lab = (a.split('=', 1) + [None])[:2]; lab = lab or os.path.basename(f)
    R = []
    for l in open(f):
        try: r = json.loads(l)
        except Exception: continue
        if 'exc' in r or 't_replan_med_s' not in r: continue
        R.append(r)
    tr = [r['t_replan_med_s'] for r in R]; cpu = [r['cpu'] for r in R]
    ks = [[t['k'] for t in r.get('trace', [])] for r in R]; kall = [k for kk in ks for k in kk]
    kmed = [float(np.median(kk)) if kk else np.nan for kk in ks]
    tps = [t / km if km and km > 0 else np.nan for t, km in zip(tr, kmed)]   # [SUPPOSE] temps par sous-probleme ~ t_replan_med / k median du tirage
    nrep = [len(kk) for kk in ks]; it0 = [r.get('it0', np.nan) for r in R]
    nsub = [r.get('it0', 0) + r.get('n_rti', 0) for r in R]; nbad = [r.get('gd', {}).get('n_bad', 0) for r in R]
    P('\n== %s : %d tirages (fichier %s)' % (lab, len(R), f))
    row('t_replan_med_s (s, mediane par tirage)', tr)
    row('k : sous-problemes par replanification', kall, '%.0f')
    row('k max par tirage', [max(kk) if kk else np.nan for kk in ks], '%.0f')
    row('replanifications par tirage', nrep, '%.0f')
    row('it0 : iterations SCvx a l\'allumage', it0, '%.0f')
    row('sous-problemes par descente (it0+n_rti)', nsub, '%.0f')
    row('t / sous-probleme ~ t_replan_med/k_med (s)', tps)
    row('cpu : simulation complete (s, mural)', cpu, '%.1f')
    P('  plans refuses par le garde-fou (gd.n_bad>0) : %d tirages ; n_scvx_replan>0 : %d tirages'
      % (sum(1 for x in nbad if x > 0), sum(1 for r in R if r.get('n_scvx_replan', 0) > 0)))
    for kq, v in (('tr', tr), ('k', kall), ('kmax', [max(kk) for kk in ks if kk]), ('nrep', nrep), ('it0', it0), ('nsub', nsub), ('cpu', cpu), ('tps', tps), ('nbad', nbad)):
        ALL[kq] += list(v)
P('\n== TOUS FICHIERS')
for nm, kq, fm in (('t_replan_med_s (s)', 'tr', '%.3f'), ('k par replanification', 'k', '%.0f'), ('k max par tirage', 'kmax', '%.0f'), ('replanifications par tirage', 'nrep', '%.0f'),
                   ('it0', 'it0', '%.0f'), ('sous-problemes par descente', 'nsub', '%.0f'), ('t / sous-probleme (s) [SUPPOSE]', 'tps', '%.3f'), ('cpu simulation (s)', 'cpu', '%.1f')):
    row(nm, ALL[kq], fm)
tps = np.asarray(ALL['tps'], float); tps = tps[np.isfinite(tps)]; kmx = np.asarray(ALL['kmax'], float)
if len(tps):
    t1, t95 = float(np.median(tps)), q(tps, 95)
    P('\nPire replanification estimee (ce CPU) : k_max %.0f x t/sous-probleme p95 %.3f s = %.2f s [SUPPOSE : temps lineaire en k]' % (kmx.max(), t95, kmx.max() * t95))
    P('Allumage (SCvx it0 = %.0f) : ~ %.2f s [SUPPOSE]' % (np.nanmax(ALL['it0']), np.nanmax(ALL['it0']) * t95))
    P('\nIntervalle entre replanifications : 180 s (noeuds 4..36, 4 noeuds de 45 s), 90 s entre 36 et 38 [nominal_*.pkl : 40 noeuds de 45 s].')
    P('La simulation suppose une replanification INSTANTANEE (aucune latence de calcul modelisee : grep latence/delay vide).')
TSOL = None
if BENCH:
    import cvxpy as cp
    P('\n== BENCH (SOCP synthetique, N=40 ; CVXPY %s ; solveur CLARABEL) ; ce CPU : %s' % (cp.__version__, open('/proc/cpuinfo').read().split('model name')[1].split('\n')[0].strip(': \t')))
    rng = np.random.default_rng(0); N, nx, nu = 40, 7, 4
    Ad = [np.eye(nx) + 0.01 * rng.standard_normal((nx, nx)) for _ in range(N)]; Bd = [0.1 * rng.standard_normal((nx, nu)) for _ in range(N)]
    comp, solv, tot = [], [], []
    for rep in range(5):
        Xr = 0.01 * rng.standard_normal((N + 1, nx))
        x = cp.Variable((N + 1, nx)); u = cp.Variable((N, 3)); s = cp.Variable(N); v = cp.Variable((N, nx))
        cons = [x[0] == np.zeros(nx), cp.norm(x - Xr, 'inf') <= 5]
        for k in range(N):
            cons += [x[k + 1] == Ad[k] @ x[k] + Bd[k] @ cp.hstack([u[k], s[k]]) + v[k], cp.norm(u[k]) <= s[k], s[k] <= 1.0, x[k + 1, 2] >= -10]
        p = cp.Problem(cp.Minimize(cp.sum(s) + 1e3 * cp.sum(cp.abs(v)) + 1e2 * cp.sum(cp.abs(x[N, :6] - 0.5))), cons)
        t0 = time.perf_counter(); p.solve(solver='CLARABEL'); t1_ = time.perf_counter() - t0
        st = p.solver_stats; comp.append(p.compilation_time or np.nan); solv.append(st.solve_time or np.nan); tot.append(t1_)
    TSOL = float(np.nanmedian(solv))
    P('  statut %s ; total %.3f s (med 5) ; canonicalisation CVXPY %.3f s ; solveur CLARABEL %.4f s ; part solveur %.0f %% ; iterations IPM %s'
      % (p.status, np.median(tot), np.nanmedian(comp), TSOL, 100 * TSOL / np.median(tot), st.num_iters))
if len(tps):
    P('\nProjection processeur de vol. Facteur F = ralentissement d\'un coeur de vol par rapport a ce CPU :')
    P('  borne basse F=25 [SUPPOSE] : rapport Dhrystone, ce Xeon ~10 000 DMIPS/coeur [SUPPOSE, non mesure] contre RAD750 >400 MIPS Dhrystone 2.1 a 200 MHz')
    P('  (fiche BAE 2025) et GR740 425 DMIPS/coeur a 250 MHz (GR740-OVERVIEW, Gaisler) ; borne haute F=100 [SUPPOSE] : penalite flottant double/memoire.')
    for nm, t_, src in (('(i) temps mural Python/CVXPY, PESSIMISTE', np.median(ALL['tr']), 'mesure'), ):
        P('  %s : replanification mediane %.2f s -> %.0f-%.0f s ; pire (k=%.0f) %.1f s -> %.0f-%.0f s' % (nm, t_, 25 * t_, 100 * t_, kmx.max(), kmx.max() * t95, 25 * kmx.max() * t95, 100 * kmx.max() * t95))
    if TSOL:
        P('  (ii) solveur seul (code dedie, sans reconstruction CVXPY), t_sol = %.3f s/sous-probleme (bench synthetique) [SUPPOSE representatif] :' % TSOL)
        for nm, k in (('k=1 (mediane)', 1), ('k=%.0f (p95)' % q(ALL['k'], 95), q(ALL['k'], 95)), ('k=%.0f (max)' % kmx.max(), kmx.max()), ('allumage it0=%.0f' % np.nanmax(ALL['it0']), np.nanmax(ALL['it0']))):
            P('      %-18s %.2f s ici -> %.1f-%.1f s en vol (F=25-100) ; a comparer a 90-180 s entre replanifications' % (nm, k * TSOL, 25 * k * TSOL, 100 * k * TSOL))
with open(OUT, 'w') as f: f.write('\n'.join(L) + '\n')
