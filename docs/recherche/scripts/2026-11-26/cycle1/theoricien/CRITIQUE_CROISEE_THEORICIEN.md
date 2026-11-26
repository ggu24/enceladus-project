# Critique croisée du Théoricien, cycle 1, 26 nov.

## Jugement par rôle

| Rôle et affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|
| **Expérimentateur.** Aucun écart chiffré ; McNemar des hypothèses H2, H2′, H3 | plausible : concorde avec le journal du 24 l. 41–54, non recalculé par moi | 5 | La borne CP de 91,2 % de C3 porte sur les 25 graines **sélectionnées parce qu'un filet s'y est déclenché**. Ce n'est pas une fiabilité de la chaîne ; il faut la retirer des tableaux de fiabilité. |
| **Ingénieur.** Rejeux exacts ; versions non fixées | plausible : rejeux décrits avec leurs logs | 5 | Il faut fixer la version de CLARABEL. Les écarts de relaxation $\varsigma>0$ sur l'arc singulier sont le centre analytique choisi par le point intérieur (LCVX_TMIN l. 64–66). Une autre version peut changer $\varsigma$, et le garde-fou avec. |
| **Veille.** CORTEX planifie à $0{,}8\,a_{\max}$ | **vérifié** : `dl/c.txt` l. 650 et 769 | 4 | — |
| **Veille.** MASTO : la marge est consommée par la rétroaction | **vérifié** : `dl/m.txt` l. 1868–1870 | 3 | — |
| **Veille.** Carson 2008 : partage fixe, éq. 5.9–5.10, Lemme 5.1 | plausible | 5 | Lu par WebFetch, c'est-à-dire un résumé produit par l'outil, pas un texte lu ligne à ligne. Selon la règle de la nuit, le papier ne compte pas comme lu en entier. Les numéros d'équation doivent porter la mention [SUPPOSÉ : résumé d'outil]. |
| **Reviewer.** Leçon 4 : « un lemme n'est pas une prévision de taux de succès » | vérifié : erreurs des 19 et 20 nov. | 5 | — |
| **Reviewer.** Ligne 8 : le scénario « avant TRN » n'existe pas avec `htrn=30` | plausible | 4 | Préciser que l'énoncé d'observabilité du lemme 0″ (T16) reste vrai. Seuls ses chiffres « avant TRN » sortent de la configuration testée. |

## (a) Abstract v2.3 : couverture théorique

L'abstract ne revendique **aucun résultat démontré**. C'est sain. Trois retouches :

1. **« … unmodelled thrust deficit, which silently consumes this reserve ».** Le 24, on a convenu de n'écrire « consume » que pour le déficit **estimé** (journal du 24 l. 125). C'est le contenu de la Prop. 1 (T6). Pour un déficit non modélisé, le mécanisme repose sur la borne $\delta_{\max}$ du 19, qui est exploratoire.
   - Formulation proposée : « …which the reserve must then absorb ».
2. **« when the convex subproblem needs virtual control ».** C'est faux à la lettre.
   - La règle se déclenche à $\lVert\nu\rVert_\infty>10^{-3}$.
   - 2,6 % des replanifications sont exécutées avec $10^{-6}\le\lVert\nu\rVert\le10^{-3}$ sans libération (T10).
   - Formulation proposée : « when the virtual control exceeds a threshold ».
3. **« Recursive feasibility is not established; the effect is measured ».** Exact, et cohérent avec T8. À garder tel quel.
   - « the terminal set is unchanged » est vérifié dans le code (S4 l. 88).

## (b) Nouveauté face à Carson, CORTEX et MASTO

Le principe d'une réserve est antérieur (Carson, CORTEX, MASTO) : sur ce point, la Veille a raison. Deux corrections mathématiques à sa formulation.

1. **« Nous la dimensionnons en ligne par l'estimé » est inexact.**
   - Le profil $\beta^\star$ est calculé **hors ligne**, par l'allocation log-concave (T4). Il est fixé a priori, comme chez Carson, mais il **décroît dans le temps**, et il est dimensionné par la statistique des sauts de navigation.
   - Seul $\hat\delta$ est en ligne. Avec la borne $\min(1-\beta_j,1-\hat\delta)$, l'estimé ne s'**ajoute** pas à la réserve : il la **remplace** dès que $\hat\delta\ge\beta_j$ (Prop. 1).
   - Mettre en avant « la borne min » comme nouveauté, c'est donc mettre en avant le mécanisme que notre propre Prop. 1 montre défaillant.
   - Formulation proposée : « a decreasing, navigation-sized reserve ($\beta^\star$, offline), an authority bound updated by an online deficit estimate, and a release of the reserve triggered by the solver's virtual control ».
2. **Il faut dire ce que Carson a et que nous n'avons pas.** Sa re-solvabilité est **prouvée** (Lemme 5.1, solution décalée, perturbation bornée). La nôtre est un test par replanification (T1) ; elle n'est pas récursive sous `nurel` global (T8). Si l'on omet cette asymétrie, un relecteur la relèvera.
   - La décroissance de $\beta$ dans le temps répond précisément au « trading authority » que Carson laisse ouvert (§7.3). C'est une vraie différence, à citer comme telle.

## (c) Concordance des étiquettes

| Résultat | Reviewer | Mes statuts | Avis |
|---|---|---|---|
| Prop. 1 | [PUBLIABLE] | T6, prouvé | concorde |
| Lemme 0′ | [À CONSOLIDER] | T15, esquisse | concorde |
| $T_{\min}$ | [À CONSOLIDER] | T24 | concorde |
| Nouveauté | [EXPLORATOIRE] | — | concorde |
| P25, §6 | [À CONSOLIDER], au motif « LV2 non relue » | T1 relu | **à scinder** |
| Lemme du filet, (S), Prop. 3 | [À CONSOLIDER], en bloc | T18–T22 | **à scinder** |

- **P25, §6.** Le motif ne tient plus : LV2 est relue (T1). Je propose :
  - Lemme 1 : **[PUBLIABLE]** après R1–R3 ;
  - §6 dans son ensemble : [À CONSOLIDER], à cause de (C), mesurée post hoc, et de (Hλ′).
- **Lemme du filet, (S), Prop. 3.** Je propose :
  - Lemme A.1 : [PUBLIABLE] (prouvé, relu ; classique) ;
  - Prop. A.2 : [À CONSOLIDER] tant que R8–R9 ne sont pas reportés ;
  - condition (S) : [EXPLORATOIRE], règle post hoc (T22).
- **Rang 22, rétrograder en annexe pour l'IAC.** D'accord.
