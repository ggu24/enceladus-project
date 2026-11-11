# Carte des problèmes

Les problèmes ouverts trouvés dans les papiers récents, les retours de missions, les feuilles de route et les forums. Ils sont classés par pertinence pour notre cas : guidage convexe d'atterrissage au pôle Sud d'Encelade, depuis les orbites de Boone, avec le lander ENCORE.

Chaque nuit complète cette carte : elle ajoute des problèmes, ajoute des preuves aux problèmes existants, et en déclasse. Un problème n'entre ici qu'avec au moins une source.

## Format d'une entrée

### P<n>. Titre court
- **Énoncé** : le problème en 2 ou 3 phrases.
- **Qui y travaille** : papiers récents (lien, année), groupes.
- **Pourquoi c'est dur** : obstacle mathématique, numérique, matériel ou opérationnel.
- **Pourquoi les méthodes actuelles n'y arrivent pas** : limite observée, avec la source.
- **Preuves** : sources, chacune taguée par nature : papier (texte intégral ou abstract seulement), retour de mission, feuille de route, forum ou actu (preuve faible).
- **Pertinence pour Encelade** : 1 à 5, avec la justification.
- **Angle possible** : piste, sans solution détaillée à ce stade.
- **Statut** : `piste sérieuse` / `à creuser` / `déjà résolu` / `hors sujet`.
- **Vu le** : dates des journaux.

## Classement

Sigles de cette page : SCvx (Successive Convexification), CS (covariance steering), TCM (Trajectory Correction Maneuver), OD (Orbit Determination), SDP (Semidefinite Programming), SOCP (Second-Order Cone Program), MC (Monte Carlo), CR3BP (Circular Restricted Three-Body Problem), RCS (Reaction Control System), MPC (Model Predictive Control), LCvx (Lossless Convexification), PIPG (Proportional-Integral Projected Gradient), HPSC (High Performance Spaceflight Computing), T/W (rapport poussée/poids), LMI (Linear Matrix Inequality), KKT (conditions de Karush-Kuhn-Tucker), CVaR (Conditional Value at Risk), WCET (Worst-Case Execution Time), EKF (Extended Kalman Filter), HDL (Hazard Detection Lidar), DPP (Disciplined Parametrized Programming, CVXPY), DQG (Dual Quaternion Guidance), STM (State Transition Matrix).

| Rang | Problème | Pertinence | Statut | Dernière mise à jour |
|---|---|---|---|---|
| 1 | P1. Corrections autonomes pendant le vol balistique de ~6 h, par CS autour du SCvx nominal, cible = ce que le freinage peut absorber | 5 | piste sérieuse | 2026-11-11 |
| 2 | P2. Boucle fermée pendant le freinage sous erreur de navigation, à marge de poussée faible (T/W 1,47) | 4 | à creuser | 2026-11-11 |
| 3 | P3. Budget de calcul par phase : SCvx complet pendant le vol balistique, re-résolution courte pendant le freinage | 4 | à creuser | 2026-11-11 |
| 4 | P4. Critère d'arrêt et queue de convergence du SCvx | 3 | à creuser | 2026-11-11 |
| 5 | P5. Guidage qui crée de l'observabilité pour la navigation terminale | 2–3 | à creuser | 2026-11-11 |
| — | P6. Solveur conique rapide embarqué / GPU / FPGA pour la descente propulsée | 2 | déjà résolu | 2026-11-11 |
| — | P7. Warm start appris (réseau) pour le SCvx | 1 | déjà résolu | 2026-11-11 |
| — | P8. Divert terminal avec atteignabilité | 2 | déjà résolu (sur abstract) | 2026-11-11 |
| — | P9. Simple précision impossible sur l'arc balistique | — | hors sujet (réfuté) | 2026-11-11 |

## Problèmes

### P1. Corrections autonomes pendant le vol balistique, par covariance steering
- **Énoncé** : entre la désorbitation à l'apoapse et le début du freinage, ~5,7 h de vol balistique en CR3BP amplifient toute erreur (1 cm/s → ~606 m au début du freinage). Placer 1 à 3 TCM à bord, sous navigation (OD), pour que la dispersion à l'entrée du freinage reste dans ce que le freinage à T/W 1,47 peut absorber, avec les ergols totaux ≤ 274 kg tenus en probabilité.
- **Qui y travaille** : Oguri & Lantoine (arXiv:2602.18416, 2026 ; OD + commande en boucle fermée, métrique $\Delta V_{99}$, forme par blocs de Cholesky, transfert interplanétaire) ; Martinelli et al. (JGCD 2026, DOI 10.2514/1.G009049, LUMIO, résumé seulement) ; Ridderhof & Tsiotras (CS en descente propulsée martienne, résumé seulement) ; Kumagai & Oguri 2025 (NRHO → halo). Ensemble atteignable de points d'allumage : Chung, Echigo, Açıkmeşe (arXiv:2503.11862, abstract).
- **Pourquoi c'est dur** : $\mathrm{cond}(\Phi) = 3{,}67\cdot10^9$ sur l'arc, donc $\mathrm{cond}(\Phi P_0 \Phi^\top)$ jusqu'à ~$10^{19}$ : une LMI sur la covariance pleine est singulière même en double précision ; il faut $N_s \ge 8$ segments (cond par segment ≤ $1{,}1\cdot10^7$) ou la forme Cholesky. Un SDP coûte ~30× le SOCP nominal.
- **Pourquoi les méthodes actuelles n'y arrivent pas** : appliquées aux transferts (poussée faible, nœuds espacés de jours) ; aucune ne couple la dispersion d'entrée à la faisabilité d'un freinage jusqu'au sol (recherche non exhaustive).
- **Preuves** :
  - mesures de la nuit : gaussianité de la dispersion jusqu'à $\sigma_{\delta v} \approx 1$ m/s (écart de covariance 2,7–2,9 %, 2000 tirages CR3BP), cassée à 3 m/s (17,5 %) ; cond par segment ($N_s$ = 1, 2, 4, 8, 16 : $3{,}7\cdot10^9$ → $2{,}0\cdot10^6$) [scripts du Théoricien, journal 2026-11-11] ;
  - retour de mission : Philae (2014), 7 h de balistique sans correction, 118 m d'écart à la cible (Muñoz et al., ISSFD 2015) ; OSIRIS-REx TAG (2020), manœuvres Checkpoint/Matchpoint recalculées à bord (Berry et al., AAS 20-088, NTRS 20200000774, Table 6) ;
  - délai lumière Terre–Saturne 67–92 min aller (calcul) ;
  - papier, lu partiellement : Oguri & Lantoine 2026, §1.
- **Pertinence pour Encelade** : 5. C'est la phase propre au cas (aucun équivalent lunaire), et le terrain « incertitude » d'Aug.
- **Angle possible** : SDP segmenté autour du nominal SCvx ; cible terminale = ensemble de faisabilité du freinage ; contrainte d'ergols en probabilité. Attention : le nominal consomme déjà 278–306 m/s sur les 347 m/s d'un plein, il ne reste que ~41–70 m/s pour corrections et dispersion. Une TCM de 1 cm/s = 0,06 s à 500 N : RCS nécessaire.
- **Statut** : `piste sérieuse` (nouveauté à confirmer contre Tomita 2026 et Martinelli 2026, lus en abstract).
- **Vu le** : 2026-11-11.

### P2. Boucle fermée pendant le freinage, marge de poussée faible
- **Énoncé** : suivre le nominal pendant ~30 min de freinage sous erreur de navigation, en tenant les contraintes terminales ; à T/W 1,47, resserrer les contraintes (tube, marges en probabilité) peut rendre le problème infaisable.
- **Qui y travaille** : SPLICE/NASA, Doll et al. 2024 (DQG, SCvx 6-DoF, NTRS 20230016186).
- **Pourquoi c'est dur** : marge de poussée faible ; bornes en probabilité conservatrices (Boole 2,1× trop prudent en probabilité, ellipsoïde 40× sur un cas jouet de 40 contraintes corrélées, mesure du Théoricien).
- **Pourquoi les méthodes actuelles n'y arrivent pas** : Doll 2024 §VI.C : 0 % de violation sur le plan, mais 25 % (vitesse verticale) et 48,2 % (tilt) sur l'état vrai, faute de suivi et de marges ; les auteurs recommandent de durcir les contraintes, sans méthode.
- **Preuves** : papier lu en entier (Doll 2024) ; navigation qui limite la précision terminale (Ward et al. 2024, §V–VI, lu en entier) ; échecs IM-2 et ispace M2 dus aux capteurs d'altitude (actus, preuve faible).
- **Pertinence pour Encelade** : 4.
- **Angle possible** : suivi LTV + resserrement calibré par MC sur notre rejeu CR3BP ; lien direct avec la covariance d'entrée de P1. Objection : chez Doll, les violations viennent d'un défaut d'architecture (pas de suivi), preuve d'ouverture faible.
- **Statut** : `à creuser`. **Vu le** : 2026-11-11.

### P3. Budget de calcul par phase
- **Énoncé** : le SCvx apoapse → sol tient-il sur un processeur de vol ? Mesure de la nuit : le solveur conique ne pèse que ~1 % du temps ; la discrétisation (STM en Python) ~88 %, CVXPY ~11 %. Le vol balistique laisse des heures pour un SCvx complet ; le point dur est une re-résolution pendant le freinage (intervalles de 45 s).
- **Qui y travaille** : Li, Xu, Shen, Gong (arXiv:2607.25260 et 2608.10395, 2026 : 68 µs en convexe condensé, 374 µs en SCvx float32, sur PC) ; QOCO (Chari & Açıkmeşe, arXiv:2503.12658 : ~10× plus lent sur ARM que sur PC) ; SeCO sur l'ordinateur de vol SPLICE (actu UW, preuve faible).
- **Pourquoi c'est dur** : aucun chiffre publié sur processeur durci sauf Chen et al. (TAES 2023, ~0,6 s, cité de seconde main) ; facteurs RAD750/HPSC seulement estimés (×25–170 sous un Xeon).
- **Preuves** : NASA Civil Space Shortfall Ranking 2024 (doc d'agence) : « High Performance Onboard Computing » (ID 1554) rang 3, « Autonomous Guidance and Navigation for Deep Space Missions » (1531) rang 11, « Advanced Algorithms and Computing for Precision Landing » (1562) rang 26 ; mesures sur notre code (journal 2026-11-11).
- **Pertinence pour Encelade** : 4. Plutôt un **résultat de section** du papier qu'un problème ouvert.
- **Angle possible** : second membre compilé, CVXPY paramétré (DPP : canonicalisation 176 → ~2 ms), cache sur rejet (~25 % du temps), intervalles parallèles ; mesurer, ne plus extrapoler.
- **Statut** : `à creuser`. **Vu le** : 2026-11-11.

### P4. Critère d'arrêt et queue de convergence du SCvx
- **Énoncé** : les théorèmes (Mao et al. 2016, lu en entier ; GuSTO, SCvx* lus en partie) donnent une convergence vers un point stationnaire sans borne sur le nombre d'itérations. Notre code s'arrêtait sur effondrement de la trust region, ce qui ne certifie rien.
- **Preuves** : bug trouvé cette nuit (linéarisation incohérente, erreur de modèle en $O(\Delta)$ au lieu de $O(\Delta^2)$), corrigé : 224,97 → 219,62 kg sur la NRHO L2 ; il reste ~80 itérations à $\rho \approx 0{,}2$–$0{,}36$ pour 1,2 % (journal 2026-11-11).
- **Pertinence pour Encelade** : 3. Ingénierie (critère KKT) ; une borne d'itérations certifiée serait de la recherche mais hors de portée en 10 nuits.
- **Statut** : `à creuser`, priorité basse. **Vu le** : 2026-11-11.

### P5. Guidage qui crée de l'observabilité
- **Énoncé** : en 3-DoF à moteur fixe, viser un capteur lié au corps vers le site devient une contrainte conique sur la poussée ; l'imposer quand la navigation en a besoin.
- **Preuves** : Ward et al. 2024 §V–VI (l'incertitude de position ne converge plus après le scan, lu en entier) ; Doll 2024 §VI.D (ligne de visée relâchée) ; shortfalls 1571 (rang 24) et 1573 (rang 25).
- **Pertinence pour Encelade** : 2–3 (il faut un modèle de capteur d'ENCORE).
- **Statut** : `à creuser`, plus tard. **Vu le** : 2026-11-11.

### P6. Solveur rapide embarqué / GPU / FPGA — `déjà résolu`
- Descente propulsée sous la milliseconde (Li 2026 ×2) ; GPU plus rapide que le CPU seulement au-delà de ~$10^5$ non-zéros (Chari 2026, QOCO-GPU, §3.2, §4, lu en entier), notre SOCP en a 7096 ; chez nous le solveur pèse 1 %. Vu le 2026-11-11.

### P7. Warm start appris — `déjà résolu`
- Volé sur l'ISS (Banerjee et al. 2025, lu en entier) : −50 à −60 % d'itérations sur du non convexe, aucun gain sur du convexe, pire hors distribution (Tableau I) ; T-PDG, T-SCvx, TOAST (abstracts). Le solveur n'est pas notre goulot. Vu le 2026-11-11.

### P8. Divert terminal avec atteignabilité — `déjà résolu` [SUPPOSÉ : abstract seulement]
- Tomita, Elango, Vinod, Di Cairano, Weiss, AIAA SciTech 2026, DOI 10.2514/6.2026-0328 (MERL TR2026-014) : ensembles contrôlables précalculés par zonotopes et LCvx, faisabilité récursive ; reciblage par frontière de contrôlabilité sur Chandrayaan-3 (arXiv:2605.29412, abstract). Vu le 2026-11-11.

### P9. Simple précision impossible sur l'arc balistique — `hors sujet` (réfuté)
- Hypothèse du Reviewer ($\kappa\varepsilon \approx 440$) réfutée par mesure : $\Phi$ arrondie en float32 → erreur relative $1{,}9\cdot10^{-8}$ ; STM intégrée en float32 → $2\cdot10^{-6}$ (~1 mm sur 606 m) ; ciblage inverse ≤ $4\cdot10^{-6}$. Seule la covariance pleine pose problème (voir P1). Vu le 2026-11-11.
