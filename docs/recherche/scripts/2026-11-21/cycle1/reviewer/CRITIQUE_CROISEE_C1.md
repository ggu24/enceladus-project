# Critique croisée du cycle 1 (Reviewer, 21 nov. 2026, 02:32–02:40 Paris)

Pas de MC. Je n'ai pas lu `run_conf`.

## Verdicts

| Agent | Affirmation | Verdict (preuve) | Utilité | Objection principale |
|---|---|---|---|---|
| Théoricien | Le biais « véhicule » simulé est purement axial, et nul moteur éteint | **VÉRIFIÉ** (`mc_final_vert2.py` l. 49–51 : `eu_vec` = EU·w/‖w‖, zéro si ‖w‖ = 0) | 5 | — |
| Théoricien | 4 états suffisent (rang 11/11) | **PLAUSIBLE** (`obs4_sortie.txt` : 11/11 en freinage plan, 10/11 sans rotation) | 4 | Jouet linéarisé, poussée plane, filtre conjoint optimal. Ce n'est ni l'EKF, ni le RLS séparé du code |
| Théoricien | Graines 2300–2324 libres | **FAUX** : déjà prises par `STRESS.jsonl` (2300–2329, 25/25 occupées) [balayage des jsonl] | — | Prendre 2400–2424 (0 occupée) |
| Théoricien | $\sigma_\delta$ ≈ 0,5–0,85 % avant la TRN | **PLAUSIBLE** (`obs4_sortie.txt` j12 : 0,615 % et 0,813 %) | 4 | Hypothèses [SUPPOSÉ] : roulis nul, bruits décorrélés |
| Ingénieur | `bframe=2` à 6 états prêt ; jacobiennes OK | **PLAUSIBLE** (diff haché `09718647…`) ; non relu ligne à ligne | 4 | Le rejeu du défaut n'est que prévu. Rotation : erreur 0,058 contre 0,012 [VÉRIFIÉ : `test_bframe2_sortie.txt` l. 29, 46] |
| Ingénieur | PLAN_BF2 : 3 × 10 graines | **Faible** | 2 | Les graines 2000–2009 et 2060–2069 ont servi à mettre au point `bframe=1` : biais de sélection. Avec n = 10, « ≤ 1 échec de moins » n'a pas de puissance |
| Terrain | Apollo : accéléromètres sur plateforme stabilisée, donc biais fixe dans un repère inertiel | **PLAUSIBLE** (TN D-8227 cité ; je ne l'ai pas relu) | 5 | — |
| Terrain | Morpheus : 12 paramètres d'accéléromètre dans le repère boîtier | **VÉRIFIÉ en partie** (`veille/n1/x.txt` : l. 334–343 repère capteur, éq. (22) l. 691) | 5 | — |
| Terrain | DPS en vol : −0,15 à +0,34 %, 3σ ±0,49 % | **PLAUSIBLE** (non relu) | 5 | Notre plage [−2 ; +2] % vaut ≈ 4× le 3σ d'Apollo. Il faut l'écrire : c'est conservateur |
| Veille | Carson 2008 : partition fixe, $U_f$ variable cité au §7.3 comme travail futur | **PLAUSIBLE, [SUPPOSÉ]** | 5 | Lu par WebFetch (un résumé), aucun PDF dans `veille/carson/` : ce n'est pas « lu en entier » selon les règles. Le Théoricien a eu un 403 sur le même lien. Açıkmeşe 2011 n'est toujours pas lu |
| Veille | Soldati 2025 : dégradation de poussée connue (FDI idéale) | **PLAUSIBLE** | 3 | — |

## (1) Le modèle « biais fixe dans le site » correspond à une plateforme stabilisée

Ce que ça change à la portée de H1 :
- H1 couvre une IMU à plateforme stabilisée, comme sur Apollo.
- Elle ne couvre pas une IMU strapdown moderne : biais, facteur d'échelle et désalignement y sont liés au boîtier.
- Le cas strapdown est pourtant le cas réaliste, donc le cas difficile. Quand la poussée suit l'axe du corps, sa composante axiale est exactement notre $e_u$ : 4 succès sur 20 à 300 µg.
- Le facteur d'échelle sur l'axe de poussée se confond avec $\delta$. À un niveau de 100–300 ppm il resterait petit devant 0,5 % [SUPPOSÉ : valeurs typiques d'un accéléromètre de navigation, non sourcées].

La décision de H1 ne change pas : elle est pré-enregistrée. Seule la rédaction change :
- gabarit R.7 réécrit, et l'abstract dit maintenant « navigation-frame-fixed (stabilised-platform-like) » (02:36, avant les résultats) ;
- **le biais strapdown devient le prochain verrou du papier JGCD**, et la raison d'être du MC du cycle 2.

## (2) Phrase de nouveauté P25

Elle est **tenable sous conditions** :
- garder « transposition of Leung & Kolmanovsky 2023 » et « measured, not guaranteed » ;
- ajouter « unlike the fixed control partition $U_o+U_f$ of Carson [2008] ».

Cet ajout reste [SUPPOSÉ] tant que la thèse n'a pas été lue en entier (PDF + pdftotext), et tant qu'Açıkmeşe 2011 n'a pas été lu. La version 2011 peut aller plus loin que la thèse.

Toujours interdit : « first », « novel reserve », « guarantees ».

## (3) Plan MC du cycle 2 : le plan du Théoricien, avec le code de l'Ingénieur

Le plan du Théoricien est supérieur : 25 graines appariées, une hypothèse avec McNemar et une non-infériorité sur le cas facile.

**Filtres** : `bframe=0` contre `bframe=2` à 6 états (code de l'Ingénieur, seul code prêt).
- Le Théoricien a raison : 4 états suffisent pour la vérité simulée.
- Mais ce code-là n'existe pas, et la direction hors plan du filtre à 6 états reste bornée par son prior.
- Le filtre est le même pour toutes les vérités : `sbv_ug=300`, $s_b$ = 100 µg. Le filtre ne connaît pas la vérité.

**Séries** :
- 0) rejeu du défaut (CHK_P1 et CHK_P4 à la graine 2000, hors `cpu` et `t_replan_med_s`) ; s'il échoue, on arrête ;
- puis T1 (100 µg fixe dans le site), T2 (300 µg axial), T3 (100 µg axial) ;
- configuration A″, $\delta$ = 2 %, `dmf=1`, graines **2400–2424** ;
- au total 150 tirages, soit ≈ 25–35 min sur 2 cœurs.

**Critère** : le critère principal du confirmatoire.
- H1 (T2) : `bframe=2` ≥ 22/25 **et** McNemar exact unilatéral p < 0,05 contre `bframe=0`.
- H2 (T1) : au plus 1 discordance défavorable.
- Futilité : T2 ≤ 15/25.
- Rapportés : $h_{\min}$ apparié, NEES, erreur de $\hat\delta$.

Plan, script et diff à **hacher avant le 1er tirage**, au plus tôt après la fin du confirmatoire.

La suite est exploratoire pour le papier IAC : rien n'entre dans l'abstract sans un nouveau confirmatoire.
