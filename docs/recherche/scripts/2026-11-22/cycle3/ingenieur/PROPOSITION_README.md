# Lignes à ajouter (Ingénieur, 22 nov. 2026, cycle 3) — à copier par le coordinateur, le dépôt n'est pas modifié

## README.md — nouvelle section après « Marée de Saturne et choix du modèle » (le README ne cite aucun script de `docs/recherche/` aujourd'hui)

```markdown
## Recherche nocturne (scripts datés)

Les campagnes Monte Carlo de la recherche sont dans `docs/recherche/scripts/<date>/` (journal : `docs/recherche/journal/`, état : `docs/recherche/ROADMAP.md`).

| Dossier | Contenu |
|---|---|
| `docs/recherche/scripts/2026-11-21/cycle4/pilote/code/` | Code figé de la chaîne guidage + EKF (`mc_final_vert2.py`, `mc_term_TR.py`, `seq.py`, `bstar.json`) utilisé par le confirmatoire v3 ; sous-problème SOCP en CVXPY + CLARABEL, commande virtuelle pénalisée en $\ell_1$ ($\lambda = 10^3$) |
| `docs/recherche/scripts/2026-11-22/confirmatoire/` | Confirmatoire pré-enregistré v3 de A‴ (= A″ + `nurel=1e-3`) : L2 390/390, P3 230/230, paires contre A″ 7 contre 0 ; `res/` = jsonl, `stats_conf3.py`, `chk_conf3.py` |
| `docs/recherche/scripts/2026-11-22/ingenieur/` | `fig_conf3_en.py` (figures `docs/figures/recherche/fig22_conf3_*.png`), `temps_calcul.py` (temps de replanification sur les jsonl), `code_instr/` + `run_instr.sh` + `ana_temps.py` (pire temps d'appel, `tinstr=1`), `scan_graines.py` (graines déjà utilisées) |
```

## autonomy/READ.md — ligne à ajouter au tableau « Structure » (après `targeting.py`)

```markdown
| (recherche) `docs/recherche/scripts/2026-11-21/cycle4/pilote/code/mc_term_TR.py` | Replanificateur SCvx/RTI du freinage utilisé par les MC (pas un module du paquet) : sous-problème SOCP reconstruit en CVXPY à chaque appel et résolu par CLARABEL (l. 89–132), commande virtuelle $\ell_1$, $\lambda=10^3$, porte molle ; temps mesurés : `docs/recherche/scripts/2026-11-22/ingenieur/TEMPS_CALCUL.txt` (+ `TI_A3.jsonl` instrumenté). Dynamique = `apoapsis_scvx.model` ($J_2$ compris). |
```

## Fichiers à copier dans le dépôt (proposition) → `docs/recherche/scripts/2026-11-22/ingenieur/`

Depuis `scratchpad/cycle1/ingenieur/` : `fig_conf3.py`, `temps_calcul.py`, `TEMPS_CALCUL.txt`, `scan_graines.py`.
Depuis `scratchpad/cycle3/ingenieur/` : `fig_conf3_en.py`, `figs/FIG22_RESUME.txt` ; `instr/` (code_instr/, DIFF_instr.diff, run_instr.sh, SHA_INSTR.txt, gen_table_instr.py, DELTAS_instr.csv, cmp_id.py, ana_temps.py) et, après le run, `TI_A3.jsonl`, `ID*_*.jsonl`, `progress.txt`, `TEMPS_INSTR.txt`.
Depuis `scratchpad/cycle2/ingenieur/` : `h5/` (run_h5.sh, SHA_H5.txt, gen_table_h5.py, DELTAS_h5.csv, ana_h5.py), `tw/` (code_tw/, DIFF_tw.diff, run_tw_rejeu.sh, nom_tw.py, SHA_TW.txt), `hl/test_hlambda.py` + sortie.
Figures → `docs/figures/recherche/` : `fig22_conf3_hmin.png` (95 Ko), `fig22_conf3_pairs.png` (79 Ko), `fig22_conf3_nurel.png` (48 Ko).
Ne PAS copier : `test_W/`, `fake3/`, `dry/` (graines factices 3100–3159/3500–3559/29xx : fausseraient `scan_graines.py`). Aucun fichier `test_*.py` : `pytest` (testpaths = tests) non touché.
