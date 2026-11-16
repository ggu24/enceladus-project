# Rapport Reviewer / expérimentateur — nuit du 16 nov. 2026, cycle 2 (P25 comme problème de sûreté)

Dossier : `R2/` = `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle2/reviewer/`. Le repo n'a pas été modifié. Commandes : `R2/CMDS.txt` (= `R2/run.sh`), un seul MC à la fois, avec `nice`.

**Cas.** NRHO L2, cas dégradé E_orb (EKF à 45 s, TRN dès 30 km, ptrn 0,5 %), V1 (porte molle, $k_p$ = 0), biais de carte 40 m horizontal / 60 m vertical, graines 40–119.

**Référence appariée.** `cycle1/reviewer/V1map_L2.jsonl` : même script, mêmes graines, mêmes flux aléatoires.

**Critère pré-enregistré (ANGLE.md)** : succès existant **et** $h_{\min}$ > 10 m.

## (1) Résumé en 5 lignes

1. **β\* contre V1 (n = 80, apparié)**, sous le critère pré-enregistré, en comptant la précision au site vrai :
   - V1 : 69/80 [Wilson 77,0 ; 92,1] ; β\* : 72/80 [81,5 ; 94,8] ; β\* gagne 3, perd 0 ; McNemar p = 0,25.
   - Dans le repère de la carte : 76/80 [87,8 ; 98,0] contre **79/80 [93,3 ; 99,8]**.
2. **β\* corrige la perte d'altitude causée par P25** :
   - $h_{\min}$ p5 : 13,1 → 28,6 m ; minimum 0,87 → 5,93 m ; Wilcoxon apparié sur $h_{\min}$ : p = 1,4·10⁻⁶ (critère secondaire, non pré-enregistré) ;
   - replanifications à $\nu_{36}$ > 1e-3 : 17 → 5 (discordants 12 / 0, p = 0,0005) ;
   - coût : **+1,08 kg** d'ergols [IC 95 % : +0,79 ; +1,36].
   - Le seul cas que β\* ne corrige pas (graine 109) est une correction verticale tardive sans $\nu$ élevé. C'est bien le mécanisme diagnostiqué dans la critique du cycle 1.
3. **« Plan figé au nœud 36 » (pas de replanification au nœud 38, n = 80, apparié) : rejeté.**
   - Il donne **3 impacts pendant le freinage** (graines 40, 95, 98 ; $h_{\min}$ = −1,0 / −4,2 / −23,6 m ; ergols jusqu'à 244 kg). V1 et β\* n'en ont aucun.
   - Critère pré-enregistré : 71/80 [80,0 ; 94,0], gagne 5 et perd 3 contre V1 (p = 0,73). Mais les 5 gains sont des cas marginaux ($r_h$ ≈ 100 m, $h_{\min}$ ≈ 10 m), et les pertes sont des crashs.
   - Le nœud 38 est le **filet de sécurité** qui rattrape un plan du nœud 36 infaisable.
4. **Le test pré-enregistré manque de puissance par construction.** Avec V1 + biais, seuls 4 cas sur 80 ont $h_{\min}$ ≤ 10 m. La meilleure p atteignable avec 4 discordants vaut donc 0,125.
   - Le critère binaire ne peut pas départager les remèdes à n = 80.
   - Il faut soit n ≥ 300, soit un critère continu pré-enregistré (quantile de $h_{\min}$).
5. **Recommandation** : **V1 + β\*** comme guidage de référence du candidat n° 1 ; garder la replanification au nœud 38. La précision au site vrai reste plafonnée par la carte : 91,2 % sur les deux variantes, avec les 7 mêmes échecs `rh`.

## (2) Affirmations numérotées

1. [VÉRIFIÉ : `R2/stats_BS.txt`] β\* (n = 80) contre V1 :

   | Mesure | V1 | β\* |
   |---|---|---|
   | Succès existant, site vrai | 73/80 | 73/80 (mêmes 7 échecs `rh`) |
   | Succès existant, repère carte | 80/80 | 80/80 |
   | $r_h$ carte, médiane / p95 / max | 20,4 / 40,8 / 44,0 m | 19,3 / 36,0 / 43,7 m |
   | $v_h$ max | 0,43 m/s | 0,12 m/s |
   | $|v_z|$ max | 1,31 m/s | 1,24 m/s |
   | Ergols, médiane / p95 / max | 220,8 / 225,6 / 230,7 kg | 221,6 / 227,5 / 233,7 kg |

2. [VÉRIFIÉ : même fichier, lignes graine par graine] $h_{\min}$ V1 → β\* sur les 4 graines à $h_{\min}$ ≤ 10 m :

   | Graine | $h_{\min}$ V1 → β\* | Ergols V1 → β\* |
   |---|---|---|
   | 40 | 0,87 → 41,6 m | 215,8 → 220,0 kg |
   | 66 | 7,2 → 44,6 m | 223,3 → 227,7 kg |
   | 98 | 7,4 → 22,5 m | 216,0 → 217,6 kg |
   | 109 | 5,3 → 5,9 m | — |

   Les trois premières ont $\nu_{36/38}$ > 1e-3 sous V1 (`cycle1/reviewer/CRITIQUE.md` §0). La graine 109 n'en a pas, ce qui est cohérent avec la correction verticale tardive (Δ$e_z$ ≈ 42 m entre 1,9 et 0,7 km).
3. [VÉRIFIÉ : `R2/stats_N38.txt`] Plan figé au nœud 36 (`no38=1`) :
   - Succès existant : 71/80. Modes d'échec : `surface_freinage` + `pas_pose` × 3, `rh` × 6.
   - $r_h$ carte : 25,9 / 49,0 / 61,3 m ; $\nu_{36}$ > 1e-3 : 17 (comme V1).
   - Contre V1, sous le critère pré-enregistré :
     - pertes : graines 40, 95 et 98 (crashs), plus 60 et 91 (`rh`) ;
     - gains : graines 66 et 109 ($h_{\min}$ 11,7 et 16,3 m, juste au-dessus du seuil), plus 80, 82 et 96 (`rh` passé sous 100 m).
   - Contre β\* : gagne 4, perd 5.
4. [VÉRIFIÉ : mécanisme sur les graines 40 et 98 ; SUPPOSÉ pour la graine 95, $\nu$ non examiné]
   - Sans le nœud 38, le résidu de commande virtuelle du plan du nœud 36 n'est plus corrigé : l'état vrai s'éloigne du plan pendant 90 s et touche le sol.
   - La proposition du Théoricien (« supprimer le nœud 38 », sa question 1 au cycle 1) est donc **réfutée avec le profil β de V1**. Elle n'est pas testée avec β\*.
5. [VÉRIFIÉ : calcul] Avec $k$ discordants tous dans le même sens, la p exacte de McNemar vaut $2\cdot0{,}5^{k}$. Avec V1 + biais, 4 cas seulement sont à $h_{\min}$ ≤ 10 m, donc p ≥ 0,125.
6. [VÉRIFIÉ : `R2/mc_ekf.py`] Implémentation :
   - copie de `cycle1/reviewer/mc_ekf_z.py` (biais de carte, trace $e_z$) ;
   - `bprof=` est repris tel quel de `cycle1/theoricien/mc_ekf.py` (l. 52, 113) et appliqué après la loi β de V1 ;
   - `beta=0.02995` pour le SCvx initial, comme le Théoricien ;
   - `no38=1` retire $N-2$ de l'ensemble des replanifications.
   - Sans option, le script reproduit V1map : la graine 40 donne $h_{\min}$ = 0,87 m dans les deux (cycle 1, `Z_map.jsonl`).

## (3) Résultats (pertinence Encelade 5/5 : ENCORE à T/W = 1,47, marge de freinage faible, sûreté du freinage)

| Variante (graines 40–119, biais 40/60 m) | n | Pré-enreg., site vrai [Wilson] | Pré-enreg., repère carte [Wilson] | Apparié contre V1 (pré-enreg., vrai) | Crashs | $h_{\min}$ min / p5 (m) | $r_h$ carte méd / p95 / max (m) | $r_h$ vrai méd / p95 / max (m) | Ergols méd / p95 / max (kg) | $\nu_{36}$ > 1e-3 |
|---|---|---|---|---|---|---|---|---|---|---|
| V1 (cycle 1) | 80 | 69 [77,0 ; 92,1] | 76 [87,8 ; 98,0] | — | 0 | 0,87 / 13,1 | 20,4 / 40,8 / 44,0 | 55,5 / 107,7 / 129,2 | 220,8 / 225,6 / 230,7 | 17 |
| **V1 + β\*** | 80 | **72 [81,5 ; 94,8]** | **79 [93,3 ; 99,8]** | +3 / −0, p = 0,25 | 0 | 5,93 / 28,6 | 19,3 / 36,0 / 43,7 | 56,0 / 107,6 / 128,7 | 221,6 / 227,5 / 233,7 (+1,08 kg en moyenne) | 5 |
| V1, plan figé au nœud 36 | 80 | 71 [80,0 ; 94,0] | 77 [89,5 ; 98,7] | +5 / −3, p = 0,73 | **3** | −23,6 / 12,8 | 25,9 / 49,0 / 61,3 | 60,2 / 105,5 / 140,0 | 221,2 / 229,4 / 243,9 | 17 |

Critère du cycle :
- (1) β\* contre V1, apparié sous le critère pré-enregistré : **fait**. Effet dans le bon sens, non significatif sur le critère binaire, très significatif sur $h_{\min}$ et $\nu_{36}$.
- (2) Plan figé au nœud 36 : **fait** (n = 80), et rejeté.

## (4) Ce qui n'a pas marché

- Le critère binaire pré-enregistré est trop rare pour trancher à n = 80 (affirmation 5).
- Le plan figé au nœud 36 n'a pas été testé avec β\* : avec β\*, $\nu_{36}$ reste > 1e-3 dans 5 cas, et le risque de crash demeure [SUPPOSÉ].
- Le Wilcoxon sur $h_{\min}$ est un critère secondaire **non pré-enregistré** : à présenter comme tel.

## (5) Livrables (`R2/`)

- `mc_ekf.py` (options `bprof`, `no38`, `smap`, `smapz`, `orb`, trace $e_z$), `mc_term_TR.py`, `bstar.json` (copie du profil du Théoricien), `nominal_NRHO_L2.pkl`.
- `stats_map.py` : critère pré-enregistré (vrai et carte), McNemar apparié sur ce critère.
- `BS_L2.jsonl` (β\*, 80), `N38_L2.jsonl` (nœud 38 supprimé, 80) ; `stats_BS.txt`, `stats_N38.txt`, `stats_N38_vs_BS.txt` ; logs `log_BS.txt`, `log_N38.txt`.
- `CMDS.txt`, `run.sh`.

## (6) Avocat du diable (mis à jour, par ordre de gravité)

**Candidat n° 1**
1. **Sûreté** : V1 seul passe à 0,87 m du sol, et le plan figé au nœud 36 percute le sol 3 fois sur 80.
   - Le plancher n'est qu'une contrainte sur l'estimé, sans marge probabiliste.
   - β\* ramène le minimum à 5,9 m sans le garantir (graine 109). Un relecteur exigera un plancher en contrainte de chance, ou une marge $k\sigma_z$, et n ≥ 300 sous un critère de sûreté.
2. **Critère binaire sans puissance** : il faut annoncer un critère continu pré-enregistré, par exemple le p5 de $h_{\min}$, ou passer à n ≥ 300 (Hanson & Beard : k ≤ 1 sur 80 pour démontrer 95 %).
3. **Précision au site vrai plafonnée par la carte** (91 %), identique pour toutes les variantes : écrire le critère dans le repère de la carte.
4. **Une seule vraie orbite** : la halo P3 est en cours chez le Théoricien ; L1 ≈ L2.
5. **Navigation idéalisée** :
   - biais de carte non estimé ;
   - TRN comme mesure de position directe ;
   - pas d'appariements ratés, pas de rejet d'innovation (HAKUTO-R M1) ;
   - 3-DoF ;
   - pas de bruit d'actionneur (±2,5 % ISRO, Veille B).
6. **Pas de L4, pas de référence IPOPT, loi verticale ad hoc.**

**P25 et β\***
1. β\* est un **choix manuel** ($j_{\min}$ = 28). Avec $j_{\min}$ = 4, l'optimum redonne V1 (Théoricien, A6). Un relecteur dira que le profil est réglé à la main, puis habillé d'un programme log-concave.
2. Le lemme ne couvre que 3 à 13 % des replanifications. **L'effet de β\* est mesuré, il n'est pas garanti.**
3. La replanification au nœud 38 est indispensable comme filet de sécurité, mais aucun lemme ne la couvre (Δβ requis ≈ 9,6 %). La sûreté finale repose sur un mécanisme sans garantie.
4. **Antériorité des remèdes** : Apollo (reprise de manette), Everett & Iyer (« lower throttle limit then full throttle »), Mahajan (porte au-dessus du sol). La nouveauté se limite au lemme, au dimensionnement de β(t) par la covariance des sauts, et au constat mesuré que P25 coûte de l'altitude.
5. **Non lus** : Lu & Davami 2024 (JGCD) et lishkova2024 (MERL), les deux antériorités les plus menaçantes.

## (7) Papiers inaccessibles

Aucun papier lu (rôle expérimental).

## (8) Questions pour Aug

1. Adopter V1 + β\* comme guidage de référence, pour +1,1 kg ?
2. Pour le papier, quel critère de sûreté pré-enregistrer : un seuil $h_{\min}$ binaire, ou le p5 de $h_{\min}$ (continu, plus puissant) ?
3. Faut-il imposer un plancher en contrainte de chance (marge $k\sigma_z$ sur l'estimé) ? C'est la réponse « propre » à P25 comme problème de sûreté, mais elle coûte des ergols et peut rendre des replanifications infaisables.
