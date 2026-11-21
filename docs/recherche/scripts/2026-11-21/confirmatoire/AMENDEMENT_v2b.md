# AMENDEMENT v2b au PLAN_CONFIRMATOIRE_A2P_v2.md (coordinateur, 2026-11-21 02:17:57 Paris, AVANT le premier tirage)

Le plan haché (sha 7932ab4a…) et l'amendement v2a ne sont pas modifiés. Cet amendement fixe ce qui restait à fixer avant le lancement (checklist du 21, points A1–A7).

- **A1 (code)** : `CODE_CONFIRMATOIRE/` copié dans un dossier neuf `run_conf/` ; sha des 4 fichiers et de `DELTAS_v2.csv` conformes à `SHA_CODE.txt` et `SHA_PLAN_v2.txt` (voir `SHA_v2b.txt`).
- **A3 (rejeu du défaut)** : fait par le coordinateur de la nuit du 21 (pas par l'Ingénieur du 20, auteur du code), graine 2000 : A″ à δ = 2 % identique à `A2P_P1` (611 feuilles sur 611), A à δ = 0 identique à `A2P_P4` (516 sur 516), hors `cpu` et `t_replan_med_s` (`chk/`).
- **A4 (script)** : `run_confirmatoire_v2b.sh` dérivé de `run_confirmatoire.sh` : A1 `orb="Halo P3 L1"` ; A2 arrêt et ligne « ERREUR » si python échoue ou si un bloc ne gagne pas 10 lignes ; A3 dossier neuf ; B1 ligne de commande complète en tête de `progress.txt`.
- **Nominaux** : `nominal_NRHO_L2.pkl` recalculé par le rejeu (sha dans `SHA_v2b.txt`) ; `nominal_Halo_P3_L1.pkl` absent (le scratchpad du 20 a été effacé) : il sera recalculé par homotopie au 1er tirage P3 (≈ 30 s, déterministe, vérifié le 20 : 6,417 349 m/s). Écart déclaré, sans effet attendu sur les résultats.
- **A5 (options)** : C et F du 19 + `dmf=1 tov=1 dtab=DELTAS_v2.csv sb=9.80665e-4` ; A″ ajoute `dhat=3 dhf=rls gb=1 hsub=1` ; bras A rien ; ni `bframe`, ni `eu_ug`, ni C2.
- **A6 (heures)** : rapport à 07:00 ; **{\text{stop}}$ = 06:35** (Paris). Futilité : arrêt de L2 si ≥ 3 échecs du critère principal sur les 100 premiers tirages L2.
- **A7 (statistiques)** : `stats_conf.py` écrit et haché avant le 1er tirage (définitions de `chk_c3.py` ; strates D : δ ≥ 0,5 %, B : δ < 0,5 %, N : |δ| ≤ 0,5 %).
- **Portée de H1 (v2a C1)** : biais d'accéléromètre constant dans le repère de navigation, classe 100 µg, cohérent avec le filtre ; le biais lié à la poussée n'est pas couvert.
