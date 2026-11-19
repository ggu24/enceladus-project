# Rapport Veille ciblée — cycle 1, nuit du 19 nov. 2026

## (1) Résumé

1. La thèse de Ridderhof (ch. 2, déclaré fondé sur le JGCD 2021 et le SciTech 2019) et le SciTech 2019 sont lus en entier. Ridderhof dimensionne une marge de manette variable dans le temps. Elle vient de la covariance d'une **rétroaction affine** (covariance steering) et sert à ce que la commande ne sature qu'avec une probabilité $\le\beta$ **à chaque instant**. Son modèle : bruit de processus brownien, état connu, aucune replanification.
2. **Antériorité établie, donc à citer** : la marge de poussée dimensionnée par l'incertitude ; la marge variable meilleure que la marge constante (−12 kg, soit 4,7 %, à performance égale) ; la monotonie stricte du coût en la marge ; une phrase qualitative sur la re-résolvabilité ([T §2.1]).
3. **Reste nouveau chez nous** (dans les textes lus) : la marge protège la **faisabilité de la replanification** (certificat $m_j$) sous **sauts d'innovation EKF** et défauts de RTI ; elle est **libérée** entre nœuds ; son profil vient d'une **allocation log-concave à budget fixe**. Q55 est close, avec une phrase de nouveauté proposée.
4. Voie verticale : Lee et al. 2023 (ASCEND, NTRS, lu en entier, nouveau) donne la précision NDL contre radar et une pente douce de réussite (−3 % à ×100 de bruit). Adams et al. 2025 (texte intégral, lu ; nous n'avions que les planches) montre une détection d'aberrants par $\chi^2$, avec gonflement plutôt que rejet, et une divergence par les états de biais. **Aucun chiffre publié sur un biais d'altimètre ou un déficit de poussée.**
5. Lu & Callan 2023 et Lu & Davami 2024 : il existe des notices NTRS « Accepted Manuscript », mais **sans PDF** (`downloadsAvailable: false`).

## (2) Affirmations

1. Le ch. 2 de la thèse est fondé sur [100] SciTech 2019 et [101] JGCD 44(3) 2021. [VÉRIFIÉ : [T] p. 23, bibliographie réf. [100]–[101], annexe C p. 190]
2. La marge $\delta(t)$ est le rayon d'une boule $\chi_3$ sur $\lambda_{\max}(P_{u,\max}(t))$, racine d'une fonction monotone. Elle s'applique symétriquement en haut et en bas. [VÉRIFIÉ : [T] Lemme 2.3.4, Th. 2.3.5, Prop. 2.3.6, éq. 2.37–2.48]
3. La garantie est **ponctuelle en $t$** : $P(u(t)\in\Omega)\ge1-\beta$. Elle n'est pas conjointe. [VÉRIFIÉ : [T] éq. 2.8, Prop. 2.3.10]
4. Le ch. 2 ne contient ni estimateur ni erreur de navigation : la rétroaction utilise l'état vrai. [VÉRIFIÉ : [T] §2.2, éq. 2.3]
5. La marge croît vers la fin de la descente. [VÉRIFIÉ : [T] p. 43, Fig. 2.8] Notre $\beta^\star$ décroît. [VÉRIFIÉ : journal du 16, §3] L'explication par le mécanisme de boucle fermée est mon interprétation [SUPPOSÉ].
6. À erreur de ciblage comparable, la marge fixe coûte environ 12 kg (4,7 %) de plus qu'à $\beta$ = 50 %. Le Tab. 2.2 va de 248,3 à 266,0 kg. [VÉRIFIÉ : [T] p. 44, Tab. 2.2]
7. Le SciTech 2019 relaxe par $\sigma^2I$ et une intégrale exacte sur la coquille, ce qui donne des bornes asymétriques. Le caractère conservateur de cette relaxation n'y est pas prouvé ; la thèse la remplace. [VÉRIFIÉ : [S] §IV, éq. 23–29]
8. Dans [S] §VI, une petite marge réglée à la main consomme moins (368,0 kg) que la méthode à $\beta$ = 0,001 (379,2 kg), en tenant presque la covariance. [VÉRIFIÉ : [S] Tab. 2]
9. Ridderhof cite Açıkmeşe, Carson & Bayard 2011 (MPC robuste) pour des marges de commande en re-résolution. C'est l'antériorité possible de P25, absente de `LITTERATURE.md`. [VÉRIFIÉ : [T] p. 6, réf. [34] ; grep négatif ; papier non lu]
10. `PAPIERS_A_TROUVER.md` croise les titres des conférences de 2018 et 2019. [VÉRIFIÉ : [T] annexe C contre `PAPIERS_A_TROUVER.md:57,78`]
11. Le texte du JGCD 2021 coïncide avec le ch. 2. [SUPPOSÉ : non lu, payant]
12. Lee 2023 : NDL Gen-3 à 2,2 m et 0,02 m/s, 4 km ; radar 10–25 fois moins précis ; réussite normalisée de 99,7 / 98,4 / 97,0 % à ×25 / ×50 / ×100 ; NDL dès 5 km au lieu de 3 km : +5 %. [VÉRIFIÉ : Tab. 2, §III.D, Fig. 7 (lecture graphique)]
13. Adams 2025 : $\chi^2_1$ à 99 % (6,635) avec gonflement de la variance ; MC de 1 000 tirages ; avec le modèle ellipsoïdal, divergence par les biais de faisceau. [VÉRIFIÉ : §IV, §V, Fig. 11–16]
14. Hakuto-R M1 aurait rejeté à tort une altitude vraie après une marche de terrain. [SUPPOSÉ : presse seulement]

## (3) Résultats

- **Verdict d'antériorité** (détail dans `NOTES_RIDDERHOF.md` §3–4). Pertinence pour Encelade : **5/5**, car c'est l'énoncé de nouveauté du papier.
- **Phrase de nouveauté proposée** : « Ridderhof et Tsiotras [JGCD 2021] dérivent une marge de manette variable dans le temps à partir de la covariance d'une rétroaction affine, pour que la commande en boucle fermée sature avec une probabilité bornée. Nous traitons un autre mécanisme de boucle fermée, la replanification convexe sous sauts d'estimé du filtre de navigation. La réserve de poussée y est libérée entre deux replanifications, et elle est dimensionnée pour que chaque sous-problème reste faisable, certificat explicite à l'appui. Son profil est alloué à budget fixe par un programme log-concave. »
- **Collision de notations** : leur $\beta$ (probabilité de saturation), leur $\delta$ (marge), leur $\rho_{1,2}$ (bornes) et leur $\gamma$ (bruit) entrent en conflit avec les nôtres. Je propose $\varepsilon_{\text{sat}}$ et $\delta_R(t)$ (nouveaux symboles).
- **Voie verticale** (`NOTES_VERTICAL.md`) : Lee 2023 vaut **3/5** ; Adams 2025 (texte intégral) vaut **4/5**. Point à tester par l'Expérimentateur : avec `ebias=1`, un état de biais peut absorber un biais d'altimètre ou une erreur de MNT, comme dans Adams Fig. 11–16. Il faut aussi tester le **rejet à tort** d'une mesure vraie après une marche de relief.

## (4) Ce qui n'a pas marché

- L'API arXiv ne renvoie rien d'utile sur l'altimètre et l'atterrissage. Les recherches NTRS (2023+) ont donné les deux papiers retenus.
- Je n'ai trouvé aucun papier 2023–2026 ouvert qui chiffre un **biais d'altimètre**, un **taux d'aberrants** ou un **déficit de poussée**. Q68 reste sans source pour ces trois chiffres.
- Lu & Callan 2023 et Lu & Davami 2024 : notices NTRS 36502078811081 et 49143984993270, « ACCEPTED_MANUSCRIPT », mais `downloadsAvailable: false` [VÉRIFIÉ : API NTRS] ; pas de PDF.
- Je n'ai pas exploité le troisième PDF du dossier `papiers/` (Leung & Kolmanovsky 2023), déjà lu le 17.

## (5) Livrables

- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/veille/NOTES_RIDDERHOF.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/veille/NOTES_VERTICAL.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/veille/RAPPORT.md
- Textes extraits : `…/veille/RIDDERHOF-DISSERTATION-2021.txt`, `…/veille/10107521.txt` ; PDF téléchargés : `…/veille/dl3/adams.pdf`, `…/veille/dl4/lee.pdf`

## (6) Papiers inaccessibles

- ridderhof2021throttle (JGCD, payant ; contenu couvert par la thèse).
- ridderhof2018 (doi:10.2514/6.2018-0611, payant).
- açıkmeşe2011rmpc (Wiley, bloqué par le proxy).
- lucallan2023 et lu2024rethink (NTRS sans PDF).

## (7) Questions pour Aug

1. Acceptes-tu la phrase de nouveauté ci-dessus, qui renonce à revendiquer l'idée de marge stochastique et la marge variable ?
2. Peux-tu récupérer le PDF de Açıkmeşe, Carson & Bayard 2011 (Int. J. Robust Nonlinear Control, Wiley, via Gorgone) ? C'est maintenant l'antériorité la plus proche de P25.
3. Veux-tu un paragraphe « travaux liés » qui contraste la rétroaction affine (Ridderhof) et la replanification (nous), et explique les profils de marge opposés ?
