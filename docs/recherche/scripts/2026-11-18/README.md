# Scripts de la nuit du 18 nov. 2026

Copiés depuis le scratchpad de la session (les chemins absolus `/tmp/...` cités dans les rapports n'existent plus) : relancer depuis le dossier du rôle en corrigeant la variable de chemin. Les `nominal*.pkl` ne sont pas versionnés (régénérés par les scripts). Les PDF et textes extraits des papiers ne sont pas versionnés.

- `cycle1/ANGLE.md`, `cycle1/CONTEXTE.md`, `cycle1/SYNTHESE_RAPPORTS.md` : angle, critère, consignes aux agents, synthèse pour la critique croisée.
- `cycle1/ingenieur/` : **loi de Klumpp figée** `mc_klumpp.py` (sha256 et commande exacte dans `FIGE.txt`), version d'avant le redémarrage, balayages de réglage (`K_*.jsonl`), exploration 900–929 (`X_d088c_all.jsonl` au seuil 0,88, `XE_d090c.jsonl` au seuil 0,90), nominaux (`N_*.jsonl`), diagnostic du repli du $t_{go}$ (`DIAG_noroot_*.jsonl`), tests (`test_throttle.py`, `test_tgo.py`), patch K13 (assert, non appliqué).
- `cycle1/experimentateur/` : **MC apparié pré-enregistré** (`PREREG.txt` avec amendements A1–A3, `SHA_*.txt`), branche A `final/FINAL_L2_730_789.jsonl`, branche K `K/K_L2_730_789.jsonl`, statistiques (`stats_k.py` → `STATS_K_FINAL.txt`, `desc_k.py` → `DESC_K.txt`), Q56 (`Q56.txt`, `Q56b.txt`, `v4/`).
- `cycle1/theoricien/` : conseil de réglage (`CONSEIL_KLUMPP.md`, jouet `klumpp_toy.py`), référence convexe à $t_f$ libre (`tf_sweep.py`, `TF*.jsonl`, `TF_TABLE.txt`).
- `cycle1/reviewer/` : `CODE_REVIEW.txt`, `PROTOCOLE_COMPARAISON.md`, `REVIEW_PREREG.txt`, `ABSTRACT_IAC_v1.md` (v1.2), `MANQUES_PAPIER_v1.md`.
- `cycle1/veille/RAPPORT.md` : 3 papiers (2 lus en entier).
- `fig_klumpp.py` : figure 2 du papier → `docs/figures/recherche/2026-11-18_klumpp_vs_convexe.png`.
- `cycle2/` (exploratoire, graines 930–959) : `ANGLE.md`, `CONTEXTE.md` ; `ingenieur/` : `mc_klumpp_c2.py` (options `p63bprof`, `p63igm=fixed`), `oracle.py` et `ANA_ORACLE.txt` (allumage oracle), `A/A_930_959.jsonl`, `KT_*_930_959.jsonl` (seuils η) ; `experimentateur/` : `PLAN.txt`, `STATS_THR.txt` (`stats_thr.py`, chemins absolus du scratchpad à adapter) → `docs/figures/recherche/2026-11-18_seuil_allumage_klumpp.png`, `Q64.txt` ; `theoricien/PROP_FALAISE.md`, `FALAISE.jsonl` (bord de l'ensemble commandable) ; `reviewer/ABSTRACT_IAC_v1_3.md` (abstract et plan du papier), `chk.py` ; `veille/RAPPORT.md`.
