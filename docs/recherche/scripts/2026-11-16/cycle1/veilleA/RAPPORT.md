# Veille A — 16 nov. 2026, cycle 1 (préprints, P25)

Sigles : MPC (Model Predictive Control, commande prédictive), SHMPC (Shrinking-Horizon MPC, horizon décroissant), VH-MPC (Variable-Horizon MPC), RPI (Robust Positively Invariant, ensemble robustement invariant), EKF (Extended Kalman Filter), COCP (Constrained Optimal Control Problem), SK (station keeping), INDI (Incremental Nonlinear Dynamic Inversion), RTI (Real-Time Iteration), SCP (Sequential Convex Programming).

## 1. Résumé (5 lignes)
1. 5 préprints arXiv nouveaux (fév. 2025 → nov. 2026) lus en entier ; aucun n'est dans LITTERATURE.md (2604.23013 trouvé puis écarté : c'est aklan2026, déjà au registre).
2. **Pas de menace directe pour P25** : aucun ne dimensionne une marge de commande à partir de la covariance d'innovation d'un filtre, ni ne traite la faisabilité à horizon décroissant sous saut d'estimé avec poussée saturée.
3. Deux antériorités proches à citer : schitz2026shmpc (SHMPC robuste à tube + étage de toucher et ensemble terminal par atteignabilité arrière, état supposé connu) et doodeman2026rvhmpc (VH-MPC robuste, Prop. 1 par séquence décalée ; écrivent que la garantie ne tient plus quand la perturbation sort de $\mathcal W$).
4. Outils réutilisables : resserrement $\mathcal U\ominus K\mathcal E$ (= réserve de poussée fixe), ensembles d'erreur d'estimation propagés (dey2026adtube §IV.A), et l'hypothèse « $u_{\max}$ assez grand » de shimane2025skmpc (Prop. 1), qui est exactement ce que P25 doit remplacer par un lemme quantitatif.
5. Positionnement proposé : P25 = tube *variable dans le temps*, de section déduite de la covariance d'innovation (contrainte de chance), sur horizon décroissant, avec réserve **libérée** ; la littérature lue n'offre que des tubes fixes, une erreur d'estimation bornée au pire cas, ou une autorité supposée suffisante.

## 2. Affirmations numérotées
1. Doodeman et al. resserrent l'entrée par $\mathcal U\ominus K\mathcal E$ avec un RPI $\mathcal E$ **fixe**, indépendant de l'horizon [VÉRIFIÉ : §III, éq. (6e) ; §IV-B].
2. Leur Prop. 1 (faisabilité récursive avec recherche d'horizon restreinte $N_k\in[N^*_{k-1}-1\pm\Delta N]$) repose sur la séquence décalée et l'égalité terminale $z_k(N_k)=r(k+N_k)$ ; $\Delta N=0$ redonne le SHMPC standard [VÉRIFIÉ : §III, éq. (6f–g), Prop. 1 et preuve].
3. Dans leurs simulations Gazebo, l'état vrai est fourni au MPC (seule la plateforme est estimée par EKF) [VÉRIFIÉ : §V-C].
4. Ils écrivent que les perturbations sortent de $\mathcal W$ en expérience, que l'extension de la recherche d'horizon sert de repli, et que ce repli n'est pas couvert par la garantie [VÉRIFIÉ : §IV-D fin, §V-E].
5. Succès Gazebo : 92,9 % avec $\Delta N=0$, 0 % en évaluant tous les horizons (retards de calcul) [VÉRIFIÉ : Tab. IV].
6. Schitz et al. garantissent un temps de manœuvre fixé $N_0$ par SHMPC à tube (RPI constant) et move blocking, si le premier problème est faisable [VÉRIFIÉ : §II-A, éq. (6) et renvoi à leur réf. [5]].
7. Leur ensemble terminal est l'ensemble des états nominaux depuis lesquels un **contrôleur de toucher** linéaire garantit un toucher sûr dans une fenêtre de $N_{TD}$ pas, calculé par atteignabilité arrière avec resserrement par $\mathcal Z$ [VÉRIFIÉ : §IV-C, éq. (24)–(28)].
8. Ils notent que si l'ensemble terminal resserré est vide, aucun toucher sûr ne peut être garanti avec ces paramètres [VÉRIFIÉ : Remarque 4].
9. Leur contrôleur auxiliaire ajoute un retour d'estimé de perturbation $-K_d\hat d$, intégré à l'état augmenté pour le calcul du RPI [VÉRIFIÉ : §IV-A, éq. (16)–(21)].
10. Les erreurs de prédiction de l'estimateur (mouvement du navire) sont explicitement laissées en travail futur [VÉRIFIÉ : §VI].
11. Shimane et al. prouvent la faisabilité récursive de leur SKMPC NRHO seulement « pour $u_{\max}$ assez grand » ; l'argument est que l'écart entre ensembles terminaux successifs est petit devant l'autorité [VÉRIFIÉ : §III-C, Prop. 1 et paragraphe suivant].
12. Leur boucle est en retour de sortie (EKF distance/vitesse radiale) mais la faisabilité sous saut d'estimé n'est évaluée que par Monte Carlo ; $u_{\max}=1$ m/s [VÉRIFIÉ : §II-D, §V-B à V-D].
13. Ils traitent chaque manœuvre incertaine comme une « remise à zéro partielle » de l'EKF [VÉRIFIÉ : §II-D.4].
14. Dey & Bhasin resserrent les contraintes d'état par des ensembles d'erreur d'estimation propagés $\tilde{\mathcal X}_{t,i}$, au pire cas (appartenance à un ensemble), pas par une covariance [VÉRIFIÉ : §IV-A, éq. (30)–(34)].
15. Ils écrivent que, quand l'estimé ponctuel change, l'argument de la solution décalée ne s'applique plus ; leur faisabilité récursive passe par un repli sur les estimés précédents [VÉRIFIÉ : §IV (intro), éq. (46), Th. 2, annexe IV].
16. Leur cadre est une régulation LTI à horizon fixe avec ensemble terminal invariant, pas un horizon décroissant [VÉRIFIÉ : §II, éq. (3), §IV-C].
17. Diz et al. identifient en fin de descente propulsée d'un lanceur réutilisable une inversion de phase de 180° (entrée → dérive latérale), propriété du véhicule et non du contrôleur ; c'est un problème de contrôle d'attitude aérodynamique, sans lien avec la faisabilité du guidage [VÉRIFIÉ : §III.A–D, §VI].
18. Dans leur MC, le guidage SCvx est calculé une fois puis gelé et la navigation est un modèle de performance [VÉRIFIÉ : §V.C.1].
19. Aucun des 5 papiers ne dimensionne une marge de poussée à partir d'une covariance d'innovation, ni ne fait varier la réserve dans le temps [VÉRIFIÉ : sur les 5 textes intégraux ; dynamic tubes cités comme alternatives non retenues par doodeman2026rvhmpc, Rem. 2].
20. Le resserrement des contraintes par la covariance d'un filtre de Kalman en MPC stochastique à retour de sortie (horizon glissant) est classique avant 2024 ; la nouveauté de P25 ne peut donc pas être « marge issue de la covariance » seule, mais doit porter sur horizon décroissant + saut d'innovation + réserve libérée + poussée saturée [SUPPOSÉ : de mémoire, papiers antérieurs non relus ; un titre de 2014 de ce type apparaît dans la recherche arXiv, 1408.6723, non ouvert].
21. Le « repli sur le plan précédent » que dey2026adtube utilise pour garantir la faisabilité est le remède jugé nuisible par notre Reviewer au cycle 2 du 15 nov. ; la différence tient sans doute à leur horizon fixe et à l'ensemble terminal invariant, que nous n'avons pas [SUPPOSÉ : interprétation].

## 3. Fiches

### schitz2026shmpc — pertinence 4, menace : non (mais antériorité à citer)
- **Réf.** P. Schitz, P. Mercorelli, J. C. Dauer, « Robust Helicopter Ship Deck Landing With Guaranteed Timing Using Shrinking-Horizon Model Predictive Control », arXiv:2602.22714v1 [cs.RO], 26 fév. 2026. Éditeur : arXiv (préprint ; DLR / Leuphana). DOI : aucun. PDF : https://arxiv.org/pdf/2602.22714 . **Lu en entier.**
- **Problème** : poser un hélicoptère sur un pont mobile à un instant imposé, sous perturbations bornées, avec garantie.
- **Pourquoi** : la cible n'est pas un équilibre ; le MPC à horizon glissant ne convient pas, et les VH-MPC existants sont trop coûteux ou sans garantie de timing (§I).
- **Méthode** : SHMPC à tube (RPI constant, Prop. 1 de Mayne et al.), move blocking (495 pas, 17 entrées libres), contrôleur auxiliaire à retour d'estimé de perturbation, ensemble terminal = ensemble d'atteignabilité arrière d'un contrôleur de toucher sur une fenêtre $N_{TD}$ (§II-A, §IV-A, §IV-C, Alg. 1). Simulation non linéaire midiARTIS, vent 8 m/s, solveur 4 ms max (§V).
- **Ce qui bloque (auteurs)** : erreurs de prédiction de l'estimateur non prises en compte ; pas encore d'essai en vol (§VI) ; ensemble terminal vide si les paramètres sont trop exigeants (Rem. 4).
- **Pour P25** : leur « étage de toucher » après la fin de l'horizon est un analogue formel de notre « atterrir où l'on est » sous la porte ; leur ensemble terminal par atteignabilité arrière donne une manière propre de définir la porte molle comme ensemble plutôt que comme égalités. Ils supposent l'état connu : le saut d'estimé n'est pas traité.
- **Catégorie** : `04 Incertitude - robuste, covariance, chance constraints`.

### doodeman2026rvhmpc — pertinence 3, menace : non
- **Réf.** S. Doodeman, N. Berkers, P. Chanfreut, E. Torta, D. Antunes, « Robust Variable-Horizon MPC for Landing a Multirotor UAV on a Moving Platform », arXiv:2609.34574v1 [eess.SY], 28 sept. 2026. Éditeur : arXiv (TU/e). DOI : aucun. PDF : https://arxiv.org/pdf/2609.34574 . **Lu en entier.**
- **Problème** : atteindre un état cible hors équilibre (pont incliné et mobile) sous perturbations bornées, en temps réel embarqué (Raspberry Pi 5, 20 Hz).
- **Pourquoi** : SHMPC et VH-MPC perdent la faisabilité récursive sous perturbation ; le VH-MPC robuste de Richards & How est trop coûteux (§I).
- **Méthode** : VH-MPC à tube RPI fixe (polytope de Trodden à normales issues d'un ellipsoïde invariant), recherche d'horizon dans un voisinage $\pm\Delta N$, découplage par platitude en sous-systèmes ≤ 3 états (§III, §IV, Prop. 1). Essais réels sur plateforme de Stewart (§V-D).
- **Ce qui bloque (auteurs)** : perturbations réelles hors de $\mathcal W$ → horizons infaisables, repli par extension de la recherche non couvert par la garantie (§V-E) ; tube fixe conservateur au toucher (Rem. 2, §V-E) ; mouvement 6-DoF complet non testé (§V-E) ; erreurs de mesure à intégrer plus tard (§VI).
- **Pour P25** : même mode d'échec que le nôtre, constaté et assumé : quand l'entrée réelle sort de l'ensemble supposé, la faisabilité tombe en fin d'horizon. Leur résultat Tab. IV ($\Delta N=0$ le plus fiable) appuie le choix d'un horizon décroissant simple. Pas de filtre sur l'état du véhicule dans la boucle.
- **Catégorie** : `04 Incertitude - robuste, covariance, chance constraints`.

### shimane2025skmpc — pertinence 3, menace : non
- **Réf.** Y. Shimane, S. Di Cairano, K. Ho, A. Weiss, « Revolution-Spaced Output-Feedback Model Predictive Control for Station Keeping on Near-Rectilinear Halo Orbits », arXiv:2502.05013v2 [eess.SY], 16 oct. 2025 (v1 fév. 2025 ; étend leur papier ACC 2025). Éditeur : arXiv (Georgia Tech / MERL). DOI : non indiqué dans le préprint. PDF : https://arxiv.org/pdf/2502.05013 . **Lu en entier** (prose intégrale ; fragments d'équations courts mal extraits par pdftotext).
- **Problème** : maintien à poste sur NRHO avec au plus une manœuvre par révolution, sans dérive de phase.
- **Pourquoi** : l'XAC (x-axis crossing control) de Gateway/CAPSTONE ne cible que 3 composantes et dérive en phase (§I, §II-E).
- **Méthode** : SOCP séquentiel (re-linéarisation par STM), coût économique $\sum\lVert u\rVert_2$, ensemble terminal ellipsoïdal à l'apolune $N_{rev}=8$ révolutions plus loin, condition de déclenchement, EKF distance/vitesse radiale avec fenêtres de poursuite (§III, §V-B, §V-C). MC 300 révolutions.
- **Ce qui bloque (auteurs)** : faisabilité récursive seulement pour « $u_{\max}$ assez grand » (Prop. 1) ; stabilité en boucle fermée non démontrée à cause de la structure économique (§III-C).
- **Pour P25** : c'est exactement la forme de garantie que P25 doit dépasser : leur preuve absorbe le saut d'estimé par une autorité supposée suffisante ; nous sommes saturés (T/W 1,47) et devons chiffrer la marge. Utile aussi côté orbite (même équipe MERL que lishkova2024 et tomita2026, NRHO, EKF dans la boucle).
- **Catégorie** : `05 Petits corps et lunes - dynamique, 3 corps, NRHO`.

### dey2026adtube — pertinence 2, menace : non
- **Réf.** A. Dey, S. Bhasin, « Output Feedback MPC with Adaptive Tubes », arXiv:2605.23661v1 [eess.SY], 22 mai 2026. Éditeur : arXiv (IIT Delhi ; gabarit IEEE Transactions). DOI : aucun. PDF : https://arxiv.org/pdf/2605.23661 . **Lu en entier** (corps et annexes I–VI).
- **Problème** : MPC à retour de sortie pour LTI à paramètres inconnus + perturbation additive, sans gain stabilisant commun à tout l'ensemble d'incertitude.
- **Pourquoi** : l'hypothèse de stabilisabilité quadratique commune restreint les ensembles admissibles (§I).
- **Méthode** : observateur adaptatif (estimés ponctuels + ensembles par appartenance), resserrement par ensembles d'erreur d'estimation $\tilde{\mathcal X}_{t,i}$, tube homothétique, critère de compatibilité des ingrédients terminaux successifs (41b), repli sur les estimés précédents (46) (§III–IV, Th. 2–4).
- **Ce qui bloque (auteurs)** : coût de calcul des mises à jour d'ensembles (Rem. 3–4, §VI) ; extension à d'autres classes de systèmes (§VI). Exemple numérique d'ordre 2 seulement (§V).
- **Pour P25** : fournit la mécanique « l'estimé saute → le problème change → la solution décalée ne suffit plus » (§IV intro), mais réglée par un repli et des bornes au pire cas, à horizon fixe. Outil possible : la propagation (31)–(34) des ensembles d'erreur, à remplacer chez nous par des ellipsoïdes de confiance issus de la covariance d'innovation.
- **Catégorie** : `04 Incertitude - robuste, covariance, chance constraints`.

### diz2026indi — pertinence 1, menace : non
- **Réf.** J. T. Diz, P. Rosa, P. Simplício, P. Acquatella, E.-J. van Kampen, S. Theodoulis, « Overcoming Fundamental Control Limitations in Powered Descent Flight through Robust Incremental Nonlinear Dynamic Inversion », arXiv:2611.08121v1 [eess.SY], 5 nov. 2026 ; accepté à AIAA SciTech 2027. Éditeur : arXiv / AIAA (à paraître). DOI : non encore attribué. PDF : https://arxiv.org/pdf/2611.08121 . **Lu en entier.**
- **Problème** : inversion de phase de 180° de la dérive latérale en fin de descente propulsée d'un lanceur réutilisable (RETALT) ; contrôle d'attitude/position latérale robuste.
- **Méthode** : condition analytique (éq. 14, 18, 20), INDI double boucle réglée par H∞, reconfiguration en simple boucle près du sol, MC 500 tirages (ESA-i4GNC), 100 % de succès (§III–V).
- **Ce qui bloque (auteurs)** : flexibilité et ballottement non traités (§V.C.1) ; reconfiguration choisie heuristiquement, allocation optimisée laissée en perspective (§IV.B).
- **Pour P25** : hors sujet (aérodynamique, pas de faisabilité de guidage) ; seul point commun : la perte d'autorité en fin de descente se lit comme propriété du véhicule (§III.D). Retenu uniquement parce que lu en entier ; à ne pas reporter au registre si la place compte.
- **Catégorie** : `07 GNC systeme - hardware, autonomie, missions`.

## 4. Ce qui n'a pas marché
- API arXiv (export.arxiv.org) : délai dépassé en HTTPS, redirection 301 en HTTP ; contourné par la page de recherche arxiv.org (tri par date d'annonce). Les listes « recent » par catégorie n'ont pas été parcourues à la main ; recherche par mots-clés seulement.
- Requêtes sans résultat utile : « powered descent estimation error MPC », « landing guidance state estimation uncertainty convex », « innovation covariance MPC constraint tightening », « input constraint tightening estimation error » (résultats hors sujet).
- 2604.23013 (Aklan et al.) trouvé puis écarté : déjà au registre.
- Le cœur de la menace (marge sur la covariance d'innovation) n'a pas de hit direct en préprints 2025–2026 ; la littérature plus ancienne de MPC stochastique à retour de sortie (resserrement par covariance de Kalman) n'a pas été relue (affirmation 20).

## 5. Livrables
- Ce rapport : `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/veilleA/RAPPORT.md`
- PDF et textes extraits : `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/veilleA/pdf/` (2602.22714, 2609.34574, 2502.05013, 2605.23661, 2611.08121).
- Lignes prêtes pour LITTERATURE.md : les 5 fiches ci-dessus (diz2026indi facultatif).

## 6. Papiers inaccessibles / pistes non lues
- Aucun papier bloqué parmi les 5. Pistes repérées, non ouvertes faute de priorité :
  - Schitz, Dauer, Mercorelli, « Robust Maneuver Planning With Scalable Prediction Horizons: A Move Blocking Approach », IEEE Control Systems Letters 8:1907–1912, 2024 ; arXiv:2408.08020 (ouvert). Source de la garantie de schitz2026shmpc ; avant nov. 2024 mais utile pour la preuve.
  - « Suboptimal Shrinking Horizon MPC with a Lower Hessian Condition Number from Adjustable Terminal Cost », arXiv:2512.03410 (déc. 2025, ouvert) : SHMPC sous-optimal, peut toucher la faisabilité en fin d'horizon (titre seulement) [SUPPOSÉ].
  - Greer & Sultan, « Shrinking Horizon MPC Method for Helicopter–Ship Touchdown », JGCD 43(5), 2020 ; Ngo & Sultan, VH-MPC hélicoptère, JGCD 45(4), 2022 (AIAA, payants ; cités par les deux papiers d'atterrissage).
  - Richards & How, « Robust variable horizon MPC for vehicle maneuvering », IJRNC 16(7), 2006 (Wiley) : base du VH-MPC robuste.
  - 1408.6723 (2014), MPC à retour de sortie de systèmes stochastiques : à ouvrir pour l'affirmation 20.

## 7. Questions pour Aug
1. Pour l'écriture de P25, préfères-tu formuler la porte molle comme **ensemble terminal par atteignabilité arrière d'un contrôleur de toucher** (forme schitz2026shmpc §IV-C) plutôt que comme pénalité ℓ1 sur 6 égalités ? Le lemme deviendrait « la réserve libérée garde l'état nominal dans cet ensemble ».
2. As-tu accès (ISAE) à la littérature MPC stochastique à retour de sortie (Cannon/Kouvaritakis, Farina et al.) pour vérifier l'affirmation 20 ? C'est le vrai test de nouveauté du dimensionnement $\beta(t)$.
3. Faut-il citer shimane2025skmpc côté orbite (même équipe MERL, NRHO, EKF dans la boucle) dans la section chaîne orbite → sol du candidat 1 ?
