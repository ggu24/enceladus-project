# Critique croisée de la Veille, cycle 1 (24 nov. 2026)

Périmètre : §1 et §10 du Reviewer (`reviewer/PAPIER_S1_S10_v0_4.md`), ses 34 références (`reviewer/REFERENCES_v0_4.md`), l'énoncé de contribution face à Iskender 2026, et la recherche du papier ACC 2006.

Les autres rôles (I, E, T) ne font aucune affirmation de littérature dans le digest. Leurs affirmations n'ont donc pas été jugées.

## (c) Papier ACC 2006 d'Açıkmeşe & Carson : non obtenu

Papier visé : « A Nonlinear Model Predictive Control Algorithm with Proven Robustness and Resolvability ».

- **Métadonnées** [VÉRIFIÉ : notices researchr.org/publication/AcikmeseC06 et bibbase, lues par WebFetch]
  - Auteurs : A. B. Açıkmeşe, J. M. Carson III.
  - Congrès : American Control Conference 2006, Minneapolis, 14–16 juin 2006, IEEE.
  - Pages et DOI : absents des deux notices.
- **Version ouverte légale : aucune trouvée.**
  - NTRS 20060044308 (même titre, JPL) : `downloadsAvailable: False`.
  - NTRS 20080008524, qui donne la preuve du Corollaire 1 de ce papier : pas de PDF non plus.
  - Les dépôts JPL (dataverse, trs) : 403 du proxy.
- **Miroir non utilisé.** Un miroir d'actes ACC existe sur la page d'un professeur de la NTNU (folk.ntnu.no/skoge/prost/proceedings/acc05, acc11). L'IEEE ne l'autorise pas explicitement, donc je ne l'ai pas utilisé. C'est à Aug de trancher.
- **Ce qui est lisible.** Le NASA Tech Brief NPO-42754 (mai 2007, NTRS 20090041645, PDF ouvert) résume le même algorithme. Je l'ai relu en entier ce cycle ; il avait déjà été lu le 20 nov. (journal/2026-11-20.md l. 134). Il n'est pas inscrit au registre (grep NPO-42754 dans LITTERATURE.md : vide).
- **Ce qu'il dit, en nos mots :**
  - un feedforward calculé en ligne sur la dynamique nominale, avec une relaxation de la contrainte d'état initial ;
  - plus un feedback conçu hors ligne à partir des bornes d'incertitude ;
  - d'où la re-solvabilité et la stabilité robuste, une fois une solution initiale faisable trouvée ;
  - **et** le fait que résoudre en ligne permet d'introduire des « model updates (possibly based on real-time information) » pour réduire l'incertitude.

  Ce dernier point est nouveau pour notre énoncé : voir (b).

## (b) L'énoncé de contribution survit-il à Iskender 2026 ? Oui, avec deux retouches

Iskender 2026 = arXiv:2608.08921, accepté à Advances in Space Research, lu en entier.

Le point 3 des contributions survit.
- Iskender réserve de l'autorité de commande en fonction de l'incertitude de poussée, mais de façon **fixe et au pire cas** : $\bar w_j=\bar w+\delta_{m,\max}|B|u_{\max}$ (éq. 12), et $\pm|K|\bar e_j$ sur la commande (éq. 17e).
- Il n'y a pas d'estimé $\hat\delta$, pas de borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$, pas de libération déclenchée par le virtual control. L'identification en ligne est listée en travail futur (§7).
- Son repli, une loi LQR saturée (§3.6), garde le point visé, comme notre règle. Notre énoncé ne compare qu'à blackmore et menou, donc il n'y a pas de conflit.

Retouches demandées :

1. **§1, phrase « Robust convex formulations … tighten the glide-slope and terminal constraints rather than the thrust bounds [gao2026robmass] ».**
   - Verdict : plausible pour Gao, que nous n'avons lu que partiellement.
   - Problème : lue comme un constat général, la phrase est fausse. En MPC à tube pour le rendez-vous, l'incertitude masse/poussée est repliée dans un resserrement **des bornes de commande** (Iskender, éq. 12 et 17e).
   - Proposition : ajouter « while tube MPC for rendezvous folds mass/thrust uncertainty into a worst-case tightening of the input bounds [iskender2026asr] ».
   - Utilité 4.
2. **Contribution 3 et phrase sur Carson et Açıkmeşe.**
   - Le Tech Brief NPO-42754 prévoit déjà des mises à jour en ligne du modèle dans leur MPC re-solvable.
   - L'estimé de rendement mis dans la borne d'autorité n'est donc nouveau que comme **combinaison** : estimé par accéléromètre, puis borne $\min(\cdot)$, puis libération sur virtual control, dans une chaîne SCvx d'atterrissage.
   - Le texte actuel ne revendique pas de priorité, donc il reste honnête.
   - Il faut ajouter la référence lue [acikmese2007tb] à côté de carson2008thesis et acikmese2011rnc.
   - Dans le §10, la puce « Prior work not read in full » doit dire que seul le résumé technique NPO-42754 a été lu.
   - Utilité 5.

## (a) Affirmations de littérature du Reviewer : verdicts

Colonnes : n°, affirmation (fichier), verdict, utilité 1–5, objection ou correction.

| # | Affirmation | Verdict | Util. | Objection / correction |
|---|---|---|---|---|
| R-1 | §1 : ESA L4, atterrissage « from the mid-2050s » [esaL4report2024] | vérifié (registre l. 124 : « à partir de mi-2054 ») | 3 | Titre exact du rapport toujours à vérifier. |
| R-2 | §1 : halo/NRHO cataloguées [boone2026] | plausible (lecture PARTIEL) | 3 | Corriger : **Spencer** Boone ; préprint arXiv:2510.12421, **14 oct. 2025** ; la clé « boone2026 » est trompeuse [VÉRIFIÉ : API arXiv]. arXiv écrit « Sanchez Cuartialles » : garder l'orthographe du papier publié une fois connue. |
| R-3 | §1 : LCvx et SCvx [luo2025dlcvx ; malyuta2021tutorial ; mao2016 ; szmuk2018] | vérifié (registre) | 3 | Mao : pp. 3636–3641, doi:10.1109/CDC.2016.7798816 [VÉRIFIÉ : arXiv journal_ref]. Szmuk : doi:10.2514/6.2018-0617 [VÉRIFIÉ : arXiv]. Malyuta : les 7 auteurs sont confirmés par arXiv ; revue, volume et pages encore de mémoire, toujours à vérifier. |
| R-4 | §1 : T/W 1,47 à l'allumage | vérifié par calcul ($500/(3000\times0{,}113)=1{,}475$) | 3 | Suppose $m_0=3000$ kg à l'allumage et $g_E=0{,}113$ m/s² ; préciser « at ignition, 3 t ». |
| R-5 | §1 : temps de lumière aller > 1 h | plausible (calcul du Reviewer, 66–92 min) | 2 | Pas de source citée ; acceptable comme calcul. |
| R-6 | §1 : mécanisme d'épuisement de l'autorité en fin de descente [jung2024rlvmpg, d'après lu2023] | vérifié pour Jung (registre l. 39) | 4 | **Jung est publié** : Int. J. Control, Automation and Systems 23(8):2198–2218, 2025, doi:10.1007/s12555-024-0628-3 [VÉRIFIÉ : journal_ref arXiv]. Lu & Callan : titre, JGCD 46(2):215–230, 2023, doi:10.2514/1.G007214 [VÉRIFIÉ : bibliographie de Jung, réf. 25 et 39]. Le « after » reste correct puisque Lu & Callan n'est pas lu. |
| R-7 | §1 : marges constantes, marges stochastiques, marge libérée garantie [jung ; ridderhof ×2 ; leung2023tdo] | vérifié (registre l. 24, 39, 50–51) | 5 | Ajouter la marge au pire cas sur la commande [iskender2026asr] (voir (b)) ; sinon un relecteur la citera contre nous. |
| R-8 | §1 : partition fixe de l'ensemble de commande, re-solvabilité déterministe [carson2008thesis ; acikmese2011rnc] | plausible | 5 | « Fixed partition » vient de la thèse (éq. 3.5, lecture PARTIEL). Le Tech Brief (lu) dit « feedforward nominal + feedback hors ligne + relaxation de l'état initial », pas « partition ». Ajouter [acikmese2007tb]. IJRNC : vol. 21, n° 5, pp. 563–590, 2011 [VÉRIFIÉ : bibbase, source secondaire] ; le DOI 10.1002/rnc.1613 est déjà au registre. |
| R-9 | §1 : replis = déplacer la cible [blackmore2010] ou négocier des paramètres [menou2022aas] | vérifié pour menou (registre l. 184) ; plausible pour blackmore (Tech Brief seul lu) | 4 | Pages et DOI du JGCD 2010 toujours non vérifiés (crossref en 403). Citer aussi blackmore2011tb tant que le JGCD n'est pas lu. |
| R-10 | §1 : Apollo 14, écart de poussée < 1 % [avvenire1972a14dps] ; estimation du rendement en vol [green2018acp] | vérifié (registre l. 53–54) | 4 | Rien à redire. |
| R-11 | §1 : Gao resserre le cône et le point terminal, pas les bornes de poussée | plausible (PARTIEL) | 4 | Voir (b).1 : ne pas généraliser. |
| R-12 | §1 contribution 3 : estimé par accéléromètre dans la borne + libération sur virtual control, sans garantie | vérifié face à Iskender (aucune antériorité) ; plausible face à Açıkmeşe-Carson (texte complet non lu) | 5 | Voir (b).2 : leur résumé prévoit des mises à jour du modèle en ligne. Énoncer la combinaison, pas l'idée d'estimer. |
| R-13 | §10 : SCvx 6-DoF existe [szmuk2018] | vérifié | 2 | — |
| R-14 | §10 : « Prior work not read in full » | vérifié, mais incomplet | 4 | Ajouter que le Tech Brief NPO-42754 a été lu ; garder la puce pour IJRNC 2011, la thèse 2008 et ACC 2006. |
| R-15 | Réf. 23 li2026samds « Li, ? et al., [titre] » | faux, mais corrigeable | 3 | W. Li, D. Shen, S. Gong, « Dual-Thrust Switching Analytical Guidance Algorithm for Powered Landing with Attitude Smoothness Optimization », arXiv:2608.16000, 2026 [VÉRIFIÉ : API arXiv]. |
| R-16 | Réf. 26 klumpp1974 | vérifié (registre l. 118, clé klumpp1971) | 1 | Harmoniser la clé avec le registre. |
| R-17 | Réf. 31 Clarabel arXiv:2405.12762 | vérifié (API arXiv) | 1 | — |
| R-18 | Réf. 27–29, 32 (Clopper-Pearson, McNemar, Newcombe, CVXPY) | plausible (de mémoire, non vérifié ici) | 2 | Toujours à vérifier ; je n'ai pas eu le temps. |

## Références à ajouter

- **iskender2026asr** : O. B. Iskender, « Horizon-Dependent Tube MPC for Spacecraft Rendezvous on Elliptical Orbits with Conditional Robust Constraint Satisfaction », Advances in Space Research (accepté), arXiv:2608.08921, 2026. Lu en entier.
- **acikmese2007tb** : A. B. Açıkmeşe, J. M. Carson III, « A Robustly Stabilizing Model Predictive Control Algorithm », NASA Tech Brief NPO-42754, mai 2007, NTRS 20090041645. Lu en entier ; une page.
- **acikmese2006acc** : A. B. Açıkmeşe, J. M. Carson III, « A Nonlinear Model Predictive Control Algorithm with Proven Robustness and Resolvability », Proc. American Control Conference, Minneapolis, 2006. NON LU ; pages et DOI à vérifier.

## Ce qui n'a pas marché

- Aucune version ouverte légale du papier ACC 2006 ni d'IJRNC 2011.
- Les pages et le DOI de Blackmore 2010 ne sont toujours pas vérifiés : les copies trouvées sont sur des sites de cours, non utilisés.
- Crossref et doi.org sont toujours inaccessibles par le proxy.
