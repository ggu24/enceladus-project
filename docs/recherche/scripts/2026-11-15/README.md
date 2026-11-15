# Scripts de la nuit du 15 nov. 2026

Copiés depuis le scratch de la session ; aucun ne modifie le projet. Les chemins codés en dur pointent vers le scratch de la session (`/tmp/claude-0/...`) : à adapter avant de relancer. Les PDF lus ne sont pas copiés (liens dans `LITTERATURE.md`).

- `cycle1/CONTEXTE.md` : consignes communes données aux agents.
- `cycle1/reviewer/` : MC du cas principal avec **EKF dans la boucle** (`mc_ekf.py`, options `nav=ekf|gm`, `sub=9` pour des mesures toutes les 5 s, `htrn`, `ptrn`, `strn`, `halt`…), statistiques (`stats_ekf.py` : Wilson, NEES, McNemar ; `pair.py`), sorties `E_main.jsonl` (TRN sous 5 km, 45 s), `E_orb.jsonl` (TRN dès 30 km, 45 s), `R_a.jsonl` / `R_b.jsonl` (réconciliation à 5 s), `G_trace.jsonl` (graines 55 et 67 du 14 rejouées avec traces).
- `cycle1/theoricien/` : covariance RF à l'allumage (`p0_rf.py`, `P0_*.npy`), MC avec filtre de Kalman discret (`mc_kf.py`, paramètres en tête ; `kf_grid.jsonl` = grille $\tau \times h_{\text{TRN}}$, `kf_rev_*.jsonl` = capteurs du Reviewer), statistiques (`stats_kf.py`, `stats_kf.txt`) ; bancs P18 propres (`p18_fixed.py`, `p18_2d*.py`, `p18_upcheck.py`). **Ne pas citer** les comptages de nœuds lâches de `p18_clean` et `p18_annulus` (bancs entachés, gardés comme historique).
- `cycle1/veilleA/`, `cycle1/veilleB/`, `cycle1/terrain/` : rapports et critiques ; `veilleB/params_filtre.md` = table « paramètre de capteur → valeur → source ».
- `cycle2/reviewer/` : remèdes P25 sur le cas dégradé (`mc_ekf.py` options `soft`, `br`, `bv`, `wg`, `fb`, `kmaxl`, `bconst`), comparaisons appariées (`cmp2.py`, `cmp_*.txt`), lignes de commande exactes (`CMDS.txt`, `run_*.sh`).
- `cycle2/theoricien/` : courbe de succès sous 5 km et biais de carte (`mc_kf.py`, `c2.jsonl`, `stats_c2.txt`), lemme de faisabilité (`t3_marge.py`, `t3_marge.txt`, `t3_box.txt`).
- `cycle3/reviewer/` : V1 (porte molle + `kp=0`), V2 (`brel` : réserve libérée), comparaisons `cmp_V*.txt`, commandes `CMDS.txt`.
- `cycle3/theoricien/` : lemme de faisabilité rédigé (`lemme_P25.md`), test sur les traces (`l2_test*.py/.txt`), version probabiliste (`l3_prob.py/.txt`).
- `cycle3/veilleA/`, `cycle3/veilleB/` : rapports (antériorité de P25 ; précision des cartes d'Encelade).
