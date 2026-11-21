# Test hors échantillon sur P3, et lemme de faisabilité de A‴ (Théoricien, cycle 3 du 21 nov.)

## 1. P3 : l'effet dose se reproduit hors échantillon

**Définition figée avant de compter.** La statistique est celle du cycle 2, sans modification. `dose_p3.py` a été haché avant la lecture de P3 ; sha256 65e8762f…, dans `SHA_dose_p3.txt`.
- On note $e_j = \hat\delta_{\text{plan}}(j)-\delta$, lu dans `dh_plan`, pour $j \in \{12, 16, 20\}$.
- On pose $E=\max_j\lvert e_j\rvert$, et on classe les tirages en $E$ < 0,3 %, 0,3–0,5 %, ≥ 0,5 %.

| Classe de $E$ | L2 (cycle 2, dans l'échantillon) | **P3 (hors échantillon)** |
|---|---|---|
| < 0,3 % | 0/40 | **0/89** |
| 0,3–0,5 % | 2/30 | **2/61 (3,3 %)** |
| ≥ 0,5 % | 7/32 | **12/80 (15,0 %)** |

- **Test** : Fisher unilatéral, classe < 0,3 % contre classe ≥ 0,5 %, p = 7,9e-5 [VÉRIFIÉ : `dose_p3_sortie.txt`].
- **Signe** :
  - les 14 filets de P3 ont tous $\min_j e_j$ < 0, entre −0,46 et −1,46 % : $\hat\delta$ est sous-estimé ;
  - parmi les tirages à $E$ ≥ 0,5 %, en classant par signe (analyse ajoutée après coup, déclarée) :
    - L2 : 7 filets sur 19 sous-estimés, 0 sur 13 autres ;
    - P3 : 12 sur 38 sous-estimés, 0 sur 42 autres.
- **Verdict** : la dose-réponse et le signe se reproduisent hors échantillon. C'est une association, pas encore une preuve causale : la causalité attend les vérifications T-oracle et T-31 en cours.

## 2. Lemme A‴ (faisabilité sous révision de $\hat\delta$)

### Nouveaux symboles

| Symbole | Sens |
|---|---|
| $\sigma_{\hat\delta}(j)$ | écart-type a posteriori de $\delta$ dans l'EKF conjoint, au nœud $j$ |
| $\sigma_{\delta,0}$ | prior moteur sur $\delta$ (recette moteur, Q91) |
| $U_j$ | borne supérieure de confiance de $\delta$, prise en minimum courant |
| $k$ | quantile de cette borne |
| $\varepsilon$ | risque total accepté |
| $N_r$ | nombre de replanifications (10) |

### Hypothèses

- **(H1)** $\delta$ est un état constant d'un EKF conjoint avec $b_s$ (et $b_{v,\parallel}$), de prior $\mathcal N(0,\sigma_{\delta,0}^2)$, et le filtre est cohérent. Dans le cas linéaire-gaussien, $\hat\delta_j=\mathbb E[\delta\mid Y_j]$ est une martingale et $\sigma_{\hat\delta}(j)$ est non croissante : conditionner sur plus de données ne peut pas augmenter la variance d'un paramètre constant.
- **(H2)** Les sauts d'état $\delta x_j$ vérifient la condition de P25 sur la marge libérée par $\beta^\star$, inchangée.
- **Bornes** :
$$U_j=\min_{i\le j}\big(\hat\delta_i+k\,\sigma_{\hat\delta}(i)\big),\qquad \lVert u_k\rVert\le(1-\beta_k)\,(1-U_j)\,T_{\max},\qquad k=\Phi^{-1}(1-\varepsilon/N_r).$$
  - Le **produit** remplace le $\min(1-\beta_j,1-\hat\delta)$ de A″.
  - Valeurs de $k$ : 2,33 pour $\varepsilon$ = 10 %, 2,58 pour $\varepsilon$ = 5 % [VÉRIFIÉ : `sig_dhat_sortie.txt`].

### Énoncé

Soit l'événement $\mathcal E=\{\delta\le\hat\delta_i+k\sigma_{\hat\delta}(i)\ \forall i\}$. Par la borne de l'union, $P(\mathcal E)\ge1-\varepsilon$. Sur $\mathcal E$ :

- **(i) Aucune saturation par $\delta$.** Toute commande planifiée est exécutable : $\lVert u\rVert/(1-\delta)\le(1-\beta)T_{\max}\le T_{\max}$. La réserve $\beta_k$ reste donc entière pour les sauts d'état.
- **(ii) La borne ne recule jamais.** $U_j$ est non croissant, donc la borne d'autorité est non décroissante en $j$. Une révision de $\hat\delta$, même vers le haut, ne rend jamais infaisable la queue du plan précédent ; seuls les sauts $\delta x_j$ comptent, et ils sont couverts par (H2).
- **(iii) Conclusion.** La faisabilité récursive de P25 s'étend à A‴ avec probabilité au moins $(1-\varepsilon)\times$ (couverture P25).

**Preuve.**
- (i) : sur $\mathcal E$, $1-U_j\le1-\delta$.
- (ii) : par construction du minimum courant.
- (iii) : sur $\mathcal E$, la dynamique exécutée est celle du plan à l'erreur de compensation près. Cette erreur vaut $(\delta-\hat\delta)\lVert u\rVert/(1-\hat\delta)$ ; c'est une accélération vue par l'IMU (`dimu=1`), donc un saut d'état de la classe (H2).

### Réponse à l'objection de l'Expérimentateur

Avec A″, le terme $1-\hat\delta$ est inactif tant que $\hat\delta<\beta_j$, c'est-à-dire avant la TRN. La réserve $\beta_j$ (3 %) **sert alors deux fois** : à absorber les sauts de navigation, pour lesquels $\beta^\star$ a été dimensionné, et à absorber le déficit.

Dans les filets, $\hat\delta$ est sous-estimé de 0,5 à 1,5 %. Le déficit non vu consomme une réserve que P25 croyait libre. Quand la TRN arrive et que $\beta$ se libère (de 2,3 % à 0), cette réserve est déjà dépensée. C'est la lecture des filets du cycle 2.

Le produit $(1-\beta_k)(1-U_j)$ rend le terme en $\delta$ **toujours actif**. Il sépare les deux réserves : $\beta$ pour la navigation, $U$ pour le moteur.

### Lien avec Dey & Bhasin (2025)

Mon texte de référence est arXiv:2502.04048 ; seuls les §III.B–C, éq. 19–24, sont lus [VÉRIFIÉ : `cycle2/veille/dey/x.txt` l. 500–625 ; le papier n'est pas lu en entier].

- **Leur approche.**
  - L'incertitude de prédiction (éq. 20) contient les **sauts futurs de l'estimé des paramètres** $\hat p_{k+1}-\hat p_k$.
  - L'éq. 24 met ces sauts dans le tube avec un terme $i\,\hat\Omega_t$ qui croît avec l'horizon de prédiction $i$.
- **Notre approche est l'autre voie.**
  - Au lieu d'agrandir le tube pour tous les sauts, on rend l'ensemble d'autorité **emboîté** (minimum courant).
  - Un saut de $\hat\delta$ ne peut alors qu'agrandir l'ensemble faisable.
  - Le prix est payé une fois, $kσ_{\hat\delta}(j)$, et il décroît avec $j$ au lieu de croître avec $i$.
  - C'est possible parce que $\delta$ est un paramètre scalaire constant dont on connaît la variance a posteriori.
- **Réserve** [SUPPOSÉ] : ce rapprochement est de moi.

## 3. Coût en réserve attendu

Jouet `sig_dhat.py` : EKF conjoint, biais fixe dans le site comme au confirmatoire, profil à pleine poussée.

| Prior moteur $\sigma_{\delta,0}$ | $s_b$ | $\sigma_{\hat\delta}$ aux nœuds 12 / 20 / 24 / 28 / 38 | $k\sigma$ au nœud 12 ($k$ = 2,58) |
|---|---|---|---|
| 0,16 % (Apollo, avvenire1972a15dps §4) | 100 µg | 0,15 / 0,14 / 0,13 / 0,10 / 0,04 % | 0,39 % |
| 0,5 % | 100 µg | 0,38 / 0,27 / 0,21 / 0,12 / 0,05 % | 0,98 % |
| 3 % (≈ RLS sans prior) | 100 µg | 0,56 / 0,32 / 0,24 / 0,13 / 0,05 % | 1,44 % |
| 0,16 % | 31 µg | 0,12 / 0,12 / 0,11 / 0,09 / 0,04 % | 0,31 % |

- **Le prior moteur divise par 1,6 à 3,7 la réserve avant la TRN.** C'est le levier principal, avant même l'état conjoint.
- Corrélation $\hat\delta$ / $\hat u^\top b_s$ ≈ +0,98 à +1,0 : dans ce cas de biais fixe dans le site, le canal poussée seul est presque dégénéré.
- **Coût en autorité.** Par rapport à A″ à $\delta$ = 0 : $U_j\approx k\sigma$, soit 0,4 % (prior Apollo) à 1,0 % (prior 0,5 %) avant la TRN, et 0,1 % au nœud 38. À $\delta$ = 2 %, A‴ retire $\delta+k\sigma$ **en plus** de $\beta$, alors que A″ retirait seulement $\max(\beta,\hat\delta)$. Le cumul avant la TRN atteint ≈ 3 + 2 + 0,4–1,0 = 5,4–6 %.
- **Coût en ergols** [SUPPOSÉ, à mesurer] : ≈ 1–2 kg par % d'autorité retiré sur le freinage. Cela donne +0,5 à 2 kg à $\delta$ = 0 et ≈ +4 à 8 kg à $\delta$ = 2 %, pour 35 kg de marge.
- **Risque à tester d'abord** : avec 5–6 % d'autorité retirée au total, le plan initial est-il encore faisable avec le $t_{\text{lead}}$ actuel ? À vérifier au pilote, sur les graines 2800–2859 (Q93), avant tout confirmatoire.
