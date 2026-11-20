# CRITIQUE_C2 — Théoricien, 20 nov. 2026, cycle 2 (04:50 Paris)
Sigles : CP (Clopper-Pearson), EKF (filtre de Kalman étendu), NEES (erreur normalisée d'estimation), TRN (navigation relative au terrain), IMU (centrale inertielle).

## 1. Certificat élargi : A″, nœuds 28–38, graines 2000–2029
**Calcul**
- `ana_npz.py` lit les 50 npz de l'Ingénieur ; je n'ai gardé que les nœuds 28–38, soit 200 sous-problèmes, en 52 s.
- J'y ai ajouté les 2000–2004 du cycle 1. Résultats dans `CERT_ELARGI.out`, données dans `CERT_NPZ.json`.
- Le calcul hors ligne (`ana_npz.py`) reprend à l'identique les contraintes du hook validé au cycle 1 (`cert_vert2.py`). Je ne l'ai pas recoupé sur une même graine, faute de recouvrement des graines.
- Aucun nœud 28–38 n'était en mode `scvx` : rien d'exclu.
- [VÉRIFIÉ : exécuté]

**Couverture par le test L ($m_j\le\tilde\rho_j$), IC CP bilatéral à 90 %**

| nœud | δ = 0 | δ = 2 % |
|---|---|---|
| 28 | 29/30 = 96,7 % [85,1 ; 99,8] | 29/30 = 96,7 % [85,1 ; 99,8] |
| 32 | 30/30 = 100 % [90,5 ; 100] | 23/30 = 76,7 % [60,6 ; 88,5] |
| 36 | 24/30 = 80,0 % [64,3 ; 90,9] | **12/30 = 40,0 %** [25,0 ; 56,6] |
| 38 | 30/30 = 100 % [90,5 ; 100] | 20/30 = 66,7 % [50,1 ; 80,7] |
| **28–38** | **113/120 = 94,2 %** [89,3 ; 97,2] | **84/120 = 70,0 %** [62,4 ; 76,9] |
| faisabilité exacte C | 95,8 % | 78,3 % |

**Lecture**
- Le pilote de 5 graines (100 / 70 %) était optimiste à δ = 0. Sur 30 graines, le nœud 36 n'est certifié que 24 fois sur 30 à δ = 0 : il y a de vrais gros sauts au nœud 36.
- Hier, avec les $m_j$ de A, on avait 97,5 / 72,7 %. Les valeurs actuelles restent dans les IC.
- $\lvert m_j(2\,\%)-m_j(0)\rvert$ apparié : médiane 1e-5, 90e centile 3e-4, n = 120. **L'indépendance de $m_j$ vis-à-vis de δ est confirmée sur 30 graines.** Toute la perte à 2 % vient de la marge $\tilde\rho$ : médiane 0,0029 au nœud 32 et 0,0003 au nœud 36.
- **Phrase pour P25** : « 94 % [89 ; 97] des replanifications tardives certifiées à δ = 0, 70 % [62 ; 77] à δ = 2 % ; le déficit ne crée aucun saut, il consomme la libération ».

## 2. STATS_S.txt (Expérimentateur)
Configuration : S1 = biais vrai fixe de 100 µg, a priori du filtre 100 µg ; S4 = 300 µg / 300 µg. Les deux sont donc **à 1σ d'un a priori cohérent**.

**S1 : 29/30 — vérifié** (STATS_S). Utilité 5.
- Le seul échec est 2015, avec $h_{\min}$ = 8,8 m.
- $h_{\min}$ − P1 = −7,1 m, IC [−18,1 ; +3,9] ; NEES9 médian 52,6 contre 8.
- **Objection** : il passe, mais de justesse (8/30 sous 20 m). Le NEES de 52 montre que le filtre n'est **pas** consistant, même avec un a priori cohérent.

**S2 / S3 : 30/30 — vérifié.** Utilité 5.
- La configuration A ne dépend pas de la classe d'IMU à δ = 0 (h_min −0,25 m, ergols +0,10 kg).
- **Objection** : dans S2/S3, le biais vrai est tiré dans le **même modèle** que celui du filtre (vecteur constant dans le repère du site). Ces essais ne testent donc pas l'écart de modèle.

**S4 : 4/19 — vérifié**, NEES9 319, erreur de vitesse 0,95 m/s au nœud 8. Utilité 5.
- C'est un **contre-exemple à ma condition (H8) du lemme 0′** : un a priori cohérent ne suffit pas.

**Ce que S4 confirme — plausible, avec des éléments mesurés.** J'ai mesuré l'erreur de δ̂ planifié aux nœuds 28 / 32 / 36 dans les jsonl S1, S2 et S4. [VÉRIFIÉ : exécuté]

| essai | 28 | 32 | 36 |
|---|---|---|---|
| S2 (pas de biais fixe) | +3 µg | +1 µg | +0,5 µg |
| S1 (100 µg) | +0,5 µg | −3 µg | −9 µg |
| S4 (300 µg) | −4 µg | −15 µg | −27 µg |

L'erreur est donnée en équivalent biais résiduel moyen ; les écarts-types sont de 9 à 15 µg dans S1/S2 et de 12 à 24 µg dans S4.

1. **L'erreur de δ̂ dérive en fin d'arc et proportionnellement à $e$** (facteur ≈ 3 de S1 à S4), alors qu'à δ = 0 elle décroît. C'est la signature d'une partie du biais **non représentable** par un vecteur fixe dans le repère du site. Le biais porté par l'axe de poussée tourne avec l'axe en fin de vol, et le $\hat b$ appris plus tôt devient faux. C'est cohérent avec mon hypothèse de NOTE_C2.
2. **Le NEES croît comme $e^2$** : l'excès de NEES vaut 45 dans S1 et 311 dans S4, soit un rapport de 6,9, pour 9 attendu.
   - Un a priori cohérent avec une erreur bien modélisée donnerait un NEES ≈ 9 indépendant de $e$.
   - Une erreur de modèle proportionnelle à $e$ donne un NEES en $e^2$.
3. **Il y a un deuxième facteur, sans lien avec la rotation** : l'erreur de vitesse au nœud 8 (0,95 m/s, avant toute rotation notable) a l'ordre de $e\tau\approx0{,}8$ m/s. Le **transitoire d'apprentissage** de $\hat b$ par la TRN dépasse la boîte $w_v$ = 0,5 m/s.
   - $Q_B\approx0$ n'aide pas : le filtre ne peut pas réduire vite cette erreur, même avec $P_0$ grand [SUPPOSÉ : non séparé du point 1].
   - **Lemme 0′ corrigé (v2)** : il faut (H8) **et** (H9) $\lvert e\rvert\tau\lesssim w_v$ **et** (H10) un biais représentable dans le modèle du filtre.
   - S1 satisfait (H9) de justesse (0,28 m/s prévu, 0,55 m/s mesuré) ; S4 la viole.
4. **Test discriminant proposé** : S4 avec un biais **fixe dans le repère du site**, de 300 µg, aligné sur la poussée initiale.
   - S'il passe : la cause est la rotation (H10).
   - S'il échoue : la cause est le transitoire (H9).
   - Il faut une option `euf=site`, qui n'existe pas (`eum` ne choisit que le canal : `mech`, `obs` ou `both`).

## 3. Plan v2 du Reviewer (PLAN_CONFIRMATOIRE_A2P_v2.md)
**$s_b$ = 100 µg dans les deux bras (branche H) — plausible.** Utilité 5.

Compatibilité avec ma condition « ≈ 17 µg a posteriori au nœud 32 » : **oui, empiriquement**.
- Dans S2 et S1, l'erreur résiduelle (1σ) au nœud 32 vaut **9,9 µg et 10,4 µg** : $3\sigma/\bar a$ = 0,17–0,18 %.
- C'est inférieur à la libération au nœud 32 : 0,71 % à δ = 0 et 0,29–0,31 % à 2 %.
- La condition porte sur l'erreur **a posteriori**, pas sur $s_b$. Elle est tenue grâce à l'apprentissage par la TRN, d'un facteur 10 environ, à condition que le biais suive le modèle du filtre.
- À 2 %, la marge n'est plus que d'un facteur 1,7. [VÉRIFIÉ : jsonl S1/S2, exécuté]

**Objection principale.** Le confirmatoire tire le biais **dans le modèle du filtre** (vecteur constant du site). Il ne peut donc pas révéler le mode de défaillance de S1/S4 (biais lié au véhicule). La phrase « IMU residual bias 100 µg (1σ), filter-consistent » est vraie **pour un biais fixe dans le repère du site**. Pour une vraie IMU, dont le biais est lié au véhicule, S1 (29/30, h_min réduit) et S4 (4/19) montrent que la garantie se dégrade.
- **Recommandation** :
  - déclarer cette limite dans le plan et dans P25 ;
  - ajouter une **strate de stress rapportée hors H1**, par exemple 60 graines de la strate D avec $e_u\sim\mathcal N(0,(100\ \text{µg})^2)$ le long de la poussée (`eu_ug` par graine dans `dtab`) et un a priori du filtre à 100 µg ;
  - budget : environ 0,25 h sur un cœur.

**Prévision « P(≤ 1 échec sur 390) ≈ 0,6 » — plausible.** Utilité 4.
- Elle est cohérente avec S1 (1 échec sur 30 à 2 % sous un biais défavorable à 1σ).
- Mais le confirmatoire tire le biais au hasard, dans le modèle du filtre, et δ sur [−2 ; 2] : S1 est plus dur. Je la trouve **pessimiste** et donnerais 0,75 [SUPPOSÉ].

**Le reste — vérifié.**
- `dmf=1`, futilité ≥ 3 sur 100, 390 / ≤ 1 et 230 / 0 : conforme à la fusion de ma CRITIQUE du cycle 1.
- Le Reviewer note que `dmf=1` est optimiste d'environ 1 % d'Isp à δ > 0, soit environ 2 kg à 2 % pour 239 kg. C'est cohérent avec mon estimation de +4,4 kg à 2 % (CRITIQUE c1), et c'est déclaré.

## 4. Pour P25
Le lemme 0′ v2 a désormais trois hypothèses :
- (H8) l'a priori du filtre couvre le biais ;
- (H9) le transitoire d'apprentissage $e\tau$ reste dans la boîte $w_v$ ;
- (H10) le biais est représentable dans le modèle du filtre.

Le domaine validé : S2/S3 (biais du modèle, 100 µg) donnent 30/30 ; S1 (biais lié au véhicule, 100 µg) donne 29/30 avec une marge réduite ; S4 (300 µg) donne 4/19.

**Remède structurel** [SUPPOSÉ : non testé] : 3 états de biais dans le repère du corps, propagés avec l'attitude, et $Q_B>0$.
