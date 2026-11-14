# Veille A, cycle 2 : fiches

## ridderhof2020csof : Ridderhof, Okamoto, Tsiotras, « Chance Constrained Covariance Control for Linear Stochastic Systems With Output Feedback », IEEE CDC 2020, arXiv:2001.04544v2
PDF : https://arxiv.org/pdf/2001.04544 (lu en entier : p1/p.pdf, c1.txt). Catégorie : `04 Incertitude - robuste, covariance, chance constraints`.

Ce que le papier couvre :
- Système linéaire en temps discret, variant dans le temps, bruits gaussiens de processus et de mesure, filtre de Kalman.
- Commande affine en l'historique de l'état filtré (éq. 32) et paramétrisation $F=K(I-BK)^{-1}$ de Skaf & Boyd (éq. 42).
- Moyenne terminale imposée et covariance terminale bornée $P_N\le P_f$, avec $P_f>\tilde P_N$ nécessaire (§II.B).
- Contraintes de chance sur des demi-plans d'état, découpées par l'inégalité de Boole (conservatrice, éq. 33) puis traduites en contraintes coniques du second ordre (éq. 55).
- Résultat : le problème est un programme convexe (Th. 3.1). Message central (§III, après éq. 55) : quand les contraintes de covariance ou de chance sont actives, la commande optimale dépend du modèle de mesure et du bruit de processus, donc la séparation au sens LQG et l'équivalence certaine tombent.
- Exemple : double intégrateur, N = 20, YALMIP + MOSEK, sans aucun chiffre de temps de calcul ni de MC (§IV).

Ce qu'il ne couvre pas :
- Aucune borne sur la commande, ni dure ni en probabilité (Remarque 1 : « facile à étendre », renvoi aux réf. 20 et 22). En particulier, pas de borne inférieure non convexe de poussée ni de LCvx.
- Information indépendante de la trajectoire : $\tilde P_k$ ne dépend pas de la commande (texte après éq. 19), et $C_k$, $D_k$ sont donnés.
- Pas de descente, pas de dynamique non linéaire, pas de masse.
- Pas de problème inverse (choisir $D_k$ ou la cadence de mesure pour une probabilité de succès donnée), alors que $D_k$ n'entre que par $\tilde P_k$ dans les contraintes.
- Limites relevées par les auteurs : conservatisme de Boole, coût $O(N^2 n_x n_u)$ (F en bloc diagonal ou en bande pour réduire), régions non convexes reportées à des travaux futurs (§V).

Pertinence Encelade : 4/5 pour P24. C'est la forme convexe de base de « fin de freinage sous connaissance imparfaite », mais sans bornes de poussée ni lien avec la spécification des capteurs.

## luo2025dlcvx : D. Luo, K. Echigo, B. Açıkmeşe, « Revisiting Lossless Convexification: Theoretical Guarantees for Discrete-time Optimal Control Problems », arXiv:2410.09748v2 (31 mars 2025, soumis à Automatica)
PDF : https://arxiv.org/pdf/2410.09748 (lu en entier : p2/p.pdf, c2.txt). Catégorie : `01 LCvx - atterrissage propulse`. Différent de Luo, Spada & Açıkmeşe arXiv:2501.06931 (pointage), qui est déjà au registre.

Ce que le papier couvre :
- Système LTI en temps discret avec bloqueur d'ordre zéro, $\rho_{min}\le g(u_i)\le\rho_{max}$ avec $g$ convexe, $t_f$ fixé (§2).
- Condition suffisante d'exactitude au nœud i : $B^\top\eta_i^*\neq0$, avec $\eta_i^*=A^{\top(N-i)}\eta_N^*$ (Th. 10).
- Distinction cas « normal » / cas « long horizon » (Déf. 13).
- Cas normal : après une perturbation aléatoire arbitrairement petite des valeurs propres de A, au plus $n_x-1$ nœuds violent la contrainte, avec probabilité 1 (Th. 20). Borne serrée pour $n_u=1$ (contre-exemple du §6.2, 3 violations sans perturbation).
- Cas long horizon : recherche par dichotomie sur l'instant de commutation $t_s$ (§5, Th. 30).
- Effet des violations sur l'état final en $O(t_f/N)$ (Th. 23, Remarque 24). Atterrissage lunaire avec N = 10 : 1 violation ; avec N = 50 et 500 : 1 violation ; avec N = 30 et 300 : aucune (§6.1).

Ce qu'il ne couvre pas :
- La commande est le rapport poussée/masse, sans dynamique de masse, et les bornes $\rho_{min}$, $\rho_{max}$ sont constantes (§6.1). Donc pas de borne dépendant de l'état $\rho(m)$, ni de $\rho'<0$.
- Pas de contraintes d'état, pas de dynamique variant dans le temps.
- L'hypothèse 25 du cas long horizon n'est pas vérifiable a priori (§6, laissé ouvert).
- Les auteurs annoncent l'extension à d'autres non-convexités comme travail futur (§1).

Pertinence Encelade : 4/5 pour le candidat 3. Le cadre lagrangien de dimension finie (Th. 9–10, Lemme 19) est l'outil exact pour attaquer P18 en temps discret, et la question $\rho(m)$ y reste ouverte.
