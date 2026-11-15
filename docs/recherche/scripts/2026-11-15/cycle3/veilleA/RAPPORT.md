# Veille A, cycle 3 (15 nov. 2026) : P25, antériorité et remèdes

## (1) Résumé en 5 lignes
- J'ai lu 3 papiers nouveaux (absents du registre) : stamouli2024shrink (MPC à horizon décroissant, faisabilité récursive), fiacchini2025flattire (MPC stochastique, la faisabilité récursive est impossible avec l'état mesuré, il faut une relaxation minimale), jung2024rlvmpg (guidage SCP d'atterrissage avec une marge de poussée $\mu_T$ en planification, levée au suivi).
- Aucun ne publie P25 tel quel : il n'y a ni horizon décroissant avec saut d'estimé de navigation ni garantie liée à la saturation de poussée.
- jung2024rlvmpg (§IV.A) écrit le mécanisme de P25 en une phrase. Comme le plan est à poussée max en fin de freinage, il ne reste aucune autorité, d'où l'infaisabilité (ils citent Lu & Callan). Leur remède : une marge en planification, libérée au suivi. C'est l'intuition de notre lemme (« marge = poussée libérée »), mais ils ne la formalisent pas.
- fiacchini2025flattire donne le cadre théorique de nos mesures. Le repli sur l'état fictif (le plan précédent) est critiqué dans le papier comme inadmissible. Leur remède est une relaxation minimale des contraintes, pénalisée et convexe (éq. 34), avec des bornes de probabilité a posteriori (§5.1). Cela rejoint « porte molle oui, repli non ».
- stamouli2024shrink : à horizon décroissant, la faisabilité récursive tient par décalage dès que les ensembles admissibles ne rétrécissent jamais entre deux replanifications (preuve du Th. 1, annexe A.2). Notre saut d'estimé casse exactement cette hypothèse, ce qui donne une forme précise à la « garantie » de P25.

## (2) Affirmations
Toutes viennent de pdftotext sur le PDF arXiv, fichiers dans `pXXXX/` du dossier livrable.

**Papier 1 : stamouli2024shrink**

1. [VÉRIFIÉ : lecture, Th. 1 et annexe A.2] À horizon décroissant (« shrinking »), la faisabilité récursive se prouve par la solution décalée. Il faut que les ensembles de contraintes soient emboîtés : $S_{\tau|0}\subseteq S_{\tau|1}$. Les auteurs l'obtiennent avec la contrainte (13), $\max_{0\le s\le t}\{c(x_{\tau|t},\hat Y_{\tau|s})-LC_{\tau|s}\}\ge 0$, c'est-à-dire l'union de toutes les régions valides passées.
2. [VÉRIFIÉ : Remarque 2, §4] D'après les auteurs, à horizon décroissant, la faisabilité « n'est pas compromise par la myopie comme en horizon fixe ». Elle l'est en revanche quand on n'utilise que les dernières régions de prédiction (ensembles qui changent d'une itération à l'autre).
3. [VÉRIFIÉ : éq. (1), §2] Le système commandé est déterministe : $x_{t+1}=f(x_t,u_t)$, état connu. Seuls les agents extérieurs sont incertains (Hyp. 1 : l'état n'influe pas sur leur loi). Il n'y a ni erreur d'estimation de l'état propre ni saturation de commande critique.
4. [VÉRIFIÉ : §6] Limites selon les auteurs : données dépendantes, dérive de distribution (Hyp. 1), passage à l'échelle en nombre d'agents. Exemple : robot bicyclette, 20 pas, $\delta=0{,}1$, 973/1000 trajectoires de test dans les régions (§5).

**Papier 2 : fiacchini2025flattire**

5. [VÉRIFIÉ : Introduction] Avec un bruit non borné, on ne peut pas garantir la faisabilité récursive avec l'état mesuré. Les méthodes existantes utilisent soit un contrôleur de secours, soit un « état fictif » (le nominal prédit au pas précédent, ou une interpolation). Les auteurs jugent cela contradictoire, puisque l'état réel est ignoré. D'où la métaphore du titre : « la crevaison doit être réparée ».
6. [VÉRIFIÉ : éq. (15) et (34), Rem. 3] Remède : on gonfle les contraintes d'état et de commande d'un facteur $\gamma_x,\gamma_u\ge 1$ (variables de décision). La pénalité $\eta\max\{\gamma_x-1,\gamma_u-1\}$ est linéaire, le problème reste conique, et il est initialisé à l'état mesuré. Les contraintes sont resserrées par des ensembles atteignables probabilistes ellipsoïdaux (PRS) de rayon $\rho(1-\lambda^\ell)$ (Prop. 1–2, Th. 1).
7. [VÉRIFIÉ : Th. 2–3] En espérance, les $\gamma$ candidats au pas suivant ne croissent pas, et la relaxation disparaît (décroissance stochastique du coût, convergence vers la région invariante du LQR). La faisabilité devient ainsi une propriété probabiliste, conditionnée à la réalisation de l'état.
8. [VÉRIFIÉ : §5.2, cas B] Imposer une borne dure sur la première commande ($v_{0|k}\in U$) détruit la faisabilité récursive et les bornes de resserrement. Raison : la prédiction faite à $k$ admettait des violations de commande que l'on n'autorise plus à $k+1$. C'est notre situation de saturation, dite par les auteurs.
9. [VÉRIFIÉ : §5.1] Les auteurs lient explicitement les $\gamma$ à une borne de probabilité a posteriori $\rho_{\ell,x}$ (éq. 45–46). On peut aussi relaxer $\rho$ (le niveau de risque) plutôt que les ensembles.
10. [VÉRIFIÉ : §6 et §7] Le modèle est linéaire invariant (LTI), à horizon glissant $N=10$, sur un double intégrateur. Près du bord de faisabilité, le coût vaut 0,77 fois celui du schéma à repli (Fig. 6). Limites et suites annoncées : contraintes à l'échelle de la mission (« mission-wide »), ensembles polytopiques au-delà des ellipsoïdes.

**Papier 3 : jung2024rlvmpg**

11. [VÉRIFIÉ : §IV.A] Citation : (paraphrase : la poussée maximale étant atteinte en fin de problème, il ne reste aucune autorité pour compenser les écarts, ce qui peut rendre le problème infaisable). Ils renvoient à Lu & Callan (JGCD, leur réf. [39]).
12. [VÉRIFIÉ : éq. (13), (22) et §II] Planification P (SCvx à temps final et allumage libres) : $T_{\min}(1+\mu_T)\le\lVert T\rVert\le T_{\max}(1-\mu_T)$. Au suivi T (problème quadratique (QP) à horizon fixe $t_h$, qui décroît quand $t_0+t_h$ atteint $t_f^*$, Rem. 1), la marge est levée (paraphrase). La marge n'existe donc que pour être libérée au suivi. Les auteurs la disent « essentielle » d'après la pratique (réf. [12, 25, 33]).
13. [VÉRIFIÉ : §IV.C] La faisabilité de T est seulement argumentée, sans preuve : on supprime les contraintes au premier nœud et on prend un angle limite assez grand. Ils écrivent qu'aucune infaisabilité de T n'a été observée.
14. [VÉRIFIÉ : §V.C–D] La replanification P devient infaisable dans les cas B et C ; seul le cas D réussit (§V.C). Monte-Carlo (MC) : 476/495 réussis (> 96 %), 5 tirages exclus faute de plan initial. Le tirage 54 (−15 % sur $C_D$ et $C_L$) n'atterrit qu'« en utilisant pleinement $\mu_T$ » (Fig. 12). Pas d'erreur de navigation : les dispersions portent sur l'état initial, l'aérodynamique et le vent (Table 8).
15. [VÉRIFIÉ : §III.A et §V.C] Limites selon les auteurs : relaxation exacte non prouvée avec dynamique non linéaire (vérifiée seulement en pratique) ; temps de calcul sur avionique peut-être dix fois plus grand. Je n'ai pas pu lire la valeur numérique de $\mu_T$ : la Table 2 est perdue à l'extraction [NON VÉRIFIÉ].

## (3) Ce que ça change pour P25 (pertinence Encelade 4)

**Antériorité.**
- Le mécanisme (fin de freinage saturée, donc pas d'autorité, donc infaisabilité) est déjà écrit (aff. 11, Lu & Callan). Il ne faut pas le présenter comme une découverte.
- Le remède « marge en planification, libérée au suivi » existe dans une architecture à deux niveaux (aff. 12), mais avec une marge constante, sans dimensionnement ni garantie.
- Notre lemme (condition suffisante : la marge utile est la poussée **libérée** entre deux replanifications) reste à notre connaissance sans antériorité formelle dans ces 3 papiers [VÉRIFIÉ sur ces 3 ; SUPPOSÉ pour le reste de la littérature].
- Notre mesure « réserve constante nuisible » (13/20 contre 19/20) n'est pas en contradiction avec jung2024rlvmpg. Chez eux, la marge est **constante en planification mais toujours libérée** au suivi. Chez nous, la RTI replanifie avec la même borne, donc rien n'est jamais libéré. Cela conforte le lemme.

**Garanties et remèdes à reprendre.**
- (a) Forme de la garantie, d'après stamouli2024shrink (Th. 1, A.2) : la faisabilité récursive à horizon décroissant tient si l'ensemble admissible du pas suivant contient la solution décalée. Pour nous, cela demande que le saut d'estimé $\hat x_{j+1}-\bar x_{j+1|j}$ soit absorbé par la poussée libérée $\beta(t_j)-\beta(t_{j+1})$ sur l'horizon restant.
  - Pour la version probabiliste : $P(\text{saut absorbable})\ge 1-\varepsilon$, avec la covariance d'innovation du filtre à la place de la région conforme.
  - Le « max sur $s$ » de l'éq. (13) s'interprète chez nous comme une porte qui ne rétrécit jamais entre deux replanifications, ce qui est cohérent avec le gain de la boîte (37/40).
  - [SUPPOSÉ : transposition non démontrée.]
- (b) Remède d'après fiacchini2025flattire, éq. (34) : remplacer la porte dure par une porte gonflée d'un facteur $\gamma\ge 1$ à pénalité linéaire. C'est la version formelle de notre boîte molle, avec un argument publié contre le repli (aff. 5, cohérent avec notre mesure « repli nuisible »).
  - Leur §5.1 permet de traduire le $\gamma^\star$ obtenu en niveau de risque a posteriori. On aurait ainsi un indicateur embarqué pour la FDIR, par exemple « atterrir où l'on est ».
- (c) Leur cas B (aff. 8) est l'analogue exact de notre saturation : une borne dure sur la commande appliquée casse la faisabilité récursive. Un $\gamma_u$ ne peut pas s'appliquer physiquement à la poussée. Il faut donc reporter la relaxation sur l'état (la porte), pas sur $u$. Je n'ai pas trouvé ce point traité chez eux pour un horizon décroissant [SUPPOSÉ].

**Ce qui reste ouvert, notre apport possible :**
1. Horizon décroissant, avec une égalité ou une boîte terminale.
2. Saut d'estimé de **l'état propre** (et non d'agents extérieurs) venu d'un filtre.
3. Profil $\beta(t)$ dimensionné par une contrainte de chance sur l'absorbabilité du saut au pas suivant. Ni Jung (marge constante) ni Fiacchini (LTI, horizon glissant) ne le font.

## (4) Ce qui n'a pas marché
- L'API arXiv a renvoyé une erreur 429 (limitation de débit). J'ai cherché par WebSearch limité à arxiv.org.
- Le papier 2602.12421 (rendez-vous convexe) a été téléchargé mais pas lu, faute de temps. Il n'est pas compté.
- fiacchini2025flattire : corps et figures lus en entier ; annexes A–F de preuves parcourues seulement, pas vérifiées ligne à ligne.
- jung2024rlvmpg : les tableaux numériques (Tables 1–4, 8–9) sont mal extraits par pdftotext.

## (5) Livrables
- `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/veilleA/RAPPORT.md`
- Textes et PDF :
  - `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/veilleA/p2405.10875/`
  - `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/veilleA/p2504.17718/`
  - `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/veilleA/p2405.01264/`

**Lignes pour le registre :**

| Clé | Papier | Année | Lien | Catégorie | Éditeur / DOI | Lu |
|---|---|---|---|---|---|---|
| stamouli2024shrink | C. Stamouli, L. Lindemann, G. J. Pappas, « Recursively Feasible Shrinking-Horizon MPC in Dynamic Environments with Conformal Prediction Guarantees », L4DC 2024, PMLR 242 | 2024 | https://arxiv.org/pdf/2405.10875 | `04 Incertitude - robuste, covariance, chance constraints` | PMLR ; DOI arXiv 10.48550/arXiv.2405.10875 | en entier, annexes comprises |
| fiacchini2025flattire | M. Fiacchini, M. Mammarella, F. Dabbene, « Recursive feasibility for stochastic MPC and the rationale behind fixing flat tires », préprint math.OC | 2025 | https://arxiv.org/pdf/2504.17718 | `04 Incertitude - robuste, covariance, chance constraints` | arXiv (venue non trouvée) ; 10.48550/arXiv.2504.17718 | corps en entier, preuves parcourues |
| jung2024rlvmpg | K.-W. Jung, S.-D. Lee, C.-G. Jung, C.-H. Lee (KAIST), « Model Predictive Guidance for Fuel-Optimal Landing of Reusable Launch Vehicles », préprint eess.SY | 2024 | https://arxiv.org/pdf/2405.01264 | `06 MPC et guidage embarque` | arXiv (format AIAA, venue publiée non vérifiée) ; 10.48550/arXiv.2405.01264 | en entier (tableaux mal extraits) |

## (6) Papiers inaccessibles
- Lu & Callan, « Propellant-Optimal Powered Descent Guidance Revisited », JGCD (réf. [39] de jung2024rlvmpg). Non tenté, faute de temps.
- Il compte parce qu'il serait la source primaire du mécanisme « saturation en fin de descente, donc infaisabilité ». Il est probablement payant (AIAA) [SUPPOSÉ].

## (7) Questions pour Aug
1. Accepte-t-on de citer Lu & Callan et jung2024rlvmpg comme antériorité du **mécanisme**, et de revendiquer seulement le **lemme** et le dimensionnement $\beta(t)$ par contrainte de chance ?
2. Pour la garantie : préfère-t-on la forme « emboîtement » (Stamouli : porte qui ne rétrécit jamais) ou la forme « relaxation minimale + probabilité a posteriori » (Fiacchini, éq. 34 et §5.1) ? La seconde est plus proche de notre boîte molle et donne un signal pour la FDIR.

## (8) Terrain : actus
Rien, ce n'est pas mon rôle à ce cycle.
