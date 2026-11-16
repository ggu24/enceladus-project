# Critique croisée du Terrain, cycle 1 (16 nov. 2026)

Point de vue : les besoins réels et les missions qui ont volé. Pour chaque résultat : statut (vérifié, plausible ou faux), utilité de 1 à 5, puis mon objection.

## Résultats clés des autres agents

| Agent : résultat | Statut | Utilité | Objection |
|---|---|---|---|
| Reviewer : V1 avec biais de 40 m réussit 73/80 au site vrai et 80/80 dans le repère de la carte | vérifié (sorties citées, appariement exact) | 5 | Hanson et Beard (Veille B) demandent de traiter le biais épistémique par lots figés, pas en le tirant à chaque graine. Le 91 % au site vrai mélange les deux. |
| Reviewer : « 95 % au site vrai » est inatteignable avec σ_carte = 40 m (0,956 pour le biais seul) | vérifié (formule fermée correcte) | 5 | C'est un défaut du critère, pas du guidage. Il faut le dire avant que quelqu'un le découvre. |
| Reviewer : L1 est un miroir de L2 | plausible (Δv de 6,50 contre 6,58 m/s) | 3 | D'accord. Pour un relecteur, P3 est le vrai test. |
| Reviewer (CRITIQUE §0) : le h_min bas vient de P25 et non de la navigation | vérifié (e_z ≤ 7 m à la porte ; 5 cas sur 6 avec ν > 1e-3) | **5** | Ce résultat change la nature de P25 : ce n'est plus un problème de précision mais de **sécurité**. C'est le mode d'échec de Resilience, en version atténuée. |
| Théoricien : une garantie à 95 % exige 37 % de réserve, donc (1−β)ρ ≈ g | vérifié (calcul cohérent) | 4 | C'est un **résultat négatif utile** pour un ingénieur : on ne règle pas P25 avec une marge de manette seule. Incohérence de T/W à corriger : 1,57 chez le Théoricien (ρ = 0,178, masse en fin de freinage) contre 1,47 chez la Veille B et moi (masse initiale). Il faut préciser la masse retenue. |
| Théoricien : β* réduit ν₃₆ de 8 à 2 (p = 0,031), pour +0,98 kg, sans gain de succès | vérifié | 2 | Un chef de mission retiendra seulement « +1 kg pour rien de visible ». À revoir sur les graines 40+ avec biais, là où h_min tombe à 0,87 m. |
| Théoricien : lemme sans faux « faisable », mais couverture de 3 à 13 % | vérifié | 3 | En l'état, c'est un critère d'explication, pas un critère de vol. |
| Théoricien : saut endogène au nœud 38 | vérifié | 4 | C'est l'argument pour supprimer la replanification au nœud 38 et passer à la loi terminale, comme le P66 d'Apollo et la descente verticale de Mahajan. |
| Veille A : aucune menace directe ; antériorités proches schitz2026 et doodeman2026 | plausible (lus en entier, mais l'état est connu dans les deux) | 3 | Leur positionnement (« tube variable déduit de la covariance d'innovation ») est le bon. L'ajouter à la liste Tomita 2026 / Apollo des remèdes déjà pratiqués. |
| Veille B : 80 graines n'autorisent qu'un seul échec (Hanson et Beard), Wilson ≥ 88 % exige au moins 77/80 | vérifié (TP NASA) | 4 | À adopter comme règle de critère. |
| Veille B : β(h) = (1−1/N₀)·Δh/h | plausible (ma vérification rapide est cohérente avec le 1D) | **4** | C'est **la forme qu'un ingénieur GNC utiliserait** : réserve en fonction de l'altitude à laquelle arrive la correction. Il faut la confronter au cas Resilience (correction à 900 m) dès qu'on a sa masse et sa poussée. |

## (a) Critère dans le repère de la carte : est-ce la pratique des missions ?

**Oui, à une nuance près.**

- **Ce que font les missions, à ma connaissance.** Mars 2020 a ciblé et évalué son atterrissage par TRN dans le repère de la carte embarquée (orthoimage HiRISE). L'erreur de rattachement de la carte au repère absolu était budgétée séparément [SUPPOSÉ : de mémoire, non relu cette nuit ; NTRS 20230005636 sans PDF]. Pour SLIM, la précision « ~10 m » est mesurée par rapport aux images de référence [SUPPOSÉ : dossier JAXA non lu, proxy 403]. Chandrayaan-3 n'a pas de critère ponctuel : sa zone d'atterrissage fait 4 km × 2,4 km (vérifié, preuve faible).
- **Ce que demande l'ESA.** L'appel 1-13230 demande « 1 km TBC ». À cette échelle, un biais de 40 m est sans effet : les deux critères passent.
- **Mon argument.** Les dangers (fissures des tiger stripes, blocs) sont cartographiés **dans la même carte** que le site. Ce qui compte pour la sécurité est donc l'écart dans le repère de la carte. L'écart au site vrai ne compte que pour la science, à l'échelle de 100 m.
- **Recommandation.** Critère principal dans le repère de la carte, critère secondaire au site vrai, avec le σ_carte affiché.
- **Nuance.** Si la HDA embarquée re-cartographie les dangers au contact, la carte n'est plus la référence. On retombe alors sur un critère au site « sûr » mesuré à bord.

## (b) h_min : existe-t-il des exigences publiées de marge d'altitude ?

**Je n'en ai trouvé aucune cette nuit sous forme chiffrée.** Ce que j'ai :

- Apollo 11 surveillait le vol avec des « abort limit lines » sur la vitesse verticale (Kraft et al., 1970, vérifié). C'est une surveillance, pas un plancher.
- Les phases d'Apollo sont définies par des portes d'altitude : high gate à 7000 ft, low gate à 150 ft (vérifié).
- Les guidages convexes publiés imposent un **cône de descente** (glide slope) sur l'état, et non une marge sur l'état vrai [SUPPOSÉ].
- Côté vols réels, les deux échecs ispace sont précisément des pertes de marge d'altitude vraie : Resilience avec une altitude valide tardive, M1 avec une altitude estimée fausse.

**Recommandation.** Écrire le plancher comme une contrainte de chance sur la hauteur vraie : h_min > k·σ_z(t) + marge. Le succès compté devient alors h_min > max(10 m, 3σ_z). C'est l'esprit de la règle de Hanson et Beard : analyser chaque cas raté. Avec cette règle, il faut publier les 4 cas supplémentaires sur 80 que perd le Reviewer, et ne pas les cacher. Pour Q-Aug : ce point vaut plus que β*.

## (c) Le lemme P25 et β* : apport ou « déjà pratiqué » ?

Un ingénieur GNC de mission dirait **« déjà pratiqué » pour le remède** :
- la reprise de manette d'environ 2 min d'Apollo (Klumpp) ;
- la manette limitée à 20–80 % puis libérée (Everett et Iyer, MSFC) ;
- la zone ×38 et les ergols de repli de Chandrayaan-3 ;
- l'atterrissage « là où l'on est » d'Apollo 11, à environ 6 km d'erreur de portée.

Il dimensionne ces marges par MC, pas par lemme. **β\* seul** (+1 kg, aucun gain de succès) ne le convaincra pas.

Ce qui serait un apport à ses yeux :
1. **La règle de dimensionnement liant la réserve à l'altitude d'arrivée de la correction**, qui dépend de la portée de l'altimètre ou du LRF (formule de la Veille B, plus la borne du lemme). C'est exactement la leçon de Resilience (900 m au lieu de 3 km) et d'IM-3 (tester le LRF avant de s'engager), et personne ne l'écrit.
2. **Le résultat négatif chiffré** du Théoricien : une garantie par la réserve seule coûte 37 % de la poussée, ce qui est exclu à T/W ≈ 1,5. Il faut donc agir sur la navigation (mesure plus tôt) ou sur la porte (porte molle).
3. **Le lien P25 → h_min** (Reviewer §0) : l'infaisabilité se traduit par une perte de hauteur vraie. Cela fait de P25 un sujet de sécurité.

**Verdict du Terrain.** Le lemme est publiable comme explication, avec la constante de Grönwall rédigée, mais pas comme contribution principale. Le titre de la sous-section devrait porter sur « quelle réserve et quelle altitude de première mesure il faut », plutôt que sur « β optimisé ».

**Pertinence pour Encelade : 4/5.** T/W est serré, et la portée de l'altimètre sur la glace est inconnue (appels 1-13318 et 1-13355).
