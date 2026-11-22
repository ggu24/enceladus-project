# Critique croisée, Veille, cycle 2 (22 nov., 03:50)

Je n'ai ouvert aucun nouveau papier. Les sources sont les lignes de `LITTERATURE.md`, les fiches de cette nuit et Kerrigan & Maciejowski 2000, lu au cycle 2.

## (1) ABSTRACT_IAC_v1_9 et PLAN_PAPIER_IAC §1–§2

**Abstract, § 2 : « this adapts stochastic throttle margins (Ridderhof and Tsiotras) to replanning ».** Mal attribué, utilité 5.
- La marge de Ridderhof protège la saturation d'une rétroaction affine, avec un état connu et sans replanification (thèse, §2.2, §2.5). Elle **croît** en fin de trajectoire (fig. 2.8, d'après NOUVEAUTE_v3).
- Le mécanisme de la réserve décroissante et libérée vient de leung2023tdo (Prop. 14, Th. 15).
- Proposition, environ 12 mots de plus : « …adapts the released margins of shrinking-horizon MPC (Leung and Kolmanovsky) and stochastic throttle margins (Ridderhof and Tsiotras) to replanning ».

**Abstract, § 2 : « an accelerometer-based thrust-efficiency estimate ».** L'antériorité n'est pas citée, utilité 4.
- Green & Lindberg 2018 estiment déjà l'efficacité moteur par l'IMU et la réinjectent dans le guidage (§IV, éq. 10–17).
- Un relecteur y verra une revendication implicite. Ajouter « (cf. Green and Lindberg) » ou écrire « as in adaptive control allocation ».

**PLAN §2 : « T/W 1,47 bas par rapport aux landers publiés : 1,8–3,3 ».** Faux pour la borne basse, déjà signalé au cycle 1 et non corrigé.
- Le registre donne HLS à 1,54 (Orphee 2023) et Argonaut à 1,58 (Capolupo 2023, §II.B).
- Écrire « 5 à 7 % sous HLS et Argonaut, environ 20 % sous l'Apollo LM ».

**PLAN §1, colonne État.** La liste d'antériorités est incomplète.
- Il manque leung2023tdo (origine de P25), Green & Lindberg (estimé $\hat\delta$), Kerrigan & Maciejowski 2000 (condition sur `nurel`), lishkova2024 et zaragoza2025dhmpc.
- La source à citer est `cycle2/veille/NOUVEAUTE_v4.md` §2, et non l'énoncé v2.

Rien d'autre n'est surévalué. Les mots « futility », « exact McNemar » et « post hoc » sont bien employés.

## (2) P25_SECTION_v2, (Hλ) puis (Hλ′), face à Kerrigan & Maciejowski 2000 Th. 1

**Fidèle :**
- la norme duale correspond à la pénalité : $\ell_1 \to \ell_\infty$ (§3.1, éq. 11 ; §3.2) ;
- le domaine est borné : le supremum est pris sur $\Xi_j$, comme sur $\Xi_0$ au §4.2 (éq. 15) ;
- la croissance sans borne près de la frontière est bien rapportée (§5) ;
- l'asymétrie est juste : si le problème dur est infaisable, alors $\nu \neq 0$, quel que soit le poids. (Hλ′) ne sert qu'à exclure les fausses alarmes. C'est bien posé.

**À corriger :**
1. « Th. 1 repris d'un manuel pour un QP linéaire » est inexact.
   - Le Th. 1 est énoncé pour le problème général $\min V(\theta)$ s.c. $c(\theta) \le 0$ (éq. 9–10).
   - Seule l'application qui suit est un QP.
   - La transposition au SOCP est donc moins fragile que ne le dit la v2.1. Je n'ai pas vérifié le manuel cité (réf. [3]), donc Slater reste [SUPPOSÉ].
2. Le Th. 1, tel que je l'ai lu, dit seulement que $\theta^*$ est **aussi** solution du problème pénalisé.
   - Pour que *tout* minimiseur pénalisé ait $\nu = 0$, il faut l'inégalité stricte, plus la convexité. C'est le résultat du manuel [SUPPOSÉ].
   - Sans cela, le solveur peut renvoyer un autre minimiseur. Il vaut mieux écrire « le minimiseur ».
3. Il faut **une norme pondérée**.
   - $\nu$ est pénalisé en unités réduites par $S_x$. La norme duale qui compte est donc $\lVert S_x\, y^\star \rVert_\infty$ (ou l'inverse, selon la convention du code), et non $\lVert y^\star \rVert_\infty$ en unités physiques.
   - La vérification `dumpcert` doit être faite dans les mêmes unités.
4. Il faut préciser à quelles contraintes s'appliquent les multiplicateurs.
   - Seules comptent celles qui portent $\nu$ : la dynamique.
   - Si la porte est dure dans le code, ses multiplicateurs ne doivent pas apparaître dans (Hλ′).
   - La v2 écrit « dynamique et porte » : à vérifier dans `mc_term_TR.py`.
5. La phrase « `nurel` en est l'instance » (quan2025prisoft) va trop loin.
   - Quan relâche une contrainte ajustable de façon bornée et décroissante. L'Hyp. 9 borne le saut de la **contrainte dure**.
   - Notre couverture de 72,7 à 97,5 % porte sur les sauts **de navigation**. Ce n'est pas la même quantité.
   - Écrire « relève du même principe que ».
6. La phrase EN du positionnement oppose notre partition décroissante à la partition fixe de Carson sans citer leung2023tdo, qui a déjà une marge décroissante.
   - Ajouter « [leung2023tdo] ».
   - Carson n'est pas lu en entier, donc sa partition fixe reste [SUPPOSÉ].

## (3) PORTEE_HYPOTHESES : ce qui manque, d'après les papiers lus

- **Erreur de connaissance d'attitude, ou désalignement de poussée.** En 3-DoF, la direction de poussée est supposée parfaite.
  - Bishop et al. 2016 estiment biais, facteur d'échelle et désalignement de l'accéléromètre dans le repère du boîtier (éq. 22–25), dans un état de 49 composantes.
  - Une erreur angulaire $\varepsilon$ crée une accélération latérale d'environ $\varepsilon\, T/m$. C'est exactement le mécanisme du filet latéral.
  - $\delta$ ne couvre que la norme. À ajouter, distinct du n° 7 (dynamique d'attitude). C'est l'attaque la plus probable.
- **Covariance de navigation initiale avant TRN.**
  - Sostaric 2007 donne environ 1 km d'erreur avant TRN pour la Lune (p. 7).
  - Orbilander ne publie aucune covariance de restitution d'orbite (OD) avant la DOI (registre).
  - Il faut écrire le prior et sa source, y compris l'éphéméride d'Encelade.
- **Mesures aberrantes et fautes de capteur, sans test d'acceptation.**
  - SPLICE rejette les aberrants (fritz2022, §II-B).
  - adams2025slant gonfle la variance après un test $\chi^2$ et montre une divergence quand le modèle de terrain est faux (fig. 11–16).
  - Le n° 10 couvre le biais de carte, pas les aberrants.
- **N° 12, facteur d'échelle.** Le classer « second ordre » ne suffit pas.
  - Il est **colinéaire** à $\delta$ (lemme 0″), donc $\hat\delta$ estime la somme des deux.
  - Le dire explicitement, en citant Bishop (éq. 22–25).
- **N° 1.** lee2023navtech constate que le biais d'accéléromètre selon X domine les échecs dus à l'IMU (tab. 1–2). Cela renforce l'ordre de priorité du Théoricien.
