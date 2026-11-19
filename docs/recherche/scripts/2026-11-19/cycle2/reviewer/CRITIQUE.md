# Critique croisée, cycle 2 (Reviewer, 04:28–04:40 CET)

Les recalculs sont faits avec `reviewer/chk2.py` ; sortie dans `out_final.txt`, bloc 04:28.

**Notation.** δ_T est le déficit de poussée réel et δ̂ son estimation. β_j est la réserve de poussée au nœud j.

**Variantes du remède comparées :**
- **dhat=1** : la commande est compensée par δ̂ ; la réserve β est dépensée pour couvrir le déficit.
- **A′** : la borne de poussée planifiée devient (1−β_j)(1−δ̂) ; δ̂ démarre à 0 et converge en vol.
- **R4′** : A′ avec δ̂ calé dès l'allumage à la valeur vraie (oracle d'une calibration pendant la désorbitation).
- **A″** : borne réelle min(1−β_j, 1−δ̂). Non testée.

## Verdicts sur les résultats

| Résultat | Statut | Utilité | Objection principale | Verdict |
|---|---|---|---|---|
| Seuil sans remède : 30/26/9/0 sur 30 à 0 / 0,5 / 1 / 1,5 % (Expérimentateur) | VÉRIFIÉ (recalcul) | 5 | Le point 2 % vient d'autres graines. Le filet se déclenche dès 0,5 % (10/30). Le seuil vaut ≈ 0,6 % sans filet et ≈ 0,8 % avec | [À CONSOLIDER] (exploratoire) ; mécanisme [PUBLIABLE] |
| R3, dhat=1 : 30/30, +4,0 kg [+2,4 ; +5,6], 2 filets (Ingénieur) | VÉRIFIÉ (R3+R3b recalculés) | 5 | **h_min min 10,2 m** ; 3 tirages sous 14 m (1002, 1014, 1026). Le critère tient de 0,2 m. Sur les graines 1000–1004, déjà vues au cycle 1 | [À CONSOLIDER] |
| A′ : 25/30, 17 filets, +14,7 kg | VÉRIFIÉ | 4 | Atteint le critère de l'ANGLE seulement grâce au filet | [NON PUBLIABLE] comme remède ; [PUBLIABLE] comme résultat négatif (corollaire B du Théoricien) |
| R2, A′ à δ = 0 : +0,01 kg [−0,20 ; +0,22] | VÉRIFIÉ | 3 | Rien à objecter | [PUBLIABLE] (corps du papier) |
| R4′ : 29/30, 4 filets, +12,5 kg, 1 passage sous la surface | VÉRIFIÉ | 4 | δ̂ initial = valeur vraie, donc oracle ; les trajectoires plongent (h médian aux nœuds 12–28 : 1197 m contre 2620 m, HMID de l'Ingénieur) | [NON PUBLIABLE] en l'état |
| Corollaire B, proposition C, lemme 1-δ̂ (Théoricien) | PLAUSIBLE (algèbre relue, pas refaite) | 4 | Le split a posteriori (13 tirages, puis 30 chez l'Ingénieur : filet 16/16 contre 1/14) est post hoc et non randomisé | [À CONSOLIDER] |
| Sortie de la Veille : Green & Lindberg 2018, Avvenire & Wood 1972 (+0,8 %) | VÉRIFIÉ par la Veille, non relu par moi | 4 | Apollo 14 était en **sur**-poussée. Pour notre mode d'échec, l'utile est l'amplitude de dispersion (±2 % à 3σ sur l'Isp, §6), pas le signe | [PUBLIABLE] avec ce bémol |

**Phrase de nouveauté proposée par la Veille.** Elle dit : « l'estimé resserre la borne et P25 en couvre l'erreur ». Je la rejette : elle décrit A′, qui ne marche pas.

## Points chauds

**(C1) Quel remède pour le papier ?**
- **dhat=1** est le seul qui marche sans oracle (30/30), mais il n'est pas démontrable au sens de P25 en fin de profil : quand β_j < δ̂, la commande est plafonnée (test jouet de l'Ingénieur : FAIL).
- **A″** = min(1−β_j, 1−δ̂) est dhat=1 rendu honnête. Il est démontrable avec la réserve réduite max(β_j − δ̂, 0) et doit se comporter comme dhat=1. Il reste à le tester ; c'est la priorité du 20.
- **R4′** n'est démontrable qu'avec la proposition C (borne a priori non croissante). Il exige une calibration réelle et coûte environ 3 fois plus d'ergols.
- **Recommandation :** A″, plus un β* redimensionné pour que la marge au sol ne tombe pas à 10 m. Exemple : budget B_0 couvrant la navigation **et** δ_3σ.

**(C2) Repli (b) du garde-fou.**
- **Mon rejeu de la graine 1021 avec guard=0 réussit** : h_min 55 m, 236 kg ; la commande exécutée a ς = 0,037. Avec le repli (b), deux fois, le tirage est perdu.
- Proposition :
  - conditionner (b) à « plan précédent faisable : ν ≈ 0 et porte atteinte sur la fenêtre » ;
  - sinon passer à (a) prolongé, puis à (c) ;
  - en dernier recours, exécuter le plan à ς > seuil et le **déclarer**. Une poussée gaspillée vaut mieux qu'un plan périmé.
- Test avant/après : graines 1021 et 1015 (R4′), puis tous les refus de R1–R4′ (12 plans).

**(C3) Le remède est-il obligatoire ?**
- Oui. Le filet se déclenche dès 0,5 %, et les écarts de vol connus (0,8 %) ou l'incertitude à 3σ (≈ 2 %) sont au niveau du seuil ou au-dessus.
- Sans remède, le papier doit déclarer « valid for |δ_T| ≲ 0,5 % » ; c'est une limite qu'un relecteur jugera rédhibitoire pour T/W 1,47.

**(C4) hfloor imposé seulement aux nœuds.**
- Oui, c'est un artefact à corriger avant tout confirmatoire. R4′ plonge vers 28 m (graine 1015) et −19 m (1021) aux nœuds de replanification ; la contrainte linéarisée nœud par nœud laisse passer la corde entre deux nœuds.
- 1021 demande les deux défauts à la fois (plongée + plan périmé), puisque le rejeu guard=0 réussit.
- Correctif : contrainte sur des sous-nœuds, ou marge de corde, plus un contrôle sur la trajectoire dense.

**(C5) Run du 20 (proposition).**
- (i) Correctifs garde-fou (b) et hfloor, avec test avant/après sur 1021, 1015 et 1072 du cycle 1.
- (ii) MC exploratoire apparié à δ = 2 % :
  - A″ contre dhat=1 ;
  - R4′ avec δ̂ initial = δ + N(0 ; 8e-4) ;
  - critère co-principal h_min ≥ 20 m.
- (iii) Plan pré-enregistré du confirmatoire du 21 :
  - configuration finale avec δ_T tiré dans une dispersion bilatérale (±1 %, uniforme) et des points de stress à 2 % ;
  - au moins 230 graines dans 1100+ ;
  - taux de filet en co-critère.
- **Problème de graines :** il ne reste que 1090–1099 en exploratoire. Il faut une nouvelle plage déclarée exploratoire (par exemple 2000+). C'est à décider par Aug ou le coordinateur.

## Abstract v1.4

Mis à jour à 04:30 (`ABSTRACT_IAC_v1_4.md`) :
- R3 30/30, +4,0 kg, h_min 10,2 m ;
- incise Apollo 14 (« deviated by 0.8 % ») ;
- 331 mots, à recouper à 300 si A″ remplace dhat=1.

La version française est mise à jour.
