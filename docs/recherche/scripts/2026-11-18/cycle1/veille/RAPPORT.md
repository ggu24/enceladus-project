# Veille ciblée — nuit du 18 nov. 2026, cycle 1 (EXÉCUTION)

## (1) Résumé en 5 lignes
- Trois papiers nouveaux, absents de LITTERATURE.md (vérifié par grep des clés, titres, auteurs, numéros NTRS et identifiants arXiv) :
  - **Steinfeldt et al. 2008** : Apollo, gradient, D'Souza et SOCP comparés dans un même MC ;
  - **Johnson, Sostaric & Lu 2020** : Apollo réglable contre FP2DG, MC 6-DoF de 3000 tirages ;
  - **Calkins, Woffinden & Putnam 2022** : E-guidance contre gains FP2DG réglés, LinCov avec navigation dans la boucle.
- Johnson et Calkins sont lus en entier (NTRS, curl puis pdftotext). Steinfeldt n'est lu que par WebFetch, deux passes sur chacune de ses deux versions (rapport SSDL et AIAA 2008-6216). curl est refusé sur ssdl1.gatech.edu et engineering.purdue.edu, donc ce n'est **pas** un texte intégral au sens strict.
- Steinfeldt est le précédent direct d'une comparaison « Apollo contre SOCP » dans un même MC. Mais son Apollo n'a **ni contrainte de poussée maximale ni logique de saturation**, et la navigation y est idéale. C'est l'homme de paille que notre comparaison « Klumpp fidèle + EKF » doit éviter.
- Chez Johnson, le gain d'environ 1 t (−11 %) de FP2DG sur l'Apollo vient surtout de l'instant d'allumage (PDI) choisi par UPG, pas de la forme de la loi. Une comparaison loyale doit donc séparer le choix de l'allumage et la loi elle-même.
- Ridderhof & Tsiotras (JGCD 2021) et Lu & Callan (2023) : aucune version ouverte légale trouvée. La fiche NTRS de Lu & Callan existe mais n'a pas de fichier.

## (2) Affirmations

1. [VÉRIFIÉ : rapport SSDL lu par WebFetch, tableau 2 et §III.E] Le rapport SSDL de Steinfeldt (AE8900, 2 mai 2008) compare quatre lois sur 1000 cas chacune, avec une navigation idéale.
   - Lois comparées : Apollo LM modifiée, optimal indirect par gradient, D'Souza analytique, SOCP d'Açıkmeşe-Ploen.
   - Optimalité au niveau de confiance 99 % (rapport PMF_min/PMF, PMF = fraction massique d'ergols) : 0,43 / 1,00 / 0,99 / 0,93.
   - Évaluations des équations du mouvement : 1 / 327 / 8 / 163.
2. [VÉRIFIÉ : WebFetch du PDF AIAA 2008-6216 sur la page de M. J. Grant (Purdue), §III.E, tableau 2] La version de conférence donne d'autres rapports : **0,36** / 1,00 / **0,97** / **0,99**.
   - Le PMF de l'Apollo modifiée vaut 0,87 au niveau 99 %. Les auteurs le jugent irréaliste pour une vraie conception.
   - Une descente de référence en gravity turn depuis Mach 0,9 coûte 231 kg d'ergols (PMF 0,088).
   - Les deux versions ne concordent pas pour le SOCP (0,93 contre 0,99).
3. [VÉRIFIÉ : WebFetch, §III.A des deux versions] L'Apollo de Steinfeldt est quadratique par axe. Son accélération verticale est linéaire ($C_2=0$), ce qui donne un $t_{go}$ analytique (éq. 9–10). Les auteurs écrivent qu'elle ne prévoit aucune contrainte sur la poussée maximale commandée.
4. [VÉRIFIÉ : WebFetch, rapport SSDL §III.E et Fig. 4] La borne de poussée minimale du SOCP (1142 ± 57 N) fait monter le PMF par rapport au gradient, qui n'a pas cette borne. Le temps de calcul du SOCP vaut environ le quart de celui du gradient.
5. [VÉRIFIÉ : WebFetch, §VI et conclusions] Les auteurs désignent la navigation comme le facteur limitant : il faut une erreur de calage de carte d'environ 25 m (1σ) pour une précision inférieure à 100 m.
6. [SUPPOSÉ] Il existe une version JSR 2010 (« Guidance, Navigation, and Control System Performance Trades for Mars Pinpoint Landing »). Je n'en ai trouvé ni le DOI vérifié (Crossref est bloqué) ni de version ouverte. Seules les versions 2008 ont été lues.
7. [VÉRIFIÉ : pdftotext NTRS 20200000240, §II.A] Johnson et al. comparent en 6-DoF l'Apollo réglable TAPDG ($k_r=9$) et FP2DG ($k_r=9$, $\gamma=1$).
   - Sur la trajectoire nominale, le PDI plus tardif de FP2DG, choisi par UPG (guidage optimal en ergols de Lu 2018), économise « an order of 1 mt », soit environ 2 % de la masse à l'entrée.
   - Le PDI de TAPDG est choisi « through trial and error ».
   - Avec $k_r=6$, on retrouve l'E-guidance, jugée trop juste en dispersé à cause des grands angles de tangage en fin de loi.
8. [VÉRIFIÉ : tableaux 3–4] MC de 3000 cas, sans modèle de navigation (renvoyé en travail futur, §IV).

   | Ergols | TAPDG | FP2DG |
   |---|---|---|
   | Moteurs principaux, moyenne | 11,3 t | 10,0 t |
   | Moteurs principaux, percentile 99,75 % | 12,3 t | 11,1 t |
   | RCS, moyenne | 0,587 t | 0,350 t |

   - L'écart moyen sur les moteurs principaux est de −11,5 % [VÉRIFIÉ : calcul].
   - 100 % des cas se posent à moins de 50 m.
   - Modèle moteur : 8 moteurs de 100 kN, manette 20 % minimum, 80 %/s ; démarrage 55 %/s, coupure 200 %/s.
9. [VÉRIFIÉ : §IV] Ce qui reste à faire d'après les auteurs : zones de manette interdites (« throttle keep-out zones »), contrôle d'attitude, erreurs de navigation. Aucun de ces points n'est modélisé.
10. [VÉRIFIÉ : pdftotext NTRS 20220010431] Calkins et al. (AAS 22-660) traitent le freinage lunaire.
    - Méthode : gains FP2DG $(k_r,\gamma)$ optimisés par algorithme génétique (1000 individus, 50 générations) sur une LinCov à 12 états (état vrai + navigation).
    - Capteurs : altimètre, vélocimètre, TRN (navigation relative au terrain), balises.
    - Référence de comparaison : l'E-guidance ($k_r=6$, $\gamma=1$, choisie pour son héritage, section Results).
    - PDI à 15 km et 1,69 km/s, fin vers 600 m (Méthodologie, tableaux 1–2).
11. [VÉRIFIÉ : tableau 8, écarts recalculés] L'E-guidance a le Δv nominal **le plus bas** (1885,39 m/s) mais la plus forte dispersion.

    | Qualité de navigation | E-guidance : Δv + 3σ | Gains optimaux : Δv + 3σ | Écart |
    |---|---|---|---|
    | Nominale | 1940,04 m/s | 1904,28 m/s (Δv nominal 1898,03 m/s, soit +0,7 %) | −1,8 % |
    | Basse | 2427,76 m/s | 2015,68 m/s | −17 % |
    | Haute | 1887,22 m/s | 1887,23 m/s | ≈ 0 % |

    Sans TRN, la dispersion 3σ dépasse 22 000 m/s (tableau 9).
12. [VÉRIFIÉ : section Guidance Algorithm, Fig. 4] Limites reconnues par Calkins :
    - la loi est coupée 5 s avant $t_f$, car la commande diverge en $1/t_{go}$ ;
    - les dispersions sont tronquées à $t_f-20$ s, où elles deviennent irréalistes ;
    - les capteurs sont simplifiés (sans biais ni facteur d'échelle) ;
    - c'est une LinCov et non un MC, en 3-DoF avec gravité sphérique ;
    - travaux futurs : 6-DoF et placement des balises (Conclusion).
13. [VÉRIFIÉ : API NTRS, fiche 36502078811081] Lu & Callan, « Propellant-Optimal Powered Descent Guidance Revisited », JGCD 46(2):215–230, 2023, doi:10.2514/1.G007214. La fiche est publique mais sans fichier (downloads = []).
14. [VÉRIFIÉ : API arXiv au:Ridderhof ; recherche NTRS « Ridderhof » vide] Le JGCD 2021 sur les marges de manette n'a pas de préprint arXiv. Les 5 préprints Ridderhof sur arXiv portent sur la commande de covariance générale, l'entrée ou l'aérocapture.

## (3) Résultats par papier

### A. Steinfeldt, Grant, Matz, Braun, Barton (2008)
- **Référence** : « Guidance, Navigation, and Control Technology System Trades for Mars Pinpoint Landing », AIAA Atmospheric Flight Mechanics Conf., AIAA 2008-6216, Honolulu, 18–21 août 2008. Éditeur AIAA, DOI non vérifié. Rapport SSDL associé : B. A. Steinfeldt, AE8900, 2 mai 2008.
- **PDF** (lisibles par WebFetch, refusés à curl) :
  - https://engineering.purdue.edu/~mjgrant/aiaa-atmospheric-flight-5.pdf
  - https://www.ssdl1.gatech.edu/sites/default/files/ssdl-files/papers/mastersProjects/SteinfeldtB-8900.pdf
- **Problème et mission** : compromis GNC (guidage, navigation, commande) pour un atterrissage martien à moins de 100 m. Sonde héritée de Viking : 2616 kg, 3047 N, Isp 220 s.
- **Méthode** : 4 lois propulsives dans un MC de 1000 cas, navigation idéale. La navigation est étudiée à part, par balayages.
- **Chiffres** : affirmations 1 à 5.
- **Ce qui bloque** : affirmations 3 à 5. D'après le résumé WebFetch des limites, s'y ajoutent une planète plate, l'absence de dispersion en altitude et un démarrage de la propulsion à Mach 0,9.
- **Ce que ça change pour nous** :
  - C'est le précédent le plus proche d'un « classique contre convexe dans un même MC ». Notre énoncé de nouveauté peut se placer contre lui : Apollo de paille (sans saturation ni manette de Klumpp, accélération verticale linéaire) et navigation parfaite.
  - Ne pas citer le rapport 0,36–0,43 comme « coût d'Apollo » sans cette réserve.
  - L'écart entre versions sur le SOCP (0,93 contre 0,99) mérite une note.
- **Pertinence Encelade** : 3/5.
- **Catégorie** : `07 GNC systeme - hardware, autonomie, missions`.
- **Fichier suggéré** : `2008_Steinfeldt_GNC-trades-Mars-pinpoint.pdf`.
- **Texte intégral lu** : **non** (WebFetch seulement).

### B. Johnson, Sostaric, Lu (2020)
- **Référence** : « Mid Lift-to-Drag Ratio Rigid Vehicle 6-DoF Performance for Human Mars Entry, Descent, and Landing: A Fractional Polynomial Powered Descent Guidance Approach », AIAA SciTech 2020 Forum. Éditeur AIAA, doi:10.2514/6.2020-1513 (DOI lu dans la réf. [12] de Calkins). NTRS 20200000240.
- **PDF** : https://ntrs.nasa.gov/api/citations/20200000240/downloads/20200000240.pdf
- **Problème et mission** : architecture humaine pour Mars (EDLAS) ; poser 20 t à moins de 50 m.
- **Méthode** : simulateur FAST en 6-DoF ; TAPDG contre FP2DG, dont le PDI est prédit par UPG ; balayage des gains ; MC de 3000 cas sans navigation.
- **Chiffres** : affirmations 7 et 8.
- **Ce qui bloque** : affirmation 9, plus l'interaction aéro-propulsive encore préliminaire (§II.B) et la vitesse horizontale résiduelle à la transition (§II.A).
- **Ce que ça change pour nous** :
  - Dans l'écart « classique contre optimal », la part due à l'instant d'allumage domine celle de la loi.
  - Pour Klumpp contre convexe, il faut rapporter deux cas : (i) un allumage commun ; (ii) un allumage optimisé pour chaque loi. Sinon, le gain attribué au convexe est surtout un gain de ciblage.
  - Notre fenêtre d'allumage d'environ 3 s pour P63 va dans le même sens [SUPPOSÉ : rapprochement qualitatif].
  - Les auteurs renvoient les zones de manette interdites au travail futur. Notre loi de Klumpp, qui exclut 65–93 %, va plus loin sur ce point.
- **Pertinence Encelade** : 3/5 (Mars avec atmosphère, mais même famille de lois).
- **Catégorie** : `07 GNC systeme - hardware, autonomie, missions`.
- **Fichier suggéré** : `2020_Johnson_FP2DG-vs-Apollo-MRV-6DoF.pdf` (copié).
- **Texte intégral lu** : **oui**.

### C. Calkins, Woffinden, Putnam (2022)
- **Référence** : « Robust Trajectory Optimization for Guided Powered Descent and Landing », AAS 22-660, AAS/AIAA Astrodynamics Specialist Conf. 2022. Éditeur AAS (Univelt), DOI non trouvé. NTRS 20220010431.
- **PDF** : https://ntrs.nasa.gov/api/citations/20220010431/downloads/ROBUST_TRAJECTORY_OPTIMIZATION_FOR_GUIDED_POWERED_DESCENT_AND_LANDING.pdf
- **Problème et mission** : projet SPLICE, rover lunaire bas coût, site à −89,9° de latitude (pôle Sud). Choisir des gains de loi explicite adaptés à la suite de capteurs embarquée.
- **Méthode** : LinCov à états augmentés et algorithme génétique. Objectif : $\sum\Delta v+3\sigma_{\Delta v}$ sous contrainte de dispersion terminale (éq. 14–15).
- **Chiffres** : affirmations 10 et 11.
- **Ce qui bloque** : affirmation 12.
- **Ce que ça change pour nous** :
  - (i) Le classement des lois dépend de la qualité de navigation. La loi la moins chère au nominal (E-guidance) est la plus chère à 3σ. Notre comparaison appariée doit donc rapporter la moyenne **et** un quantile haut (p90 ou p99), ou la marge restante sur le budget de 274 kg.
  - (ii) Ce papier est un précédent « navigation dans la boucle + loi explicite au pôle Sud », mais en LinCov et sans loi convexe. Notre MC non linéaire, avec EKF et loi convexe, reste distinct.
  - (iii) Il remplace en partie la thèse calkins2023, bloquée et listée dans PAPIERS_A_TROUVER.md.
- **Pertinence Encelade** : 4/5.
- **Catégorie** : `04 Incertitude - robuste, covariance, chance constraints`. La catégorie `07` serait défendable, comme pour woffinden2022 ; à trancher.
- **Fichier suggéré** : `2022_Calkins_robust-trajectory-optimization-powered-descent.pdf` (copié).
- **Texte intégral lu** : **oui**.

## (4) Ce qui n'a pas marché et pourquoi
- Aucun papier 2024–2026 en accès ouvert ne compare une loi classique et une loi convexe dans un même MC avec des chiffres d'ergols. Cela confirme le constat de la veille du 17.
  - Recherches arXiv faites : ZEM, Apollo + descente, Monte Carlo + descente propulsée, petits corps.
  - Elles n'ont rendu que des papiers déjà au registre ou hors sujet. Exemples : 2404.18034 (MC sur GPU du SCvx seul) ; 2203.06485 (astéroïde, sans comparaison de lois).
- Accès refusés à curl par le proxy : api.archives-ouvertes.fr (HAL), api.crossref.org, ssdl1.gatech.edu, engineering.purdue.edu.
- La recherche plein texte de NTRS est pauvre ; les fiches utiles ont été trouvées par WebSearch.

## (5) Livrables (chemins absolus)
- Ce rapport : /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/veille/RAPPORT.md
- Johnson 2020, PDF : /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/veille/dl/2020_Johnson_FP2DG-vs-Apollo-MRV-6DoF.pdf
- Johnson 2020, texte : /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/veille/dl/johnson2020.txt
- Calkins 2022, PDF : /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/veille/dl/2022_Calkins_robust-trajectory-optimization-powered-descent.pdf
- Calkins 2022, texte : /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/veille/dl/calkins2022.txt
- Steinfeldt 2008 : pas de PDF local (curl bloqué).

## (6) Papiers inaccessibles
- **Ridderhof & Tsiotras, JGCD 2021 (marges de manette)**
  - Tentatives : pas sur arXiv ni sur NTRS ; thèse sur repository.gatech.edu, bloqué par le proxy.
  - Pourquoi il compte : c'est l'antériorité sur une marge de manette dimensionnée par l'incertitude, au cœur de P25.
- **Lu & Callan, « Propellant-Optimal Powered Descent Guidance Revisited »**, JGCD 46(2):215–230, 2023, doi:10.2514/1.G007214
  - Tentative : fiche NTRS 36502078811081, sans fichier.
  - Pourquoi il compte : c'est la référence récente côté Lu/NASA pour le guidage optimal en ergols.
- **Steinfeldt et al., JSR 2010**
  - Tentative : pas de version journal trouvée en accès ouvert ; seules les versions 2008 ont été lues, par WebFetch.
  - Pourquoi il compte : c'est la version archivée du seul MC « Apollo contre SOCP » trouvé.
- **Lu, « Theory of Fractional-Polynomial Powered Descent Guidance »**, JGCD 43(3):398–409, 2020, doi:10.2514/1.G004556
  - Tentative : pas cherché en profondeur.
  - Pourquoi il compte : c'est la théorie de FP2DG ; avec $k_r=6$ et $\gamma=1$, la loi redonne l'E-guidance.

## (7) Questions pour Aug
1. Pour le MC apparié Klumpp contre convexe, veux-tu rapporter deux variantes d'allumage, l'une commune et l'autre optimisée pour chaque loi ? Elles sépareraient le ciblage de la loi, comme le suggère Johnson 2020.
2. Quelle métrique principale pour les ergols : la moyenne appariée, ou un quantile haut avec la marge restante sur le budget de 274 kg (leçon de Calkins, tableau 8) ?
3. Peut-on citer Steinfeldt 2008 comme exemple d'Apollo « sans saturation » dans l'énoncé de nouveauté ? Ou faut-il d'abord obtenir la version JSR 2010, par exemple via la bibliothèque de l'ISAE ?
