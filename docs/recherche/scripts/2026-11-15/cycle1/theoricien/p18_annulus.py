"""Cycle 1 (15 nov.), Theoricien : banc P18 cible -- anneau etroit (T_min = 400 N > m g = 340 N : stationnaire impossible), ou la relaxation
peut etre active. Meme modele que p18_clean.py (u >= 0, exact = SOCP avec u = sigma). Seuil de noeud lache 1e-3 (le seuil 1e-4 de p18_clean
compte du bruit de solveur : slack_max ~ 1e-4 avec ecart de valeur <= 0). h0 = 2 km, v0 = -12 m/s.
Pour chaque c (rho' = -c) et N : balayage de t_f ; on note faisabilite relaxe / exact, ecart d'ergols, nombre de noeuds laches (relaxe).
Usage : python p18_annulus.py > p18_annulus.jsonl"""
import json, sys, numpy as np
sys.argv = ['x']; src = open(__file__.replace('p18_annulus.py', 'p18_clean.py')).read().split('out = []')[0]; exec(src)
Tmin = 400.0; TOL = 1e-3
import cvxpy as cp
def count(r):
    return None if r is None else r
h0, v0 = 2000.0, -12.0
for c in (2.0, 1.0, 0.0, -1.0):
    for N in (10, 20, 40, 80):
        for tf in (230.0, 260.0, 300.0, 350.0, 400.0, 450.0, 500.0, 600.0, 700.0):
            r = solve(N, tf, h0, v0, c, 'relax'); e = solve(N, tf, h0, v0, c, 'exact')
            ns = None
            if r is not None:
                ns = int(sum(1 for q in r['slack_nodes'] if True)) if False else None
            print(json.dumps(dict(c=c, rho_p=-c, N=N, tf=tf, relax_feas=r is not None, exact_feas=e is not None,
                relax_fuel=None if r is None else r['fuel'], exact_fuel=None if e is None else e['fuel'],
                gap_kg=None if (r is None or e is None) else round(e['fuel'] - r['fuel'], 4),
                slack_max=None if r is None else r['slack_max'], n_slack_1e4=None if r is None else r['n_slack'],
                n_slack_1e3=None if r is None else r['n_slack_1e3'], slack_nodes_1e3=None if r is None else r['nodes_1e3'])), flush=True)
