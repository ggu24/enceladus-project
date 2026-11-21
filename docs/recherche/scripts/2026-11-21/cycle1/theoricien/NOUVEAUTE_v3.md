# Énoncé de nouveauté v3 : P25 + A″ (Théoricien, 21 nov., cycle 1)

Ce texte remplace l'énoncé v2 (`scripts/2026-11-19/cycle1/reviewer/NOUVEAUTE_v2.md` §5). Il reste **[À CONSOLIDER]** : le confirmatoire n'est pas fini, et Açıkmeşe et al. 2011 et Carson 2008 ne sont pas lus. Sigles : EKF (filtre de Kalman étendu), IMU (centrale inertielle), MC (Monte Carlo), MPC (Model Predictive Control), RTI (Real-Time Iteration), TRN (Terrain-Relative Navigation), CR3BP (problème restreint circulaire à trois corps).

## Ce que fait chaque antériorité lue, et ce qui reste à nous

| Référence (lue) | Ce qu'elle fait déjà | Ce qu'elle ne fait pas, et que P25 + A″ font |
|---|---|---|
| Ridderhof & Tsiotras 2021 (thèse ch. 2, SciTech 2019) | Marge de manette **stochastique et variable dans le temps**, dimensionnée sur la covariance de commande pour borner la probabilité de saturation d'une rétroaction affine (lemme 2.3.4, th. 2.3.5, éq. 2.37–2.48) [VÉRIFIÉ : journal du 19, lu en entier] | Ni filtre ni replanification : état connu, bruit brownien centré (§2.2, §2.5) ; re-résolvabilité affirmée sans preuve (§2.1) ; leur marge croît en fin de trajectoire (fig. 2.8). Nous : réserve **libérée** entre replanifications, dimensionnée sur les sauts d'innovation de l'EKF, profil décroissant $\beta^\star$, certificat $m_j$ |
| Leung & Kolmanovsky 2023 (leung2023tdo) | **Le mécanisme de P25** : marge décroissante $\beta_k$ dont la libération $\beta_k - \beta_{k+1}$ absorbe une perturbation bornée ; arbitrage à budget fixe (Th. 15, Rem. 17) [VÉRIFIÉ : journal du 16, « Après la nuit »] | Marge sur la fonction valeur, contraintes d'entrée seules, état mesuré, perturbation bornée, trois profils réglés à la main. Nous : marge sur la norme de poussée avec contraintes dures (boîte terminale, plancher, trust region), version probabiliste nourrie par l'EKF, $\beta^\star$ alloué par un programme log-concave |
| Green & Lindberg 2018 (green2018acp) | **Estimation en vol de l'efficacité moteur par l'IMU**, réinjectée dans l'allocation et le guidage (§IV, éq. 10–17) ; identifiabilité seulement avec une manœuvre d'excitation (§IV.C, §V.A) [VÉRIFIÉ : journal du 19 l. 193, lu en entier] | Pas d'optimisation convexe, pas de garantie, lissage au lieu d'un filtre de navigation (§VII). Nous : l'estimé $\hat\delta$ entre dans la **borne d'autorité** $\min(1-\beta_j, 1-\hat\delta)T_{\max}$ d'un guidage convexe re-résolu. C'est la borne qui donne la marge, +9,6 m de $h_{\min}$ [+7,4 ; +11,7] (ablation du 20, cycle 1) |
| Gao et al. 2026 (gao2026robmass) | Guidage convexe robuste aux incertitudes de **masse et d'Isp** (±1,05 % d'accélération) : resserre le cône et le point terminal (éq. 52–64) [SUPPOSÉ : lu par WebFetch, figures non vues, ne compte pas comme lu en entier] | Autorité de poussée nominale (éq. 35–36), pas d'estimation en ligne, infaisabilité traitée par allongement du temps sans certificat (§4.4), MC sans statistique. Nous : autorité estimée et réservée, re-résolvabilité mesurée |

## Ce qui est à nous (à écrire ainsi)

1. Une **chaîne convexe séquentielle** d'une orbite de libration Saturne–Encelade (CR3BP) jusqu'au sol, avec un EKF dans la boucle, évaluée par MC **pré-enregistrés** (taux et bornes de Clopper-Pearson, graines appariées, comparaison à une loi de type Apollo figée).
   - [À CONSOLIDER : « first » repose sur la recherche des nuits 15–18, pas sur une revue systématique.]
2. Un estimé **multiplicatif** d'efficacité moteur dans la borne d'autorité d'un guidage convexe re-résolu, avec une couverture de re-résolvabilité **mesurée** (marginale) : 94,2 % [89,3 ; 97,2] à $\delta$ = 0 et 70,0 % [62,4 ; 76,9] à 2 %. Rien n'est certifié avant le nœud 28.
   - [VÉRIFIÉ : `ROADMAP.md`, ligne « Certificat P25 »]
3. P25 comme **transposition citée** de leung2023tdo à la réserve de poussée sous contraintes dures, avec deux ajouts : la version probabiliste (sauts d'innovation de l'EKF) et l'allocation $\beta^\star$.
4. Une **limite d'estimation**, énoncée et testée :
   - A″ ne vaut que si l'estimation de $\delta$ est séparée du biais d'accéléromètre axial ;
   - avant la TRN, cette séparation est limitée par le prior : $\sigma_\delta \approx \sigma(b_{v,\parallel})/\lVert u\rVert$ (lemme 0″, `LEMME_0pp.md`) ;
   - c'est l'analogue, dans un filtre de navigation, du besoin d'excitation de Green & Lindberg (§IV.C) [SUPPOSÉ : rapprochement de ma part, à confirmer en relisant leur §IV.C].

**Phrase proposée** (anglais, pour l'introduction) : *« We place a multiplicative engine-efficiency estimate inside the thrust-authority bound of a re-solved convex guidance problem, and size a thrust reserve released between real-time replans from the navigation filter's innovation statistics — a transposition of the released-margin mechanism of shrinking-horizon MPC [Leung & Kolmanovsky 2023] to hard-constrained landing; stochastically derived throttle margins are due to Ridderhof and Tsiotras [2021]. Re-solvability is measured (marginal coverage) on pre-registered closed-loop Monte Carlo campaigns with the EKF in the loop, not guaranteed. »*

Expressions interdites (inchangées depuis le 19–20) : « novel reserve », « guarantees recursive feasibility », « first » sans réserve, « stochastic throttle margin » sans citer Ridderhof.

## Ce qui reste à vérifier contre Açıkmeşe, Carson & Bayard 2011 et Carson 2008 (non lus)

D'après les citations secondaires seulement, ils donnent une **re-résolvabilité déterministe** pour une incertitude bornée, par une partition fixe de la commande $U_o + U_f \subseteq U$, avec un mode de sûreté. [SUPPOSÉ : thèse de Ridderhof §1.1.1 réf. [34], `PAPIERS_A_TROUVER.md` l. 19–25, Q87 ; aucun des deux textes n'est lu.] Avant toute phrase sur P25, il faut vérifier :

1. **Partition fixe ou libérée ?** Si leur $U_f$ décroît au fil des replanifications, le mécanisme de P25 est chez eux dès 2008–2011, et la citation de leung2023tdo ne suffit plus.
2. **Incertitude multiplicative sur l'actionneur.** Les « incrementally conic uncertainties » couvrent-elles une incertitude sur $B$, du type $(1-\delta)u$ ? Si oui, A″ (estimer plutôt que robustifier) doit être présenté comme une alternative à leur robustification, avec un argument d'ergols.
3. **Retour d'estimé.** Traitent-ils un état estimé (sauts d'estimé, covariance), ou seulement un état mesuré ? C'est notre ajout le plus net si leur état est mesuré.
4. **Contraintes terminales dures et horizon décroissant.** Leur application porte sur les petits corps (opérations de proximité), pas sur l'atterrissage à temps final fixé.
5. **Énoncé probabiliste.** Une version en probabilité ou une couverture mesurée existe-t-elle ?

S'ils couvrent les points 1 et 3, P25 se réduit à « application et mesure » ; A″ (point 2 de la section précédente) et la limite d'estimation (point 4) restent.

## Papiers inaccessibles (cette nuit)

- **Carson 2008**, thèse Caltech, https://thesis.library.caltech.edu/1664/2/Carson_Thesis_2sided.pdf : `CONNECT tunnel failed, response 403` (proxy, 02:24). Lien ouvert légal ; à déposer par Aug.
- **Açıkmeşe et al. 2011**, IJRNC 21(5), doi:10.1002/rnc.1613 : Wiley, non retenté (bloqué les nuits précédentes, Q72).
