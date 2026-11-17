# Veille ciblée, cycle 2 (nuit du 17 nov. 2026)

## (1) Résumé en 5 lignes
- La thèse de Ridderhof (Georgia Tech, avril 2021, « Applied Stochastic Optimal Control for Spacecraft Guidance ») est en accès ouvert. J'ai trouvé son PDF direct sur le dépôt, mais **je n'ai pas pu le lire** : le proxy refuse repository.gatech.edu (curl 403), et WebFetch échoue (client_error, deux fois). Le chapitre sur les marges de manette n'est donc pas lu, et rien n'est conclu sur la nouveauté de $\beta^\star$.
- J'ai seulement le résumé de la thèse (page du dépôt) et un poster de Ridderhof & Tsiotras sur la descente propulsée, lus via WebFetch. D'après eux, la manette est tenue en probabilité, avec $\varepsilon = 10^{-3}$, en bornant la commande moyenne dans un rayon réduit par la covariance de la commande en boucle fermée. Le gain de rétroaction affine est optimisé avec la moyenne [SUPPOSÉ : résumé et poster].
- Papier (2), lu en entier : Han, Jo & Ho, JGCD 2024 (arXiv:2409.01465). Une loi par gravity turn est comparée à ZEM/ZEV, TZEM/ZEV, FP²DG et à l'optimum GPOPS sur 3 scénarios martiens. Les lois classiques coûtent de +4,3 à +10,9 % d'ergols de plus que l'optimum, la loi GT de +2,6 à +3,9 % (Tab. 3).
- Ce papier n'est **pas** un MC convexe contre classique. Le MC (1000 tirages) ne porte que sur la loi GT, et le SOCP ne sert qu'à comparer le temps de calcul (« not a fair comparison », §V.A). Il apporte quand même deux choses : une réserve de poussée constante choisie à la main ($C_\beta$ = 0,95 nominal, 0,85 en MC, §IV.D), et la remarque que l'optimum devrait porter la même marge pour que la comparaison soit loyale (§V.B).
- Pour notre point (d) : ZEM/ZEV, avec le $t_{go}$ de l'éq. (56), est la base classique la plus simple à coder. La loi GT est un bon candidat pour la phase terminale seulement. Ce papier ne calibre pas la comparaison sur le freinage depuis le périapse.

## (2) Affirmations numérotées

### Thèse de Ridderhof (non lue)
1. [VÉRIFIÉ : WebFetch de https://repository.gatech.edu/entities/publication/496aad2f-56ee-4c7d-8b83-86d61e8de4ca] La thèse est de Jack Ridderhof (directeur P. Tsiotras), datée du 30 avril 2021. Elle a trois applications : la descente propulsée (« minimum-variance, covariance-constrained control » pour fixer des marges de poussée moins conservatrices, commande non saturée et faible erreur d'atterrissage avec forte probabilité), l'entrée atmosphérique et l'aérocapture. La page n'affiche pas de lien PDF.
2. [VÉRIFIÉ : WebSearch, résultat intitulé « APPLIED STOCHASTIC OPTIMAL CONTROL FOR SPACECRAFT GUIDANCE A Dissertation »] Le PDF ouvert est https://repository.gatech.edu/server/api/core/bitstreams/dbf51b1f-ba72-43e2-9681-054ba358306c/content.
3. [VÉRIFIÉ : tentatives de cette nuit] Ce PDF est illisible d'ici. curl donne « CONNECT tunnel failed, response 403 » (repository.gatech.edu refusé par le proxy). WebFetch donne client_error deux fois. L'URL alternative /bitstreams/…/download a été refusée (permission non accordée). Le même serveur sert pourtant un autre PDF via WebFetch (thèse Pilipovsky 2025, bitstream 31154cff…) : le blocage est propre à ce fichier, probablement sa taille [SUPPOSÉ].
4. [VÉRIFIÉ : WebFetch de https://hg.gatech.edu/node/645469] La soutenance a eu lieu le vendredi 9 avril (page créée en mars 2021). Jury : Tsiotras, K. Ho, G. Lightsey, S. Dutta (NASA LaRC), B. Açıkmeşe, J. Carson III (NASA JSC).
5. [SUPPOSÉ : résumé WebFetch d'un poster, https://hg.gatech.edu/sites/default/files/attachments/Jack-Poster-compressed.pdf ; pas de texte intégral, et je ne sais pas si le poster correspond à SciTech 2018/2019 ou au JGCD 2021] Le poster décrit une PDG convexe avec bruit brownien. La moyenne et la covariance (rétroaction) sont séparées puis résolues de façon interdépendante, en 3 itérations (« iterative CS-PDG »). La manette est tenue en probabilité ($\varepsilon$ = 0,001) en bornant la commande moyenne dans un rayon qui tient compte de la covariance de commande en boucle fermée. Cas traité : divert de MSL (1905 kg, 1500 m, 125 m/s, −36,9°, cible 2000 m en arrière), $P_0$ = diag(200,200,200,10,10,10), $P_f$ = diag(10,10,10,1,1,1). Le poster ne donne aucun chiffre de MC ni d'ergols.
6. [SUPPOSÉ : déduit de 5] Si c'est bien le mécanisme du JGCD 2021, la marge varie dans le temps, puisqu'elle suit la covariance de commande à chaque instant. Elle est **dérivée** d'un risque donné, pas allouée par un budget. Elle porte sur la **saturation d'une rétroaction affine** $u = \bar u + K(x-\bar x)$, pas sur la **faisabilité d'une replanification**. C'est exactement le point que le chapitre doit confirmer ou infirmer.

### Han, Jo & Ho 2024 (lu en entier)
7. [VÉRIFIÉ : arXiv:2409.01465v1, Tab. 1 et §V] Hypothèses : lander martien de Açıkmeşe & Ploen (1905 kg humide, 1405 kg sec), $T_{\max}$ = 13 258 N (80 %), $T_{\min}$ = 4971,8 N (30 %), $c$ = 1965 m/s, $g$ = 3,7114 m/s². Soit T/W ≈ 1,88 à l'allumage [VÉRIFIÉ : calcul]. Arrêt de la simulation à $r$ < 0,01 m et $v$ < 0,05 m/s.
8. [VÉRIFIÉ : §IV.B, éq. (24), (32)–(34)] La loi GT inverse la solution analytique du gravity turn (éq. 11–16) pour obtenir une vitesse désirée $v_d(x_{go}, z_{go}, \beta)$. Elle suit cette vitesse par linéarisation par rétroaction, $a_{trk} = \dot v_d + \omega\times v_d - g + (k/\hat t_{go})e$, avec $k$ = 2,4. Le $\hat t_{go}$ (éq. 33) est un temps restant heuristique.
9. [VÉRIFIÉ : §IV.D, éq. (44) et Remarque] La réserve de poussée est fixe. La décélération de référence vaut $\beta(t) = C_\beta T_{\max}/(m(t)g)$ avec $C_\beta < 1$ constant. Règles empiriques des auteurs : 5 % de marge ($C_\beta \approx$ 0,95) suffit en général ; $C_\beta \approx$ 0,85 si $d_{\max}$ < 10 % de $T_{\max}$. Un $C_\beta \approx 1$ « offers no control margin ». La marge est choisie « based on the numerical simulation result », sans dérivation.
10. [VÉRIFIÉ : Tab. 3, écarts recalculés] Ergols $\Delta m$ en kg, cas 1 / 2 / 3 :
    - GT : 246,62 / 390,16 / 410,39
    - ZEM/ZEV : 254,98 / 421,72 / 417,08
    - TZEM/ZEV : 254,98 / 421,73 / 415,35
    - FP²DG : 257,00 / 421,73 / 418,09
    - optimum GPOPS : 237,39 / 380,33 / 398,31
    
    Écart à l'optimum : GT +3,9 / +2,6 / +3,0 % ; ZEM/ZEV +7,4 / +10,9 / +4,7 % ; TZEM/ZEV +7,4 / +10,9 / +4,3 % ; FP²DG +8,3 / +10,9 / +5,0 %.
11. [VÉRIFIÉ : §V.A] Conditions de comparaison jugées loyales par les auteurs :
    - les paramètres des lois concurrentes sont pris dans leurs papiers d'origine ;
    - le $t_{go}$ « optimal » de FP²DG est jugé « not a practical approach » et remplacé par le $t_{go}$ énergie-optimal de ZEM/ZEV (éq. 56, quartique en $t_{go}$) ;
    - le SOCP [8] ($t_f$ fixé, N = 78 : 0,382 s, contre 2,5e-5 s pour GT) n'est donné que « for benchmark reference (though not a fair comparison) ».
12. [VÉRIFIÉ : §V.B, dernière phrase] Les auteurs reconnaissent que l'écart à l'optimum vient surtout de $C_\beta$ et de la concavité imposée : « if the fuel-optimal trajectory considers the thrust constraint and thrust margin for the practicality, the difference in fuel usage becomes much smaller ». Une comparaison loyale doit donc donner la même marge de poussée aux deux lois.
13. [VÉRIFIÉ : §V.C, Tab. 4, Fig. 10–12] MC de 1000 tirages sur la loi GT seule :
    - dispersions : $r_0$ ~ N(500, 100²) m par axe horizontal et N(1500, 100²) m vertical ; $v_0$ ~ N(100,10²), N(10,5²), N(−75,5²) m/s ; facteur d'échelle de poussée U(±0,04) ; instabilité N(0, 0,003) ; désalignement U(±0,3°) ; biais U(±0,02 g) ;
    - $C_\beta$ = 0,85, car la poussée effective peut perdre jusqu'à 10 % ; traînée négligée ;
    - **les cas où la pente de descente est infaisable sont exclus** ;
    - résultat : tous les tirages respectent $r$ < 0,01 m, $v$ < 0,05 m/s et la pente de 4°. Aucun taux d'échec ni aucune statistique d'ergols n'est publié.
14. [VÉRIFIÉ : §II, §IV.A, §IV.E] Limites (à lire dans le texte, il n'y a pas de section dédiée) :
    - phase terminale seulement, planète plate, $g$ constant, Coriolis négligé ;
    - pas de navigation dans la boucle ; seule précaution : $C_e$ doit dépasser l'erreur de navigation ;
    - évitement du sol heuristique (éq. 46–52) ;
    - si $m(t)$ est inconnue, « slight performance drop » (§IV.D).

## (3) Résultats et pertinence pour Encelade

| Papier | Ce que ça change pour nous | Pertinence |
|---|---|---|
| Thèse Ridderhof 2021 | **Bloquant pour la phrase de nouveauté de $\beta^\star$.** Si le résumé dit vrai (aff. 5–6), leur marge est une marge de saturation **dérivée** d'un risque pour une rétroaction affine, variable dans le temps, sans budget. Notre $\beta^\star$ est une réserve **allouée** (programme log-concave à budget fixe $B_0$ = 3 %, Prop. 5 du lemme P25 v2). Elle protège la **faisabilité de la replanification** contre le saut d'innovation de l'EKF (Prop. 4), avec indépendance entre nœuds par blancheur des innovations. Les deux se recouvrent probablement sur la « réserve dimensionnée par la covariance » : notre point 4 de nouveauté (version probabiliste, lemme P25 v2 §6) est donc **menacé** tant que le chapitre n'est pas lu. Les points 1 (marge sur la poussée et non sur la fonction valeur) et 3 (H2 / Prop. 3) ne sont pas menacés par cette ligne, puisque Ridderhof travaille déjà sur la poussée. Le point 5 (allocation optimisée) ne l'est que si la thèse optimise une répartition du risque dans le temps, comme dans la risk allocation de Pilipovsky/Okamoto [SUPPOSÉ]. | 5 |
| Han, Jo & Ho 2024 | (i) Ordre de grandeur pour (d) : en phase terminale, une loi classique coûte de +4 à +11 % d'ergols de plus que l'optimum (Tab. 3), avec un écart surestimé si l'optimum n'a pas de marge. (ii) Règle de loyauté à reprendre dans le pré-enregistrement : même marge de poussée, même $t_{go}$ calculable à bord, paramètres des concurrents tirés de leurs papiers, et aucun cas exclu (eux excluent les cas à pente infaisable : biais de sélection à ne pas reproduire). (iii) ZEM/ZEV avec l'éq. (56) se code en quelques lignes et sert de base pour la porte des 30 m. La loi GT est une candidate pour sous la porte, avec nos T/W : $C_\beta$ = 0,85 donne $\beta \approx$ 1,25 à l'allumage avec T/W = 1,47 ($\beta$ > 1 requis, Prop. 2), et davantage en fin de descente quand la masse a baissé. (iv) Leur $C_\beta$ est une réserve **constante choisie à la main**, comme celle de Moore 1967 ou d'Everett 2020 : c'est l'exemple récent à citer contre une réserve allouée. | 3 |

## (4) Ce qui n'a pas marché
- Thèse : voir aff. 3. Aucune version arXiv du JGCD 2021 trouvée. arXiv:1903.10919 (Ridderhof et al., CS itérative) a été ouvert : pas d'exemple de descente avec marge de manette, écarté sans le compter. arXiv:2101.09634 (aérocapture) écarté pour la même raison.
- Papier (2) : aucun papier 2023–2026 ouvert ne compare, dans un même MC, un guidage convexe et une loi classique. Candidats écartés :
  - déjà au registre : 2604.23013, 2607.02750, 2405.01264, 2508.10439, 2510.09610 ;
  - sans loi convexe : 2311.05150 (ZEM/ZEV contre ZEM/ZEV modifiée, t-test apparié sur 300 tirages, §5.2) ; 2610.20252 (RL contre ZEM/ZEV) ;
  - sans loi classique : 2608.10395 ; thèse METU de Kuran (2025, MC du convexe seul sur 35 tirages, §4.2, d'après WebFetch) ;
  - inaccessibles (403 du proxy) : MDPI Aerospace 12(3):183 et IRIS PoliTo.
  
  Han et al. 2024 est donc un **substitut partiel**.

## (5) Livrables
- /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/veille/RAPPORT.md (ce fichier)
- /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/veille/dl1/han.txt (texte intégral, pdftotext -layout) et han.pdf

Lignes prêtes à coller :

LITTERATURE.md, « Registre » :
```
| han2024gtland | S. Han, B.-U. Jo, K. Ho, « Terminal Soft Landing Guidance Law Using Analytic Gravity Turn Trajectory », JGCD (2024), arXiv:2409.01465 | 2024 | https://arxiv.org/pdf/2409.01465 (doi:10.2514/1.G007903) | `07 GNC systeme - hardware, autonomie, missions` | Loi de phase terminale par suivi d'une vitesse de gravity turn analytique (éq. 11–16, 32–34), réserve de poussée constante choisie à la main $C_\beta$ = 0,95 / 0,85 (§IV.D) ; comparée à ZEM/ZEV, TZEM/ZEV, FP²DG et à l'optimum GPOPS : classiques +4 à +11 % d'ergols, GT +2,6 à +3,9 % (Tab. 3) ; règle de loyauté : l'optimum devrait porter la même marge (§V.B) | MC de 1000 tirages sur GT seule, cas à pente infaisable exclus, pas de taux d'échec (§V.C) ; planète plate, pas de navigation ; convexe cité pour le temps de calcul seulement (« not a fair comparison », §V.A). Base pour la référence classique (d), pas un MC convexe contre classique | intégral (arXiv, pdftotext) | à télécharger | 2026-11-17 |
```

A_TELECHARGER.md, « En attente » :
```
| han2024gtland | Han, Jo & Ho 2024, loi d'atterrissage terminal par gravity turn analytique, comparée à ZEM/ZEV (JGCD, arXiv) | `07 GNC systeme - hardware, autonomie, missions` | `2024_Han_gravity-turn-terminal-landing.pdf` | ouvert | https://arxiv.org/pdf/2409.01465 | 2026-11-17 |
| ridderhof2021thesis | Ridderhof 2021, thèse Georgia Tech « Applied Stochastic Optimal Control for Spacecraft Guidance » (contient la PDG à marges de manette) | `04 Incertitude - robuste, covariance, chance constraints` | `2021_Ridderhof_thesis-applied-stochastic-optimal-control.pdf` | ouvert | https://repository.gatech.edu/server/api/core/bitstreams/dbf51b1f-ba72-43e2-9681-054ba358306c/content | 2026-11-17 |
```

PAPIERS_A_TROUVER.md, ligne `ridderhof2021throttle` : compléter « version ouverte probable : chapitre de la thèse, PDF ci-dessus, bloqué par le proxy de la nuit (403), à télécharger par Aug ». Ne pas fermer la ligne tant que le chapitre n'est pas lu.

## (6) Papiers inaccessibles
- **Ridderhof 2021, thèse** : https://repository.gatech.edu/server/api/core/bitstreams/dbf51b1f-ba72-43e2-9681-054ba358306c/content. Blocage : proxy 403 (curl), WebFetch client_error ×2, URL alternative refusée. Pourquoi elle compte : c'est l'antériorité n° 1 de $\beta^\star$ et de la Prop. 4 du lemme P25. Il faut y lire la dérivation de la marge, sa dépendance au temps, si elle est allouée ou dérivée, si elle protège une replanification ou une rétroaction, et les chiffres.
- **ridderhof2021throttle**, doi:10.2514/1.G005400 (AIAA, payant) : toujours sans version ouverte hors thèse.
- MDPI Aerospace 12(3):183 (2025) et IRIS PoliTo 11583/3006559 : 403 du proxy, contenu inconnu. Pistes seulement, pas de titre ni de contenu certifiés.

## (7) Questions pour Aug
1. Peux-tu télécharger la thèse de Ridderhof (lien ci-dessus, ouvert, sans proxy universitaire) et la déposer ? Il suffit du chapitre « powered descent » pour trancher la phrase de nouveauté de $\beta^\star$ avant l'IAC.
2. Pour la référence classique (d) : vise-t-on une loi de tout le freinage (E-guidance ou polynomiale Apollo depuis le périapse) ou seulement la phase sous la porte (ZEM/ZEV ou GT) ? Han et al. ne couvrent que la seconde.
3. D'accord pour inscrire dans le pré-enregistrement de (d) la règle de loyauté de Han et al. §V.B (même marge de poussée pour les deux lois, aucun cas exclu) ?

Aucune instruction trouvée dans les pages lues ; mémoire non consultée (sans objet).
