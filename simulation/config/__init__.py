"""Constantes de la simulation, lues dans simulation/config/parametres.yaml.

Usage : `from simulation.config import P`, puis ex. P['lander']['isp'].
"""
import os

import yaml

with open(os.path.join(os.path.dirname(__file__), 'parametres.yaml'), encoding='utf-8') as f:
    P = yaml.safe_load(f)
