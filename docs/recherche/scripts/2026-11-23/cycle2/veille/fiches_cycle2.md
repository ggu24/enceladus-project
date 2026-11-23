# Veille ciblée cycle 2 (nuit du 23 nov. 2026) : fiches

Résumés écrits avec nos mots. Citations < 15 mots. PDF et textes extraits dans `dl/`.

## Fiche 1 : li2026samds

- Référence : W.-B. Li (Tsinghua), D. Shen, S.-P. Gong (Beihang), « Dual-Thrust Switching Analytical Guidance Algorithm for Powered Landing with Attitude Smoothness Optimization », prépublication arXiv:2608.16000 [17 août 2026], 37 p.
- Éditeur : aucun (prépublication arXiv, pas de revue indiquée). DOI : aucun.
- PDF ouvert : https://arxiv.org/pdf/2608.16000
- Lu en entier : oui pour le texte, les algorithmes 1 et 2, les tableaux et les annexes A à C. Les équations des annexes B et C ont été parcourues, pas vérifiées une à une.
- Catégorie : `01 LCvx - atterrissage propulse` (autre choix possible : `06 MPC et guidage embarque`, vu l'argument du temps réel).
- Problème : guidage analytique 3-DoF d'un premier étage réutilisable avec deux niveaux de poussée (rapport n = 3), en minimisant les variations d'attitude (∫ des dérivées secondes de tangage et de lacet au carré, Problème 1, §III).
- Motivation : les méthodes numériques (SCP, pseudospectral) sont lourdes à bord et donnent des attitudes agitées. Le mode bi-poussée, utilisé par le premier étage de Starship et par New Glenn (§I), limite la modulation profonde demandée au moteur.
- Méthode : le Théorème 1 (preuve en annexe A) montre que tangage et lacet optimaux sont cubiques par morceaux, sous des hypothèses de petits angles et de faible variation de masse. Le problème se réduit à 16 coefficients en forme fermée (Éq. 25–40) et à une quartique en t_go (Éq. 22, annexe C). La descente a trois phases (§III, Fig. 2, Algorithme 2) :
  1. Pré-activation : à chaque cycle, le guidage résout le problème « QLP » à poussée nominale, hauteur finale libre, et calcule la hauteur r_yt atteinte à vitesse nulle. Il allume quand r_yt ≤ 0.
  2. Haute poussée : la poussée est fixe et égale à n·T. La contrainte de hauteur est tenue en réglant la part de temps κ entre les deux phases, par Newton (Éq. 42–43).
  3. Basse poussée : κ est gelé et la magnitude T est recalculée à chaque cycle pour tenir la hauteur (Éq. 44).
  - Les canaux horizontaux (x, z) sont tenus par l'attitude (Éq. 23–24, 36, 40). Les auteurs ajoutent des contraintes auxiliaires (Éq. 15–16) pour que le profil d'attitude ne change pas l'incrément de vitesse sur l'axe vertical. Ce découplage vertical/horizontal est construit à dessein.
  - Une correction aérodynamique par polynômes s'ajoute (§V.F, Algorithme 1).
- Résultats : 0,56 ms en MATLAB (§VII.A). Sur 1000 tirages Monte-Carlo, la poussée en phase basse reste dans 97–105 % du nominal, la vitesse verticale au contact entre 0,25 et 0,55 m/s, l'erreur horizontale sous 0,6 mm (§VII.B, Fig. 11).
- Ce qui bloque encore (aucune section « limites » ; à lire en creux) :
  - validité du Théorème 1 sous ses préconditions, vérifiées a posteriori (Éq. 53) ;
  - écart à la solution « précise » dû à l'approximation aérodynamique (§VII.A, Fig. 8) ;
  - aucun traitement si T calculé par l'Éq. 44 sort des bornes, et aucune analyse de faisabilité ;
  - la conclusion (§VIII) ne liste pas de travaux futurs.
- Pertinence Encelade : 2/5. Le volet aérodynamique est sans objet (pas d'atmosphère). Le critère d'allumage par hauteur d'arrêt prédite et la répartition « vertical par la magnitude, horizontal par la direction » sont transposables à la phase terminale.
- Verdict mécanisme (`nurel`) : ABSENT.
  - La seule réserve est une marge fixe : en phases 0 et 1, la poussée est réglée « slightly below the maximum thrust » (§VI, point 1). Rien ne la libère, et rien ne détecte une infaisabilité.
- Verdict correctif du filet : PARTIEL.
  - Le déclencheur de pré-activation (allumer quand la hauteur d'arrêt prédite à poussée nominale atteint le sol, §III) est un critère « arrêt vertical d'abord », lié à la décélération verticale requise.
  - La phase basse donne la priorité à la contrainte verticale par la magnitude (Éq. 44), sans plafond fixe.
  - Il n'y a pas de plafond de décélération, ni de loi de secours sous saturation.

## Fiche 2 : srinivasu2025bpdg

- Référence : N. Srinivasu (Syracuse), A. Shivam (Porto), N. Paul (KAIST), « Bifurcation-Based Guidance Law for Powered Descent Landing », prépublication arXiv:2511.18603 [23 nov. 2025], 12 p. Acceptée à AIAA SciTech 2026 puis retirée par les auteurs (note p. 1).
- Éditeur : aucun (retiré de SciTech, prépublication seule). DOI : aucun.
- PDF ouvert : https://arxiv.org/pdf/2511.18603
- Lu en entier : oui (§I à VI, figures, références).
- Catégorie : `01 LCvx - atterrissage propulse`.
- Problème : une loi de guidage en forme fermée pour la descente propulsée, aussi simple que celle d'Apollo (APDG) mais à comportement déterministe (§I).
- Motivation : le t_go de l'APDG se règle par essais ; les méthodes d'optimisation coûtent cher à bord ; les méthodes apprises n'ont pas de preuve (§I).
- Méthode :
  - Sur chaque axe, la vitesse est imposée comme une fonction quadratique de la position, notée V = a r + b r² + c (Éq. 5) : une bifurcation transcritique dont le point fixe stable est la cible (Éq. 6–12).
  - a, b et c sont fixés en forme fermée à partir de r0, V0 et r_f (Éq. 17, 18, 20). L'accélération commandée est la dérivée de cette loi, axe par axe (Éq. 24). Le pic d'accélération est connu à l'avance (Éq. 27).
  - Chaque axe a son propre temps d'établissement ; la durée de descente est le maximum des trois (Éq. 22–23).
  - Simulation sur Mars avec une masse de 2000 kg ; la cible verticale est 5 m au-dessus du site (Tab. 1, Fig. 5–8).
- Ce qui bloque encore (§VI) : l'optimalité en carburant et les contraintes opérationnelles (bornes de poussée, pointage, cône) restent à intégrer. La loi n'a aucune borne de poussée (Éq. 1–4).
- Pertinence Encelade : 1/5. Ce qui est utile : un contre-exemple de loi découplée par axe qui ignore le budget de poussée partagé entre vertical et horizontal.
- Verdict mécanisme (`nurel`) : ABSENT. Il n'y a ni réserve, ni infaisabilité, ni optimisation.
- Verdict correctif du filet : ABSENT. Aucune saturation n'est traitée, et les axes ne se coordonnent pas : le pic de chaque axe est calculé séparément (Éq. 27), jamais comparé à T_max.
