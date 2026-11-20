# Abstract IAC v1.7 (Reviewer, 20 nov. 2026, cycle 3). Les chiffres sont exploratoires jusqu'au confirmatoire du 21 ; les crochets [ ] sont à remplir après.

## EN
**Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**

We present an orbit-to-ground guidance chain for a 3-t lander. The lander descends from the Boone libration-point orbits to the south polar terrain of Enceladus, in the Saturn–Enceladus restricted three-body problem.

Successive convexification re-solves a fixed-horizon braking problem at each navigation update. A 12-state extended Kalman filter, with map-bias states and terrain-relative navigation, closes the loop.

A reserve on thrust authority protects re-plans. A conservative per-replan sufficient check covers about 94 % of late re-plans without deficit and 70 % at a 2 % deficit, over 30 paired runs. This coverage is empirical and marginal, not conditional. Keeping authority in reserve follows the robust-resolvability work of Carson and Açıkmeşe.

Without compensation, braking tolerates only 0.6–0.7 % of unmodelled thrust deficit. An accelerometer-based thrust-efficiency estimate enters the authority bound min(1−β_j, 1−δ̂)T_max and the commanded thrust. In paired runs at a 2 % deficit, this bound alone raises the minimum altitude by about 10 m; without a deficit, it costs under 0.1 kg. Over-thrust of 1–2 % is benign.

Performance depends on the inertial measurement unit (IMU). The chain tolerates a 100 µg (1σ) accelerometer bias if the filter models it consistently. A bias tied to the thrust axis can break it instead: at 300 µg, 4 of 20 runs succeed, against 18 of 20 when the same bias is fixed in the navigation frame. We therefore state an IMU requirement, related to Apollo-style pre-ignition calibration.

A pre-registered Monte Carlo campaign assesses the chain: [390] NRHO-L2 and [230] halo runs, deficit stratified over [−2, +2] %, with a paired uncompensated arm. Reliability is a one-sided Clopper–Pearson bound: [≥ 99 %].

## FR
**Guidage convexe séquentiel des orbites de libration au pôle Sud d'Encelade, navigation dans la boucle et compensation du déficit de poussée**

Nous présentons une chaîne de guidage de l'orbite au sol pour un atterrisseur de 3 t. Il descend des orbites de libration de Boone au terrain polaire sud d'Encelade, dans le problème restreint à trois corps Saturne–Encelade.

Une convexification successive re-résout à chaque mise à jour de navigation un problème de freinage à horizon fixe. Un filtre de Kalman étendu à 12 états, avec des états de biais de carte et une navigation relative au terrain, ferme la boucle.

Une réserve d'autorité de poussée protège les replanifications. Un test suffisant et conservateur, appliqué à chaque replanification, couvre environ 94 % des replanifications tardives sans déficit et 70 % à 2 % de déficit, sur 30 tirages appariés. Cette couverture est empirique et marginale, pas conditionnelle. L'idée de garder de l'autorité en réserve suit les travaux de Carson et Açıkmeşe sur la résolvabilité robuste.

Sans compensation, le freinage ne tolère que 0,6–0,7 % de déficit de poussée non modélisé. Une estimée de l'efficacité de poussée, tirée de l'accéléromètre, entre dans la borne d'autorité min(1−β_j, 1−δ̂)T_max et dans la poussée commandée. Sur des tirages appariés à 2 % de déficit, cette borne seule relève l'altitude minimale d'environ 10 m ; sans déficit, elle coûte moins de 0,1 kg. Une sur-poussée de 1 à 2 % est bénigne.

La performance dépend de la centrale inertielle (IMU). La chaîne tolère un biais d'accéléromètre de 100 µg (1σ) si le filtre le modélise de façon cohérente. Un biais lié à l'axe de poussée peut au contraire la casser : à 300 µg, 4 tirages sur 20 réussissent, contre 18 sur 20 quand le même biais est fixe dans le repère de navigation. Nous en tirons une exigence sur l'IMU, liée à la calibration avant allumage pratiquée sur Apollo.

Une campagne Monte Carlo pré-enregistrée évalue la chaîne : [390] tirages en NRHO L2 et [230] en halo, déficit stratifié sur [−2 ; +2] %, avec un bras non compensé apparié. La fiabilité est donnée par une borne de Clopper–Pearson unilatérale : [≥ 99 %].
