# Critique croisée du cycle 1 par la Veille (20 nov. 2026, écrite à 03:37 Paris)

Base : RAPPORTS_SYNTHESE.md. Faute de temps, les fichiers sources des autres agents n'ont pas été rouverts : les tags « vérifié » s'appuient sur la synthèse et sur le recalcul indépendant du Reviewer (chk_c1.py).
Légende : V = vérifié, P = plausible, F = faux ; U = utilité de 1 à 5.

## 1. Point central : le biais d'accéléromètre $e_u$ (Expérimentateur, E3 et E4)

### Ordres de grandeur
Calcul à la main, avec les chiffres du CONTEXTE :
- accélération de poussée de l'atterrisseur : $T/m \approx 500/3000 = 0{,}167$ m/s² ;
- 100 µg = $9{,}8\times10^{-4}$ m/s², soit **0,59 %** de l'accélération de poussée ;
- 300 µg = $2{,}94\times10^{-3}$ m/s², soit **1,8 %** ;
- gravité d'Encelade : $g \approx 0{,}113$ m/s², donc 300 µg ≈ 2,6 % de g.

Pendant la poussée, un biais d'accéléromètre aligné sur la poussée est **indiscernable** d'un écart d'efficacité $\delta$ de même ordre (0,6 à 1,8 %), sauf si une mesure de vitesse externe le sépare. Le test $e_u$ ajoute donc un deuxième « $\delta$ » caché dans la navigation, du même ordre que le $\delta$ testé. [V : calcul ci-dessus]

### Spécifications réelles
- **LN-200** (unité de mesure inertielle (IMU) à gyromètres à fibre optique (FOG), famille du LN-200S de vol) : répétabilité du biais des accéléromètres de **0,3 mg = 300 µg**, et 1,0 °/h pour les gyromètres. Le niveau σ n'est pas précisé. [V : page NovAtel « LN-200 IMU Performance », https://docs.novatel.com/OEM7/Content/Technical_Specs_IMU/LN_200_IMU_Performance.htm, lue via WebFetch, donc pas en entier]
  - Point clé : 300 µg est un biais de **répétabilité d'allumage à allumage**, c'est-à-dire *avant* calibration en vol. Ce n'est pas un résidu après calibration.
- La fiche technique PDF du LN-200S chez Northrop Grumman a renvoyé une page 404 ; je n'ai pas cherché la spécification de stabilité du biais en cours de fonctionnement.
- Je n'ai pas cherché les spécifications du MIMU Honeywell, de l'Astrix, ni des IMU de SLIM, Chang'e ou des atterrisseurs CLPS : il ne restait plus le temps pour une 2e source. [non fait]

### Comment les vols séparent biais et efficacité moteur
[P, de mémoire et non sourcé ce soir : Apollo LGC, MSL, Phoenix]
- Pendant les phases balistiques qui précèdent l'allumage, la force spécifique vraie est quasi nulle (seulement la pression de radiation solaire et les dégazages). Toute lecture moyenne de l'accéléromètre est donc du biais. Il est estimé et compensé juste avant l'allumage, sur quelques minutes de mesure.
- Le résidu est alors limité par la stabilité du biais en cours de fonctionnement et par le bruit (marche aléatoire de vitesse) intégré sur la fenêtre de mesure, plus la dérive thermique quand le moteur chauffe. Ordre de grandeur pour une IMU de classe LN-200 : quelques dizaines de µg.
- En descente, l'observabilité du biais vient des mesures externes de vitesse et de distance : NDL, radar ou altimètre laser, navigation relative au terrain (TRN).
- À vérifier au cycle 2 avec des sources : Apollo 14, Supplément 5 (`avvenire1972a14dps`, déjà lu par la nuit) pour la poussée du moteur de descente (DPS) et l'IMU ; MSL, Sell et al. 2013 (`sell2013msl`).

### Verdict
- **300 µg après calibration en vol : irréaliste.** C'est la valeur avant calibration d'une IMU de classe LN-200. Avec un biais estimé pendant la croisière ou juste avant l'allumage, le scénario E3 tient du cas de panne (calibration sautée ou ratée), pas du cas nominal. [P]
- **100 µg : pessimiste mais pas absurde** comme résidu (dérive thermique, désalignement, facteur d'échelle). [P]
- **Plage nominale réaliste : environ 10 à 50 µg résiduels.** [P]
- **Objection principale contre E3 et E4** : le prior du filtre est $s_b$ = 31 µg et le biais vrai vaut 300 µg. C'est une erreur de modèle d'environ 10σ, donc E3 teste la **cohérence du filtre** (NEES9 médian à 240–270) et non la robustesse du remède A″.
- **Test à recommander** :
  - (i) prior $s_b$ cohérent avec la calibration revendiquée ;
  - (ii) $e_u$ tiré dans ce prior ;
  - (iii) un cas « calibration ratée » à 300 µg, traité comme un mode de défaillance, avec un garde-fou qui le détecte.

Le garde-fou actuel ne refuse rien alors que $\nu$ = 3e-3 dès le nœud 16 : c'est le vrai défaut révélé par E3. [V : synthèse, Expérimentateur]

## 2. Ingénieur
| Affirmation | Statut | U | Objection principale |
|---|---|---|---|
| Ablation : la borne seule donne la marge de $h_{min}$ (P1 − Q1 = +9,4 m [+7,4 ; +11,5]) | V (Reviewer chk_c1) | 5 | Q2 est post hoc (déclaré). L'énoncé causal est solide pour $h_{min}$, pas pour le taux de succès (30/30 partout). |
| Mécanisme : écrêtage de $u/(1-\hat\delta)$ à $T_{max}$ quand $\beta_j<\hat\delta$ | P (lien causal [SUPPOSÉ]) | 4 | Il manque un tirage où l'écrêtage est neutralisé. |
| hsub=2 corrige les sous-nœuds | V (test) | 3 | Infaisabilité possible (bosse de 150 m), et le plancher aux nœuds reste sauté. |
| gbt = 1e-3 à garder | V (1021 re-crashe à 2e-3) | 3 | Seuil réglé sur une seule graine. |
| C2 : +2,55 kg pour 0,8 % | V | 3 | Taille 13–14, et le bug max(·,0) n'est pas corrigé : à corriger avant toute conclusion. |

## 3. Expérimentateur
| Affirmation | Statut | U | Objection |
|---|---|---|---|
| E1/E2 sur-poussée −2 et −1 % avec dmf=1 : 30/30 | V (Reviewer) | 4 | Remède, dmf et δ confondus dans la comparaison avec M10 (relevé par le Reviewer). La poussée vraie dépasse $T_{max}$ de +0,08 % au plus : négligeable. |
| −1,34 kg d'hier = Isp gratuit | P→V | 4 | Cohérent avec le défaut connu du modèle de débit. |
| E3 0/30, E4 19/30 | V (chiffres) | 4 | Mauvais calibrage du réalisme (§1). |

## 4. Théoricien
| Affirmation | Statut | U | Objection |
|---|---|---|---|
| $m_j$ indépendant de δ ; couverture 100 / 95 / 70 % (nœuds 28–38) | V (hook, sorties identiques) | 5 | 5 graines × 3 δ seulement, donc IC larges. Couverture marginale sur le prior (Nakka 2026, Remarque 1). |
| Geler $\hat\delta$ dès le nœud 32 | P | 3 | Non testé. Risque si δ varie en fin de vol (dérive thermique du moteur). |
| Proposition M (A′ ajoute δ, A″ l'inclut) | P | 3 | L'infaisabilité de A′ si $\eta\hat\delta\gtrsim\mu_T$ est une condition suffisante non vérifiée en simulation. |
| Tailles du confirmatoire (390, ≤ 1 échec) | V (Clopper-Pearson standard) | 5 | La puissance de 0,82 suppose un vrai taux de 99,8 %, arbitraire. Justifier la strate à 2 % comme ≈ 3σ (Shen 2026, Table 2 : 3σ = 2,1 % ; SLIM σ = 1,67 %). |
| E3 ≈ 29/30 prévu, 0/30 observé | V (prévision fausse) | 4 | Bon exemple de prévision réfutée, à garder dans le journal. |

## 5. Reviewer
| Affirmation | Statut | U | Objection |
|---|---|---|---|
| Plan v0, strates par parité, patch `dtab` | P | 5 | « e_u cohérent avec $s_b$ » : d'accord, et c'est le point du §1. Mais ajouter une strate « calibration ratée » hors critère principal. |
| Tech Brief NPO-42754 : re-résolvabilité DÉTERMINISTE pour incertitude bornée | V (lu en entier par le Reviewer) | 5 | Cela renforce la nécessité de positionner P25 comme *mesurée* (statistique), et pas comme une nouveauté de la re-résolvabilité en soi. Antériorités sur petits corps : Carson & Açıkmeşe AIAA GNC 2006 (doi:10.2514/6.2006-6780) et NTRS 20060044308. |
| Timbres horaires des plans faux | V | 3 | Corriger avant de hacher le confirmatoire. |

## 6. Sources de cette critique
- Nouvelle source : NovAtel, LN-200 IMU Performance (WebFetch, non lue en entier).
- La fiche technique Northrop Grumman du LN-200S a été tentée : 404.
