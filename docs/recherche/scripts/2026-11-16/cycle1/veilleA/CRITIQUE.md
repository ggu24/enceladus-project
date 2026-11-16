# Critique croisée — Veille A (littérature de méthode), 16 nov. 2026, cycle 1

Sigles : SMPC = MPC stochastique ; CC = contrainte de chance ; RPI = ensemble robustement invariant.

## 0. Nouveau papier lu en entier pour le point (b)
**farina2014smpcof** : M. Farina, L. Giulioni, L. Magni, R. Scattolini, « An MPC approach to output-feedback control of stochastic linear discrete-time systems », arXiv:1408.6723v1 [cs.SY], 28 août 2014 (version courte : IFAC World Congress 2014). Éditeur : arXiv ; PDF : https://arxiv.org/pdf/1408.6723 . Lu en entier, prose et annexes ; les équations courtes sont mal extraites par pdftotext.
- Les CC sur l'état et l'entrée sont resserrées par la covariance de l'erreur d'estimation propagée. Pour l'entrée : $U_t=K_t\Sigma_{22}K_t^\top$, avec un resserrement $\sqrt{c^\top U c}\,f(p)$, où $f$ vient de Cantelli ou de la gaussienne [VÉRIFIÉ : §2.2–2.3, Prop. 1–2, éq. (11), (15)].
- La faisabilité récursive sous bruit non borné repose sur deux stratégies d'initialisation [VÉRIFIÉ : §3.3, Th. 1, annexe A] :
  - Stratégie 1 : remise à zéro sur l'estimé $\hat x_t$ ;
  - Stratégie 2 : on garde la prédiction $\bar x_{t|t-1}$, c'est-à-dire qu'on **ignore la mesure** quand la Stratégie 1 est infaisable.
- Le cadre est une régulation à horizon glissant vers l'origine, avec ensemble terminal invariant et covariance terminale stationnaire $\bar\Sigma$. Pas d'horizon décroissant, et pas de saturation dure de l'entrée : celle-ci n'est traitée que par CC ou par $HK=0$ [VÉRIFIÉ : §3.2, §4.3].

**Verdict sur la menace.** C'est une **menace partielle** :
- elle **confirme** mon affirmation 19 : le resserrement de l'entrée par une covariance de filtre est publié depuis 2014 ;
- elle ne couvre ni l'horizon décroissant, ni le saut d'innovation en fin d'horizon, ni la réserve libérée, ni la poussée saturée.

Le remède de Farina pour garder la faisabilité (la Stratégie 2, qui rejette la correction) est exactement le mode d'échec de HAKUTO-R M1 (Terrain, aff. 5). C'est un argument fort pour la position de P25 : **garder la correction et relaxer la porte**, plutôt que garder la prédiction.

## 1. Points demandés

**(a) Antériorité de $\beta^\star$ (allocation log-concave à budget fixe).** Aucun des 6 papiers que j'ai lus en entier ne la fait :
- doodeman2026rvhmpc et schitz2026shmpc utilisent un tube fixe ;
- dey2026adtube utilise des ensembles au pire cas ;
- farina2014smpcof utilise un niveau $p$ fixé par contrainte, sans répartition.

De mémoire, non relu : la *risk allocation* d'Ono & Williams (2008) et de Blackmore & Ono (2009) répartit un budget de risque $\sum\varepsilon_j\le\Delta$ entre contraintes. Le problème est convexe pour des gaussiennes avec $\varepsilon<0{,}5$, via la borne de Boole. $\beta^\star$ en est la **forme duale** : on répartit une marge à budget fixe pour maximiser $\prod F_j$, au lieu de répartir un risque pour minimiser un coût. La structure (séparable, log-concave, bissection sur un multiplicateur) est donc très probablement connue, et la méthode n'est pas nouvelle [SUPPOSÉ : de mémoire]. Farina et al. citent bien Ono 2012 et Blackmore et al. 2010 [VÉRIFIÉ : réf. [29] et [4] de 1408.6723 ; contenu non lu]. Le papier doit citer la *risk allocation* et présenter $\beta^\star$ comme son application à une réserve de poussée sur horizon décroissant. Utilité de $\beta^\star$ comme contribution : 2/5.

**(b) arXiv:1408.6723** : lu, voir §0. Menace partielle sur « marge tirée de la covariance », aucune sur la combinaison propre à P25. Utilité 4/5 : c'est l'antériorité à citer en premier.

**(c) Everett & Iyer 2020 et Lu & Davami 2024.**
- **Everett & Iyer** (planifier sous une manette plafonnée, voler à pleine poussée) : avec Apollo (Klumpp), cela retire la nouveauté du **mécanisme** « réserve libérée ». **Plausible**, d'après les extraits du Terrain.
- **Lu & Davami** (poussée continue prescrite, sans bang-bang) : c'est un remède **concurrent**, qui évite la saturation par la forme même du profil. S'il est confirmé, il faut une comparaison chiffrée (ergols et faisabilité finale) dans le papier, sinon un relecteur la demandera. **Plausible** sur abstract seulement.
- **Effet global** : la nouveauté défendable de P25 se réduit au **lemme quantitatif** (marge égale à la réserve libérée, condition suffisante sans faux positif sur 800 replanifications), appliqué à un horizon décroissant avec saut d'innovation. Le dimensionnement de $\beta(t)$ en est l'illustration, pas la contribution principale. Menace : modérée et cumulée (Apollo + MSFC + Farina + *risk allocation*).

## 2. Verdict sur les affirmations clés des autres rapports

| Source | Affirmation | Verdict | Util. | Objection (perspective méthode) |
|---|---|---|---|---|
| Théoricien A4–A5 | LP dur infaisable ; 37 % de réserve pour une CC à 95 % par nœud, soit vol stationnaire seulement | vérifié (arithmétique refaite : $g_E$ = 7,211·10⁹/252 100² = 0,1135 m/s²) | 5 | Le résultat est cohérent avec Farina, où une CC ponctuelle sous bruit non borné réclame une marge qui croît sans fin quand $p\to0$. **Mais $\rho$ = 0,178 donne T/W = 1,57, alors que le brief dit 1,47 (500 N / 3 t = 0,167).** À réconcilier : masse instantanée ou masse initiale ? |
| Théoricien A6 | $F_j$ log-concave par Prékopa | plausible (forme correcte de mémoire : $\{(\delta,s):g(\delta)\le s\}$ convexe et mesure gaussienne log-concave donnent une marginale log-concave) | 3 | La méthode est dans la lignée de la *risk allocation* (point a). $j_{\min}$ = 28 est un choix manuel, ce qui affaiblit l'« optimalité ». |
| Théoricien A3 | saut au nœud 38 endogène (causé par $\nu_{36}$) | vérifié par leurs traces, mécanisme plausible | 5 | Point méthode majeur : toute CC « exogène par nœud » (Farina, *risk allocation*) suppose $\delta$ indépendant de la décision. À énoncer comme hypothèse du lemme, et à justifier pour supprimer la replanification au nœud 38. |
| Théoricien A9 | 0 faux « faisable » sur 800 replanifications, couverture de 3 à 13 % | vérifié (sortie de script) | 4 | Couverture faible : un relecteur dira que le lemme est vide en pratique. Un lemme par axe avec rotation de poussée paraît nécessaire pour publier. |
| Théoricien A7 | $\beta^\star$ : $\nu_{36}$ passe de 8 à 2 (p = 0,031), succès inchangé | vérifié | 3 | Le p-value repose sur 6 discordants : fragile. Pas de gain de succès. |
| Reviewer 1–3 | 91,2 % au site vrai, 100 % dans le repère de la carte ; critère inatteignable avec σ = 40 m | vérifié ($1-e^{-100^2/(2\cdot40^2)}$ = 0,956, recalculé) | 5 | D'accord : le critère doit être écrit dans le repère de la carte, le biais étant épistémique (cf. Hanson, Veille B). |
| Reviewer 4 | L1 ≈ L2, donc pas une « autre orbite » | vérifié (Δv 6,50 contre 6,58 m/s) | 4 | D'accord : le test sur une 2ᵉ orbite reste à faire (Halo ou Butterfly). |
| Reviewer 5, 7–8 | $h_{\min}$ = 0,87 m ; cause rattachée à P25 dans leur CRITIQUE | plausible | 5 | Signal de sûreté plus grave que les échecs `rh`, et plus favorable à P25 que tout le reste du cycle. |
| Veille B 1–5 | 77/80 au moins pour Wilson ≥ 88 % ; au plus 1 échec sur 80 selon Hanson | vérifié (Wilson standard) | 4 | — |
| Veille B 3 | $\beta(h)=(1-1/N_0)\,\Delta h/h$ ; 12,8 % à 100 m ; contact à 2,06 m/s | vérifié (j'ai redérivé au premier ordre ; $\sqrt{2\cdot0{,}47\cdot0{,}1135\cdot40}$ = 2,07) | 4 | Borne 1D, verticale, au premier ordre en $\Delta h/h$. Bonne référence analytique pour le lemme, à comparer à la trace $\delta v$. |
| Veille B 20 | Lu & Davami : poussée prescrite sans bang-bang | supposé (abstract) | 4 | Voir (c) : concurrent direct des remèdes ; à obtenir via l'ISAE. |
| Terrain 1–4 | Resilience = cas P25 | plausible (seconde main ; faisabilité physique non établie, aff. 4) | 4 | Bonne motivation, mais « correction tardive + manque d'autorité » n'est pas prouvé sans la masse et la poussée. |
| Terrain 5 | HAKUTO-R M1 : correction rejetée par une porte d'innovation | vérifié (communiqué ispace) | 5 | Rejoint la Stratégie 2 de Farina : c'est l'argument méthode central pour « garder la correction, relaxer la porte ». |
| Terrain 10 | Everett & Iyer : plafond de manette en planification | plausible (extraits) | 4 | Voir (c). |
| Terrain 13 | Tomita 2026 : rétrécissement de la cible, pas de filtre | vérifié (WebFetch) | 3 | Même famille que la porte de schitz2026shmpc (ensemble terminal par atteignabilité). |

## 3. Résumé (≤ 25 lignes)
1. **arXiv:1408.6723** (Farina et al. 2014), lu en entier : SMPC à retour de sortie qui resserre les CC d'entrée par la covariance d'estimation propagée $K\Sigma K^\top$ (§2.3, éq. 15). Mon affirmation 19 est **confirmée** : « marge tirée de la covariance » n'est pas nouveau.
2. Il ne couvre pas la combinaison de P25 : horizon glissant vers l'origine, ensemble terminal invariant, ni horizon décroissant, ni saut d'innovation en fin d'horizon, ni poussée saturée (§3.2, §4.3).
3. Sa faisabilité récursive passe par la « Stratégie 2 » : ignorer la mesure si la remise à zéro sur l'estimé est infaisable (§3.3, Th. 1). C'est le mode d'échec de HAKUTO-R M1 (Terrain) : argument fort pour le choix de P25 (garder la correction, relaxer la porte).
4. **$\beta^\star$** : aucune antériorité dans mes 6 lectures intégrales. De mémoire, c'est la forme duale de la *risk allocation* (Ono & Williams 2008, Blackmore & Ono 2009) : séparable, log-concave, bissection sur un multiplicateur. Méthode probablement connue ; à citer comme telle. Contribution : 2/5 [SUPPOSÉ].
5. **Everett & Iyer + Apollo** retirent la nouveauté du mécanisme « réserve libérée ». **Lu & Davami** (abstract) est un remède concurrent qui évite la saturation : comparaison chiffrée nécessaire si on peut lire le papier.
6. **Ce qui reste nouveau pour P25** : le lemme quantitatif sur horizon décroissant avec saut d'innovation. Mais sa couverture de 3 à 13 % (Théoricien A9) le rend fragile devant un relecteur ; un lemme par axe avec rotation de poussée paraît nécessaire.
7. **Hypothèse à expliciter** : le saut au nœud 38 est endogène (Théoricien A3). Toute CC par nœud (Farina, *risk allocation*) suppose des sauts exogènes, ce qui justifie de supprimer ou figer la replanification au nœud 38.
8. **Incohérence à régler** : $\rho$ = 0,178 m/s² donne T/W = 1,57 (Théoricien), alors que le brief dit 1,47 (500 N / 3 t).
9. **Vérifiés par calcul** : 0,956 du Reviewer pour σ = 40 m ; formule 1D de Veille B ($\beta$ = 12,8 % à 100 m, contact à 2,07 m/s) ; $g_E$ du Théoricien.
10. **Le signal $h_{\min}$ = 0,87 m** (Reviewer) est le résultat le plus favorable à P25 du cycle.
