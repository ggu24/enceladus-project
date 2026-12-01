"""Variante de test_auto_lqr : Monte Carlo avec suivi LQR, guidage jusqu'à un stationnaire à 50 m au-dessus du site.

Même script que test_auto_lqr, lancé avec la config de ce dossier (test_auto_lqr_stationnaire_50m.yaml, qui hérite de
test_auto_lqr.yaml). Résultats écrits dans ce dossier.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_lqr_stationnaire_50m.test_auto_lqr_stationnaire_50m
"""
import os
import runpy
import sys

sys.argv = [sys.argv[0], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_auto_lqr_stationnaire_50m.yaml')]
runpy.run_module('autonomy.tests.test_auto_lqr.test_auto_lqr', run_name='__main__')
