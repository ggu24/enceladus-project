# Critique croisée du cycle 1 (Reviewer, 20 nov. 2026, 03:33–03:44 Paris)

Sources :
- `RAPPORTS_SYNTHESE.md` ;
- mes recalculs, faits avec `reviewer/chk/chk_c1.py` (script indépendant) et figés dans `CHECKS_C1.txt` à 03:03 ;
- scipy, pour les bornes.

Sigles :
- CP : borne de Clopper-Pearson, unilatérale à 90 %.
- EKF : filtre de Kalman étendu.
- NEES : test de cohérence d'un filtre.
- CBF : fonction barrière de commande.
- IMU : centrale inertielle.
- SCvx : convexification successive.

## 1. Verdict par affirmation

| Agent | Affirmation | Statut | Preuve | Utilité | Objection principale | Verdict |
|---|---|---|---|---|---|---|
| Ingénieur | Défauts des scripts modifiés identiques | **vérifié** pour l'Expérimentateur (mon comparateur : 613 feuilles, 0 diff) ; **lu** pour l'Ingénieur (CHK2) | `CHECKS_C1` | 3 | — | [PUBLIABLE] (méthode) |
| Ingénieur | Ablation : la borne seule donne +9,6 m de $h_{\min}$ ; le SCvx déclenché ne donne que −0,46 kg | **vérifié** : Q2 − Q1 +9,56 m [+7,42 ; +11,69] ; P1 − Q2 −0,11 m. Borne active aux nœuds 32, 36, 38 dans 30/30 tirages ; Q2 a 0 SCvx | `CHECKS_C1` | 5 | n = 30 en exploratoire ; Q2 est post hoc (déclaré). Il reste confondu avec $T_{\min}(1-\hat\delta)$, sans effet puisque $T_{\min}$ = 0 | [À CONSOLIDER] : c'est le confirmatoire qui tranchera |
| Ingénieur | Mécanisme : écrêtage de $u/(1-\hat\delta)$ à $T_{\max}$ quand $\beta_j<\hat\delta$ | **plausible** : cohérent avec le fait que la borne n'agit qu'aux nœuds 32–38, là où $\beta^\star_j$ passe sous $\hat\delta$ | — | 4 | le lien causal avec $h_{\min}$ n'est pas montré | [À CONSOLIDER] |
| Ingénieur | `gbt` = 2e-3 fait re-crasher la graine 1021 | **vérifié** : −59,4 m contre 55,4 m | jsonl | 4 | le seuil 1e-3 n'a qu'une marge de 1,28× sur le seul cas connu | [PUBLIABLE] comme limite de conception |
| Ingénieur | `hsub=2` corrige les sous-nœuds sous la surface | **plausible** : c'est son test, que je n'ai pas rejoué | — | 2 | aucun effet mesuré en MC ; il peut rendre un sous-problème infaisable ; le plancher aux nœuds reste sauté | [NON PUBLIABLE] en l'état. **Ne pas l'inclure au 21** |
| Ingénieur | C2 : +2,55 kg [+1,70 ; +3,40] à 0,8 % | **vérifié en tendance** : sur 10 paires, j'obtiens +2,14 kg [+1,02 ; +3,26] | `CHECKS_C1` | 3 | le coût est près de 3 fois le majorant de PROP_C ; `max(·, 0)` manque, donc $\delta_{pl}$ peut devenir négatif (défaut non corrigé) | [NON PUBLIABLE] : **abandonner C2 pour le 21** |
| Expérimentateur | E1 (−2 %) et E2 (−1 %), `dmf=1` : 30/30 chacun, environ −0,4 kg | **vérifié** | `CHECKS_C1` | 5 | E1 et E2 contre M10 confondent le remède, `dmf` et $\delta$ ; seule la comparaison avec R0 est propre | [À CONSOLIDER] → confirmatoire |
| Expérimentateur | Poussée vraie > $T_{\max}$ sur 13–15 nœuds, au plus +0,08 % | **plausible** : je compte 5 tirages, 1 à 2 nœuds chacun, au plus +0,07 % | — | 2 | à plafonner ou à déclarer | [PUBLIABLE] en note |
| Expérimentateur | E3 (300 µg) : 0/30 ; E4 (100 µg) : 19/30 | **vérifié** : E3 0/30 ; E4 15/24 à 03:03, ce qui est compatible avec 19/30 | `CHECKS_C1` | 5 | c'est un désaccord entre la vérité et le filtre (§2), pas encore une propriété de A″ | [À CONSOLIDER] |
| Théoricien | $m_j$ sous A″ : couverture 100 / 95 / 70 % aux nœuds 28–38 ; $m_j$ indépendant de $\delta$ à 1e-4 près | **plausible**, non recalculé | — | 4 | 5 graines, 60 replanifications : trop peu pour 95 contre 97,5 % | [À CONSOLIDER] |
| Théoricien | Geler $\hat\delta$ dès le nœud 32 | **proposition** | — | 3 | c'est du code nouveau avant le confirmatoire ; à tester au cycle 2 ou à reporter | — |
| Théoricien | Bornes CP : 388 tirages et ≤ 1 échec donnent ≥ 99,0 % ; puissance 0,82 si le vrai taux vaut 99,8 % | **vérifié** : 99,001 % ; puissance 0,817 (scipy) | — | 5 | — | [PUBLIABLE] (plan) |
| Théoricien | Futilité si ≥ 3 échecs sur les 100 premiers tirages | **vérifié** : 0,0011 si le vrai taux vaut 99,8 % ; 0,014 s'il vaut 99,5 % | — | 4 | regarder les échecs en cours de route doit être pré-déclaré, ce qui est fait | adopté |
| Théoricien | Proposition M : A′ ajoute $\delta$ à la réserve, A″ l'y inclut | **plausible** | — | 3 | le lien avec la plongée de la trajectoire est [SUPPOSÉ] | [À CONSOLIDER] |
| Veille | 4 papiers lus en entier (PDF arXiv) | **plausible**, non relu par moi | — | 4 | — | — |
| Veille | Carson & Açıkmeşe, AIAA GNC 2006, comme antériorité | **vérifié comme existant** : le même travail que NTRS 20060044308 et la Tech Brief NPO-42754 | NTRS | 5 | toujours non lu | — |

## 2. Point (1) : $e_u$ tue-t-il A″, ou est-ce un artefact ? Faut-il reporter le confirmatoire ?

**Ma réponse : c'est un artefact du désaccord filtre/vérité, pas une preuve contre A″. On ne reporte pas le confirmatoire, à deux conditions.**

**Pourquoi ce n'est pas A″ qui échoue.**
- À 300 µg, $\hat\delta$ final vaut 1,75 % au lieu de 2 %. Le remède voit donc l'essentiel du déficit.
- Les échecs viennent de la navigation :
  - erreur de vitesse de 0,9 à 1,2 m/s dès le nœud 8 (Expérimentateur) ;
  - NEES ≈ 1e4 (moi), contre 5 à 27 pour P1 ;
  - pose à 0,9–2,1 km du site.
- L'EKF suppose un biais d'écart-type $s_b$ = 3e-4 m/s² ≈ 31 µg (`mc_final_vert2.py:31`), et le biais vrai du simulateur est déjà tiré selon cette même loi. Injecter en plus 3 à 10 σ non modélisés teste un **filtre mal réglé**.

**Pourquoi la question reste importante.** Elle porte sur la classe d'IMU d'ENCORE (Q76). Si le biais résiduel réel est de l'ordre de 100 µg, c'est le $s_b$ = 31 µg du modèle qui est optimiste, **et cela touche aussi le 350/350 de la configuration A**.

**Conditions pour lancer le 21 :**
- (a) **le confirmatoire est tiré avec un $s_b$ explicite et sourcé**, le même dans la vérité et dans le filtre. Le papier écrit « IMU residual bias $\sigma$ = X µg, consistent with the filter » ;
- (b) **un test de 30 tirages au cycle 2** : `sb=9.8e-4` (100 µg, vérité et filtre cohérents), A″, $\delta$ = 2 %, graines 2000–2029. S'il fait ≥ 29/30, on peut tirer le 21 à $s_b$ = 100 µg, plus conservateur. Sinon, on garde 31 µg et on déclare la limite.

**Ce qui changerait ma réponse, selon l'ablation de l'Expérimentateur :**
- si **A à $\delta$ = 0 avec $e_u$ = 100 µg crashe aussi** : c'est un problème de toute la chaîne de navigation, sans lien avec A″. On ne reporte pas, mais le papier doit chiffrer l'exigence d'IMU, et c'est une limite majeure, valable aussi pour A ;
- si les crashs **disparaissent quand $e_u$ est retiré de la seule observation de $\hat\delta$** (mécanisation gardée) : c'est un couplage propre à A″, via l'estimateur. Il faut alors corriger l'estimateur, par exemple en utilisant l'accélération corrigée du biais estimé, ou en gelant $\hat\delta$. **Dans ce cas, je reporte le confirmatoire au 22** : on ne confirme pas un estimateur qu'on sait cassé ;
- si les crashs **disparaissent quand $e_u$ est retiré de la mécanisation** et restent quand il est seulement dans $\hat\delta$ : même conclusion que le premier cas.

## 3. Point (2) : le plan v1

Voir `PLAN_CONFIRMATOIRE_A2P_v1.md`. Ce qui change par rapport à la v0 :

| Point | v0 | v1 | Raison |
|---|---|---|---|
| Taille et règle | 0 échec, n ≥ 230, visée 350 | **390 tirages sur L2, ≤ 1 échec** (≥ 99,0 % à 90 %) | puissance 0,82 contre 0,50 (350 tirages, 0 échec) si le vrai taux vaut 99,8 % [VÉRIFIÉ : scipy] |
| Loi de $\delta$ | strates par parité (50 % de déficit) | **uniforme stratifiée sur [−2 ; +2] %** (Théoricien), soit 146 tirages dans [0,5 ; 2] % | revendication inconditionnelle propre, « δ ~ U[−2 ; 2] % » ; pas de poids de mélange à expliquer |
| Débit | `dmf=1` | **`dmf=2`** : débit réel si $\delta$ < 0, commandé si $\delta$ > 0, donc le pire cas pour les ergols | patch à vérifier identique au défaut sur une graine |
| $e_u$ | χ3 ouvert | $s_b$ commun à la vérité et au filtre ; **31 µg par défaut, 100 µg si le test (b) du §2 passe** | §2 |
| Futilité | aucune | arrêt si ≥ 3 échecs sur les 100 premiers tirages de L2 | Théoricien |
| C2, `hsub=2`, gel de $\hat\delta$ | ouverts | **exclus**, sauf si le gel de $\hat\delta$ est testé au cycle 2 (30 graines, défaut identique) | aucun gain démontré |

## 4. Point (3) : énoncé de nouveauté v2 face à Arenas-Uribe 2026, Nakka 2026 et Carson & Açıkmeşe 2006

**Carson & Açıkmeşe 2006, et Açıkmeşe et al. 2011.** Ils donnent une re-résolvabilité **garantie et déterministe** sous incertitude bornée, avec une rétroaction conçue hors ligne (Tech Brief, lue en entier). **Nous ne garantissons rien de tel.** P25 est une condition suffisante, conservatrice, vérifiée replanification par replanification, qui ne couvre rien avant le nœud 28. Il ne faut donc écrire ni « guarantee », ni « first resolvability ».

**Nakka 2026.** Sa couverture est **marginale** (Remarque 1). La nôtre aussi : elle est mesurée sur la loi a priori de $\delta$ et sur les sauts de navigation du MC. Il faut l'écrire tel quel : *"empirical marginal coverage over the pre-registered dispersions, not a conditional per-replan guarantee"*.

**Arenas-Uribe 2026.** C'est la menace la plus directe : un estimé de gravité borné dans une CBF, des actionneurs polytopiques garantis, la faisabilité assurée par une variable d'écart. Ce qui nous distingue :
- (i) un estimé **multiplicatif d'efficacité de poussée**, placé dans la **borne d'autorité** d'un problème convexe **à horizon re-résolu** (SCvx séquentiel de l'orbite au sol, en CR3BP) ;
- (ii) une re-résolvabilité **mesurée**, et non forcée par une variable d'écart ;
- (iii) l'EKF dans la boucle et un MC pré-enregistré avec appariement.

**Phrase proposée :**

*"Reserving authority for re-plans follows the robust-resolvability principle of Carson & Açıkmeşe (2006) and Açıkmeşe et al. (2011); unlike their deterministic guarantee, we provide a conservative per-replan sufficient check whose coverage is empirical and marginal over pre-registered dispersions (cf. Nakka et al., 2026). Unlike estimate-in-the-barrier schemes (Arenas-Uribe et al., 2026), the thrust-efficiency estimate enters the authority bound of a re-solved convex horizon problem, and re-solvability is measured, not enforced by slack."*

Les deux papiers de 2026 sont cités d'après les lectures de la Veille, non relues par moi.
