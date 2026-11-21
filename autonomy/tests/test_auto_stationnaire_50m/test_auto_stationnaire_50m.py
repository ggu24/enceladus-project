"""Variante de test_auto_cone : même config (cône à 30°), mais le guidage finit en stationnaire à 50 m au-dessus du site (vitesse nulle), au lieu de se poser. La descente finale verticale est une phase à part, non planifiée ici.

Même script que test_auto_cone, lancé avec la config de ce dossier (test_auto_stationnaire_50m.yaml, qui hérite de test_auto_cone.yaml).
Résultats écrits dans ce dossier.
Lancer depuis la racine du repo :  python -m autonomy.tests.test_auto_stationnaire_50m.test_auto_stationnaire_50m
"""
import os
import runpy
import sys

sys.argv = [sys.argv[0], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_auto_stationnaire_50m.yaml')]
runpy.run_module('autonomy.tests.test_auto_cone.test_auto_cone', run_name='__main__')
