# Abstract IAC v1.6 (Reviewer, 20 nov. 2026, cycle 2) — les chiffres sont EXPLORATOIRES tant que le confirmatoire du 21 n'est pas fait

## EN (≈ 290 words)

**Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**

We present an orbit-to-ground guidance chain for a 3-t lander reaching Enceladus' south polar terrain from the Boone libration-point orbits, modelled in the Saturn–Enceladus restricted three-body problem. Successive convexification re-solves a fixed-horizon braking problem at each navigation update, inside a closed loop driven by a 12-state extended Kalman filter with map-bias states and terminal-range navigation.

Re-plans are protected by a reserve on thrust authority. A per-replan sufficient check tells when a navigation jump leaves the next problem feasible. This check is conservative, and its coverage is empirical and marginal over the pre-registered dispersions; it is not a conditional guarantee. The idea of keeping authority in reserve follows the robust-resolvability line of work of Carson and Açıkmeşe.

Without compensation, the planned braking tolerates only about 0.6–0.7 % of unmodelled thrust deficit. A thrust-efficiency estimate, computed from the accelerometer, enters the authority bound min(1−β_j, 1−δ̂)T_max and the commanded thrust. In paired exploratory runs, this bound alone raises the minimum altitude by about 10 m at a 2 % deficit, and adds less than 0.1 kg of propellant without a deficit. A 1–2 % over-thrust is benign under a consistent mass-flow model.

These results require an IMU whose residual bias is consistent with the filter. With a 100 µg (1σ) class modelled on both sides, 30/30 landings succeed with and without compensation. A residual bias of 3σ or more beyond the filter prior is not covered.

A pre-registered Monte Carlo campaign (390 NRHO-L2 and 230 halo runs, deficit drawn in [−2, +2] %, paired uncompensated arm) assesses the full chain. The criterion is touchdown within 100 m of the map target with a minimum altitude above 10 m, and reliability is stated as a one-sided Clopper–Pearson bound.

## FR (≈ 290 mots)

**Guidage convexe séquentiel des orbites de libration au pôle Sud d'Encelade, navigation dans la boucle et compensation du déficit de poussée**

Nous présentons une chaîne de guidage de l'orbite au sol pour un atterrisseur de 3 t qui gagne le terrain polaire sud d'Encelade depuis les orbites de libration de Boone. Le cadre est le problème restreint à trois corps Saturne–Encelade. Une convexification successive re-résout à chaque mise à jour de navigation un problème de freinage à horizon fixe. La boucle est fermée par un filtre de Kalman étendu à 12 états, qui inclut les biais de carte et la navigation par corrélation de terrain.

Les replanifications sont protégées par une réserve d'autorité de poussée. Un test suffisant, appliqué à chaque replanification, indique quand un saut de navigation laisse le problème suivant réalisable. Ce test est conservateur. Sa couverture est empirique et marginale sur les dispersions pré-enregistrées ; ce n'est pas une garantie conditionnelle. L'idée de garder de l'autorité en réserve suit la lignée de résolvabilité robuste de Carson et Açıkmeşe.

Sans compensation, le freinage planifié ne tolère qu'environ 0,6–0,7 % de déficit de poussée non modélisé. Une estimée de l'efficacité de poussée, tirée de l'accéléromètre, entre dans la borne d'autorité min(1−β_j, 1−δ̂)T_max et dans la poussée commandée. Sur des tirages appariés exploratoires, cette borne seule relève l'altitude minimale d'environ 10 m à 2 % de déficit, et coûte moins de 0,1 kg d'ergols sans déficit. Une sur-poussée de 1 à 2 % est bénigne avec un débit cohérent.

Ces résultats exigent une IMU dont le biais résiduel est cohérent avec le filtre. Avec une classe à 100 µg (1σ) modélisée des deux côtés, 30 atterrissages sur 30 réussissent, avec et sans compensation. Un biais résiduel au-delà de 3σ du prior du filtre n'est pas couvert.

Une campagne Monte Carlo pré-enregistrée (390 tirages en NRHO L2 et 230 en halo, déficit tiré dans [−2 ; +2] %, bras non compensé apparié) évalue la chaîne complète. Le critère est une pose à moins de 100 m de la cible sur la carte avec une altitude minimale supérieure à 10 m. La fiabilité est donnée par une borne de Clopper–Pearson unilatérale.
