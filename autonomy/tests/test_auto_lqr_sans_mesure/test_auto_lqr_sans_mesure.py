"""Variante de test_auto_lqr : mêmes réglages (hérités), mais erreurs de mesure à zéro (navigation parfaite en vol).

Même script que test_auto_lqr, lancé avec la config de ce dossier (test_auto_lqr_sans_mesure.yaml, qui hérite de test_auto_lqr.yaml).
Résultats écrits dans ce dossier.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_lqr_sans_mesure.test_auto_lqr_sans_mesure
"""
import os
import runpy
import sys

sys.argv = [sys.argv[0], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_auto_lqr_sans_mesure.yaml')]
runpy.run_module('autonomy.tests.test_auto_lqr.test_auto_lqr', run_name='__main__')
