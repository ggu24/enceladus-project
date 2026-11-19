# Ébauche d'abstract IAC 2027, v1.5 (Reviewer, nuit du 19 nov. 2026, cycle 3, 05:10–05:25 CET)

*Réécrit à partir de `cycle2/reviewer/ABSTRACT_IAC_v1_4.md` (331 mots). Le texte anglais fait 299 mots (`wc -w`, titre exclu).*

**Diff v1.4 → v1.5 :**
- (a) le remède décrit est A″ (borne $\min(1-\beta_j,1-\hat\delta_T)$ et commande compensée) ; `dhat=1` et A′ sortent de l'abstract et vont dans le corps ;
- (b) le seuil sans remède est dit « about 0.6 % (0.8 % with the fallback) ». Le seuil à 50 % mesuré ce soir sur des graines neuves est plus bas (≈ 0,7 %, CHECKS_C3 K4), ce qui ne change pas la phrase ;
- (c) Apollo 14 sert d'**ordre de grandeur**, pas de signe : le moteur était en sur-poussée, et la sur-poussée de 1 % est bénigne (K4) ;
- (d) le « 2 of 660 plans » est retiré : il n'est pas vrai de la configuration du 350/350 ;
- (e) les chiffres A″ sont **exploratoires**. Ceux du confirmatoire restent entre crochets [X].

Notation : $\delta_T$ est le déficit relatif de poussée et $\hat\delta_T$ son estimée. L'anglais écrit « thrust deficit » sans symbole.

---

**Sequential convex guidance from Saturn–Enceladus libration-point orbits to the South Polar Terrain, with a navigation filter in the loop and in-flight thrust estimation**

We present a chain of sequential convex problems from Saturn–Enceladus libration-point orbits to the South Polar Terrain in the circular restricted three-body problem: a homotopy-targeted deorbit burn, a braking phase solved by successive convexification with one iteration per replan, and a vertical terminal phase, for a 3 t lander with one 500 N engine (thrust-to-weight ratio 1.47). A 12-state extended Kalman filter with a map-tie bias runs in the loop, and every executed command is checked for exactness of the thrust relaxation. Adapting the stochastic throttle margins of Ridderhof and Tsiotras to replanning, a thrust reserve sized from the filter's update statistics is released between replans, with a conservative convex certificate of replan feasibility. At nominal thrust, pre-registered Monte Carlo campaigns met the primary criterion (soft contact, 10 m clearance, within 100 m of the target) in 350 of 350 runs from an L2 near-rectilinear halo orbit (Clopper–Pearson lower bound 99.3 %, 90 % confidence) and 230 of 230 from an L1 halo orbit; an Apollo-type explicit law used 23.6 kg (10.7 %) more propellant on 60 paired seeds. An unmodelled thrust deficit is the main weakness: in exploratory runs, the planned braking tolerates about 0.6 % (0.8 % with the fallback), the size of the in-flight deviation of the Apollo 14 descent engine, because the reserve is scheduled rather than available on demand. We estimate the deficit from the accelerometer, compensate the command, and cap the planning bound by the smaller of the reserve and the estimate, keeping the certificate valid with a reduced reserve. In exploratory runs, this landed **30 of 30** at a 2 % deficit and **28 of 28** at 0.8 % (clearance ≥ **24 m**), at no measurable cost without deficit; a pre-registered campaign with a two-sided thrust dispersion of ±2 % gave [X] of [X].

---

## Chiffres : statut (arrêtés à 05:20, `CHECKS_C3.txt` K5)

| # | Phrase | Tag | Preuve / objection |
|---|---|---|---|
| B1 | chaîne, EKF, ς contrôlé | [VÉRIFIÉ] | v1.4 A1. Le garde-fou est dans la configuration A″, **pas** dans celle du 350/350 : « every executed command is checked » décrit le système proposé. À dire dans le corps (Objection 1 de v1.4) |
| B2 | Ridderhof & Tsiotras ; « conservative certificate » | [PUBLIABLE] | NOUVEAUTE_v2.md §3. Couverture du certificat : ≈ 39 % des sauts à δ = 0 et ≈ 24 % à 2 % (prévision du Théoricien, à vérifier sur son CERT_L2) : « conservative » est obligatoire |
| B3 | 350/350, 99,3 %, 230/230, +23,6 kg | [VÉRIFIÉ] | v1.4 A6–A7 |
| B4 | « about 0.6 % (0.8 % with the fallback) » | [À CONSOLIDER] | cycle 2, 1030–1059. Ce soir, sur 2060–2089 : 9/30 à 0,8 %, avec filet 30/30 (K4). Le seuil à 50 % est plutôt ≈ 0,7 % ; la phrase reste vraie à « about » près. Exploratoire |
| B5 | « the size of the in-flight deviation of the Apollo 14 descent engine » | [PUBLIABLE] avec ce libellé | Avvenire & Wood 1972 (Veille, cycle 2) : +0,8 % en **sur**-poussée. Ce soir, −1 % donne 30/30 sans filet (K4), ce qui donne raison au libellé « size », et non « deficit » |
| B6 | « 30 of 30 … minimum clearance 24 m … 0.0 kg » | [À CONSOLIDER] | **Exploratoire**, 2000–2029, n = 30 (K5). A″ : 0 crash, 1 filet (2000), h_min min 24,4 m ; coût du déficit +3,78 kg [+2,88 ; +4,68] ; P3 − P4 = −0,015 kg [−0,10 ; +0,07] (« no measurable cost »). Contre `dhat=1` sur les mêmes graines : 2 échecs h_min < 10 m (7,9 et 8,85 m), mais ce bras diffère aussi par le filtre et le repli (b) (REVIEW I1) |
| B7 | « two-sided dispersion ±2 % … [X] of [X] » | [X] | Confirmatoire du 21 (MANQUES v1.5 §4). **À retirer** si la campagne n'est pas faite |
| — | retiré | — | `dhat=1` (h_min 7,9 m), A′ (résultat négatif) et la phrase « 2 of 660 plans » vont dans le corps |

**Objections que l'abstract doit encaisser :**
1. « estimate the deficit from the accelerometer » : seul un biais de 3e-4 m/s² (≈ 30 µg) est testé. Le corps doit donner la classe d'IMU et le balayage de $e_u$ (MANQUES v1.5, rang 1).
2. « 30 of 30 at 2 % » est exploratoire, n = 30, CP90 inf 92,6 %. Il ne devient une phrase de fiabilité qu'avec le confirmatoire.
3. « keeps the certificate valid with a reduced reserve » : c'est le lemme du cycle 2 ($\beta_{\text{eff}}$). Il est [À CONSOLIDER] (algèbre relue, pas refaite).

---

## Version française courte pour Aug (≈ 140 mots)

**Guidage convexe séquentiel des orbites de libration Saturne–Encelade au terrain polaire sud, avec filtre de navigation dans la boucle et estimation de la poussée en vol.**

- **Chaîne convexe** : désorbitation par homotopie, freinage par convexification successive (une itération par replanification), phase verticale.
- **Véhicule** : atterrisseur de 3 t, un moteur de 500 N, T/W 1,47.
- **Navigation et commande** : un EKF à 12 états dans la boucle ; chaque commande exécutée est contrôlée (relaxation exacte).
- **Réserve de poussée** : elle adapte Ridderhof et Tsiotras à la replanification, avec un certificat convexe conservateur.
- **MC pré-enregistrés, à poussée nominale** : 350/350 depuis la NRHO L2 (≥ 99,3 % à 90 %), 230/230 depuis le halo L1 ; la loi de Klumpp consomme +23,6 kg.
- **Faiblesse** : un déficit de poussée non modélisé de plus d'environ 0,6 % fait échouer la chaîne, parce que la réserve est programmée. Cet ordre de grandeur est celui de l'écart en vol d'Apollo 14.
- **Remède** : estimer le déficit par l'accéléromètre, compenser la commande, et borner le plan au minimum de la réserve et de l'estimée.
- **Résultats exploratoires** : 30/30 à 2 % (h_min ≥ 24 m, +3,8 kg), coût nul mesurable sans déficit.
- **Confirmatoire bilatéral à ±2 %** : [X].


**MAJ 05:40 (critique croisée)** : P5 intégré (A″ à 0,8 % : 28/28, +1,06 kg [+0,67 ; +1,45], h_min min 24,7 m, STATS_A2P_P5_partiel_0527.txt de l'Ingénieur, partiel). Le « +3,8 kg à 2 % » est retiré du texte pour la longueur et reste dans le corps. Le certificat (97,5/94,5/72,7 % des sauts aux nœuds 28–38) va dans le corps : « conservative » dans l'abstract est donc justifié (aucun saut certifié avant le nœud 28). SLIM (σ ΔA ≈ 1,67 %, Ueda 2025, Tab. 7, d'après la Veille) justifie ±2 % comme dispersion de conception ; il n'est pas cité dans l'abstract, faute de place.
