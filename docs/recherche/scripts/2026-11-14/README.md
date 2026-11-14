# Scripts de la nuit du 14 nov. 2026

Copiés depuis le scratch de la session ; aucun ne modifie le projet. Lancement depuis la racine du repo, par ex. `python -I docs/recherche/scripts/2026-11-14/cycle1/theoricien/navcov.py "NRHO L2"`.

- `cycle1/CONTEXTE.md`, `cycle1/RAPPORTS.md` : consignes données aux agents et synthèse de leurs rapports.
- `cycle1/theoricien/` : filtre de Kalman en covariance le long de l'arc balistique (`navcov.py`, `tau_scan.py`, `p24_terminal.py`), ergols en fonction de $t_{\text{lead}}$ (`fuel_tlead.py`), sorties `*.jsonl`, `synth.txt`, `tau_synth.txt`.
- `cycle1/terrain/` : jouets de Fisher en durée de vol et en déphasage de l'orbiteur avec occultation (`nav_traj.py`, `nav_phase_los.py`), logs.
- `cycle1/veilleA/` : test d'observabilité RF avec orbiteur estimé (`veilleA_obs.py`), fiches de lecture.
- `cycle1/veilleB/` : notes et critique (fiches de lecture).
- `cycle1/reviewer/` : MC séparant connaissance à l'allumage et fin de descente (`mc_sep*.py`, `R*.jsonl`), grille de décision v4 (base de `DECISION.md`).
