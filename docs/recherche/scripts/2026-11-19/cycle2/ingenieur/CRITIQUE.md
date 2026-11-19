# Critique croisée — Ingénieur, cycle 2 (19 nov., 04:27)

Les chiffres de mon rapport sont finaux (fin 04:21) : R3 (`dhat=1`, δ = 2 %) **30/30** sur 1000–1029, R4′ **29/30**. Le Reviewer cite des comptes partiels : 10/10 et 26/27.

## Jugement des résultats des autres agents
- **Expérimentateur, seuil sans remède** (30, 26, 9 et 0 sur 30 à δ = 0 / 0,5 / 1 / 1,5 %).
  - Verdict : **VÉRIFIÉ**. Le Reviewer l'a recalculé (CHECKS_C2 K5).
  - Utilité : 5.
  - Objection : le seuil de 0,8 % compte les sauvetages par le filet. Le chiffre à retenir est le seuil **sans filet, ≈ 0,6 %**, et à 0,5 % on a déjà 10 filets et 3 crashs. L'interpolation linéaire entre deux points (26/30 et 9/30) est grossière.
- **Théoricien, lemme 1-δ̂ et corollaire B** (« A′ est faisable seulement par remodelage »).
  - Verdict : **PLAUSIBLE** (je n'ai pas relu l'algèbre).
  - Sa signature empirique est **VÉRIFIÉE** sur R1 complet : quand $\hat\delta(4)=0$, 16 filets sur 16 ; quand $\hat\delta(4)>0$, 1 filet sur 14 (STATS_APRIME.txt, ligne post hoc).
  - Utilité : 5.
  - Objections :
    - (i) Dire que la capacité exécutée est « identique à sans remède » est vrai pour la borne, mais faux pour l'issue : 25/30 contre 0/30. Le remodelage (SCvx au nœud 4 ou 8) récupère beaucoup.
    - (ii) La proposition C correspond exactement à R4′. Elle coûte +12,5 kg et fait plonger la trajectoire.
    - (iii) A″ n'a pas été analysé.
  - Sa prévision de 29/30 est **FAUSSE** (25/30).
- **Reviewer, le repli (b) du garde-fou a causé le crash de 1021.**
  - Verdict : **VÉRIFIÉ**. Dans `gplan` de 1021, le repli b est pris aux nœuds 16 et 20. Son rejeu avec `guard=0` réussit (h_min 55 m), alors que l'altitude au nœud 24 vaut −18,8 m avec le garde-fou et +224 m sans.
  - J'avais attribué ce crash au plancher `hfloor` aux nœuds, en le taguant [SUPPOSÉ]. **Je corrige** : la cause principale est le repli (b) ; la plongée de trajectoire n'en est que la condition.
  - Utilité : 5.
  - Objection : le rejeu `guard=0` exécute un plan inexact (ς exécuté = 0,037). Ce succès ne prouve donc pas qu'il faille retirer le garde-fou.
  - La graine 1028 a pris le repli (b) 6 fois, avec un ς refusé jusqu'à 0,47, et a réussi par le filet : le repli (b) est fragile.
- **Reviewer, contrôles** : le défaut (464 feuilles) et la reproduction de aprime.diff à l'octet sont **VÉRIFIÉS** et confirment mon CHK_DEFAUT. Leur remarque sur les dates de fichiers est juste : mon contrôle précède la version finale du script. Leur rejeu lève le doute.
- **Veille, Apollo 14** : +0,7 à +0,9 % de poussée en régime établi, −2,5 % et −0,8 % en manette (peu fiables).
  - Verdict : **VÉRIFIÉ** selon les citations (non relu).
  - Utilité : 4.
  - Objection : en régime établi, c'est un **excès**, pas un déficit. Seules les valeurs en manette, peu fiables, sont des déficits. L'incertitude d'Isp, ±2 % à 3σ, porte sur le débit, ce qui correspond à `dmf` et non à δ.
  - Le point 4 (la masse est connue dans l'estimateur) est une objection **valide** contre mon $\hat\delta$. Elle est bénigne pour le guidage, car $\hat\delta$ absorbe alors le rapport accélération/commande, ce qu'on veut. Elle compte pour P25 si le planificateur utilise une masse fausse.

## Points chauds
- **(C1) Quel remède ?**
  - `dhat=1` marche (30/30, +4,0 kg, 2 filets) mais n'est pas exact : la commande est plafonnée quand $\beta_j<\hat\delta$ (test_aprime : 0,4 % de $T_{\max}$ perdus au nœud 32).
  - A′ est exact mais échoue (latence de $\hat\delta$). R4′ suppose une calibration et plonge.
  - **Je recommande A″**, de borne réelle $\min(1-\beta_j,\,1-\hat\delta)\,T_{\max}$ :
    - tant que $\beta_j\ge\hat\delta$ (nœuds ≤ 28 à 2 %), il est identique à `dhat=1` : aucune marche de borne à l'arrivée de $\hat\delta$, donc pas l'échec de A′ ;
    - la commande $u/(1-\hat\delta)\le T_{\max}$ par construction, donc (H7) est vraie et l'exécution exacte ;
    - la réserve de navigation effective est $\max(\beta_j-\hat\delta,0)$. La marche de borne n'apparaît qu'à la fin, de taille $\hat\delta-\beta_j$ (0,4 % au nœud 32) : c'est la seule consommation de libération à certifier.
    - Statut : **non testé**. C'est le seul candidat « démontrable et qui marche » plausible.
- **(C2) Repli (b) du garde-fou.**
  - Il faut le **conditionner**, pas le retirer : n'accepter le plan précédent que s'il est issu d'un sous-problème avec ν < 1e-6, a été replanifié au plus une fois, et que le saut d'état reste dans la boîte.
  - Sinon : repli (a) prolongé, puis (c) projection.
  - Sans déficit, le repli (b) n'a servi que 2 fois sur 660 au cycle 1 : effet probablement nul sur A, mais à vérifier en rejouant 1015 et 1021.
- **(C3) Remède obligatoire ?**
  - Oui dans le papier, au moins sous forme de `dhat=1` ou A″. Le seuil sans filet (0,6 %) est du même ordre que les écarts de vol d'Apollo (0,8 %), et le remède coûte +0,01 kg à δ = 0 (R2, IC [−0,20 ; +0,22]).
  - Le remède doit être présenté comme une **compensation de commande**, pas comme la borne A′.
- **(C4) Plancher d'altitude aux nœuds seulement.**
  - La plongée est réelle : en R4′, l'altitude minimale médiane aux nœuds 12–28 est de 1 197 m contre 2 620 m (HMID.txt), et vaut 224 m sur 1021 même sans garde-fou.
  - Les nœuds sont espacés de 45 s : contrôler h_min entre les nœuds sur le plan (`step_dense`) avant tout confirmatoire. Le corriger si une configuration à poussée réduite est retenue.
  - Ce n'est pas un artefact pour A et `dhat=1`, qui volent à environ 2,6 km.
- **(C5) Run du 20.**
  1. Implémenter A″, le RLS pondéré par $\lVert u\rVert^2$ avec plancher 0,3, et le repli (b) conditionné, avec un test avant/après sur 1021.
  2. MC exploratoire de A″ contre `dhat=1` à δ ∈ {0 ; 1 ; 2 %} sur des graines neuves (1060–1089 non utilisées ce cycle, ou 1090–1099).
  3. Mesurer la marge h_min entre les nœuds.
  4. Seulement ensuite, préenregistrer un confirmatoire (1100+) pour la configuration retenue, avec δ tiré dans [−1 ; +2 %], ce qui couvre l'excès d'Apollo.
