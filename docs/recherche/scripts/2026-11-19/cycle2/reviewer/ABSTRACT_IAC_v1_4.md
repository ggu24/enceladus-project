# Ébauche d'abstract IAC 2027, v1.4 (Reviewer, nuit du 19 nov. 2026, cycle 2, 03:45–04:25 CET)

*Mis à jour à 04:15 avec les MC du cycle 2 (exploratoires) : les crochets [X] sont remplis ; il ne reste que ceux d'un confirmatoire futur. Réécrit à partir de `docs/recherche/scripts/2026-11-18/cycle2/reviewer/ABSTRACT_IAC_v1_3.md` (≈ 370 mots). Diff v1.3 → v1.4 : (a) énoncé de nouveauté v2 (`cycle1/reviewer/NOUVEAUTE_v2.md` §5) avec Ridderhof & Tsiotras (JGCD 2021) et Leung & Kolmanovsky (IFAC-PapersOnLine 2023) cités, « first » réduit à la chaîne ; (b) garde-fou d'exactitude de la relaxation ; (c) déficit de poussée : limite (0/30 à 2 %) et remède (δ̂ dans la borne de planification), chiffres en crochets [X] tant que les MC du cycle 2 ne sont pas lus ; (d) retirés pour tenir ≈ 300 mots : le 230/230 L1 est gardé, mais la décomposition oracle 14,5 / 8,7 kg [FRAGILE] et la phrase sur le filet forcé (60/60) sortent de l'abstract (corps du papier) ; (e) aucun chiffre exploratoire présenté comme confirmatoire : les deux phrases δ_T sont marquées « exploratory ». ≈ 331 mots (compté par `wc -w` sur le texte anglais, titre exclu).*

Notation propre à l'abstract : $\delta_T$ = déficit relatif de poussée non modélisé (option `dthr`), distinct du saut $\delta$ du lemme P25 ; $\hat\delta_T$ son estimée par l'accéléromètre. Dans l'anglais, écrit « thrust deficit » sans symbole.

---

**Sequential convex guidance from Saturn–Enceladus libration-point orbits to the South Polar Terrain, with a navigation filter in the loop and on-line thrust estimation**

We present a chain of sequential convex problems linking Saturn–Enceladus libration-point orbits to the South Polar Terrain in the circular restricted three-body problem: a homotopy-targeted deorbit burn, a braking phase solved by successive convexification with one iteration per replan, and a vertical terminal phase. The vehicle is a 3 t lander with one 500 N engine (thrust-to-weight ratio 1.47). A 12-state extended Kalman filter with a map-tie bias, fed by altimetry and terrain-relative fixes, runs inside the loop. Every executed command is checked for exactness of the thrust relaxation (2 of 660 plans re-solved). Throttle margins derived from uncertainty are due to Ridderhof and Tsiotras; we adapt them, with the released-margin mechanism of Leung and Kolmanovsky, to replanning: a thrust reserve released between replans, sized from the filter's update statistics, with a convex certificate of replan feasibility. Pre-registered Monte Carlo campaigns met the primary criterion (soft contact, 10 m clearance, within 100 m of the target) in 350 of 350 runs from a near-rectilinear halo orbit about L2 (Clopper–Pearson lower bound 99.3 % at 90 % confidence) and 230 of 230 from a halo orbit about L1, at nominal thrust. On 60 paired seeds, a frozen Apollo-type explicit law also landed every run but used 23.6 kg (10.7 %) more propellant. In exploratory runs, an unmodelled thrust deficit, seen by the accelerometer but ignored by guidance, is the main weakness (the Apollo 14 descent engine deviated by 0.8 % in flight): 26 of 30 runs met the criterion at 0.5 %, 9 of 30 at 1 % and none at 2 %, because the reserve is scheduled rather than available on demand. Compensating the engine command with an accelerometer estimate of the deficit, which spends the reserve, landed 30 of 30 runs at 2 % (4.0 kg more propellant, but clearance down to 10.2 m); inserting the estimate in the planning bound landed only 25 of 30, 17 through the fallback, because the estimate converges after the plan's slack is spent. 

---

## Chiffres : statut

| # | Phrase | Tag | Preuve / objection |
|---|---|---|---|
| A1 | chaîne, homotopie, SCvx/RTI, porte, phase verticale, EKF 12 états | [VÉRIFIÉ] | v1.3 [1]–[3] (`mc_term_TR.py` l. 39, 69, 71) |
| A2 | « 2 of 660 plans » | [À CONSOLIDER] | CONTEXTE.md cycle 2 (garde.diff, Ingénieur cycle 1) ; mon recalcul du cycle 1 : 1/30 par bras sur 1060–1089 (`cycle1/reviewer/CHECKS.txt` K5) ; le total 660 = 2 × 30 tirages × ≈ 11 replans exécutés [SUPPOSÉ : décompte de l'Ingénieur, non recompté par moi]. **Exploratoire** ; le garde-fou n'était PAS actif dans les 350 confirmatoires (K7 : 1072 aurait exécuté ς = 0,274). La phrase est vraie de la configuration A′, pas de celle qui a produit le 350/350 : voir §Objection 1. **04:16** : le repli (b) du garde-fou a causé un crash (R4′, graine 1021, qui réussit sans garde-fou, CHECKS_C2 K7). Tant que le repli (b) n'est pas corrigé, la phrase ne peut pas suggérer que le garde-fou est sans risque |
| A3 | Ridderhof & Tsiotras ; Leung & Kolmanovsky | [PUBLIABLE] | `NOUVEAUTE_v2.md` §3 (Ridderhof ch. 2 lu, §2.1, §2.3.3) ; Leung & Kolmanovsky 2023 Th. 15, Rem. 17 [VÉRIFIÉ : via `lemme_P25_v2.md` §6, pas relu par moi]. Pas de « guarantees », pas de « novel reserve » |
| A4 | « sized from the filter's update statistics » | [VÉRIFIÉ] | allocation log-concave sur la covariance d'innovation (`l4_alloc.py`, RAPPORT du 16) |
| A5 | « convex certificate of replan feasibility » | [À CONSOLIDER] | lemme 1 P25 ; couverture 13 %, H2 violée (Prop. 3) : le corps doit dire « conservative ». Avec $\hat\delta_T$ : exact seulement si $\hat\delta_T$ est dans la borne (Théoricien, cycle 1) |
| A6 | 350/350, 99,3 % ; 230/230 | [VÉRIFIÉ] | `stats_k.py`, v1.3 [5] ; « at nominal thrust » ajouté (honnêteté : aucune dispersion de poussée dans ces campagnes) |
| A7 | +23,6 kg, 10,7 % | [VÉRIFIÉ] | confirmatoire 730–789 ; IC [22,8 ; 24,4] dans le corps |
| A8 | 2 % → 0/30 | [VÉRIFIÉ : recalcul `chk_stats.py vert`, cycle 1] | exploratoire, graines 1000–1029 ; 30 crashs ; McNemar exact $p = 2\cdot 0{,}5^{30}$ |
| A9 | 26/30 à 0,5 % ; 9/30 à 1 % ; 0/30 à 2 % | [VÉRIFIÉ : `chk2.py`, CHECKS_C2 K5] | **exploratoire** ; 0,5 et 1 % sur 1030–1059, 2 % sur 1000–1029 (autres graines : à dire dans le corps) ; seuil à 50 % ≈ 0,8 % (interpolation) ; sans filet ≈ 0,6 %. Le filet sauve 7/10 de ses déclenchements à 0,5 % : à déclarer |
| A10 | **MAJ 04:30 : 30/30 à 2 %, +4,0 kg [+2,4 ; +5,6], h_min min 10,2 m** (R3 + R3b, recalculé par moi) ; ancien : 10/10, +4,5 kg | [VÉRIFIÉ : CHECKS_C2 K6, R3] | **exploratoire, n = 10**, dont 1000–1004 = graines de développement du cycle 1 ; IC 90 % [+1,1 ; +7,8] kg ; h_min min 13,1 m (la marge au sol baisse : à dire dans le corps). La phrase « restored 10 of 10 » est fragile : CP 90 % inf 79 % seulement |
| A11 | 25/30 dont 17 par le filet (estimée dans la borne de planification) | [VÉRIFIÉ : CHECKS_C2 K6, R1] | +14,7 kg [+10,4 ; +19,0] ; mécanisme « converges after the slack is spent » [VÉRIFIÉ : CHK_FEAS de l'Ingénieur (faisable depuis l'allumage) + dh_plan] ; avec $\hat\delta_T$ connu dès l'allumage (oracle) : 26/27, 3 filets, 1 crash dû au repli (b) du garde-fou, +11,6 kg (partiel, R4′) — non cité, car c'est un oracle |
| A12 | « Apollo 14 … 0.8 % » | [VÉRIFIÉ par la Veille, pas par moi] | Avvenire & Wood 1972, Tab. 3 et §2 : sur-poussée de +0,7 à +0,9 % en régime établi. C'est un écart de SIGNE opposé à notre déficit : il faut écrire « deviated », pas « fell short » |
| — | « without deficit the estimator costs nothing » | retiré pour la longueur | R2 : +0,01 kg [−0,20 ; +0,22], 30/30, 0 discordance [VÉRIFIÉ] ; à mettre dans le corps |

## Objections que l'abstract doit pouvoir encaisser

1. **Deux configurations.** Le 350/350 est celui de A ; le remède et le garde-fou sont ceux de A′. Un relecteur lira « 350/350 » comme la fiabilité du système décrit. Phrase minimale : « at nominal thrust » (fait). Mieux, avant le 25 : un confirmatoire de A′ avec une dispersion de poussée **dans** le tirage (y compris des sur-poussées, $\delta_T<0$), et le 350/350 de A cité comme référence. Voir RAPPORT.md §3.
2. **« seen by the accelerometer »** : vrai dans la simulation (dimu = 1, biais accéléromètre $\sigma$ = 3e-4 m/s², `mc_final_vert2.py` l. 31). Avec un accéléromètre de classe tactique (≈ 1 mg), l'erreur d'estimée serait de l'ordre de plusieurs % (calcul §4 de RAPPORT.md) : le corps doit dire quel accéléromètre et comment son biais est calé (vol balistique avant l'allumage).
3. **« Released between replans »** puis « not available on demand » : pas contradictoire, mais il faut que le corps l'explique (libération programmée en fin de freinage, pas en réponse à un déficit).

---

## Version française courte pour Aug (≈ 150 mots)

**Guidage convexe séquentiel des orbites de libration Saturne–Encelade au terrain polaire sud, avec filtre de navigation dans la boucle et estimation de la poussée en vol.**

- **Chaîne** : problèmes convexes successifs (désorbitation par homotopie, freinage par convexification successive à une itération par replanification, phase verticale) pour un atterrisseur de 3 t à un moteur de 500 N (T/W 1,47), avec un EKF à 12 états dans la boucle.
- **Garde-fou** : chaque commande exécutée est contrôlée (relaxation exacte ; 2 plans sur 660 re-résolus).
- **Réserve de poussée** : elle adapte Ridderhof et Tsiotras, et Leung et Kolmanovsky, à la replanification.
- **MC pré-enregistrés à poussée nominale** :
  - 350/350 depuis la NRHO L2 (≥ 99,3 % à 90 %) ;
  - 230/230 depuis le halo L1 ;
  - Klumpp : +23,6 kg.
- **Exploratoire, déficit de poussée non modélisé** :
  - 26/30 à 0,5 %, 9/30 à 1 %, 0/30 à 2 % ;
  - avec la commande compensée par l'estimée de l'accéléromètre (qui dépense la réserve) : 30/30 à 2 %, +4,0 kg, mais h_min min 10,2 m ;
  - avec l'estimée mise dans la borne de planification : 25/30 seulement, dont 17 par le filet.
