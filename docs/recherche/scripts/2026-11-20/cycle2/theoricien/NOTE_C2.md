# Théoricien — cycle 2 (20 nov. 2026), rendu en urgence à 04:35 Paris

**Écart majeur, déclaré** : la consigne du cycle 2 m'est parvenue à 04:30, après l'échéance des prévisions (03:55). `cycle2/experimentateur/STATS_S.txt` existait déjà, et je ne l'ai pas ouvert. **Aucune prévision S1–S4 n'est donc recevable** : je n'en écris pas, pour ne pas produire de fausse antériorité.

## Lemme 0′ (énoncé ; esquisse de preuve, en partie [SUPPOSÉ])
**Notations.**
- $e_\parallel=\langle b_a,\hat u\rangle$ : biais vrai le long de la poussée.
- $\hat e_\parallel$ : son estimé par le filtre de Kalman étendu (EKF).
- $\sigma_b^{\text{post}}(t)$ : écart-type a posteriori de l'EKF sur ce biais.
- $s_b$ : a priori de l'EKF sur le biais.
- $\tau$ : constante de temps d'apprentissage du biais par la navigation relative au terrain (TRN) et l'altimètre.

Nouveaux symboles : $e_\parallel$, $\hat e_\parallel$, $\sigma_b^{\text{post}}$, $\tau$, $k$.

**Hypothèses.**
- (H8) Consistance : $\lvert e_\parallel-\hat e_\parallel\rvert\le k\,\sigma_b^{\text{post}}(t)$, avec $\sigma_b^{\text{post}}\le s_b$. Cela exige que le biais réel de la centrale inertielle (IMU) soit couvert par $s_b$.
- (H1)–(H7) de LEMME_P25_DHAT.

**Énoncé.**
- (a) $\lvert\hat\delta_k-\delta\rvert\le k\,\sigma_b^{\text{post}}(t_k)/\bar a+$ bruit filtré.
- (b) Le saut de navigation a la loi de la configuration A pour un filtre consistant.
- (c) La libération $\tilde r_j$ reste certifiable si $k\,\sigma_b^{\text{post}}(t_{j'})/\bar a\le\beta_{j'}-\delta-m_j$. Avec $\bar a\approx0{,}17$ m/s², $k=3$ et une libération de 0,3 % au nœud 32, il faut $\sigma_b^{\text{post}}\lesssim1{,}7\cdot10^{-4}$ m/s² (≈ 17 µg) au moment de la décision.

**Esquisse de preuve.**
- (a) Par DIM_DHAT §1, $y_k-\delta=-(e_\parallel-\hat e_\parallel)/\lVert u\rVert$ + bruit.
- (b) Par le lemme 0 : la dynamique de l'écart vrai − estimé est celle de A ; la consistance de l'EKF donne la loi.
- (c) On reporte (a) dans le corollaire A du lemme 1-δ̂.

**[SUPPOSÉ]** : la décroissance $\sigma_b^{\text{post}}(t)\approx s_b\,(1+t/\tau)^{-1/2}$, avec $\tau\sim(\sigma_r^2/q)^{1/4}\approx280$ s, est une approximation d'un filtre à 2 états, non vérifiée sur le code.

**Sans (H8), il n'y a aucune borne.** Le cycle 1 le montre : avec un biais de 3,2 fois l'a priori, 19/30 ; avec 9,6 fois, 0/30. La vitesse estimée dérive de $\approx e\tau$ (E3 : 1,11 m/s mesuré).

**Biais lié à l'axe de poussée contre biais fixe dans le repère du site.**
- L'EKF modélise $b$ comme constant dans le repère du site. Le biais réel est lié au véhicule : il tourne avec l'axe de poussée et n'existe que moteur allumé, car l'injection est proportionnelle à $\hat u$.
- Si $\hat u$ tourne d'un angle $\theta$ sur l'arc, la part non représentable vaut $\approx\lvert e\rvert\,\lvert1-\cos\theta\rvert$ pour la composante le long de l'axe, et $\lvert e\rvert\sin\theta$ pour la composante transverse.
- Sur l'arc saturé, $\hat u$ varie lentement : 36–38° en moyenne dans mon modèle réduit (`reduit_2d.py`), mais il bascule vers la verticale en fin de vol.
- **Gravité** :
  - faible tant que l'arc est quasi rectiligne, car l'erreur résiduelle est du second ordre en $\theta$ ;
  - **sérieuse en phase terminale** (rotation de l'ordre de 50°) : la part apprise devient fausse au pire moment, avec une erreur de l'ordre de 0,8 $e$.
  - [SUPPOSÉ : la variation réelle de $\hat u$ n'a pas été mesurée sur les traces]
- **Remède** : un état de biais dans le repère du corps (3 états, propagés avec l'attitude), ou un facteur d'échelle de poussée. Mais un facteur d'échelle est **inséparable de δ** (cycle 1, CRITIQUE §1). Il faut donc garder δ̂ hors de l'EKF et poser un état de biais dans le repère du corps.

## P25 v2 — sous-section (proposition, ≤ 1 page)

**Faisabilité des replanifications sous déficit de poussée estimé.**
- **Commande et borne.** La commande est compensée, $u/(1-\hat\delta)$. La borne d'autorité est $\min(1-\beta_j,1-\hat\delta)\,T_{\max}$ : le déficit estimé est absorbé **dans** la réserve β* au lieu de s'y ajouter.
- **Ablation** (30 graines appariées, δ = 2 %). Retirer la borne, en gardant la compensation, coûte **9,4 m d'altitude minimale** (IC à 90 % de [7,4 ; 11,5] m). Le remplacement du SCvx (programmation convexe séquentielle) n'en coûte que 0,1 m et 0,46 kg d'ergols. La borne évite l'écrêtage de la commande aux nœuds où $\beta_j<\delta$.
- **Lemme 0′** : la partie biais de l'erreur sur δ̂ ne crée pas de saut **si et seulement si** le biais de l'IMU est couvert par l'a priori du filtre. La réserve n'est alors entamée que de $k\,\sigma_b^{\text{post}}/\bar a$. Hors de ce domaine, la garantie tombe ; c'est mesuré : 0/30 à 9,6 fois l'a priori.
- **Certificat mesuré** : 140 replanifications rejouées. La correction minimale $m_j$ est indépendante de δ à $10^{-4}$ près. La couverture des nœuds 28–38 est de 100 / 95 / 70 % à δ = 0 / 0,8 / 2 %, sur 5 graines seulement ; la perte vient entièrement de la libération consommée aux nœuds 36–38.
- **Nature de la couverture.** C'est une couverture **marginale**, au sens de la loi a priori de (δ, navigation, graines), comme la couverture conforme de Nakka et al. 2026 (Remarque 1). Elle n'est **pas conditionnelle** à une réalisation de δ.
- **Positionnement face à Carson & Açıkmeşe** (re-résolvabilité déterministe pour une incertitude bornée, Tech Brief NPO-42754) :
  - ce n'est pas une première garantie ;
  - c'est une borne d'autorité **estimée en ligne et multiplicative**, insérée dans une réserve planifiée β* ;
  - elle est accompagnée d'un certificat SOCP (programme conique du second ordre) **mesuré** sur des replanifications réelles, et du domaine de validité explicite donné par (H8).
  - [SUPPOSÉ : NPO-42754 a été lu par le Reviewer, pas par moi]

## Certificat élargi (npz de l'Ingénieur)
**Non fait**, faute de temps. Les replanifications doivent être résolues par SOCP, environ 1 s chacune, soit plus de 3 min pour plus de 400 replanifications.

À reprendre au prochain cycle, en remplaçant le hook de `cycle1/theoricien/work/cert_vert2.py` par le chargement des npz :
- clés `<champ>_<j>` ;
- exclure `mode == 'scvx'` et les compter à part ;
- la borne vient de `TF_<j>`.
