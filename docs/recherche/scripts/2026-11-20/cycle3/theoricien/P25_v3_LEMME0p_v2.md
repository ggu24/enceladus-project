# Théoricien, cycle 3 (20 nov. 2026) : lemme 0′ v2 et sous-section P25 v3 (écrit à 05:35 Paris)

**Écart déclaré.** La consigne m'est parvenue à 05:32, après l'échéance des prévisions (05:05). Je n'ai ouvert aucun résultat du cycle 3. Je n'écris **aucune prévision hachée** pour T-site, `bframe` et la strate de stress : elle serait postérieure à l'échéance et donc invérifiable. En §1.3, je donne seulement ce que chaque issue impliquerait.

Sigles : EKF (filtre de Kalman étendu), TRN (navigation relative au terrain), IMU (centrale inertielle), SOCP (programme conique du second ordre), CP (Clopper-Pearson), NEES (erreur normalisée d'estimation).

Nouveaux symboles :
- $e_\parallel$ : biais vrai projeté sur l'axe de poussée ;
- $\hat e_\parallel$ : son estimé par l'EKF ;
- $\sigma_b^{\text{post}}$ : écart-type a posteriori du biais ;
- $\tau$ : constante de temps d'apprentissage du biais ;
- $k$ : multiplicateur de consistance ;
- $\theta(t)$ : angle de l'axe de poussée par rapport à sa direction au nœud 8 ;
- $\pi_{\text{rep}}$ : projection du biais vrai sur l'ensemble des biais représentables par le modèle de l'EKF.

## 1. Lemme 0′ v2

### 1.1 Cadre
- A″ : borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$, commande $u/(1-\hat\delta)$, et δ̂ observé par $y=1-\langle a_{\text{mes}}-\hat b,u\rangle/\lVert u\rVert^2$ (DIM_DHAT §1).
- Le biais vrai $b_a(t)$ se décompose en $\pi_{\text{rep}}b_a$ (un vecteur constant du repère du site dans l'EKF actuel ; un vecteur constant du repère du corps avec `bframe=1`) et un reste $b_a^\perp=b_a-\pi_{\text{rep}}b_a$.
- Pour un biais constant dans le repère du corps et aligné sur la poussée, d'amplitude $e$, vu par un modèle « site fixe » : $\lVert b_a^\perp(t)\rVert\approx e\,\lvert2\sin(\theta(t)/2)\rvert$ si l'on prend comme représentant le biais au nœud 8.

### 1.2 Énoncé
On suppose (H1)–(H7) de LEMME_P25_DHAT, plus :
- (H8) **consistance** : $\lvert e_\parallel-\hat e_\parallel\rvert\le k\,\sigma_b^{\text{post}}$ sur la partie représentable, l'a priori $s_b$ couvrant la spécification de l'IMU ;
- (H9) **transitoire** : $\lvert\pi_{\text{rep}}b_a\rvert\,\tau\le w_v$ ($\tau\approx280$ s, $w_v$ = 0,5 m/s, soit un biais d'au plus 180 µg environ) ;
- (H10) **représentabilité** : $\sup_t\lVert b_a^\perp(t)\rVert\,\tau\le\epsilon_v$ avec $\epsilon_v\ll w_v$.

Alors, au nœud $j$ :
- (a) $\lvert\hat\delta^{\text{pl}}_j-\delta\rvert\le\big(k\,\sigma_b^{\text{post}}(t_j)+\lVert b_a^\perp(t_j)\rVert\big)/\bar a$ + bruit filtré ;
- (b) le saut vaut $\delta x_j=\delta x^{\text{nav}}_j+\delta x^{\perp}_j$, où $\delta x^{\text{nav}}$ a la loi de la configuration A à filtre consistant, et $\lVert\delta v^{\perp}\rVert\lesssim(\lVert b_a^\perp\rVert+\lvert\pi_{\text{rep}}b_a\rvert e^{-t/\tau})\tau$ ;
- (c) la libération du nœud $j$ reste certifiée si $m_j(\delta x^{\text{nav}})+\bar m_j(\delta x^\perp)\le\tilde r_j-(1-\beta_j)\,(\text{a})$.

### 1.3 Esquisse de preuve et parts supposées
- (a) Par DIM_DHAT §1, $y-\delta=-\langle b_a-\hat b,\hat u\rangle/\lVert u\rVert$. On écrit $b_a-\hat b=(\pi_{\text{rep}}b_a-\hat b)+b_a^\perp$ : le premier terme est borné par (H8), le second par sa norme. [VÉRIFIÉ : algèbre]
- (b) La dynamique de l'écart vrai − estimé vaut $-(b_a-\hat b)-\eta_a$ (lemme 0). La partie représentable est apprise avec la constante $\tau$ ; l'écart résiduel est le transitoire. La partie non représentable agit comme une accélération non modélisée, filtrée par le gain de la TRN.
  - [SUPPOSÉ : la constante $\tau\sim(\sigma_r^2/q)^{1/4}$ vient d'un filtre à 2 états ; elle n'est pas dérivée pour l'EKF à 12 états]
- (c) On reporte (a) et (b) dans le lemme 1-δ̂ (sous-additivité). [VÉRIFIÉ : comme au 19 c2]

### 1.4 Appui expérimental (cycles 1–2)
- S2/S3 (biais tiré dans le modèle du filtre, 100 µg) : 30/30. Erreur résiduelle au nœud 32 de 9,9 µg (1σ), donc (H8) tenue.
- S1 (100 µg lié au véhicule, a priori 100 µg) : 29/30, NEES 52, et dérive de l'erreur de δ̂ en fin d'arc (−3 puis −9 µg aux nœuds 32 et 36). (H9) et (H10) sont limites.
- S4 (300 µg, a priori 300 µg) : 4/19, NEES 319, erreur de vitesse de 0,95 m/s au nœud 8, dérive de −15 puis −27 µg. (H9) et/ou (H10) sont violées.
- L'excès de NEES croît comme le carré du biais (rapport 6,9 pour 9 attendu) : c'est la signature d'une erreur de modèle proportionnelle à $e$.

### 1.5 Ce que les tests du cycle 3 trancheront
- **T-site** (300 µg fixe dans le repère du site, orienté selon la poussée au nœud 8) supprime $b_a^\perp$ : (H10) est vraie par construction.
  - Réussite (≥ 15/20) : la cause de S4 est (H10). Le remède est le modèle de biais, et `bframe` doit corriger S4.
  - Échec : la cause est (H9), le transitoire. Le remède est alors d'apprendre plus vite (Q_B > 0, calibration moteur éteint avant l'allumage, cf. Apollo 11) ou de borner la classe d'IMU (biais ≲ 180 µg).
  - Résultat intermédiaire : les deux causes jouent.
  - Point de vigilance : un biais fixe dans le repère du site **existe aussi pendant les phases non poussées**, alors que le biais lié à la poussée de S4 n'existe que moteur allumé. T-site change donc deux choses à la fois : la rotation et la présence en roue libre. L'arc de freinage est poussé presque en continu, donc l'effet est mineur [SUPPOSÉ], mais il faut le déclarer.
- **`bframe=1`** (biais dans le repère du corps) rend représentable le biais de S1/S4. (H9) demeure.
  - Si S4 avec `bframe` réussit autant que T-site, le remède est complet.
  - Si S4 avec `bframe` fait moins bien que T-site, l'écart mesure le coût de l'observabilité réduite du biais du corps quand l'attitude varie peu. Sur l'arc quasi rectiligne, biais du corps et biais du site sont quasi indiscernables ; c'est la rotation qui rend le biais du corps observable.
- **Strate de stress** ($e_u$ ~ N(0, (100 µg)²) le long de la poussée, δ ∈ [0,5 ; 2] %) : elle mesure la loi de défaillance réaliste. Le |e_u| médian vaut environ 67 µg, en dessous de S1 qui est un pire cas à 1σ et de signe défavorable dans tous les tirages. On attend donc au moins S1, soit environ 29/30.
  - C'est une attente écrite APRÈS l'échéance des prévisions, **non recevable comme prévision**.

## 2. Sous-section P25 v3 (proposition pour le papier, ≤ 1,5 page)

**P25 — Faisabilité des replanifications sous déficit de poussée estimé**

*Principe.* Le guidage A″ estime en ligne un déficit multiplicatif d'autorité δ̂, par moindres carrés pondérés sur l'accéléromètre. Il compense la commande, $u/(1-\hat\delta)$, et borne l'autorité planifiée par $\min(1-\beta_j,1-\hat\delta)\,T_{\max}$. Le déficit estimé est **absorbé dans** la réserve planifiée β* au lieu de s'y **ajouter**. Avec une borne produit $(1-\beta_j)(1-\hat\delta)$, l'autorité réelle planifiée baisse d'environ δ. À durée de vol fixe, cela rapproche le plan de sa durée minimale faisable : l'élasticité vaut 1,38 dans le modèle réduit et la marge 1,4–2,8 % (TF_TABLE), d'où la plongée observée.

*Ablation* (δ = 2 %, 30 graines appariées). Avec la compensation seule, sans borne, la commande est écrêtée à $T_{\max}$ aux nœuds où $\beta_j<\delta$, et l'altitude minimale perd **9,4 m** (IC à 90 % de [7,4 ; 11,5]). Le SCvx (programmation convexe séquentielle) déclenché par le saut de δ̂ ne rapporte que des ergols : 0,46 kg, et −0,1 m d'altitude minimale.

*Certificat mesuré.* À chaque replanification, on résout exactement un SOCP de correction minimale $m_j$ autour du plan précédent. La replanification est certifiée si $m_j\le\tilde\rho_j$, la marge de la référence sous la nouvelle borne. Sur 30 graines (L2, 120 replanifications tardives par niveau de δ) :
- **94,2 %** des sauts des nœuds 28–38 sont certifiés à δ = 0 (IC CP bilatéral à 90 % de [89,3 ; 97,2]) ;
- **70,0 %** à δ = 2 % ([62,4 ; 76,9]) ;
- le nœud le plus faible est le 36 à δ = 2 % : 12/30.

**$m_j$ ne dépend pas de δ** : l'écart apparié a une médiane de 1e-5 et un 90e centile de 3e-4. Le déficit compensé ne crée pas de saut ; il **consomme de la libération** (marge médiane au nœud 36 : 0,8 % → 0,03 %). Avant le nœud 28, rien n'est certifié, car β* y est constant (libération nulle). C'est une limite du certificat, pas du guidage : les sous-problèmes y sont faisables sans commande virtuelle dans 90–100 % des cas aux nœuds 8–24, et dans 55 % des cas au nœud 4, le premier saut (CERT_L2 du 17 et pilote du cycle 1).

*Navigation (lemme 0′).* La partie biais d'accéléromètre de l'erreur sur δ̂ ne crée pas de saut sous trois conditions :
- l'a priori du filtre couvre le biais (H8) ;
- le transitoire d'apprentissage $e\tau$ reste dans la boîte terminale (H9) ;
- le biais est représentable dans le modèle du filtre (H10).

Mesures : à 100 µg tiré dans le modèle du filtre, 30/30, avec une erreur résiduelle de 10 µg au nœud 32 (marge d'un facteur 1,7 à δ = 2 %). À 100 µg lié au véhicule, de signe défavorable : 29/30, marge réduite. À 300 µg lié au véhicule : 4/19. Le domaine de validité est donc **une IMU dont le biais est couvert par l'a priori et dont la part non représentable reste petite devant $w_v/\tau$**. Le test du cycle 3 dira laquelle des deux dernières conditions domine. La pratique Apollo, qui calibre le biais d'accéléromètre moteur éteint avant l'allumage (MSC-00171, Table 9.6-VII), vise précisément (H9). [SUPPOSÉ : source non lue par moi, citée d'après la Veille et le coordinateur]

*Nature de la garantie.* La couverture est **marginale** : c'est une fréquence sur la loi a priori de (δ, erreurs de navigation, graines), et non une garantie conditionnelle à une réalisation. C'est la même nature que la couverture conforme de Nakka et al. (2026, Remarque 1).

*Positionnement.* Carson et Açıkmeşe (re-résolvabilité garantie ; Tech Brief NPO-42754) donnent une garantie **déterministe** pour une incertitude bornée connue, par conception hors ligne. Notre contribution est différente :
- une borne d'autorité **estimée en ligne et multiplicative**, insérée dans une réserve planifiée β* ;
- un certificat SOCP **évalué sur des replanifications réelles**, avec IC ;
- un domaine de validité explicite côté navigation (H8–H10).

[SUPPOSÉ : je n'ai lu ni Carson & Açıkmeşe 2006 ni NPO-42754 en entier ; la Veille et le Reviewer les ont lus]

*Limites.*
- (i) Rien n'est certifié avant le nœud 28.
- (ii) Le biais lié au véhicule sort du domaine au-delà d'environ 100 µg avec le modèle de biais actuel (site fixe).
- (iii) La loi de δ est une boîte uniforme sur ±2 % ; δ est supposé constant ou lentement variable.
- (iv) Le facteur $(1+\alpha\bar a_{\max}T_j)\le1{,}08$ est omis dans le test.
- (v) Le débit est modélisé en Isp constant (`dmf=1`).
