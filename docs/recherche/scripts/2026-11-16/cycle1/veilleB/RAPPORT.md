# Veille B, cycle 1, nuit du 16 nov. 2026 : rapport

Fenêtre de travail : 02:15 à environ 02:35, heure de Paris (limite 03:15). Seuls arXiv, NTRS et HAL passent par le proxy ; MERL, Wiley/AGU, SPJ/SciOpen, J-STAGE, MDPI, IAF, ESA et SpaceOps sont refusés (403 de politique).

## (1) Résumé en 5 lignes

1. **hanson2010mctp** (la version NASA ouverte de « hanson2012mc », lue presque en entier) : avec 80 graines, « $\ge 95\,\%$ observés » ne démontre pas 95 %. Démontrer 95 % avec un risque consommateur de 10 % n'autorise qu'**un seul échec** sur 80. Et 76/80 (95,0 %) donne une borne de Wilson de **87,8 %, sous le seuil de 88 %** du critère : il faut au moins 77/80.
2. **mahajan2024vert** (AAS 24-253, lu en entier) : la descente verticale à ergols minimaux est **chute libre puis pleine poussée jusqu'au contact** (§ « Optimal Solution for Vertical Descent », éq. 15-19). C'est la forme 1D de P25 : la poussée est saturée à la fin, et le Monte Carlo (MC) de l'article n'injecte le bruit qu'*avant* l'allumage (Fig. 4).
3. J'en tire une formule fermée pour P25, **ma dérivation, pas celle de l'article** : la réserve nécessaire est $\beta(h)=(1-1/N_0)\,\Delta h/h$. Pour $N_0=1{,}47$ (T/W, rapport poussée/poids) et un biais de carte $\Delta h=40$ m, cela donne 12,8 % de $T_{max}$ si la correction arrive à 100 m, 1,3 % si elle arrive à 1 km. Sans réserve, on touche le sol à $\sqrt{2(N_0-1)g\Delta h}=2{,}06$ m/s.
4. **kumar2025thrdyn** (ISRO, arXiv:2511.08612, lu en entier, mince) : moteurs pilotables de 800 N (famille Chandrayaan). L'erreur du modèle de poussée vaut ±20 N en transitoire et ±2 N en régime établi, ±15 N sur un profil de descente complet, soit environ 2,5 % de la poussée d'un moteur. C'est un plancher pour le terme « actionneur » de la réserve $\beta$.
5. Les « à trouver » sont toujours bloqués : lishkova2024/MERL TR2024-174 (MERL refusé par le proxy), cheng2021lvsmap (Wiley refusé, la permission WebFetch a expiré), lucallan (pas de version ouverte). En cherchant lucallan, j'ai trouvé **Lu & Davami, JGCD 47(10) 2024, DOI 10.2514/1.G008343**. Ce papier évite volontairement la structure bang-bang pour gagner en robustesse : antériorité possible pour P25, mais abstract seulement.

## (2) Affirmations numérotées

1. Le TP (Technical Publication) NASA/TP-2010-216447 de Hanson & Beard recommande des statistiques d'ordre et des plans binomiaux $(k,N)$ indépendants du nombre d'entrées dispersées. [VÉRIFIÉ : § 1.4 et § 4.1]
2. Le nombre minimal de tirages pour $P_{fail}=0{,}27\,\%$, un risque consommateur de 10 % et $k=1$ est $N=1440$. Mon script retrouve ce chiffre. [VÉRIFIÉ : Table 2, § 4.1]
3. Pour $P_{fail}=5\,\%$ et 10 % de risque consommateur : $N_{min}=45$ pour $k=0$, 77 pour $k=1$, 105 pour $k=2$. [Calculé avec l'éq. 34-35 de l'annexe B ; script `scripts/mc_plans.py`]
4. Sur 80 graines, prouver 95 % au risque de 10 % n'autorise donc que $k\le1$ échec, alors que le critère du cycle, « $\ge 95\,\%$ observés », en tolère 4. [Calculé, éq. 34-35 de l'annexe B]
5. La borne basse de Wilson à 95 % vaut 0,8784 pour 76/80, 0,8955 pour 77/80 et 0,9134 pour 78/80. Le critère « Wilson $\ge 88\,\%$ » exige donc au moins 77/80, plus strict que « $\ge 95\,\%$ observés ». [Calculé]
6. Hanson & Beard demandent de lancer des MC séparés autour de véhicules épistémiques « pénalisants » plutôt que de tout mélanger dans un seul MC (Fig. 2). Pour nous, le biais de carte de 40 m est épistémique (fixe pour un vol donné) : il vaut mieux le figer par lot plutôt que de le tirer à chaque graine. [VÉRIFIÉ : § 2.1-2.2, Fig. 2] [SUPPOSÉ : la transposition au biais de carte est de moi]
7. Pour les événements rares (ici, une correction tardive), il faut forcer l'événement dans *chaque* tirage, à un instant aléatoire, et ne pas le laisser apparaître par hasard. [VÉRIFIÉ : § 4.3]
8. Chaque cas raté doit être analysé, même si le plan d'échantillonnage l'autorise. [VÉRIFIÉ : § 3 et § 5]
9. La variabilité d'un lot à l'autre des valeurs extrêmes est grande et normale. Pour 3 lots de 2000 tirages, les minima restent dans l'intervalle 10-90 % de la statistique d'ordre ($Z_{10}=3{,}048$, $Z_{90}=3{,}878$). [VÉRIFIÉ : annexe F.10.1, Fig. 48]
10. La descente verticale à ergols minimaux n'a pas d'arc singulier et commute au plus une fois. Sa structure optimale est chute libre puis $T=T_{max}$ jusqu'au contact. [VÉRIFIÉ : Mahajan, éq. 13-19 et le texte qui suit]
11. La condition de faisabilité (approximation de Meditch) est $v_0\ge-\sqrt{2(N_0-1)gh_0}-N_0^2gh_0/((N_0-1)c)$. [VÉRIFIÉ : Mahajan, éq. 32]
12. Mahajan conseille de viser un point au-dessus de la surface avec une petite vitesse de descente, puis une phase à vitesse constante, « pour réduire la sensibilité aux erreurs de navigation et de commande ». C'est l'analogue 1D de la porte molle. [VÉRIFIÉ : Mahajan, fin de la sous-section Meditch]
13. Le MC de Mahajan (500 tirages, bruit de 0,1 m / 0,01 m/s) n'injecte le bruit qu'*à la fin de la chute libre*. Il ne teste donc pas une correction pendant l'arc saturé, c'est-à-dire précisément P25. [VÉRIFIÉ : Mahajan, Fig. 4 et texte associé]
14. Le preprint de Mahajan renvoie à des éq. (55), (56)-(58) et (63) qui n'existent pas dans la numérotation de cette section : ce sont des coquilles de renvoi. [VÉRIFIÉ : texte]
15. En 1D, avec $N_0=1{,}47$ et $g=0{,}113$ m/s², la décélération nette vaut $0{,}053$ m/s². Si une correction de $\Delta h$ (véhicule plus bas qu'estimé) arrive alors que l'arc est saturé, la vitesse au contact vaut $\sqrt{2\cdot0{,}053\,\Delta h}$ : 1,03 m/s pour 10 m, 2,06 m/s pour 40 m. [SUPPOSÉ : ma dérivation ; hypothèses : masse et g constants, vertical, vitesse connue]
16. Réserve libérable nécessaire : $\beta(h)=(1-1/N_0)\Delta h/h$, soit $0{,}32\,\Delta h/h$. Elle décroît en $1/h$, ce qui justifie un profil $\beta(t)$ croissant vers la fin, qu'on peut comparer au $\beta(t)$ optimisé du lemme P25. [SUPPOSÉ : ma dérivation]
17. Une erreur de vitesse $\delta v$ équivaut à un décalage d'altitude $\Delta h_{eq}=v\,\delta v/a_{net}$ : 6 m pour $\delta v=0{,}1$ m/s à 100 m, 11 m à 300 m. La faible décélération nette d'Encelade amplifie donc les erreurs de vitesse. [SUPPOSÉ : ma dérivation]
18. Le modèle appris de la poussée des moteurs ISRO de 800 N a une erreur bornée à ±20 N en transitoire, ±2 N en régime établi et ±15 N sur un profil de descente complet ; la masse est prédite à ±1,5 kg près. Ces erreurs sont injectées comme incertitude dans les MC en boucle fermée. [VÉRIFIÉ : kumar2025thrdyn, § VI, Fig. 5, 7-9]
19. Les réponses montante et descendante du moteur diffèrent, car le système est non linéaire. [VÉRIFIÉ : kumar2025thrdyn, § VI, Fig. 6]
20. Lu & Davami (2024) imposent une poussée de forme continue prescrite (constante ou linéaire) à la place du bang-bang. Ils obtiennent des ergols « très proches » de l'optimum et la jugent plus robuste. [SUPPOSÉ : abstract seulement, lu via la notice du catalogue bib-bvb]

## (3) Fiches

### hanson2010mctp
- **Référence** : J. M. Hanson, B. B. Beard, « Applying Monte Carlo Simulation to Launch Vehicle Design and Requirements Analysis », NASA/TP-2010-216447, NASA MSFC, sept. 2010. C'est la version longue et ouverte de l'article J. Spacecraft and Rockets 49(1), 2012, noté « hanson2012mc » dans PAPIERS_A_TROUVER.
- **Problème** : combien de tirages MC faut-il, et comment conclure avec un risque consommateur donné ?
- **Motivation / mission** : Ares I (séparation d'étages, réserve d'ergols, charges structurelles).
- **Méthode** :
  - plans binomiaux $(k,N)$ et courbe opérationnelle (Fig. 6) ;
  - statistiques d'ordre non paramétriques ;
  - séparation entre incertitudes épistémiques et aléatoires ;
  - événements rares forcés dans chaque tirage ;
  - tables de plans (annexe C) et variabilité d'un lot à l'autre (F.10) ;
  - échantillonnage préférentiel (importance sampling, annexe G).
- **Ce qui bloque** : statistiques d'ordre très coûteuses dans les queues (§ 1.4) ; échantillonnage préférentiel inapplicable quand on suit plusieurs sorties (§ 4.4) ; la manière de traiter l'épistémique reste une question ouverte (§ 2.1).
- **Pertinence Encelade** : 4/5.
- **Ce qu'il change pour notre MC** :
  - avec 80 graines, rapporter « 95 % démontré au risque de 10 % » exige au plus 1 échec ; la borne de Wilson $\ge 88\,\%$ exige au moins 77/80 ;
  - figer le biais de carte de 40 m par lot ;
  - forcer la correction tardive dans chaque tirage ;
  - faire la post-analyse de chaque échec.
- **Catégorie** : 08 Revues et bases.
- **Éditeur** : NASA STI.
- **DOI** : celui de la version revue (JSR) est 10.2514/1.52910 (d'après PAPIERS_A_TROUVER, non revérifié).
- **PDF ouvert** : https://ntrs.nasa.gov/api/citations/20100038453/downloads/20100038453.pdf
- **Lu en entier ?** Corps du texte § 1-6 et annexes B, C.1 et F.10 lus en entier ; annexes A (recontact), D, E et G parcourues.

### mahajan2024vert
- **Référence** : B. Mahajan (Odyssey Space Research, puis NASA JSC), « Revisiting Optimal Guidance Solution for Vertical Landing and Take-Off », AAS 24-253 (preprint), AAS/AIAA Astrodynamics Specialist Conference, août 2024.
- **Problème** : solution exacte du guidage vertical à ergols minimaux, pour des conditions aux limites quelconques.
- **Motivation / mission** : phase terminale d'un atterrisseur lunaire (descente) et de son ascension.
- **Méthode** :
  - principe du minimum de Pontryagin ;
  - preuve qu'il n'existe pas d'arc singulier et que la commutation est unique (éq. 13-19) ;
  - équation non linéaire en $y$ pour la durée de poussée (éq. 38) ;
  - fonction de commutation exacte (éq. 51) ;
  - comparaison avec l'approximation de Meditch (Fig. 1-3) ;
  - MC de 500 tirages comparant les implémentations « horaire » et « fonction de commutation » (Fig. 4).
- **Ce qui bloque** :
  - la fonction de commutation dépend de $m_0$ (via $N_0$), mal connu en vol, d'où le paramètre $\tau$ de Cherry estimé par accéléromètres ;
  - aucune erreur de navigation après l'allumage ;
  - modèle 1D, sans marge.
- **Pertinence Encelade** : 4/5. C'est le squelette 1D de P25, avec un T/W proche du nôtre ; les exemples de l'article sont à $N_0=1{,}1$ et jusqu'à 2.
- **Ce qu'il change pour P25** :
  - **antériorité** : la saturation de fin d'horizon est la structure *optimale* elle-même, pas un artefact de SCvx/RTI (Real-Time Iteration). P25 doit le dire : tout guidage proche de l'optimum en ergols est saturé au contact ;
  - **remède « porte molle »** : déjà recommandé qualitativement par Mahajan (cible à $h_f>0$, $v_f<0$, puis vitesse constante) ;
  - **chiffres** : $\beta(h)=0{,}32\,\Delta h/h$ ; vitesse au contact de 2,06 m/s pour 40 m sans réserve (voir les affirmations 15 à 17).
- **Catégorie** : 01 LCvx - atterrissage propulsé.
- **Éditeur** : AAS (preprint NTRS).
- **DOI** : aucun trouvé.
- **PDF ouvert** : https://ntrs.nasa.gov/api/citations/20240009208/downloads/OptVerticalGuidance_Mahajan.pdf
- **Lu en entier ?** Oui (17 p.).

### kumar2025thrdyn
- **Référence** : S. Kumar, A. Rallapalli, B. Kumar GVP (ISRO URSC), « Learning based Modelling of Throttleable Engine Dynamics for Lunar Landing Mission », arXiv:2511.08612v1 (eess.SY), nov. 2025.
- **Problème** : un modèle de la dynamique des moteurs pilotables assez rapide pour les simulations 6-DoF (six degrés de liberté) et OILS (tests avec le calculateur de bord dans la boucle).
- **Motivation / mission** : atterrisseur lunaire à 4 moteurs de 800 N alimentés par pression d'hélium (famille Chandrayaan-2/3).
- **Méthode** :
  - excitation par sinus sur une sphère 4D, plus des échelons et des rampes (§ III) ;
  - variables choisies à la main avec un historique de 6 pas (§ IV, Fig. 2) ;
  - régression lasso polynomiale, avec un $\mu$ réglé vers $10^{-2}$ (§ V, Fig. 3).
- **Ce qui bloque** : erreur transitoire de ±20 N sur un échelon (§ VI, Fig. 5) ; aucune donnée de vol, la validation se fait contre le modèle Simulink haute fidélité ; aucun résultat de MC en boucle fermée chiffré dans l'article.
- **Pertinence Encelade** : 2/5.
- **Ce qu'il change pour P25 et le MC** :
  - pour un moteur de 500 N, l'analogue de ±2,5 % en transitoire place le terme « actionneur » de $\beta$ vers 2 à 3 % de $T_{max}$, à ajouter au terme navigation $0{,}32\,\Delta h/h$ [SUPPOSÉ : transposition] ;
  - en dessous d'environ 300 m, le terme actionneur domine pour $\Delta h=10$ m ;
  - l'asymétrie entre montée et descente de la poussée (Fig. 6) plaide pour un retard du premier ordre asymétrique dans notre simulateur.
- **Catégorie** : 07 GNC système - hardware, autonomie, missions.
- **Éditeur** : arXiv (preprint).
- **DOI** : aucun.
- **PDF ouvert** : https://arxiv.org/pdf/2511.08612v1
- **Lu en entier ?** Oui (5 p.).

## (4) Échecs

- **Chadalavada et al., « Successive Convexification in Human Mars EDL Simulations »**, IPPW 2025 (NTRS 20250001233) : téléchargé, mais ce n'est qu'un résumé étendu de 2 pages sans résultats. Non compté.
- **arXiv:2604.23013** (Aklan et al., cadre intégré atterrisseur-propulsion-GNC) : déjà pris par Veille A. Abandonné.
- **arXiv:2512.07043** (Kamath et al., commande ensembliste) : préprint de méthode, sans doute proche de kamath2025. Laissé à Veille A.
- **Karlgaard et al., version AAS du rapport IM-1 NDL** (NTRS 20250007036 et 20250008015) : même travail que karlgaard2025, déjà au registre.
- **Recherche directe de retours de vol** (SLIM, Chang'e-5/6, Chandrayaan-3) : les sources ouvertes sont sur J-STAGE, SPJ/SciOpen et SpaceOps, tous refusés par le proxy.
- **API de recherche** : l'API arXiv (export.arxiv.org) et l'API HAL sont bloquées ; seuls arxiv.org/abs|pdf, l'API NTRS et hal.science répondent.

## (5) Livrables

Tous dans `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/veilleB/` :

- `RAPPORT.md` : ce rapport.
- `scripts/mc_plans.py` : plans de Hanson $N_{min}(p_f,k)$, vérifiés sur la Table 2 ($N=1440$) ; bornes de Wilson et de Clopper-Pearson pour 76 à 80 succès sur 80.
- `scripts/p25_1d.py` : vitesse au contact sans réserve, $\beta(h)$, $\Delta h_{eq}$ d'une erreur de vitesse.
- `dl/` : `hanson.pdf/.txt`, `OptVerticalGuidance_Mahajan.pdf/.txt`, `ch3eng.pdf/.txt`, `IPPW25_EDL_SCP_Guidance_in_POST2.pdf/.txt`.

## (6) Papiers inaccessibles

| Clé | Référence | Lien tenté | Blocage | Pourquoi il compte |
|---|---|---|---|---|
| lishkova2024 / merl2024tr174 | Lishkova, Vinod, Di Cairano, Weiss, « Divert-feasible lunar landing under navigational uncertainty », IEEE CDC 2024, doi:10.1109/CDC56724.2024.10886637 | https://merl.com/publications/docs/TR2024-174.pdf (ainsi que www. et shadow.) | proxy 403 (politique) sur merl.com | faisabilité de divert sous incertitude de navigation : antériorité directe de P25 |
| cheng2021lvsmap | Cheng, Ansar, Johnson, Earth and Space Science 8(8), 2021, doi:10.1029/2020EA001560 (accès ouvert AGU) | agupubs.onlinelibrary.wiley.com (pdfdirect et full) | proxy refusé ; permission WebFetch expirée | erreur de géoréférencement de la carte embarquée du LVS (Lander Vision System), pour calibrer notre biais de carte de 40 m |
| lucallan | Lu & Callan, « Propellant-Optimal Powered Descent Guidance Revisited », JGCD (réf. 39 de jung2024rlvmpg) | WebSearch, sans version ouverte | AIAA payant | origine du mécanisme de P25 |
| lu2024rethink (nouveau) | P. Lu, C. Davami, « Rethinking Propellant-Optimal Powered Descent Guidance », JGCD 47(10):2016-2028, 2024, doi:10.2514/1.G008343 | notice bib-bvb (abstract) | AIAA payant `[SUPPOSÉ : abstract seulement]` | poussée continue prescrite au lieu du bang-bang, donc sans saturation : remède possible à P25 ou antériorité |
| Chang'e-5 GNC | « Guidance Navigation and Control for Chang'E-5 Powered Descent », Space: Science & Technology 2021, doi:10.34133/2021/9823609 (accès ouvert) | spj.science.org, sciopen.com | proxy refusé | retour de vol avec évitement d'obstacles et réserve |
| SLIM | briefings JAXA, papiers SpaceOps 2025 (id 0078), IAC-24 C1.4.3 x86272 et C1.4.4 x86703 | publications.spaceops.org, iafastro.directory | proxy refusé | navigation par images et correction tardive en vol réel |

## (7) Questions pour Aug

1. Le critère « $\ge 95\,\%$ sur $\ge 80$ graines avec Wilson $\ge 88\,\%$ » est ambigu : 76/80 satisfait la première partie et échoue la seconde (87,8 %). Faut-il viser 77/80 ? Ou adopter la formulation de Hanson : « 95 % au risque consommateur de 10 % », soit au plus 1 échec sur 80 ou au plus 2 sur 105 ?
2. Le biais de carte de 40 m est-il tiré à chaque graine (aléatoire) ou figé par lot (épistémique, recommandation de Hanson § 2.2) ? Les deux ne donnent pas la même probabilité de succès.
3. P25 peut-il intégrer la formule 1D $\beta(h)=(1-1/N_0)\Delta h/h$ comme borne analytique, pour la comparer au $\beta(t)$ optimisé du lemme ? Si oui, il faut la vérifier contre la trace $dv$, $e_N$ du test exact.
4. Peux-tu télécharger depuis ton Mac le TR2024-174 de MERL, Cheng 2021 (AGU, ouvert) et Lu & Davami 2024 (AIAA, via ISAE) ? Ce sont les trois pièces d'antériorité qui manquent à P25.
5. Faut-il ajouter au simulateur un retard de poussée asymétrique, de l'ordre de ±2,5 % en transitoire (d'après ISRO), pour que la réserve $\beta$ couvre aussi l'actionneur ?

## Pour la mémoire et le registre

Rien n'a été tiré de la mémoire. Trois lignes candidates pour LITTERATURE.md : hanson2010mctp, mahajan2024vert, kumar2025thrdyn. Lu & Davami 2024 et Chang'e-5 GNC sont à ajouter à PAPIERS_A_TROUVER. Je n'ai pas modifié le dépôt.
