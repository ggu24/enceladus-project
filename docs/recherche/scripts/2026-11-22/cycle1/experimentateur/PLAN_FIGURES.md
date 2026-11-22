# Plan des figures du papier IAC 2027

*Expérimentateur, 22 nov. 2026, cycle 1. Les figures sont dans `docs/figures/recherche/`. Chaque script a été vérifié présent dans le dépôt par `ls`, et le lien entre figure et script vient du journal cité.*

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), TRN (navigation relative au terrain), T/W (rapport poussée/poids), L2 (NRHO L2), P3 (halo de période 3).

| # | Figure | Existe ? | Fichier, script, journal | Ce qu'il manque |
|---|---|---|---|---|
| F1 | Mission : orbites de Boone et arc apoapse → pôle Sud (repère synodique), avec les phases (balistique, freinage, terminal) | **partiel** | `2026-11-10_nrho_l2_apoapse.png` ; `python -m autonomy.apoapsis_scvx "NRHO L2" apo … fig=…` (journal du 10, l. 140) | Le cas L2 seul, avec l'ancien réglage. Il faut une figure L2 + P3 avec le nominal actuel et les phases annotées |
| F2 | Schéma de la chaîne : SCvx de freinage, replanifications, EKF à 12 états, TRN, altimètre, filet du nœud 38, A″ (borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$) | **manque** | — | Schéma bloc à dessiner (SVG ou TikZ), sans calcul |
| F3 | Confirmatoire de la configuration A : points de contact, distance au site contre biais de carte, fonction de répartition de $h_{\min}$, ergols | **oui, à mettre à jour** | `2026-11-17_confirmatoire.png` ; `scripts/2026-11-17/fig_confirmatoire.py` | La figure ne contient que 190–419 (230 tirages). Il faut la relancer sur les 350 tirages L2 (3 jsonl, ligne 1 de `CHIFFRES_CLES.md`). C'est le script seul, quelques secondes. **Fait cette nuit** : `fig_confirmatoire_350.png` (ce dossier), produite depuis `L2_A_350.jsonl`, la concaténation des 3 jsonl. Les légendes donnent 350/350, 329/350, 230/230, 217/230 et les mêmes min/médianes que `recalc_chiffres.py`. **Défaut** : le titre est figé dans le script et devient faux (« 350 draws per orbit (seeds 190-419) »), alors que P3 n'a que 230 tirages et que L2 couvre 190–789. Il faut corriger le titre dans le script avant de publier la figure |
| F4 | Klumpp contre convexe : ergols appariés (+23,6 kg) et seuil d'allumage de Klumpp | **oui** | `2026-11-18_klumpp_vs_convexe.png` (`scripts/2026-11-18/fig_klumpp.py`) ; `2026-11-18_seuil_allumage_klumpp.png` (`scripts/2026-11-18/cycle2/experimentateur/stats_thr.py`, chemins absolus à adapter) | À fusionner en une figure à 2 panneaux |
| F5 | Déficit de poussée sans remède : réussite et filets contre δ, avec les écarts réels (Apollo 14, SLIM) | **oui** | `2026-11-19_seuil_deficit_poussee.png` (`scripts/2026-11-19/cycle2/experimentateur/fig_seuil.py`) ; `2026-11-19_enveloppe_poussee.png` (`scripts/2026-11-19/cycle3/experimentateur/fig_env.py`) | Un seul panneau suffit. Signaler que les points viennent de 2 jeux de graines |
| F6 | **Résultat principal, H2 confirmatoire** : réussite appariée A contre A″ en fonction de δ (1100–1199), $h_{\min}$ contre δ | **partiel** | `fig21_hmin.png` (`scripts/2026-11-21/cycle4/ingenieur/fig_nuit21.py`) ; `2026-11-20_enveloppe_A2P.png` (`scripts/2026-11-20/cycle1/experimentateur/fig_env.py`, exploratoire, 30 graines) | Il manque une figure H2 dédiée : histogramme de δ par issue, A et A″ côte à côte, avec les 30/1 discordantes de McNemar. Elle se fait depuis `CONF_L2.jsonl`, `CONF_A.jsonl` et `DELTAS_v2.csv`, sans simulation |
| F7 | Mécanisme du résidu et remède : $\hat\delta_{16}-\delta$ (les 23 filets ont une erreur négative), $\nu$ par nœud avec et sans `nurel` | **oui (exploratoire)** | `fig21_dhat16.png`, `fig21_nurel.png` (`scripts/2026-11-21/cycle4/ingenieur/fig_nuit21.py`) | Si le confirmatoire v3 réussit, ajouter un panneau A‴ (pas avant le 26) |
| F8 | Sensibilité au T/W : ergols nominaux, durée du freinage et seuil de déficit contre T/W | **manque** | 3 nominaux existent en texte (`QUESTIONS.md` Q16) | Balayage décrit dans `TW_ENCORE.md` §5 (≈ 3 h, ou ≈ 15 min en version minimale) |
| (S1) | Annexe : voie verticale (biais d'altimètre, perte d'altimètre sous 2 km) | **oui** | `2026-11-19_voie_verticale.png` (`scripts/2026-11-19/cycle1/experimentateur/fig_vert.py`) | — |

**Bilan** :
- prêtes : F4, F5, F7 (et S1) ;
- à relancer sur les données existantes, sans simulation : F3, F6 ;
- partielle, à refaire avec le nominal actuel : F1 ;
- à créer : F2 (schéma) et F8 (calcul).

Les figures du 13 nov. (`2026-11-13_*`) relèvent de l'exploration et sont hors papier.
