# Abstract IAC 2027, v2.0 (Reviewer, 22 nov. 2026, cycle 3, ≈ 05:25 Paris)

Base : la v1.9 (`cycle2/reviewer/ABSTRACT_IAC_v1_9.md`). Les slots ⟨CONF⟩ sont remplis **mot pour mot** avec les variantes du gabarit v3 qui s'appliquent :
- S1 ;
- S2 « H1 acceptée » ;
- S3 « H1′ acceptée » ;
- S4 « significatif », avec la phrase de coût « no measurable propellant cost ».

Le centre de l'abstract est celui de la ligne « H1 et H1′ acceptées » du gabarit : la borne de fiabilité sous la portée déclarée, plus H2 du 21. Toutes les phrases « 99 % » portent la portée IMU.

Les chiffres viennent de `cycle3/reviewer/RESULTATS_v3.md`.

## Corrections de la critique du cycle 2, intégrées

1. **Cadence de replanification.** « re-solves … at each navigation update » devient « every fourth navigation update ». Il y a 10 replanifications par descente pour 40 nœuds (`TEMPS_CALCUL.txt`).
2. **TRN.** Ajout de « terrain-relative navigation from 30 km ».
3. **Antériorités.** La marge libérée est citée avec Leung & Kolmanovsky (leung2023tdo) en plus de Ridderhof & Tsiotras. L'estimation en vol de l'efficacité moteur est citée avec Green & Lindberg 2018.
4. **Contradiction « tolère 100 µg ».** La v1.9 disait que la chaîne tolère un biais de 100 µg, alors que la campagne 1 échouait justement par fuite de ce biais. La phrase devient conditionnelle : l'IMU est la portée, et non une tolérance démontrée de A″.
5. **Ajouts.** Configuration A, 350/350 à poussée nominale ; comparaison à la loi de Klumpp (+23,6 kg).
6. **Retrait.** « reliability rests on » (exact-penalty) n'apparaît pas dans l'abstract.
7. **Mots interdits.** Aucun : « first », « guarantee », « proves », « certif » ; « premier », « garanti », « prouve », « certifié » [VÉRIFIÉ : grep ci-dessous].

## EN (329 mots hors titre et hors ⟨H5⟩)

**Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**

We present an orbit-to-ground guidance chain for a 3-t, 500-N lander (thrust-to-weight ratio 1.47) descending from the Boone libration-point orbits of the Saturn–Enceladus restricted three-body problem to the south polar terrain. Successive convexification re-solves the braking problem every fourth navigation update. A 12-state extended Kalman filter closes the loop, with map-bias states and terrain-relative navigation from 30 km. At nominal thrust, 350/350 NRHO-L2 runs succeeded, and the chain used 23.6 kg less propellant than a classical Klumpp law on paired runs.

A thrust reserve protects re-plans, as in released and stochastic throttle margins (Leung and Kolmanovsky; Ridderhof and Tsiotras). Without compensation, braking tolerates only 0.55–0.7 % of unmodelled thrust deficit, because the deficit silently consumes this reserve. An accelerometer-based estimate of thrust efficiency (cf. Green and Lindberg) enters the authority bound and the commanded thrust.

An earlier compensated chain was tested in a pre-registered campaign that stopped for futility (99/102 runs; one-sided 90 % Clopper–Pearson lower bound 93.6 %). Against an uncompensated arm, failures still fell from 32 to 3 in 100 paired runs (exact McNemar p = 1.5 × 10⁻⁸). Post-hoc replays attributed the residual failures to accelerometer-bias leakage into the efficiency estimate. We therefore added one rule (chain A‴).

A second pre-registered Monte Carlo campaign assessed chain A‴, in which the thrust reserve of a replan is released when the convex subproblem needs virtual control, under a navigation-frame-fixed (stabilised-platform-like) 100 µg accelerometer bias and a thrust deficit stratified over [−2, +2] %. 390 of 390 NRHO-L2 runs met the landing criterion (one-sided 90 % Clopper–Pearson lower bound 99.41 %), meeting the pre-registered 99 % target. Halo runs gave 230/230 (lower bound 99.00 %), with the reserve profile allocated on the L2 nominal. Against the previous chain on 200 paired seeds, failures fell from 7 to 0 (exact McNemar p = 0.0078), and safety-net activations from 15 to 1, at no measurable propellant cost (+0.02 kg [−0.01; +0.06]). A bias fixed along the thrust axis (strapdown) is not covered.

⟨H5⟩ *(à insérer seulement si le mini-pilote `htrn=5` tombe dans le cas « restriction » de `PREVISIONS_HTRN5.md`)* : « Terrain-relative navigation starts at 30 km; a 5 km start degraded the chain in exploratory runs. »

## FR

**Guidage convexe séquentiel des orbites de libration au pôle Sud d'Encelade, navigation dans la boucle et compensation du déficit de poussée**

Nous présentons une chaîne de guidage de l'orbite au sol pour un atterrisseur de 3 t et 500 N (rapport poussée/poids de 1,47). Il descend des orbites de libration de Boone, dans le problème restreint à trois corps Saturne–Encelade, jusqu'au terrain polaire sud. Une convexification successive re-résout le problème de freinage toutes les quatre mises à jour de navigation. Un filtre de Kalman étendu à 12 états ferme la boucle, avec des états de biais de carte et une navigation relative au terrain dès 30 km. À poussée nominale, 350 tirages sur 350 réussissent en NRHO L2 ; sur des tirages appariés, la chaîne consomme 23,6 kg d'ergols de moins qu'une loi classique de Klumpp.

Une réserve de poussée protège les replanifications, comme les marges libérées et les marges de manette stochastiques (Leung et Kolmanovsky ; Ridderhof et Tsiotras). Sans compensation, le freinage ne tolère que 0,55 à 0,7 % de déficit de poussée non modélisé : le déficit consomme silencieusement cette réserve. Une estimée de l'efficacité de poussée tirée de l'accéléromètre (cf. Green et Lindberg) entre dans la borne d'autorité et dans la poussée commandée.

Une version antérieure de la chaîne compensée, évaluée dans une campagne pré-enregistrée, a été arrêtée pour futilité : 99 tirages réussis sur 102, borne de Clopper–Pearson unilatérale à 90 % de 93,6 %. Face à un bras non compensé, les échecs passaient néanmoins de 32 à 3 sur 100 tirages appariés (McNemar exact p = 1,5 × 10⁻⁸). Des rejeux post hoc attribuent les échecs restants à la fuite du biais d'accéléromètre dans l'estimée d'efficacité. Nous avons donc ajouté une règle (chaîne A‴).

Une seconde campagne Monte Carlo pré-enregistrée évalue cette chaîne A‴, qui libère la réserve de poussée d'une replanification quand le sous-problème convexe a besoin de commande virtuelle. Les conditions sont un biais d'accéléromètre de 100 µg fixe dans le repère de navigation (comme sur une plateforme stabilisée) et un déficit de poussée stratifié sur [−2 ; +2] %.
- 390 tirages sur 390 en NRHO L2 satisfont le critère d'atterrissage, avec une borne de Clopper–Pearson unilatérale à 90 % de 99,41 % : l'objectif pré-enregistré de 99 % est atteint.
- En halo, 230/230 (borne 99,00 %), avec le profil de réserve alloué sur le nominal L2.
- Face à la chaîne précédente sur 200 tirages appariés, les échecs passent de 7 à 0 (McNemar exact p = 0,0078) et les déclenchements du filet de 15 à 1, sans coût mesurable en ergols (+0,02 kg [−0,01 ; +0,06]).

Un biais fixe le long de l'axe de poussée (IMU liée au boîtier) n'est pas couvert.

## Notes de remplissage

- La campagne du 21 est désignée par « earlier » / « antérieure » (règle des mots interdits).
- **Phrase S4.** La phrase « safety-net activations from 15 to 1 » compte seulement les filets d'A‴ sur les graines appariées 3100–3299 : une graine, 3277. Sur les 390 tirages, A‴ en compte 2.
- **Longueur.** La version EN fait 329 mots. Si la limite IAC est de 300 mots, couper d'abord la phrase Klumpp, puis la cadence de replanification.
