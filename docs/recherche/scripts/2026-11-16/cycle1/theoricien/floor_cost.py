"""Cout en ergols d'un plancher resserre (plancher en CC : h_f + k sigma_z, ou marge de l'hypothese (iii) du lemme) : SCvx du freinage
depuis l'etat nominal d'allumage, beta = 3 %, HFLOOR varie. Usage : python floor_cost.py"""
import sys, pickle, numpy as np
sys.argv = ['x', 'scen=B', 'soft=1']
import mc_term_TR as M
nom = pickle.load(open('nominal.pkl', 'rb')); t = nom['t']
for hf in (0.040, 0.052, 0.065, 0.080, 0.100):
    M.HFLOOR = hf; M.TF[0] = 0.97
    X, W, it, nu = M.scvx(t, nom['xi'], nom['X'], nom['W'], iters=30)
    hs = [M.hgt(X[k]) * M.L for k in range(1, len(t) - 1)]
    print(f'hfloor={hf*1e3:.0f} m : ergols freinage {M.ld.m0 - np.exp(X[-1,6]):.3f} kg, iters {it}, nu {nu:.1e}, h min aux noeuds {min(hs):.1f} m', flush=True)
