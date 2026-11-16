# Critique croisée du cycle 1, par la Veille B (16 nov. 2026, vers 03:20, heure de Paris)

Calculs : `scripts/critique_calc.py`, qui réutilise `scripts/mc_plans.py`, validé sur la Table 2 de Hanson. Notations :
- « démontré à 10 % de risque consommateur (RC) » = borne basse unilatérale de Clopper-Pearson à 90 %, c'est-à-dire le plan binomial de Hanson & Beard, annexe B, éq. 34-35 ;
- Wilson = borne basse bilatérale à 95 %, le critère du cycle.

## (a) La grille de Hanson & Beard appliquée aux MC du Reviewer et du Théoricien

| Résultat | Wilson 95 % (borne basse) | Démontré à 10 % de RC | Lecture |
|---|---|---|---|
| Reviewer L2, site vrai, 73/80 | 0,830 | **0,857** | ne démontre ni 95 % ni 90 %. Le taux vrai prédit, 0,930 (Reviewer, affirmation 4), est sous 0,95 : **aucun $N$ ne démontrera 95 %** |
| Reviewer L2, repère carte, 80/80 | 0,954 | **0,972** | démontre 95 % (il suffisait de 45 tirages sans échec), pas 99 % |
| Reviewer contrôle sans biais, 59/59 | 0,939 | 0,962 | démontre 95 % |
| Reviewer L1, site vrai, 18/20 | 0,699 | 0,755 | rien de démontré à 90 % |
| Reviewer L1, repère carte, 20/20 | 0,839 | 0,891 | ne démontre pas 90 % (il faudrait 22 tirages sans échec) |
| Théoricien V1 et $\beta^\star$, 40/40 chacun | 0,912 | **0,944** | **ne démontre pas 95 %** (il faut 45 tirages sans échec) |

Observations :
- À 0 échec, le critère du cycle (Wilson bilatéral à 95 %) est plus sévère que celui de Hanson (unilatéral à 90 %). Le critère « Wilson $\ge 88\,\%$ » correspond à peu près à « démontré à 90 % ».
- Dans le repère de la carte, le seul critère où le guidage est en cause, V1 cumule 120/120 : 80 graines avec biais chez le Reviewer et 40 sans biais chez le Théoricien. Ce cumul n'est valable que si l'on admet que le biais ne touche pas $r_h$ carte, ce que montre l'affirmation 2 du Reviewer (Δ médian −0,04 m) [PLAUSIBLE]. On démontre alors 0,1^{1/120} = **98,1 %**.
- Le seuil « $h_{\min}$ > 10 m » produit des échecs : au moins 4/80 (Reviewer, (6) 1). Avec 4 échecs sur 80, on démontre seulement environ 91 %.

**Nombre de tirages à prévoir au cycle suivant** (plans de Hanson, 10 % de RC) :

| Succès à démontrer | 0 échec | 1 échec | 2 échecs |
|---|---|---|---|
| 95 % | 45 | 77 | 105 |
| 99 % | 230 | 388 | 531 |
| 99,73 % | 852 | 1440 | 1970 |

- Recommandation : **viser 99 % dans le repère de la carte**. Il manque 110 graines sans échec (230 − 120) ; avec un échec toléré, il en faut 388.
- Au site vrai, ne pas faire de MC. Il vaut mieux écrire $P_{\text{vrai}}=\Pr(\lVert b_h + e_{\text{GNC}}\rVert<100)$ comme une convolution, celle du Reviewer, et la valider par le MC.
- Le 99,73 % (« 3σ ») demande plus de 850 tirages : hors budget de faisabilité.

**Biais tiré par graine ou figé par lot ? Tranché avec Hanson § 2.1-2.2.**
- Le biais de carte est **épistémique** : il a une valeur vraie unique pour un site et une carte donnés. Mais, contrairement aux paramètres moteur, il **n'est pas connu le jour du vol**, puisqu'aucune mesure ne le révèle avant la TRN.
- Le passage de Hanson sur le jour du vol (§ 2.2 : retirer du MC ce qui sera connu au lancement) ne s'applique donc pas. Le tirage par graine du Reviewer donne la bonne **probabilité de succès a priori**, et c'est ce chiffre qu'on publie.
- Hanson exige *en plus* des lots figés autour de valeurs pénalisantes, et la recherche du point de rupture (§ 2.1 : « déterminer où le véhicule casse »). Il le fait d'autant plus pour un engin unique, pour lequel on ne peut pas « changer de composant » (§ 2.2, fin).
- **Décision proposée** :
  1. garder le tirage par graine pour la statistique principale ;
  2. ajouter 2 lots figés à $\lVert b_h\rVert$ = 98 m et 121 m (quantiles de Rayleigh à 95 % et 99 % pour σ = 40 m par axe), avec $b_z$ au quantile correspondant, dans des directions défavorables ;
  3. rapporter le $r_h$ carte et le $h_{\min}$ de ces lots.
- **Correction de ma propre recommandation** (RAPPORT, affirmation 6, « figer par lot ») : elle était trop forte. Il faut les deux, et non figer à la place de tirer.

## (b) Les chiffres du Terrain sur ispace M2 (< 900 m, 66 contre 44 m/s)

- **Seconde main.** Les sources sont seradata.com et une dépêche AFP reprise par solardaily. Le communiqué primaire d'ispace du 24 juin 2025 ne contient aucun chiffre, comme le Terrain l'écrit lui-même (affirmations 3 et (4)). La source primaire probable est la conférence de presse ou les planches d'ispace du 24 juin 2025, que personne n'a lues.
- **Verdict** : PLAUSIBLE, et cohérent entre deux secondes mains (900 m ≈ « under half a mile » ≈ 0,8 km). Utilité 4 comme motivation, 1 comme preuve.
- **Objection** : l'étiquette [VÉRIFIÉ] des affirmations 1 et 2 du Terrain ne vérifie que ce que dit la source secondaire. Il faudrait écrire [SUPPOSÉ : seconde main, seradata et AFP].
- Le calcul de l'affirmation 4 est juste : $66^2/(2\cdot900)$ = 2,42 m/s², plus 1,62, soit 4,04 m/s². Mais, comme le Terrain le dit, sans masse ni poussée publiées, ce n'est pas encore un cas P25 chiffré.
- Le Terrain a aussi raison sur HAKUTO-R M1 (rejet de l'innovation, ispace 26 mai 2023, source primaire) : VÉRIFIÉ par la source citée, utilité 4.

## (c) Ma formule 1D $\beta(h)=(1-1/N_0)\,\Delta h/h$ contre le $\beta^\star$ du Théoricien

Entrées :
- nœud 36 du Théoricien (A2) : $q_{95}\lVert\delta r\rVert_\infty$ = 36,4 m mesuré, 40,9 m selon le KF ; $\lVert\delta v\rVert_\infty$ = 0,110 et 0,121 m/s ;
- altitude d'environ 650 m : PLAUSIBLE seulement. Le journal du 15 dit « 200-650 m » pour la fenêtre de repli et ne lie pas ce chiffre au nœud 36 ;
- **écart de T/W** : le brief donne 1,47, le Théoricien utilise $\rho/g$ = 0,178/0,1135 = **1,57**. C'est à trancher avec Aug.

| $N_0$ | Terme position seul (36,4 m) | Terme vitesse $\Delta h_{eq}=v\,\delta v/a_{net}$ | $\beta$ total, $q_{95}$ | $\Delta h$ couvert par $\beta^\star$ = 0,81 % |
|---|---|---|---|---|
| 1,47 | 1,79 % | 17 m | **2,6 %** (KF : 2,9 %) | 16,5 m |
| 1,57 | 2,03 % | 16 m | **2,9 %** (KF : 3,2 %) | 14,5 m |

Lecture :
1. La formule 1D place le besoin à $q_{95}$ au nœud 36 vers **2,6 à 3,2 %**. Le LP « dur » du Théoricien demande 3,8 % à ce nœud (A4). Le rapport n'est que de 1,2 à 1,5, alors que le Théoricien estime le conservatisme de son lemme à $\sqrt3(1+\gamma_T)$. Ce rapport est PLAUSIBLE : la 1D néglige les axes horizontaux mais prend la norme infinie comme si elle était verticale.
2. **$\beta^\star$ ne libère au nœud 36 que de quoi absorber environ 15 m**, soit à peu près la médiane des sauts, pas leur $q_{95}$. C'est cohérent avec $F_{36}$ faible et une garantie conjointe de 3,4·10⁻³ (A6). La 1D explique donc pourquoi un budget de 3 % ne peut pas garantir les nœuds 28 à 38 : il faudrait environ 3 % *au seul nœud 36*.
3. Le terme vitesse pèse autant que le terme position (environ 16-17 m contre 36 m). Le $\delta v_{38}$ endogène de 0,33 m/s (A3) donnerait à lui seul $\Delta h_{eq}$ ≈ 30-45 m vers 300-650 m. Cela confirme l'avis du Théoricien : la contrainte de chance du nœud 38 est mal posée tant que le nœud 36 est infaisable.
4. La 1D prédit aussi le $h_{\min}$ de 0,87 m du Reviewer, sous la forme d'une correction verticale sur un arc saturé. C'est cohérent avec la réattribution à P25 dans la CRITIQUE du Reviewer (§ 0). Utilité 4 : borne analytique de contrôle pour le papier. Elle n'est **pas un résultat publié** [SUPPOSÉ : ma dérivation].

## Autres affirmations clés (verdict, utilité, objection)

| Source, affirmation | Verdict | Utilité | Objection |
|---|---|---|---|
| Reviewer : critère au site vrai inatteignable à σ = 40 m (0,930 prédit) | VÉRIFIÉ par le calcul ($1-e^{-100^2/3200}$ = 0,956 pour le biais seul) | 5 | publier les deux repères, comme le Reviewer le propose |
| Reviewer : L1 et L2 quasi miroirs (6,50 contre 6,58 m/s) | VÉRIFIÉ (fichiers o9) | 4 | « 2e orbite » est surévalué : il faut P3 ou Butterfly |
| Reviewer : McNemar p = 0,031 (6 contre 0) | VÉRIFIÉ ($2\cdot0{,}5^6$ = 0,031) | 3 | — |
| Théoricien A4-A5 : garantie dure à 95 % = 37 % de réserve, soit un vol stationnaire | PLAUSIBLE, cohérent avec ma formule 1D sommée sur les nœuds | 5 | l'argument physique est fort ; à mettre dans P25 |
| Théoricien A7 : $\nu_{36}$ 8/40 → 2/40, p = 0,031 | VÉRIFIÉ (au niveau des nœuds) | 3 | 40/40 ne démontre pas 95 % (0,944) |
| Théoricien A6 : log-concavité par Prékopa | PLAUSIBLE (Prékopa 1971, énoncé classique) | 4 | citer la source primaire |
| Veille A : aucune menace directe pour P25 ; Doodeman (§ III-IV) et Schitz (§ IV-C) | PLAUSIBLE, non relu | 3 | Lu & Davami 2024 (poussée non bang-bang, JGCD) est absent des deux veilles et c'est le plus proche d'un remède publié |
