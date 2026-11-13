# Scripts d'exploration du 13 nov. 2026 (cycle 1)

Scripts des agents de la nuit, copiés tels quels pour la reproductibilité des chiffres du journal `../../journal/2026-11-13.md`. Ce ne sont pas des modules du projet ; ils ne sont pas testés. Lancer depuis le dossier du script (`cd docs/recherche/scripts/2026-11-13/<rôle> && python <script>.py`), le paquet étant installé en mode editable.

| Script | Chiffre du journal |
|---|---|
| `theoricien/scvx_trunc.py`, `run1.py`, `post1.py` | SCvx tronqué à $K$ itérations depuis l'apoapse (copie instrumentée de `autonomy/apoapsis_scvx.py` ; diff dans `scvx_trunc.patch`) |
| `theoricien/rti.py` | Freinage en real-time iteration (options `dr_km dv_ms thr Delta lam Tfac conv`) |
| `theoricien/cc_terminal.py`, `cc_front.py` | Phase terminale du lander L4 sous contrainte de chance (carte de 61 disques) |
| `theoricien/cc_tilt.py`, `hedge_robust.py` | Navigation qui dépend de l'inclinaison ; robustesse du jouet du Reviewer au modèle de bruit (`hedge_robust.py <dossier de toy_hedge_low.py>`) |
| `reviewer/toy_hedge*.py`, `toy_tilt.py` | « Inspecter ou attendre » : 2 sites, bruit ∝ portée oblique, inclinaison |
| `veilleA/fim_tilt.py` | Information de Fisher d'amers en fonction de l'inclinaison de la caméra |
| `veilleB/cc_lander_scale.py` | Contrainte de chance à l'échelle du lander (carte de 125 m, obstacles ≥ 0,5 m) |
| `terrain/ordres.py` | Ordres de grandeur : chute libre, dérive de l'IMU, NDL |
