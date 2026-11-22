# T/W d'ENCORE : vérification de la consigne de Tomohiro

*Expérimentateur, 22 nov. 2026, cycle 1. Calcul : `tw_check.py`, sortie dans `tw_sortie.txt` (ce dossier).*

Sigles :
- T/W : rapport poussée/poids ;
- $n_{\text{eff}}$ : T/W effectif $(1-\beta)T_{\max}/(mg_E)$ ;
- $g_E$ : gravité de surface d'Encelade ;
- Isp : impulsion spécifique ;
- LM : module lunaire d'Apollo.

## 1. Les valeurs du code

Les paramètres du lander sont définis à un seul endroit : `simulation/descent.py` l. 32–38 (`Lander`).

| Paramètre | Valeur |
|---|---|
| $m_0$ | 3000 kg |
| $m_{\text{dry}}$ | 2726 kg, soit 274 kg d'ergols dans les tampons (H2 39 kg + O2 235 kg) |
| Isp | 370 s |
| $T_{\max}$ | 500 N (commentaire du code : « T/W = 1,5 à m0 ») |
| $T_{\min}$ | 150 N |
| $g_0$ | 9,80665 m/s², qui ne sert qu'à convertir l'Isp (l. 26) |

[VÉRIFIÉ : lecture du fichier]

Le code de la chaîne MC utilise les valeurs par défaut :
- `mc_final_vert2.py` (copie du pilote, `scripts/2026-11-21/cycle4/pilote/code/`) lit `ld.T_max` partout et n'instancie jamais `Lander(...)` avec d'autres valeurs ;
- les seules surcharges du dépôt sont `Lander(T_min=0.0)` (`autonomy/apoapsis_scvx.py` l. 25, `tests/test_long_tf.py`, scripts du 13 nov.).

[VÉRIFIÉ : `grep -rn "Lander("`]

Gravité : $g_E = GM/R^2$ = **0,1135 m/s²**, avec $R$ = 252,1 km (`simulation/saturn_enceladus.py`). Au pôle Sud, le $J_2$ du code et la marée de Saturne ajoutent environ 1,3 %, d'où 0,1150 m/s². Pour ce second chiffre, j'ai pris au premier ordre $g(1+3J_2)+n^2R$. [VÉRIFIÉ : `tw_check.py` ; la formule au pôle est SUPPOSÉE et donne un effet de second ordre]

## 2. T/W selon la gravité de référence

| Gravité | $m_0$ = 3000 kg | Fin de freinage, 2783 kg | $m_{\text{dry}}$ |
|---|---|---|---|
| Terre (9,807 m/s²) | 0,017 | 0,018 | 0,019 |
| Lune (1,625 m/s²) | 0,103 | 0,111 | 0,113 |
| **Encelade, $GM/R^2$ (0,1135 m/s²)** | **1,469** | 1,583 | 1,617 |
| Encelade, pôle avec $J_2$ et marée | 1,449 | 1,562 | 1,595 |

[VÉRIFIÉ : `tw_sortie.txt`]

- **Le « T/W 1,5 » de la consigne est à la gravité d'Encelade.** 500 N / (3000 kg × 0,1135 m/s²) = **1,47**. Pour avoir exactement 1,5 à $m_0$, il faudrait 510,6 N. À la gravité terrestre, 1,5 demanderait 44 kN.
- **Le « ≈ 1475 » de la feuille de tâche est une erreur d'un facteur 1000.** 500 / (3000 × 0,113) = 1,475, pas 1475. [VÉRIFIÉ]
- **D'où vient $n_{\text{eff}}$ ≈ 1,43–1,53** (`scripts/2026-11-18/cycle1/theoricien/CONSEIL_KLUMPP.md` l. 34 ; ROADMAP, notations du 18) : c'est $(1-\beta)T_{\max}/(m g_E)$ avec une réserve $\beta$ = 3 % (le facteur 0,97 du fichier).
  - À l'allumage ($m$ = 3000 kg) : 0,97 × 500 / (3000 × 0,1135) = **1,425**.
  - En fin de freinage ($m \approx$ 2783 kg, soit 217 kg brûlés au nominal L2) : **1,536**.

  [VÉRIFIÉ : `tw_check.py`]
- La ROADMAP (Q47, `QUESTIONS.md` l. 256–259) avait déjà relevé l'écart entre 1,47 (masse initiale) et 1,57 (masse en fin de freinage). La recommandation était d'écrire 1,47 à l'allumage dans le papier. [REPRIS]
- Ordres de grandeur, pour se représenter le cas : l'accélération de poussée vaut $T/m_0$ = 0,167 m/s², soit 17 mg terrestres. Le débit maximal est de 0,138 kg/s, donc les 274 kg s'épuisent en 1988 s à pleine poussée, alors que le freinage nominal dure environ 2050 s. [VÉRIFIÉ : `tw_sortie.txt` ; durée du nominal REPRISE de `QUESTIONS.md` Q16]

## 3. Ce que les journaux en disent

- **10 nov.** (`journal/2026-11-10.md` l. 116) : « T/W "haut" → **bas** ». Le LM avait un T/W lunaire de 1,8 (Wilhite et al., AIAA 2008-6939) et Konstantinidis prend T/W = 5 à Encelade, donc ENCORE à 1,47 est bas. La consigne est restée non cochée faute de source ENCORE (l. 146). [REPRIS]
- **Q16** (`QUESTIONS.md` l. 85–89) :
  - les valeurs 3 t, 500 N, 370 s et 274 kg n'ont aucune source publique ; elles n'apparaissent que dans `simulation/descent.py` (commit du 29 oct.) ;
  - les landers publiés ont un T/W de 1,8 à 3,3 au début de la descente : Apollo 1,8, Chang'e 3 1,9, MSL environ 2,9, Viking 3,3, et Orbilander (≈ 3 t, Encelade) 2,6 avec 2 × 445 N ;
  - **1,47 est le plus bas de tous**.

  [REPRIS]
- **Nominaux L2 déjà calculés** (13 nov., cycle 5, Théoricien, même source) :

  | Cas | Ergols | $\Delta v$ | Durée du freinage |
  |---|---|---|---|
  | T/W 1,47 | 217,3 kg | 273 m/s | ≈ 2050 s |
  | T/W 2,95 (1000 N, 3 t) | 193,7 kg | 242 m/s | 700–900 s |
  | T/W 5,53 (500 N, 800 kg, lander L4) | 51,9 kg | 243 m/s | — |

  Le gain sature vers T/W ≈ 3. [REPRIS]
- La difficulté du papier (falaise d'allumage, mur de durée minimale, sensibilité au déficit de poussée, Klumpp à seuil ≥ 75 %) vient de ce T/W bas (Q16 ; journal du 18, l. 52). [REPRIS]

## 4. Conclusion

- **Au sens physique, 500 N n'est pas « haut » pour 3 t, c'est bas.** Le T/W vaut 1,47 à la gravité d'Encelade, sous tous les landers publiés de 1,8 à 3,3, et Orbilander, de masse comparable sur Encelade, est à 2,6.
- **Les valeurs du code sont exactement celles de la consigne** (≈ 500 N, ≈ 3 t, T/W ≈ 1,5). La consigne peut donc être cochée pour la partie « vérifier la valeur ». [VÉRIFIÉ]
- Une seule lecture rendrait 500 N « haut » [SUPPOSÉ] : Tomohiro raisonnerait en T/W terrestre, ou trouverait 500 N grand pour le moteur réel d'ENCORE, qui serait alors plus petit. Dans ce cas le T/W descendrait vers 1,2, et tous nos résultats sous déficit deviendraient plus durs.
- **À demander à Tomohiro** :
  - le T/W 1,5 est-il à la gravité d'Encelade ?
  - quelle est la poussée réelle d'ENCORE ?

  C'est la Q70/Q71 de la ROADMAP.

## 5. Balayage proposé (non lancé)

**Grille** : $T_{\max}$ ∈ {400, 500, 750, 1000} N à $m_0$ = 3000 kg, soit T/W ≈ {1,17 ; 1,47 ; 2,20 ; 2,94}. On peut y ajouter, en option, le lander L4 (800 kg, 500 N, T/W 5,5). Les deux bornes de la grille ont chacune une raison :
- **400 N** répond à la lecture « 500 N est trop haut ». Il faut vérifier que $T_{\min}$ = 150 N reste sous $mg_E \approx$ 340 N (limite $\chi < m_{\text{dry}}g_E/T_{\max}$ de la ROADMAP : 0,62 à 500 N, 0,77 à 400 N ; $T_{\min}/T_{\max}$ = 0,375 à 400 N) et que les ergols tiennent dans 274 kg, ce qui n'est pas acquis à T/W 1,17 à cause des pertes par gravité [SUPPOSÉ] ;
- **1000 N** reprend le point déjà calculé à 2,95.

**Par cas** :
1. Refaire le nominal ($t_c$, $t_b$, β*, `bstar.json`). β*, le nœud du filet (38), la porte et le seuil de Klumpp sont réglés à 500 N, donc il faut refaire ces réglages ou les déclarer gelés : c'est un choix de protocole à faire avant tout regard.
2. Lancer le MC apparié A contre A″ (ou A‴), 30 graines neuves, δ ∈ {0 ; 1 % ; 2 %}, L2 seul.

**Sorties** :
- ergols nominaux et durée du freinage ;
- seuil de déficit à 50 % ;
- réussite et $h_{\min}$ de A et A″ à 2 % ;
- taux de filets.

**Hypothèse à pré-enregistrer** : le seuil sans remède croît avec $n_{\text{eff}}-1$, et l'avantage de A″ disparaît vers T/W ≈ 3.

**Coût** :
- 4 cas × 3 δ × 30 graines × 2 lois = 720 tirages ;
- le pilote `nurel` a fait 120 tirages en 29 min sur 2 cœurs (`scripts/2026-11-21/cycle4/pilote/progress.txt`), soit environ 29 s par tirage et par cœur ;
- total : **≈ 3 h sur 2 cœurs**, plus environ 30–60 min de nominaux.

  [VÉRIFIÉ : horodatages de `progress.txt` ; le reste est une extrapolation]

**Version minimale** : 400 et 1000 N seulement, δ = 2 %, A″ seul, soit 60 tirages et ≈ 15 min. À placer après la fin du confirmatoire v3.
