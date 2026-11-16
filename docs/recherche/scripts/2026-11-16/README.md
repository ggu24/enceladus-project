# Scripts de la nuit du 16 nov. 2026

Copiés depuis le scratchpad de la session (les chemins absolus `/tmp/...` cités dans les rapports et `CMDS.txt` n'existent plus) : relancer depuis la racine du repo en remplaçant le dossier par `docs/recherche/scripts/2026-11-16/cycle<k>/<rôle>/`. Les `nominal*.pkl` ne sont pas versionnés : ils sont régénérés automatiquement par `mc_term_TR.py` (fonction `nominal()`, option `orb=`).

- `cycle1/reviewer/` : `mc_ekf.py` (options `smap`, `smapz` = biais de carte, `orb=` = orbite de Boone), résultats V1 avec biais (L2, L1) et sans biais, traces de l'erreur verticale (`mc_ekf_z.py`, `Z_*.jsonl`), rejeu de $\beta^\star$ sur les graines critiques (`bstar/`), `CRITIQUE.md`.
- `cycle1/theoricien/` : allocation de la réserve (`l4_alloc.py`, `alloc_*.json`, `bstar.json`), test exact du lemme (`l2_exact.py`), MC apparié V1 / $\beta^\star$ (`V1t.jsonl`, `VB.jsonl`, `cmp_V1_VB.txt`), prédiction écrite avant le MC (`PREDICTION.txt`), coût du plancher (`floor_cost.txt`), boîte de 70 m (`VBR70.jsonl`).
- `cycle4/` : repli au nœud 38 (`reviewer/`, options `fb38=1..5`, `fbth=`, `PREREG.txt` avec amendements post hoc), EKF à biais de carte (`theoricien/`, option `ebias=1`) et contrefactuel de la graine 109.
- `cycle3/` : MC confirmatoire pré-enregistré V1 / $\beta^\star$ sur graines 120–189 (`reviewer/PREREG.txt`, `BS3_L2.jsonl`, `V13_L2.jsonl`), nominal P3 corrigé par homotopie et MC P3 (`theoricien/`), mécanisme de la graine 109 (`theoricien/t2.txt`), critique recalculée (`CRITIQUE.md`).
- `cycle2/` : $\beta^\star$ et variante sans nœud 38 (`reviewer/`), halo P3 (`theoricien/`), critique recalculée (`CRITIQUE.md`, `critique/chk.py`), rapports des veilles.
- `cycle1/veilleA`, `veilleB`, `terrain` : rapports et critiques ; `veilleB/scripts/` : plans de Hanson & Beard (`mc_plans.py`), borne 1-D de P25 (`p25_1d.py`).
- Aucun PDF ni texte extrait de papier n'est versionné.
