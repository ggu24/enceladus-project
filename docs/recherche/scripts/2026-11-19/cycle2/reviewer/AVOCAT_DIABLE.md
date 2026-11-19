## Avocat du diable sur A′ (Reviewer, cycle 2, 04:00–04:10)

Notation : $\delta_T$ = déficit de poussée (option `dthr`), $\hat\delta_T$ son estimée, $\varepsilon=\delta_T-\hat\delta_T$, $e_u$ = erreur de biais d'accéléromètre projetée sur la poussée (symbole du Théoricien, `theoricien/DIM_DHAT.md` §1), $\bar a\approx0{,}17$ m/s² = accélération de poussée sur l'arc saturé.

### D1. L'estimation par l'accéléromètre est-elle réaliste ?

L'observation du code est $y_k=1-\langle a_{\rm mes}-\hat b,u_k\rangle/\lVert u_k\rVert^2=\delta_T-e_u/\lVert u_k\rVert-\ldots$ (`ingenieur/aprime.diff`, `dh_update` ; DIM_DHAT §1, que j'ai relu sur le code).

1. **Biais d'accéléromètre : c'est lui qui fixe la précision, et il est optimiste dans la simulation.** L'erreur d'estimée vaut $e_u/\bar a$. Mon calcul (04:00, `python3`, $T=0{,}97\times500$ N, $m$ = 3000 → 2780 kg) :

   | biais résiduel le long de la poussée | erreur sur $\hat\delta_T$ |
   |---|---|
   | 10 µg | 0,06 % |
   | 31 µg (= `sb` = 3e-4 m/s², a priori du code, l. 31, tag [SUPPOSÉ] dans le code) | 0,17–0,19 % |
   | 100 µg | 0,56–0,61 % (= $\delta_{\max}$ ≈ 0,6 % du Théoricien) |
   | 300 µg | 1,7–1,8 % |
   | 1 mg (classe tactique) | 5,6–6,1 % |

   Le code tire le biais vrai à 31 µg (1σ), et l'EKF le ramène à $\lvert e_u\rvert\sim1{,}3\cdot10^{-4}$ m/s² ≈ 13 µg (DIM_DHAT §1, n = 5). Le remède n'est donc démontré que pour un accéléromètre de classe navigation dont le biais est connu à ~10–30 µg le long de la poussée. Un relecteur demandera trois choses :
   - le capteur visé ;
   - comment le biais est calé. La réponse réaliste est **en vol balistique avant l'allumage** : la force spécifique y est nulle à la pression de radiation près, donc l'accéléromètre lit son biais [SUPPOSÉ : argument standard, non chiffré ici] ;
   - le décalage de biais sous vibration moteur (rectification), que le calage balistique ne voit pas [SUPPOSÉ : ordre de grandeur non sourcé ce soir].

   À écrire dans le papier : « remedy valid if the along-thrust accelerometer bias is known to ≲ 100 µg ».
2. **Couplage avec l'EKF.** L'analyse du Théoricien me convainc : pas de double comptage tant que $\hat\delta_T$ reste hors de l'EKF et que `dimu=1` (DIM_DHAT §4) [VÉRIFIÉ : algèbre relue, pas refaite numériquement]. Mais :
   - (i) $\varepsilon$ est corrélé à 0,95 avec $e_u$, donc il ne se moyenne pas : c'est un biais par tirage, pas un bruit ;
   - (ii) si l'on voulait faire mieux en ajoutant un état $\delta_T$ à l'EKF, $\delta_T$ et la composante de $b_a$ le long de $u$ ne seraient **pas séparables** sur l'arc saturé (direction de poussée quasi fixe). Seule la variation de manette ou d'attitude les sépare : la fin de freinage ou la désorbitation ;
   - (iii) la simulation donne à l'EKF la **masse vraie** (`mc_final_vert2.py` l. 346, « masse connue »). En réalité, l'accéléromètre mesure $T/m$ : une erreur de masse et un déficit de poussée sont confondus. Pour le guidage, c'est sans gravité (c'est l'accélération disponible qui compte), mais la consommation prédite est fausse ;
   - (iv) le bruit de l'observation de $\hat\delta_T$ est tiré d'un flux indépendant de celui de l'EKF (même capteur en réalité) : légèrement pessimiste, sans conséquence (DIM_DHAT §4).
3. **Poussée non alignée.** L'estimateur projette sur la direction commandée. Un désalignement $\theta$ ne biaise $\hat\delta_T$ que de $1-\cos\theta$ : 1,5e-6 à 0,1°, 3,8e-5 à 0,5°, négligeable. Il crée en revanche une accélération latérale non modélisée par le guidage : 2,9e-4 m/s² à 0,1°, **1,5e-3 m/s² à 0,5°**, soit 10 fois le biais résiduel. L'accéléromètre la voit (`dimu=1`), donc la navigation reste juste. Le guidage la subit comme une dérive entre replanifications : 4 nœuds × 45 s ≈ 0,26 m/s et ≈ 24 m latéraux par intervalle à 0,5° [VÉRIFIÉ : calcul ; effet en boucle fermée SUPPOSÉ absorbé par la replanification, non testé]. Le désalignement ne coûte presque rien en autorité, mais un estimateur scalaire ne le voit pas. L'estimation standard est vectorielle : facteur d'échelle plus deux angles.
4. **Autres réalismes.**
   - Une dispersion de poussée réelle est bilatérale. La borne $[0\ ;0{,}2]$ ignore les sur-poussées et redresse le bruit à $\delta_T=0$ (+2e-4, bénin ; DIM_DHAT §2).
   - Le déficit peut dépendre de la manette. $\hat\delta_T$ appris à pleine poussée est gelé en phase terminale à ~0,63 $T_{\max}$.
   - La latence est le vrai défaut (D2) : le gain de 0,5 par nœud de 45 s met 4 nœuds à converger. Or la seule marge du plan nominal est l'arc balistique des nœuds 3–8 (CHK_FEAS.txt de l'Ingénieur).

### D2. Ce que les tirages de ce cycle disent de A′ (recalcul indépendant, `chk2.py`)

- **R1** (A′, $\delta_T$ = 2 %, 1000–1029) : 25/30 au critère principal. C'est exactement le seuil de l'ANGLE (≥ 25/30), mais :
  - le **filet s'est déclenché dans 17/30 tirages**, dont 12 réussis. Sans filet, 13/13 sont réussis ;
  - 4 crashs ;
  - ergols **+14,7 kg [+10,4 ; +19,0]** contre VERT_iv apparié ;
  - $\nu>10^{-4}$ dès le nœud 8 sur 25/30.

  Les prévisions étaient : Théoricien 29/30, filet 0/30 [0–2], +3,5 kg ; Ingénieur 28/30, filet ≤ 3, +4,5 kg [+3 ; +6]. Elles sont **fausses sur le mécanisme** (filet) et sur le coût. Le critère n'est atteint que grâce au filet.
- **R2** (A′, $\delta_T$ = 0) : 30/30, 0 discordance, +0,01 kg [−0,20 ; +0,22]. Ce n'est pas un problème.
- **R3** (`dhat=1`, 1000–1009) : 10/10, 1 filet, +4,5 kg [+1,1 ; +7,8], h_min min 13,1 m.
- **R4′** (A′ avec $\hat\delta_T$ initialisé à la valeur vraie, oracle ; partiel) : 21/21, 1 filet, +9,8 kg [+7,8 ; +11,9], h_min médian 48 m. **Connu dès l'allumage, $\hat\delta_T$ dans la borne marche** : le défaut de A′ est la latence.
- **Comparaison clé, sur les mêmes graines 1000–1004** :
  - la commande compensée seule (`dhat=1`, cycle 1) fait **5/5** sans filet sauf 1000 ;
  - A′ fait 3/5 (1002 et 1003 échouent, 1004 passe par le filet).

  La version « exacte au sens de P25 » est **moins bonne** que la version qui dépense la réserve. Explication : A′ garde la réserve $\beta_j$ intacte par rapport à une autorité réduite et apprend $\delta_T$ trop tard pour utiliser l'arc balistique (REVIEW_PLANS_C2 C1). `dhat=1` paie le déficit avec la réserve, toujours disponible en fin de freinage.
- **Conséquence** : la phrase de l'abstract « feeding the estimate into the planning bound restored [X] of 30 » doit changer de sujet. Les variantes à tester sont :
  - A″, borne réelle $\min(1-\beta_j,1-\hat\delta_T)\,T_{\max}$ : la réserve absorbe le déficit, et P25 s'applique avec la réserve réduite $\max(\beta_j-\hat\delta_T,0)$ ;
  - ou un $\hat\delta_T$ calé dès la désorbitation (R4′ de l'Ingénieur, mais avec une erreur réaliste, pas la valeur vraie).

### D3. Un relecteur accepterait-il « 350/350 à poussée nominale » plus un confirmatoire de A′ ?

**Non, pas en l'état. Oui, avec trois conditions.**

1. **Le 350/350 n'est pas celui du système décrit.** Il a été obtenu sans garde-fou, sans $\hat\delta_T$ et sans dispersion de poussée. Un relecteur JGCD tient une dispersion de la poussée et de l'$I_{sp}$ pour standard dans un MC de descente propulsée [SUPPOSÉ : pratique courante des MC de type MSL ou Apollo, non sourcée ce soir ; la Veille peut le sourcer]. Or nous avons nous-mêmes montré qu'un déficit de 0,5 % suffit à déclencher le filet dans 10/30 tirages. « 350/350 » sans dispersion de poussée sera lu comme un résultat de laboratoire.
2. **A′ tel qu'il est ne mérite pas de confirmatoire.** 17/30 tirages passent par le filet et la solution coûte 14,7 kg. Un confirmatoire de A′ fixerait par pré-enregistrement une solution déjà dominée par `dhat=1` sur les graines communes. Il faut d'abord choisir le remède (A″ ou une calibration à la désorbitation) sur des graines exploratoires (1090–1099, puis une nuit de plus). Le confirmatoire ne vient qu'ensuite.
3. **Forme acceptable** pour le papier :
   - (a) le 350/350 de A cité comme « fiabilité à poussée nominale, navigation et terrain dispersés » ;
   - (b) un confirmatoire de la configuration finale (garde-fou + remède) d'**au moins 230 tirages** sur 1100+, avec $\delta_T$ **tiré dans la dispersion**, par exemple uniforme sur $[-2\ ;+2]$ %, bilatérale, avec en plus deux points de stress à 2 % et 3 %. Avec 0 échec sur 230, la borne CP unilatérale à 90 % vaut 99,0 % ; sur 60, 96,2 % ; sur 100, 97,7 % [VÉRIFIÉ : $0{,}1^{1/n}$]. Au rythme mesuré ce soir (≈ 15–33 s par tirage), 230 tirages tiennent en une nuit sur deux cœurs ;
   - (c) le taux de filet déclaré comme co-critère. Une réussite « par le filet » à 300 m n'est pas la même chose qu'un freinage réussi, et le relecteur le demandera après avoir vu ces chiffres ;
   - (d) l'équivalence de la configuration finale à $\delta_T=0$ avec A, montrée sur des graines appariées (R2 la montre déjà en exploratoire : 0 discordance et ≈ +0,1 kg).

   Sans (b), le papier doit présenter la sensibilité à la poussée comme une **limite**, avec le seuil mesuré. Le remède devient alors une perspective, non une contribution.


*Mise à jour 04:16 : R4′ à 27/30 = 26/27, 3 filets, 1 crash (graine 1021) causé par le repli (b) du garde-fou (rejouée avec `guard=0`, elle réussit : CHECKS_C2 K7) ; +11,6 kg [+8,5 ; +14,7]. Les chiffres « 21/21, +9,8 kg » ci-dessus sont ceux de 04:13.*
