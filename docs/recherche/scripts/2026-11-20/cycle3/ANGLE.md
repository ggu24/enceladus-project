# Angle du cycle 3 — nuit du 20 nov. 2026 (écrit à 04:55 Paris, avant les agents)

Approfondissement du cycle 2. Meilleur point ouvert : un biais d'accéléromètre lié au véhicule casse A″ (S4 : 4/20 à 300 µg malgré un prior cohérent) ; hypothèse : l'EKF modélise le biais fixe dans le repère du site (H10), ou le transitoire d'apprentissage est trop long (H9).
**Angle** : « Le biais lié au véhicule : causalité, remède, et ce qu'on peut écrire. »
1. Test causal (Expérimentateur) : S4 rejoué avec le même biais de 300 µg mais FIXE dans le repère du site (orienté selon la poussée au nœud 8), graines 2000–2019 ; si ≥ 15/20 → H10 est la cause ; sinon H9.
2. Remède (Ingénieur) : prototype d'EKF avec 3 états de biais dans le repère du véhicule (ou de la poussée), propagés avec l'attitude, option nouvelle ; défaut identique ; test sur S4 (300 µg, 2000–2009) et S1 (100 µg, 2010–2019).
3. Strate de stress exploratoire (Expérimentateur, après 1) : A″, δ ∈ [0,5 ; 2] % tiré, e_u ~ N(0,(100 µg)²) le long de la poussée, prior 100 µg, graines 2300–2329.
4. Théoricien : lemme 0′ v2 propre (H8–H10) et sous-section P25 v3 avec les chiffres sur 30 graines ; prévisions hachées de 1–3 AVANT 05:05.
5. Reviewer : abstract v1.7, manques du papier v1.7, audit et recalcul indépendant.
6. Veille : 2 papiers lus en entier sur la modélisation/estimation du biais d'IMU en descente propulsée (repère corps vs inertiel, calibration avant allumage), absents du registre.
**Critère** : (a) test causal tiré et conclusion H9/H10 ; (b) remède prototypé, défaut identique, résultat sur ≥ 10 graines S4 ; (c) strate de stress ≥ 20 graines ; (d) P25 v3 ; (e) ≥ 2 papiers lus en entier.
Heure limite des rapports : 05:50 Paris. Critique croisée : 05:50–06:15.
