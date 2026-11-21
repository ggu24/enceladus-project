# Diagnostic des filets de A″ sous IMU 100 µg (Expérimentateur, cycle 2, 21 nov. 2026) — analyse POST HOC, exploratoire

Données : `docs/recherche/scripts/2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl` (102 tirages, 9 filets), `CONF_A.jsonl` (bras A), `DELTAS_v2.csv`, séries du 19–20 nov. (P1, P5, Q2, E1, E2, S2, STRESS). Aucun tirage MC. Scripts dans ce dossier, chacun < 1 s de CPU (`nice -n 19`).

Notations : $\delta$ déficit de poussée vrai, $\hat\delta$ son estimé RLS, $\beta_j$ réserve de poussée au nœud $j$ (`bstar.json`), $\nu_j$ commande virtuelle du sous-problème replanifié au nœud $j$ (champ `trace[].nu`). **Nouveaux symboles** : $b$ biais vrai d'accéléromètre (repère synodique, tiré dans le code par `sb`) ; $b_z$ sa composante verticale vers le haut au site ; $b_h$ la norme de sa composante horizontale ; $e_{\hat\delta,j}=\hat\delta_j-\delta$, l'erreur du $\hat\delta$ utilisé par le plan du nœud $j$ (champ `dh_plan`).

## 1. Deux corrections de lecture de `RESULTATS_L2A.md`

1. **« Erreur vraie à la porte 8–9 m/s, 340–670 m » est un artefact.** Quand le filet se déclenche au nœud 38, la boucle s'arrête (`mc_final_vert2.py` l. 376, 386) et `gate_err_m`/`gate_err_v` sont calculés sur l'état **au nœud 38**, pas à la porte (l. 418–420). Les 8–9 m/s mesurent la distance entre l'état du nœud 38 et la porte, 90 s avant elle. De même, `fuel_brk` s'arrête au nœud 38 (206 kg contre 217 kg, sans signification physique). [VÉRIFIÉ : lecture du code]
2. **Le filet n'est pas un événement du nœud 38 : c'est l'aboutissement d'une infaisabilité qui commence aux nœuds 24–28.** $\nu_{28}$ vaut 2,0e-3 à 1,9e-2 pour les 9 filets, contre une médiane de 2,3e-12 (95e centile 1,1e-5) pour les 93 autres. La séparation est parfaite (AUC 1,00). $\nu_{24}$ sépare presque aussi bien (AUC 0,97 ; min. des filets 3,7e-3). Les filets arrivent **hauts** : $h_{38}$ = 360–408 m contre une médiane de 242 m (95e centile 319 m) ; $h_{36}$ = 824–1002 m contre 601 m. [VÉRIFIÉ : `feat_filet.py` → `mw_L2.txt`]

## 2. Ce qui distingue les 9 filets (L2, A″)

Tests de Mann-Whitney sur tous les champs scalaires et dérivés (`mw_L2.txt`, 60 premières lignes ; AUC = P(filet > non-filet)). Les champs postérieurs au filet ($\nu_{32..38}$, `gate_*`, `hmin_cont_m`, `fuel_brk`, `thr_term`) en sont des **conséquences**. Les candidats **antérieurs** sont les suivants :

| Variable (antérieure au filet) | AUC | p (MW) | Filets : médiane [min ; max] | Autres : médiane [p5 ; p95] |
|---|---|---|---|---|
| $e_{\hat\delta,16}$ | 0,01 | 1,1e-6 | −0,67 % [−1,09 ; −0,43] | +0,04 % [−0,34 ; +0,45] |
| $e_{\hat\delta,20}$ | 0,02 | 1,9e-6 | −0,45 % [−0,60 ; −0,25] | +0,01 % [−0,28 ; +0,30] |
| $\nu_{24}$ | 0,97 | 3,3e-6 | 6,4e-3 [3,7e-3 ; 1,5e-2] | 1,2e-11 [4e-13 ; 4,9e-3] |
| $b_z$ (biais vrai vertical, µg) | 0,87 | 3,1e-4 | +127 [+55 ; +224] | −3 [−155 ; +189] |
| $\lVert b\rVert$ (µg) | 0,79 | 4,3e-3 | 251 [84 ; 277] | 142 [52 ; 276] |
| $b_h$ (µg) | 0,77 | 7,1e-3 | 180 [64 ; 238] | 109 [39 ; 222] |
| $\lvert\delta\rvert$ | — | 0,49 | — | — |
| `e_ign_*`, `d0_*`, `bmap_*`, `n_rti_fail`, `gd`, `n_exe_gap`, NEES6 | ≤ 0,70 | ≥ 0,045 | — | — |

Le biais vrai $b$ n'est pas écrit dans le jsonl. Je l'ai **rejoué** depuis le flux de navigation : `rn = default_rng(7000000 + 1000·seed + i)`, $e_0=\sqrt{\mathrm{diag}\,P_0}\,\mathcal N(0,1)^9$, $b=e_0[6{:}9]$ (l. 263, 279, 283–284). Contrôle : les normes de $e_0[0{:}3]$ et $e_0[3{:}6]$ redonnent `e_ign_r_m` et `e_ign_v` à 0,05 m et 5e-4 m/s près (arrondi) sur 262 tirages de 4 fichiers. [VÉRIFIÉ : `check_replay.py` → `check_replay.txt`] La verticale est prise égale à $(0,0,-1)$ synodique (site au pôle Sud exact, `descent.site_frame`). [SUPPOSÉ : latitude du site exactement −90°]

Tableaux de contingence (`stats_filet.txt`) :
- **Les 9 filets ont tous $b_z$ > 0** (+55 à +224 µg). $b_z$ > 0 : 9/55 ; $b_z$ ≤ 0 : 0/47 (Fisher p = 0,0034). Au seuil $b_z$ > 50 µg, choisi après lecture : 9/37 contre 0/65 (p = 5e-5). [VÉRIFIÉ : script]
- **$\lvert\delta\rvert$ ne joue pas** : régression logistique sur $\lvert\delta\rvert$ seul, rapport de vraisemblance (LR) = 0,3 ; sur $\delta$ signé, LR = 0,1 ; $\lvert\delta\rvert$ < 0,5 % : 1/30, ≥ 0,5 % : 8/72 ; $\delta$ > 0 : 6/58, $\delta$ < 0 : 3/44. Dans le sous-groupe $b_z$ > 50 µg, $\lvert\delta\rvert$ a une AUC de 0,50. [VÉRIFIÉ : script]
- Régressions logistiques sur variables standardisées (9 événements : à lire comme une description). $b_z$ seul : coefficient +1,59 (écart-type 0,51), LR = 13,4. $b_z$ + $b_h$ : LR = 19,8. $e_{\hat\delta,16}$ seul : LR = 48,7. $b_z$ + $e_{\hat\delta,20}$ : le coefficient de $b_z$ tombe à +1,39 (0,98) et celui de $e_{\hat\delta,20}$ reste à −4,51 (1,80). C'est compatible avec une **médiation par $\hat\delta$**. [VÉRIFIÉ : script ; l'interprétation causale est SUPPOSÉE]
- Dans le sous-groupe $b_z$ > 50 µg (37 tirages), $e_{\hat\delta,16}$ sépare parfaitement (AUC 0,00) et $b_h$ aide (AUC 0,78, p = 0,014). La grandeur pertinente est donc le biais **le long de la poussée** (vertical et horizontal), que le jsonl ne permet pas de calculer (la direction de poussée n'y est pas). [VÉRIFIÉ : script]

Les 9 filets (`stats_filet.txt`, `mw_L2.txt`, bras A : `feat_A.csv`) :

| Graine | $\delta$ | $b_z$ / $b_h$ (µg) | $e_{\hat\delta,16}$ | $e_{\hat\delta,20}$ | $\nu_{24}$ | $\nu_{28}$ | $h_{38}$ (m) | Issue A″ | Bras A |
|---|---|---|---|---|---|---|---|---|---|
| 1115 | +0,91 % | 177 / 180 | −0,67 % | −0,55 % | 3,7e-3 | 4,1e-3 | 388 | réussi | filet |
| 1123 | +1,18 % | 82 / 237 | −0,80 % | −0,45 % | 1,2e-2 | 1,4e-2 | 392 | réussi | filet |
| 1129 | +1,47 % | 145 / 236 | −0,56 % | −0,48 % | 3,8e-3 | 5,6e-3 | 380 | **échec** | filet |
| 1131 | −0,90 % | 55 / 64 | −0,43 % | −0,25 % | 6,4e-3 | 5,0e-3 | 408 | réussi | — |
| 1135 | −1,33 % | 224 / 152 | −0,69 % | −0,57 % | 5,4e-3 | 2,0e-3 | 379 | réussi | — |
| 1148 | +0,24 % | 127 / 221 | −1,09 % | −0,60 % | 1,5e-2 | 1,9e-2 | 360 | réussi | filet |
| 1169 | +1,41 % | 144 / 132 | −0,66 % | −0,27 % | 1,1e-2 | 7,9e-3 | 404 | **échec** | filet |
| 1173 | −1,12 % | 114 / 167 | −0,75 % | −0,35 % | 1,0e-2 | 9,1e-3 | 398 | **échec** | — |
| 1195 | +0,67 % | 110 / 204 | −0,48 % | −0,44 % | 5,6e-3 | 4,8e-3 | 369 | réussi | filet |

Bras A sur 1100–1199 (`stats_filet.txt`). Croisement filet A″ × filet A : [[6, 3], [34, 57]]. Les 3 filets propres à A″ (1131, 1135, 1173) sont à $\delta$ < 0, là où A n'a pas de filet : ce mécanisme appartient à A″, et c'est A″ qui possède $\hat\delta$. Les 2 filets de A à $\lvert\delta\rvert$ < 0,5 % sont 1148 ($b_z$ = +127 µg, aussi filet en A″) et 1191 ($b_z$ = −30 µg). **Réserve** : 1148 donne un filet **sans** $\hat\delta$ en A, donc le biais a au moins une autre voie (navigation ou guidage) que la fuite dans $\hat\delta$. [VÉRIFIÉ : script]

## 3. Comparaison aux séries du 19–20 nov.

Scan de tous les jsonl (`scan_series.py`) et options relevées dans `2026-11-20/cycle2/experimentateur/run.sh`, `cycle3/experimentateur/run.sh` et le journal du 20 (l. 55–72, 197–200, 304–306). Les séries P1, P5, E1, E2 et STRESS ont `sb` par défaut, soit 3e-4 m/s² ≈ 31 µg (`mc_final_vert2.py` l. 31).

| Série | Remède | `sb` (biais vrai et prior) | $\delta$ | `dmf` | autre | Filets | $b_z$ > 50 µg : filets/n | $e_{\hat\delta,16}$ p5 |
|---|---|---|---|---|---|---|---|---|
| **Confirmatoire L2** (1100–1201) | A″ | **100 µg** | U[−2 ; 2] % stratifié | 1 | — | **9/102** | **9/37** | −0,66 % |
| S2 (2060–2089) | A″ | **100 µg** | 0 | 0 | — | 0/30 | 0/5 | −0,50 % |
| P1 (2000–2029) | A″ | 31 µg | 2 % | 0 | — | 1/30 (2000) | 0/4 | −0,13 % |
| P5 (2000–2029) | A″ | 31 µg | 0,8 % | 0 | — | 0/30 | 0/4 | −0,14 % |
| E1 / E2 (2060–2089) | A″ | 31 µg | −2 / −1 % | 1 | — | 0/30, 0/30 | 0/0 | −0,29 % |
| STRESS (2300–2329) | A″ | 31 µg (site) | U[0,5 ; 2] % | 1 | $e_u$ ~ N(0, 100 µg) le long de la poussée, prior 100 µg | 2/30 | 1/1 | −0,49 % |

- L2 contre l'ensemble « 31 µg, $\delta\ne 0$ » (P1+P5+E1+E2, 1/120) : Fisher p = 0,006. L2 contre S2 (0/30) : p = 0,21, **non concluant**. S2 n'a que 5 graines à $b_z$ > 50 µg. Au taux de L2 (9/37), on y attendait 1,2 filet, et P(0) ≈ 0,25 : S2 ne contredit pas l'hypothèse. [VÉRIFIÉ : `stats_filet.py`, `pool_bz.py`]
- Le filet de P1 (graine 2000, $b_z$ = 23 µg) est un cas connu : cette graine fait un filet dans toutes les variantes de A″ (CHK_*_2000). Les 2 filets de STRESS portent un biais lié à la poussée positif ($e_u$ = +128 et +64 µg ; 2311 a aussi $b_z$ = +69 µg). C'est le même signe, celui qui « masque le déficit ». [VÉRIFIÉ : `pool_bz.txt`]
- Toutes séries A″ confondues : $b_z$ > 50 µg → 10/51 filets ; $b_z$ ≤ 50 µg → 2/231 (Fisher p = 8e-7). Hors confirmatoire seul : 1/14 contre 2/166 (p = 0,22). **L'association repose donc sur le confirmatoire.** [VÉRIFIÉ : `pool_bz.txt`]
- **La queue négative de $e_{\hat\delta}$ croît avec `sb`** : 95e centile inférieur à −0,13 % (31 µg) contre −0,50 à −0,66 % (100 µg), aux nœuds 16–20. [VÉRIFIÉ : script]

**Réponse à la question centrale.** Le taux de filet de 8,8 % vient du **biais vrai de l'IMU 100 µg** (`sb`), précisément de sa composante positive le long de la poussée : elle sous-estime $\hat\delta$ au milieu du freinage. La loi de $\delta$ n'y est pour rien dans le confirmatoire (ni $\lvert\delta\rvert$ ni son signe ne jouent). `dmf=1` n'est séparé par aucune donnée, et aucun mécanisme ne le relie au filet [SUPPOSÉ]. Prior et biais vrai sont **confondus** dans toutes les séries sauf S1, E3, E4 et STRESS, qui injectent un $e_u$ et non `sb`. Le plan du §5 les sépare.

## 4. Hypothèses classées

1. **H1 (la plus étayée) — fuite du biais vrai dans $\hat\delta$, puis épuisement de la réserve.** L'observation de $\hat\delta$ vaut $d=1-\langle a_{\text{mes}},u\rangle/\lVert u\rVert^2$, avec $a_{\text{mes}}=u(1-\delta)+(b-\hat b)$ (l. 107–109). Donc $d=\delta-\langle b-\hat b,u\rangle/\lVert u\rVert^2$ [VÉRIFIÉ : code]. Un biais positif le long de la poussée fait **sous-estimer** $\delta$. Ordre de grandeur : $\bar a=T/m$ ≈ 500/2900 ≈ 0,17 m/s², donc 100 µg le long de la poussée font 0,57 % d'erreur. Les filets ont $e_{\hat\delta,16}$ = −0,43 à −1,09 %, soit 75–190 µg le long de la poussée si $\hat b$ ≈ 0 à ces nœuds, ce qui reste compatible avec $\lVert b\rVert$ = 84–277 µg [VÉRIFIÉ : arithmétique ; SUPPOSÉ : $\hat b$ peu appris aux nœuds 12–20]. À 31 µg, l'erreur tombe sous ≈ 0,2 %. La commande $u/(1-\hat\delta)$ sous-livre alors d'environ $(\delta-\hat\delta)$ ; la réserve $\beta_j$ passe de 3 % (nœuds ≤ 24) à 2,3 %, 1,6 %, 0,8 % puis 0 (nœuds 28, 32, 36, 38 ; `bstar.json`). Les sous-problèmes deviennent infaisables dès les nœuds 24–28 ($\nu$ > 1e-3), le véhicule arrive haut et rapide au nœud 38, et le filet se déclenche. Le chaînage $b_z$ → $e_{\hat\delta}$ (Spearman $\rho$ = −0,39, p = 5e-5 au nœud 20) → $\nu_{24..28}$ → filet est **corrélationnel** [VÉRIFIÉ : script]. Le sens causal et le passage « sous-livraison → trajectoire haute » sont [SUPPOSÉ]. Tests : F1, F4, F6, N_H/N_L.
2. **H2 — c'est le prior (100 µg) et non le biais vrai.** Un prior large ferait sur-réagir le filtre (S4 : sur-apprentissage aux nœuds 12–20, journal du 20 l. 204). Ce n'est pas exclu, car prior et biais vrai sont confondus. Contre H2 : à prior égal (100 µg), le signe de $b_z$ sépare tout (9/55 contre 0/47), ce qu'un effet du prior seul n'expliquerait pas. Test : F3/F4.
3. **H3 — $\delta\neq 0$ est nécessaire (interaction avec le biais).** Pour : S2 ($\delta$ = 0, 100 µg) donne 0/30, mais avec p = 0,21 et seulement 5 graines exposées. Contre : aucun effet de $\lvert\delta\rvert$ dans L2 (1148 fait un filet à $\delta$ = 0,24 %). Test : F5.
4. **H4 — `dmf=1`.** Aucun mécanisme identifié (la masse est connue du filtre, l. 415) ; pas de données. Test : F2. [SUPPOSÉ]
5. **H5 — une autre voie du biais, par la navigation ou le guidage, sans $\hat\delta$.** Indice : le filet de A à 1148 (pas de $\hat\delta$ en A) et l'erreur de vitesse verticale estimée au nœud 16, un peu plus forte chez les filets (AUC 0,78). La navigation à 38 est bonne (`nav_gate`, `trace[].err_*`). Test : F6 (si les filets persistent avec $\hat\delta$ oracle, c'est H5).
6. Écartées : carte (`bmap_*`, AUC ≤ 0,67), erreurs d'allumage (`e_ign_*`, `d0_*` : hors des 60 premières lignes, p > 0,1), solveur (`n_rti_fail` = 0, `n_exe_gap` = 0 ; garde-fou : `gd n_bad` > 0 sur 5 tirages, aucun filet). [VÉRIFIÉ : `mw_L2.txt`, `STATS_L2A.txt` (e)]

## 5. Plan de vérification (59 tirages, à lancer APRÈS la fin de P3)

Fichiers : `verif/run_verif.sh` (commandes exactes), `verif/gen_verif.py` → `VERIF_DELTAS.csv`, `VERIF_DELTA0.csv`, `verif/PREVISIONS_VERIF.md` (prévisions écrites avant), `verif/ana_verif.py` (analyse écrite avant), `verif/ref_conf.json` (lignes de référence). Hachés dans `verif/SHA_VERIF.txt`.

- **Code** : `CODE_CONFIRMATOIRE` copié à l'identique dans `verif/code/` (sha vérifié par le script ; identique à `SHA_PLAN_v2.txt`). Base = options du confirmatoire (`run_confirmatoire_v2b.sh` : C, F, A2, `dmf=1 dtab sb=9.80665e-4`). Chaque bloc ajoute **une** option, qui remplace la valeur de base parce que `kw` est un dict et que la dernière valeur gagne (`mc_term_TR.py` l. 22). Les sorties vont dans `verif/code/V_<bloc>.jsonl` (l. 303). R0 tourne seul en premier, pour créer le cache nominal sans course entre processus, puis 2 flux tournent en parallèle (`nice -n 10`). Durée estimée : 59 × 15–35 s sur 2 cœurs, soit ≈ 10–15 min, plus le calcul du nominal (inconnu, peut-être quelques minutes).
- **Graines rejouées** : filets 1129, 1169, 1173 (échecs), 1115, 1148 ; témoins 1126 ($b_z$ = +104 µg, presque-filet), 1153 ($b_z$ = +191 µg, sans erreur de $\hat\delta$), 1132 ($b_z$ = −128 µg).
- **Blocs** : R0 (1173 inchangé, 1 tirage) ; F1 `sb=3e-4` (8) ; F2 `dmf=0` (5) ; F3 `sbf_ug=30.59` (prior 31 µg, biais vrai 100 µg ; 8) ; F4 `sb=3e-4 sbf_ug=100` (biais vrai 31 µg, prior 100 µg ; 5) ; F5 $\delta$ = 0 (8) ; F6 $\hat\delta$ oracle `dhf=ema dhg=0 dh0=δ`, réservé aux graines à $\delta$ > 0 parce que l'EMA borne $\hat\delta$ à [0 ; 0,2] (l. 113) (4) ; **N_H** : 10 graines neuves (2403, 2439, 2444, 2524, 2545, 2550, 2597, 2608, 2610, 2613) sélectionnées **avant tirage** par $b_z$ > 100 et $b_h$ > 150 µg, à partir du biais rejoué ; **N_L** : 10 graines neuves à $b_z$ < −50 µg (2400, 2401, 2404, 2405, 2406, 2408, 2410, 2415, 2417, 2418). Le $\delta$ des graines neuves suit U[−2 ; 2] % (`default_rng(20261121)`). **Appariement** : `sb` ne change que l'échelle de $b$ (mêmes normales tirées) ; `sbf_ug` ne modifie que $P_0$ du filtre, après le tirage de $b$ (l. 283–285) ; tous les autres flux aléatoires restent identiques.
- **Prévisions** (détail dans `PREVISIONS_VERIF.md`) : F1 et F4 → 0–1/5 filets ; F2 → ≥ 4/5 ; F3 → ≥ 4/5 ; F5 → ≥ 3/5 ; F6 → 0–1/4 ; N_H → 3–7/10 ; N_L → 0–1/10.
- **Limite de conception** : F6 n'existe que pour $\delta$ > 0, et il change aussi le plan d'allumage, où la borne vaut $1-\delta$ dès $j$ = 0. N_H/N_L teste la sélection sur $b_z$, pas sur le biais le long de la poussée. Un « biais horizontal seul » n'est pas testable sans patch.

## 6. Ce que ça change pour le papier [SUPPOSÉ : à confirmer par le §5]

- Le filet ne se lit pas comme « le guidage n'atteint pas la porte » : c'est **l'estimateur de $\hat\delta$ de A″ qui confond déficit de poussée et biais d'accéléromètre le long de la poussée**. C'est exactement la limite (H8–H10) du lemme 0′ v2 : $\lvert\hat\delta-\delta\rvert\le(k\sigma_b^{\text{post}}+\lVert b_a^\perp\rVert)/\bar a$. Ici, c'est la part $k\,\sigma_b^{\text{post}}$ qui est trop grande aux nœuds 12–20, alors que le biais est fixe dans le site, donc représentable.
- Remèdes à étudier (non testés) : geler la mise à jour de $\hat\delta$ tant que $\sigma_{b\parallel}^{\text{post}}/\bar a$ dépasse la réserve restante ; ajouter $\sigma_{b\parallel}^{\text{post}}/\bar a$ à $\hat\delta$ dans la borne (une marge `dhm` dynamique) ; estimer $\delta$ et $b$ conjointement dans l'EKF (un état de plus) plutôt qu'avec un RLS séparé.

## 7. Scripts et sorties

`feat_filet.py` (caractéristiques et Mann-Whitney ; `feat_<série>.csv`, `mw_L2.txt`), `stats_filet.py` (`stats_filet.txt`), `pool_bz.py` (`pool_bz.txt`), `check_replay.py` (`check_replay.txt`), `scan_series.py` ; `verif/` (plan).
