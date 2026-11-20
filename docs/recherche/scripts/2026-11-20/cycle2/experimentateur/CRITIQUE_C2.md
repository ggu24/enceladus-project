# Critique croisée du cycle 2 — Expérimentateur (écrite de 04:45 à 04:55 Paris)

Barème : **V** = vérifié (comment), **P** = plausible, **F** = faux (preuve) ; utilité de 1 à 5.

## Reviewer — PLAN_CONFIRMATOIRE_A2P_v2.md

| # | Point | Verdict | Utilité | Objection |
|---|---|---|---|---|
| R1 | Table `DELTAS_v2.csv` : L2 = 390 tirages dont 146 avec δ ≥ 0,5 % ; A = 100 tirages dont 34 avec δ > 0,7 % ; P3 = 230 ; δ ∈ [−1,99 ; +2,00] % | **V** : recompté avec `csv.DictReader` (620 lignes, 390 / 146 / 34 / 230). Le CSV a les colonnes `graine,bloc,delta` ; le parseur `dtab` de l'Ingénieur les lit par nom (`CODE_CONFIRMATOIRE/mc_final_vert2.py` l. 64), donc la colonne `bloc` ne gêne pas | 4 | — |
| R2 | **Branche H : $s_b$ = 100 µg cohérent (`sb=9.80665e-4`)**, justifiée par S2/S3 | **V** pour les données (S2 = S3 = 30/30, `STATS_S.txt`). La conclusion est **incomplète** | **5** | **`sb` tire un biais CONSTANT DANS LE REPÈRE DU SITE, c'est-à-dire exactement le modèle d'état de l'EKF. Le confirmatoire v2 ne teste donc que le cas où le modèle de biais du filtre est juste.** Or un biais d'IMU réel est lié au véhicule (en 3-DoF : à l'axe de poussée). Le diagnostic S4 ci-dessous montre que c'est justement ce cas que l'EKF représente mal : erreur transverse jamais apprise, et erreur le long de la poussée de 6 à 10σ en fin d'arc. La phrase « IMU residual bias 100 µg (1σ), filter-consistent » serait trompeuse. Propositions : (a) ajouter une colonne `eu_ug` tirée par graine (par exemple N(0, (100 µg)²), donc de signe aléatoire) dans `DELTAS_v2.csv`, ce que `dtab` sait déjà lire, avec `sbf_ug=100` ; (b) à défaut, déclarer dans le papier que le biais simulé est fixe dans le repère du site. Sans (a), la prévision « P(≤ 1 échec) ≈ 0,6 » et la référence à S1 ne correspondent pas à la loi tirée. S1 utilise un biais lié à la poussée, de signe défavorable ; la loi v2 ne contient aucun biais de ce type. |
| R3 | `dmf=1` partout ; le pire cas `dmf=0` « vaut environ 1 % d'Isp » | **P / imprécis** | 3 | À δ = 2 %, `dmf=0` coûte 2 % d'Isp, pas 1 %. Écrire « jusqu'à δ, en moyenne ≈ 1 % sur la loi ». |
| R4 | Le défaut du code fusionné n'a pas été rejoué par le Reviewer | **P** : l'Ingénieur annonce 3 contrôles, dont un dans un même processus (`chk/CHK_FUSION.txt`). Je ne les ai pas rejoués non plus | 4 | Il faut le rejouer avant le lancement du confirmatoire, avec `sb=9.80665e-4` actif (option jamais testée dans le code fusionné). |
| R5 | Prévision A : environ 35 échecs sur 100 ; H2 : p < 1e-8 | **P** : cohérent avec le seuil de A entre 0,6 et 0,75 % et les 34 tirages au-delà de 0,7 % | 4 | Ces échecs de A seraient obtenus avec `dmf=1` et $s_b$ = 100 µg : S3 justifie le second choix à δ = 0 seulement. |
| R6 | H1 (≤ 1 échec sur 390), futilité (≥ 3 sur 100), arrêt dur | **V** : bornes CP recalculées au cycle 1 (388 donne 0,99001) | 4 | La futilité arrête un système vraiment à 99 % dans environ 8 % des cas : peu sévère, mais acceptable. |

## Théoricien — NOTE_C2.md

| # | Point | Verdict | Utilité | Objection |
|---|---|---|---|---|
| T1 | Aucune prévision S1–S4, déclarée | **V** (honnête) | — | — |
| T2 | Lemme 0′ : $\lvert\hat\delta-\delta\rvert\le k\sigma_b^{post}/\bar a$ si (H8) est vraie ; exige $\sigma_b^{post}\lesssim$ 17 µg au nœud 32 | (a) **P**. Le chiffre est compatible avec le diagnostic : $\sigma_\parallel$ vaut 11 µg au nœud 32 avec un prior de 300 µg (`DIAG_S4.txt`) | 4 | **(H8) n'est pas impliquée par un prior cohérent.** En S4 (prior 300 µg pour un biais de 300 µg), $\lvert e_\parallel-\hat e_\parallel\rvert/\sigma_\parallel$ vaut **6 à 10 aux nœuds 36–38** sur les 3 échecs. La consistance est rompue par le **modèle** (biais fixe dans le site contre biais lié à la poussée), pas par le prior. La phrase de P25 v2 « ne crée pas de saut si et seulement si le biais est couvert par l'a priori » est donc **fausse telle qu'écrite** : 4/19 en S4 avec un prior cohérent. Elle doit dire « si et seulement si le filtre est consistant », ce qui suppose aussi un modèle de biais correct. |
| T3 | Biais lié à l'axe de poussée contre biais fixe dans le site : rotation de 36–38° sur l'arc saturé et d'environ 50° en fin de vol ; erreur ≈ $e(1-\cos\theta)$ le long de l'axe et $e\sin\theta$ en travers | **V en ordre de grandeur** par le diagnostic : rotation de 31–34° du nœud 8 au nœud 32, puis 52–60° du nœud 8 au nœud 38 ; erreur transverse de 105 à 180 µg (≈ $e\sin\theta$ = 150–260 µg pour θ = 30–60°) ; erreur le long de l'axe de 50 à 68 µg aux nœuds 36–38, sous $e(1-\cos\theta)$ ≈ 100–150 µg | 5 | Le remède proposé (état de biais dans le repère du corps, δ̂ gardé hors de l'EKF) est cohérent avec les données, mais non testé. |
| T4 | Dérive de vitesse ≈ $e\tau$ (E3 : 1,11 m/s) | **P** : 300 µg × 280 s ≈ 0,82 m/s ; mesuré 0,9–1,2 m/s au nœud 8 (E3) | 3 | — |
| T5 | P25 v2 : ablation 9,4 m ; SCvx 0,1 m et 0,46 kg ; couverture marginale | **V** (`ingenieur/STATS_Q2.txt`) | 5 | Ajouter que la couverture 100 / 95 / 70 % repose sur 5 graines par δ. |

## Diagnostic S4 (≤ 20 min de calcul ; plan et prévisions hachés à 04:46 dans `SHA_PLAN.txt`)

**Méthode.**
- Option `diag=1` (`diag.diff`) : journal seulement, aucun tirage aléatoire. Au début de chaque nœud de freinage, elle enregistre :
  - la direction de la poussée réelle $\hat u$ dans le repère du site ;
  - l'erreur d'accélération non compensée $e = b + e_u\hat u - \hat b$ ;
  - ses composantes le long de $\hat u$ ($e_\parallel$) et en travers ($e_\perp$) ;
  - $\sigma_\parallel = \sqrt{\hat u^\top P_b\hat u}$.
- **Défaut** : les 4 lignes sont identiques champ par champ aux lignes S4, hors le champ ajouté, `cpu` et `t_replan_med_s` [V : `DIAG_S4.txt`, lignes CHK].
- Tirages : graines 2009, 2011 et 2017 (échecs) plus 2001 (témoin).
- Au nœud 4, la poussée est presque nulle sur 2009 et 2001 ($\lVert a\rVert$ ≤ 0,02 m/s²). La rotation est donc aussi donnée depuis le nœud 8.

| Graine | Rotation u4→u20 / u32 / u38 | Rotation u8→u20 / u32 / u38 | $e_\parallel$ nœuds 8 / 16 / 32 / 36 / 38 (µg) | $e_\perp$ nœuds 32 / 38 (µg) | $\lvert e_\parallel\rvert/\sigma_\parallel$ nœuds 20 / 32 / 36 / 38 | δ̂ maximal |
|---|---|---|---|---|---|---|
| 2009 (impact) | 64,7 / 86,2 / 105,4° | 12,0 / 34,0 / 52,1° | +71 / −43 / +14 / +46 / +49 | 125 / 175 | 0,6 / 1,2 / 5,8 / 7,4 | 0,0225 |
| 2011 (impact) | 18,8 / 39,8 / 65,9° | 13,0 / 34,0 / 60,1° | +104 / −133 / +12 / +68 / +66 | 108 / 179 | 2,8 / 1,1 / 8,7 / 10,5 | 0,0255 |
| 2017 (impact) | 23,7 / 43,1 / 65,2° | 12,1 / 31,5 / 53,7° | +17 / −57 / +7 / +60 / +50 | 124 / 174 | 1,8 / 0,7 / 7,9 / 7,9 | 0,0226 |
| 2001 (réussite, rattrapée par le filet) | 32,4 / 57,0° / journal arrêté au nœud 37 | — | +91 / −66 / +31 / +67 / — | 153 / — | — | 0,0228 |

**Lecture.**
1. **La rotation de la poussée est réelle et forte en fin d'arc** : environ 33° du nœud 8 au nœud 32, puis 52–60° jusqu'au nœud 38. C'est plus que les 36–38° du modèle réduit du Théoricien.
   - Prévision « u4→u20 < 15° » : **fausse** (19–65°, à cause de la direction de poussée quasi nulle au nœud 4).
   - Prévision « 40–60° au nœud 38 » : juste depuis le nœud 8 (52–60°), dépassée depuis le nœud 4.
2. **L'hypothèse est soutenue.** Le filtre apprend la composante le long de la poussée tant que celle-ci tourne peu : $\lvert e_\parallel\rvert\le$ 15 µg au nœud 32, soit environ 1σ. Ensuite :
   - quand la poussée tourne aux nœuds 32–38, l'erreur le long de l'axe remonte à 46–68 µg, alors que $\sigma_\parallel$ = 6–8 µg, d'où **6 à 10σ** ;
   - l'erreur transverse n'est jamais apprise : 105–180 µg de bout en bout.
   - C'est la prévision « remontée ≥ 100 µg » qui était trop forte : la remontée observée est d'environ 50–70 µg.
3. **Il y a aussi un 2e mécanisme, plus précoce.** Le filtre **sur-apprend** le biais le long de la poussée aux nœuds 12–20 ($e_\parallel$ de −57 à −133 µg, soit $\hat b\cdot\hat u$ jusqu'à 440 µg pour 300 µg vrais). δ̂ dépasse alors δ (0,022–0,0255 contre 0,020) : c'est une sur-compensation, puis une redescente de δ̂ vers 0,017–0,018 au nœud 38.
4. **Limite.** Le témoin 2001 montre **la même signature**, et il n'a réussi que grâce au filet. Le diagnostic établit donc la mauvaise représentation du biais dans **tout S4**, mais ne prouve pas qu'elle **cause** l'impact (pas de contraste échec / réussite exploitable, n = 4). Le test causal reste à faire : même biais, mais fixe dans le repère du site (`sb` déterministe = 300 µg orienté selon $\hat u$ au nœud 8), à comparer à S4 sur 2000–2019.

Fichiers :
- /tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/PLAN_DIAG.txt
- /tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/diag.diff
- /tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/diag/DIAG_S4.jsonl
- /tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/DIAG_S4.txt
- /tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/ana_diag.py
