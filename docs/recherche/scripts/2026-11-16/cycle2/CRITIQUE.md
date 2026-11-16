# Critique croisée, cycle 2 (16 nov. 2026, ~04:25 Paris)

Script de vérification (lecture seule, aucun MC) : `cycle2/critique/chk.py`, lancé avec `python -I`. Il relit `cycle1/reviewer/V1map_L2.jsonl`, `cycle2/reviewer/BS_L2.jsonl` et `N38_L2.jsonl`, ainsi que `cycle2/theoricien/V1map_P3.jsonl`.

**Champs utilisés** :
- `ok` : critère existant, avec `hmin > 0`, $|v_z| \le 1{,}5$, $v_h \le 0{,}5$, $r_h < 100$ et `fuel` ≤ 274 kg ;
- `hmin_cont_m` ;
- `rh_map_m` ;
- `fuel` : ergols totaux depuis $m_0$ = 3000 kg, désorbitation comprise ;
- `trace[].nu`, `trace[].j`.

Critère pré-enregistré : `ok and hmin_cont_m > 10`. Les quatre fichiers contiennent les graines 40–119 (40–59 pour P3), sans doublon.

## 0. Recalcul indépendant

| Variante | n | Pré-enreg., site vrai [Wilson 95 %] | Pré-enreg., repère carte | $h_{\min}$ min / p5 (m) | Ergols méd / p95 / max (kg) | Crashs | $\nu_{36}>10^{-3}$ |
|---|---|---|---|---|---|---|---|
| V1 (L2) | 80 | 69 [77,0 ; 92,1] | 76 [87,8 ; 98,0] | 0,87 / 13,15 | 220,8 / 225,6 / 230,7 | 0 | 17 |
| β\* (L2) | 80 | 72 [81,5 ; 94,8] | 79 [93,3 ; 99,8] | 5,93 / 28,62 | 221,6 / 227,5 / 233,7 | 0 | 5 |
| N38 (L2) | 80 | 71 [80,0 ; 94,0] | 77 [89,5 ; 98,7] | −23,64 / 12,75 | 221,2 / 229,4 / 243,9 | 3 (40, 95, 98) | 17 |
| P3 (V1) | 20 | 19 [76,4 ; 99,1] | 20 [83,9 ; 100] | 17,89 / 21,87 | 244,1 / 253,6 / 265,1 | 0 | 4 (nœud 36) |
| L2, graines 40–59 | 20 | 17 [64,0 ; 94,8] | 19 [76,4 ; 99,1] | 0,87 / 12,82 | 219,7 / 224,0 / 224,4 | 0 | — |

**Comparaisons appariées (McNemar exact)** :
- β\* contre V1 : gagne {40, 66, 98}, perd ∅, p = 0,25. Même résultat dans le repère de la carte.
  - Wilcoxon sur $\Delta h_{\min}$ : p = 1,4·10⁻⁶, médiane +1,20 m.
  - Ergols : +1,08 kg [+0,79 ; +1,36].
  - $\nu_{36}$ : 12 discordants contre 0, soit p = 4,9·10⁻⁴.
- N38 contre V1 : gagne {66, 80, 82, 96, 109}, perd {60, 91, 95}, p = 0,73. Dans le repère de la carte : +2 / −1, p = 1.
  - Wilcoxon sur $\Delta h_{\min}$ : p = 0,014, **médiane +2,72 m en faveur de N38**.
- N38 contre β\* : +4 / −5, p = 1.
- P3 contre L2 (graines 40–59) : gagne {40, 57}, perd ∅, p = 0,5.

**Tous les chiffres des deux rapports sont reproduits à l'arrondi près**, sauf ceux-ci :
- **E1 (Reviewer, résumé 3 et affirmation 3)** : « pertes : graines 40, 95 et 98 (crashs), plus 60 et 91 » est faux. Les graines 40 et 98 échouent déjà sous V1 avec le critère pré-enregistré ($h_{\min}$ 0,87 et 7,44 m). Ce ne sont donc pas des pertes appariées.
  - Les pertes sont {60, 91, 95} : 2 échecs `rh` et **un seul** crash. Le tableau (« +5 / −3 ») est juste, mais le texte « les pertes sont des crashs » ne l'est pas.
  - Ce qu'il fallait écrire : N38 transforme deux échecs de justesse (0,87 m et 7,4 m) en impacts à −1 m et −24 m, et un succès confortable (24,7 m) en impact à −4 m.
- **E2 (Reviewer, affirmation 4)** : il notait « SUPPOSÉ pour la graine 95 ». C'est vérifié : la graine 95 a $\nu_{36}>10^{-3}$ sous V1. **Les 3 crashs de N38 font tous partie des 17 cas à $\nu_{36}$ élevé**, soit 3 sur 17.
- **E3 (Théoricien, cause des ~21 kg)** : la cause donnée est fausse (voir §2.3).

## 1. Affirmations du Reviewer

| # | Affirmation | Statut | Utilité | Objection principale |
|---|---|---|---|---|
| R1 | Pré-enregistré : V1 69/80 contre β\* 72/80, +3 / −0, p = 0,25 | **Vérifié** | 4 | Ce test ne pouvait pas réussir. V1 n'a que 4 cas à $h_{\min}\le10$ m, donc $p_{\min}=2\cdot0{,}5^4=0{,}125$, et c'était connu avant le pré-enregistrement (journal du cycle 1 : β\* rejoué sur 40, 66 et 98). Les 3 gains ne sont donc pas une surprise hors échantillon. |
| R2 | « β\* améliore la sûreté » | **Plausible, pas démontré au sens pré-enregistré** | 4 | Voir §1.1. |
| R3 | $\nu_{36}$ : 17 → 5, p = 5·10⁻⁴ | **Vérifié** | 5 | C'est le seul résultat confirmatoire : il réplique une prédiction écrite avant le cycle 1 (`cycle1/theoricien/PREDICTION.txt` : 8 → 2 sur les graines 0–39), sur 80 graines neuves avec biais de carte. C'est lui qu'il faut mettre en avant, pas le Wilcoxon. |
| R4 | +1,08 kg | **Vérifié** | 3 | — |
| R5 | N38 rejeté (3 crashs) | **Vérifié sur le fond, avec une erreur de texte (E1)** | 5 | Voir §1.2. |
| R6 | Le critère binaire manque de puissance | **Vérifié** | 4 | Le remède proposé (n ≥ 300) est trop vague. Voir §3. |
| R7 | Graine 109 : correction verticale tardive sans $\nu$ élevé | **Plausible** (mécanisme repris du cycle 1, pas retracé ici) | 3 | C'est le seul cas que β\* ne couvre pas. Il borne ce que P25 peut expliquer. |

### 1.1 β\* et sûreté

La conclusion « β\* améliore la sûreté » repose sur deux tests non pré-enregistrés : le Wilcoxon sur $h_{\min}$ et le p5 de $h_{\min}$. Le Reviewer le dit honnêtement (§4), mais le résumé 2 le présente en titre.

Surtout, **le Wilcoxon est un mauvais test de sûreté**. Il mesure un décalage de médiane, alors que la sûreté est une propriété de queue. La preuve est dans nos propres fichiers : N38 « bat » V1 au Wilcoxon (p = 0,014, +2,7 m) tout en percutant le sol 3 fois. Ce test doit disparaître du papier.

Le balayage de seuils montre aussi la dépendance au choix du seuil :

| Seuil | β\* gagne / perd | p exact |
|---|---|---|
| 10 m | 3 / 0 | 0,25 |
| 20 m | 4 / 0 | 0,125 |
| 30 m | 13 / 0 | 2·10⁻⁴ |

Choisir 30 m après coup serait du p-hacking. Le constat honnête est le suivant :
- β\* est **non inférieur** partout : 0 perte sur 80, sur tous les critères ;
- il est significatif sur le **mécanisme** ($\nu_{36}$), sous une prédiction pré-enregistrée ;
- son effet sur le **risque** reste non démontré à n = 80.

Point fort à souligner : β\* a été conçu sur les graines 0–39 sans biais de carte (cycle 1, `bstar_B0.03_j28.json`) et testé ici sur les graines 40–119 avec biais. C'est un vrai test hors échantillon. La seule réserve est que $j_{\min}$ = 28 a été choisi à la main.

### 1.2 N38

Le rejet est **justifié sur le plan de l'ingénierie, pas statistiquement** :
- 3 crashs sur 80 contre 0 sur 80 : McNemar sur « crash », p = 0,25 ;
- Clopper-Pearson à 90 % sur le taux de crash N38 : [1,0 % ; 9,4 %].

Un taux de crash supérieur à 1 % avec 90 % de confiance suffit à disqualifier une variante pour une mission qui vise 99 %. Le mécanisme est cohérent : 3 crashs sur 3 dans le sous-groupe $\nu_{36}>10^{-3}$, et aucun ailleurs.

Conséquence pour le journal : la synthèse du 16 (l. 126, « supprimer la dernière replanification » comme remède structurel) est **réfutée** pour le profil β de V1 et doit être corrigée. N38 combiné à β\* n'a pas été testé.

## 2. Affirmations du Théoricien

| # | Affirmation | Statut | Utilité | Objection principale |
|---|---|---|---|---|
| T1 | Nominal P3 faisable, Δv de désorbitation 28,7 m/s, 237,7 kg | **Vérifié** (lecture du rapport, cohérent avec la médiane MC de 244 kg) | 3 | Ce nominal est **sous-optimal d'environ 21 kg** (§2.3). |
| T2 | P3 au-dessus du pôle Sud | **Vérifié** | 4 | Voir §2.1. |
| T3 | V1 sur P3 : 19/20 au site vrai, 20/20 dans le repère de la carte | **Vérifié** | 3 | Voir §2.2. |
| T4 | Marge de 9 kg (max 265,1 kg pour 274 kg) | **Vérifié (8,9 kg), mais le risque est un artefact** | 4 | Voir §2.3. |
| T5 | « ~21 kg dus à $t_{\text{lead}}$ / $h_p$ non ré-optimisés » | **Faux** | 5 | Voir §2.3. |
| T6 | P25 présent sur P3 ($\nu_{36}$ : 4/20) sans perte de sûreté | **Vérifié** pour les comptes | 2 | n = 20 et une géométrie de fin différente (30 m au nœud 39). Ce nominal est à refaire avant toute conclusion. |

### 2.1 P3 au-dessus du pôle Sud (T2)

Deux vérifications indépendantes :
- **Par construction** : `seq.target` impose $r(T)=h_p\,e_3$ dans le repère du site (SEZ, `simulation/descent.py` l. 13, `lat_deg = -90`). Le périapse est donc à 2 km à la verticale du site du pôle Sud.
- **Par l'orbite naturelle** : j'ai propagé `boone_orbits` (calcul d'orbite seul, pas de MC). Le périapse de P3 est à 31,2 km d'altitude et à une latitude de −86,7°. Celui de NRHO L2 est à −86,9°.

### 2.2 V1 sur P3 (T3)

Avec 0 échec sur 20, on ne démontre que $R \ge 0{,}891$ à 90 % de confiance. P3 contre L2 donne p = 0,5, et l'écart tient entièrement aux graines 40 ($h_{\min}$) et 57 (`rh`). « Le n° 1 tient sur P3 » est donc **plausible, pas démontré**.

### 2.3 La marge d'ergols et sa cause (T4, T5)

**La marge mesurée.** Le maximum de 265,1 kg vient de la graine 51 ($d_0$ = 3,7 km et 4,5 m/s, la plus forte dispersion initiale). La valeur suivante n'est qu'à 253,0 kg. Moyenne 245,7 kg, écart-type 5,8 kg. Une queue lourde de ce genre est un vrai risque *pour ce nominal*.

**La cause.** Le 13 nov., la même chaîne séquentielle a été lancée sur P3 avec les **mêmes réglages**, $h_p$ = 2 km et $t_{\text{lead}}$ = 960 s (`2026-11-13/cycle4/theoricien/scan_P3.jsonl`). Elle donnait :
- Δv de désorbitation : **6,417 m/s** ;
- total : **217,29 kg** (215,97 kg à 990 s).

Le SCvx joint (`joint_P3.log`) donne $\Delta v_0$ = 3,26 m/s, soit 2,7 kg de désorbitation à Isp = 370 s, pour 216,5 kg au total.

L'écart avec ce soir (237,7 kg) vient **presque entièrement de la désorbitation** :
- 23,6 kg ce soir contre environ 5,3 kg le 13 nov. ;
- le freinage, lui, est quasi identique : 214,1 kg contre environ 212 kg.

Cause probable [SUPPOSÉ, très probable] : `mc_term_TR.nominal()` appelle `seq.target` en Newton direct. `o9.py`, le 13 nov., utilisait une homotopie et un pas borné, « reste sur la branche longue ». Le Newton direct a convergé vers une **autre racine** du ciblage (28,7 m/s).

Conséquences :
- en rétablissant la bonne branche, la marge passerait d'environ 9 kg à environ 30 kg [SUPPOSÉ : décalage d'environ 20 kg, non rejoué] ;
- la géométrie d'arrivée change aussi : les résultats $h_{\min}$ et $\nu$ de P3 sont à refaire ;
- ré-optimiser $t_{\text{lead}}$ et $h_p$ ne récupérerait que 1 à 3 kg.

## 3. Pour devenir [PUBLIABLE]

**Hanson & Beard**, risque consommateur de 10 %, recalculé (binomiale) :

| Fiabilité à démontrer | 0 échec | 1 échec | 2 échecs | 3 échecs |
|---|---|---|---|---|
| 95 % | 45 | 77 | 105 | 132 |
| 99 % | 230 | 388 | 531 | 667 |

**Ce que démontrent les données actuelles** (Clopper-Pearson unilatéral à 90 %) :
- β\* dans le repère de la carte (79/80) : $R \ge 0{,}952$, donc **95 % est démontré dès maintenant** (1 échec sur 80 ≤ 77) ;
- V1 dans le repère de la carte (76/80) : 0,903, ce qui ne suffit pas ;
- au site vrai : β\* 0,843 et V1 0,800. Ce critère est plafonné par la carte et ne passera jamais 95 % sans estimer le biais.

**Plan minimal** :
1. **Corriger le nominal P3** (homotopie, branche à 6,4 m/s), puis rejouer V1 et β\* sur au moins 80 graines appariées.
2. Pour 99 % sur le critère de sûreté, viser **n = 388** (1 échec toléré) par orbite, sur 2 orbites, avec β\*, critère carte + $h_{\min}$ > 10 m.
3. **Pré-enregistrer, avant ce run** :
   - (i) un critère binaire de succès ;
   - (ii) un critère de queue continu, par exemple la borne supérieure de $P(h_{\min}<10\ \text{m})$, ou le quantile 1 % de $h_{\min}$ avec un IC par bootstrap apparié ;
   - (iii) le test de mécanisme $\nu_{36}$ (McNemar).
   Ne plus citer le Wilcoxon sur la médiane.
4. N38 combiné à β\* : non nécessaire, puisque la replanification au nœud 38 est conservée.
5. Contre le biais de sélection : faire tourner les graines à partir de 120, jamais vues.
