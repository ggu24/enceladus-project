"""Sonde de la perte de relaxation vue sur L4_600, h0 = 250 m (envelope.py) : affiche sigma, ||u|| et la poussee par noeud.
Usage : python lossless_probe.py"""
import numpy as np, cvxpy as cp, envelope as e
L = e.LAND['L4_600']; h0 = 250.
for vz in (18.0, 18.7):
    for fac in (0.7, 1.0, 1.4, 2.0, 3.0):
        tf = h0 / vz * fac; s = e.solve(L, [0, 0, h0], [0, 0, -vz], [0, 0, e.HC], [0, 0, -e.VC], tf, N=30, free_xy=True)
        if s: print(vz, round(tf, 1), {k: round(v, 5) for k, v in s.items()})
