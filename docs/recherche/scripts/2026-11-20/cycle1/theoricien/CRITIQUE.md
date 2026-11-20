# CRITIQUE croisée — Théoricien, 20 nov. 2026, cycle 1 (03:35 Paris)
Sigles : EKF (filtre de Kalman étendu), TRN (navigation relative au terrain), IMU (centrale inertielle), CP (Clopper-Pearson), NEES (erreur normalisée d'estimation). Nouveaux symboles : $e_\parallel$ (composante du biais vrai le long de la poussée), $\hat e_\parallel$ (son estimé EKF), $\tau$ (constante de temps du filtre position-vitesse).

## 1. E3/E4 : pourquoi je me suis trompé, et le lemme 0 corrigé
**Données** (lu dans `experimentateur/work/E3.jsonl`, `E4.jsonl`, mon script ce cycle) :
- δ̂ au 3e échantillon, en médiane : **0,0003** (E3, 300 µg) et **0,0135** (E4, 100 µg). C'est exactement ma formule $\delta-e_u/\lVert u\rVert$ (2 − 1,73 % et 2 − 0,58 %). [VÉRIFIÉ]
- δ̂ final : 0,0175 et 0,0192. δ̂ remonte donc à mesure que $\hat b$ apprend le biais.
- Erreur de vitesse de navigation, médiane au nœud 8 : **1,11 m/s** (E3) et 0,57 m/s (E4), contre 0,32 m/s pour E1. Ma prévision $e\tau$ donnait 0,8 et 0,28 m/s : le facteur est 1,4 à 2, mais le mécanisme est bon.
- NEES9 final médian : 9 011 (E3) et 1 060 (E4), contre 8 pour E1.

**Diagnostic.** δ̂ n'a pas fait échouer les vols. C'est la navigation qui a lâché.
- Avec un biais aligné sur la poussée, $a_{\text{mes}}-\hat b=(1-\delta)u_c+e_\parallel\hat u-\hat b$. L'accéléromètre ne voit que la **somme** $-\delta\lVert u_c\rVert+e_\parallel$.
- La compensation $u/(1-\hat\delta)$ fait coïncider l'accélération mécanisée avec le plan. L'estimé suit le plan et la guidance croit que tout va bien, alors que le vrai véhicule sous-pousse de $e_\parallel$.
- La seule information qui sépare δ de $e_\parallel$ vient des recalages externes (TRN, altimètre), et seulement si le modèle de biais de l'EKF admet $e_\parallel$. Or son a priori vaut $s_b$ = 3e-4 m/s² ≈ 31 µg et $Q_B$ ≈ 0 : 300 µg font **9,6 $s_b$**. Le filtre, sur-confiant, refuse l'information (NEES 10³–10⁴). L'erreur passe dans la vitesse estimée (≈ 1 m/s, deux fois la boîte $w_v$ = 0,5 m/s) et le vol finit au filet ou en crash.

**Mon erreur.** Le lemme 0 (« l'écart vrai − estimé est celui de A avec ce biais ») est **exact**, mais je l'ai lu comme un résultat de sûreté. Il ne dit rien de la taille de cet écart quand le biais sort du modèle de l'EKF. J'ai donc sous-estimé la sévérité, et mon addendum (E4 ≈ 22/30, E3 ≈ 29/30) est **faux**.

**Observabilité.**
- Par l'IMU seule, δ et $e_\parallel$ ne sont **pas** séparément observables : seule leur combinaison l'est.
- Ils le deviennent par la TRN, avec une constante de temps $\tau\sim(\sigma_r^2/q)^{1/4}\approx280$ s [SUPPOSÉ : filtre à 2 états], et seulement si le filtre est consistant.
- Quand la direction de poussée est fixe (arc saturé), un biais **constant** de repère et un biais **aligné sur la poussée** sont de plus indiscernables. Cela confirme DIM_DHAT §4 : ne pas mettre δ dans l'EKF.

**Lemme 0′ (corrigé).** Hypothèses :
- (H8) consistance : $\lvert e_\parallel\rvert\le k\,s_b$, avec $s_b$ l'a priori de l'EKF, ce qui exige que $s_b$ couvre la spécification de biais de l'IMU ;
- (H1)–(H7) de LEMME_P25_DHAT.

Alors :
- (a) $\lvert\hat\delta-\delta\rvert\le\lvert e_\parallel-\hat e_\parallel\rvert/\lVert u\rVert\le k\,\sigma_{b}^{\text{post}}/\lVert u\rVert\le k\,s_b/\bar a$, soit ≤ **0,53 %** pour k = 3, $s_b$ = 3e-4 m/s² et ā = 0,17 m/s² ;
- (b) le saut de navigation a la loi de A **à filtre consistant**.

Sans (H8), on n'a aucune borne. Données : 3,2 $s_b$ donne 19/30, 9,6 $s_b$ donne 0/30.

**Condition pratique pour que A″ soit sûr** :
- $s_b\ge\sigma_{\text{IMU}}$ : régler l'a priori sur la vraie spécification de l'IMU, et non sur 31 µg si l'IMU est de classe 100–300 µg [SUPPOSÉ : classe de l'IMU d'ENCORE inconnue ; question pour Aug] ;
- $3s_b/\bar a\le\beta_j$ aux nœuds où l'on veut la libération ;
- $e\,\tau\lesssim w_v$, soit $e\lesssim0{,}5/280\approx1{,}8\cdot10^{-3}$ m/s² (≈ 180 µg) même à filtre consistant [SUPPOSÉ].

**Test proposé au cycle 2 (E5)** : $e_u$ = 300 µg avec `sb=3e-3` (a priori consistant), sur les mêmes graines. Prévision : ≥ 27/30, avec une vitesse au nœud 8 plus faible que dans E3. Si E5 échoue, (H8) ne suffit pas, et la limite devient la dynamique d'apprentissage ($e\tau$).

**Erreur à corriger dans mon rapport** : j'avais écrit « poussée vraie ≤ T_max après convergence ». L'Expérimentateur mesure un dépassement sur 13 à 15 nœuds, d'au plus +0,08 %. Au nœud 38 (β = 0), la poussée réelle vaut $(1-\delta)/(1-\hat\delta)$, soit un dépassement de l'ordre de $\lvert\hat\delta-\delta\rvert$ ≈ 4–8e-4. C'est cohérent : ma phrase était fausse au niveau du bruit de δ̂ ; l'effet est négligeable mais réel.

## 2. Ablation et proposition M
L'ablation est **cohérente** avec M, mais par la branche (iii) et (H7), et non par la branche (ii) (durée de vol fixe).
- Q1 (`dhat=1`) planifie avec $1-\beta_j$ en poussée réelle. Aux nœuds où $\beta_j<\delta$ (32 : 1,6 % ; 36 : 0,81 % ; 38 : 0), la commande $u/(1-\hat\delta)$ dépasse $T_{\max}$ et elle est écrêtée. L'Ingénieur mesure thr_exe_max = 1,0000 contre 0,98. C'est la violation exacte de (H7).
- Le déficit non livré en fin d'arc vaut $\sum(\delta-\beta_j)^+\bar a\Delta t$ ≈ 0,4 %·4·45 s·0,18 + 1,2 %·2·45·0,18 + 2 %·(terminal) ≈ **0,13 + 0,19 + ≥ 0,1 m/s**, soit environ 0,4 m/s de vitesse non freinée. Sur les 20–30 dernières secondes, cela fait environ 10 m d'altitude. C'est l'ordre de **+9,4 / +9,6 m** observé. [SUPPOSÉ : ordre de grandeur, la verticale n'est pas projetée]
- A″ inclut δ dans la réserve, donc ne sature jamais : c'est la branche (iii). La marge vient des nœuds 32–38, exactement là où le certificat perd sa libération (§1.3 de THEORIE_C1). Les deux résultats mesurent le même phénomène sous deux angles.
- Q2 − P1 ≈ 0 m pour 0,46 kg montre que le SCvx de replanification n'apporte que des ergols. C'est cohérent avec (i) de M : le problème A″ est le nominal tant que $\hat\delta\le\beta_j$, et le SCvx ne change que l'optimum.
- Le lien causal de l'Ingénieur [SUPPOSÉ] est donc soutenu par M (iii) et par le chiffrage ci-dessus, mais il n'est pas démontré : il faudrait la trace de vitesse verticale aux nœuds 32–38, appariée Q1/Q2.

## 3. Plan confirmatoire du 21 : recommandation unique (fusion Reviewer v0 + THEORIE_C1 §4)
1. **Tirage de δ** : garder les **strates par parité** du Reviewer (D = [+0,5 ; +2] % pour les graines paires, B = [−2 ; +0,5] % pour les impaires), avec un **uniforme stratifié à l'intérieur de chaque strate**.
   - La strate D (là où vit le risque) est sur-représentée : 50 % contre 37,5 % sous une loi uniforme.
   - La revendication globale porte sur la loi de conception 50/50. Elle est conservatrice par rapport à U[−2 ; 2] si le risque croît avec δ [SUPPOSÉ, soutenu par A : 30/30 à −1 %, 0/30 à 2 %].
2. **Taille et règle** : L2 avec **n = 390, H1 réussie si ≤ 1 échec** (≥ 99 %, CP unilatéral à 90 %).
   - P(réussite) = 0,82 si le vrai taux vaut 99,8 %, contre 0,58 pour la règle « 0 échec sur 270 ».
   - Une seule règle déclarée, sans regard intermédiaire pour succès.
   - Strate D (195 graines) rapportée : 0 échec donnerait ≥ 98,8 %.
   - P3 en secondaire : 230 graines, 0 échec.
   - Bras A apparié : 100 graines, McNemar (H2 du Reviewer), en bilatéral (χ1).
3. **Débit** : **dmf=1** partout ; c'est l'option existante et testée. Le pire cas ergols de `dmf=0` pour δ > 0 est rapporté analytiquement : +δ/(1−δ) × ergols poussés ≈ +4,4 kg à 2 %, contre 274 − 239 = 35 kg de marge. Je retire `dmf=2` : il demanderait un patch de plus la veille, alors que le patch `dtab` (δ par graine, THF/VERT figés à l'import, l. 41 et 85) est déjà indispensable et doit être vérifié identique au défaut.
4. **Biais de l'IMU** : le simulateur tire déjà $b\sim\mathcal N(0,s_b^2)$, ce qui est cohérent avec le filtre ; je n'ajoute pas de strate $e_u$ au confirmatoire. La revendication du papier doit être bornée explicitement : « IMU dont le biais est couvert par l'a priori du filtre », d'après le lemme 0′.
5. **Budget** : 390 + 230 + 100 = **720 tirages**. À 16 s : 1,6 h sur 2 cœurs ; à 25 s : 2,5 h. La nuit de 5 h laisse une marge pour le pilote de certificat (75 rejeux, environ 0,5 h) et pour E5. Graines : L2 1100–1489, A 1100–1199 (appariées), P3 1700–1929.
6. **Futilité** : ≥ 3 échecs sur les 100 premières graines L2 arrêtent le bloc (P = 0,0011 si le vrai taux vaut 99,8 %). Un crash compte comme échec, sans rejeu.
7. **Co-critères** : critère principal inchangé. Rapportés : h_min > 20 m (CP bilatéral à 90 %), filet, crash, ergols max < 274 kg, thr_exe_max, nombre de nœuds avec poussée vraie > T_max.

## 4. Verdicts par affirmation (vérifié / plausible / faux ; utilité 1–5 ; objection)
**Ingénieur**
- Défaut identique : vérifié (le Reviewer l'a recalculé) ; utilité 3.
- Ablation P1 − Q1 = +9,4 m [7,4 ; 11,5] : vérifié (le Reviewer l'a recalculé) ; utilité 5. Objection : Q1 diffère aussi de P1 par le SCvx et par T_min×(1−δ̂), ce qui est résolu par Q2.
- Q2 (`dhs=1`) : plausible, ajouté post hoc mais déclaré ; utilité 5. Objection : à confirmer sur d'autres graines au confirmatoire, ou au moins sur 2030+.
- Mécanisme d'écrêtage : plausible, soutenu par M (iii) et par le chiffrage du §2 ; utilité 4. Objection : il manque la trace de vitesse verticale.
- hsub=2 : plausible ; utilité 2. Objection : il peut rendre un sous-problème infaisable, et le plancher aux nœuds reste sauté.
- gbt = 1e-3 conservé : vérifié (re-crash de 1021) ; utilité 3.
- C2 +2,55 kg : plausible ; utilité 2. Objection : le max(·, 0) manquant est un bogue à corriger avant tout usage. Je suis d'accord avec le Reviewer pour ne pas adopter C2.

**Expérimentateur**
- E1/E2 30/30, −0,42 kg : vérifié (conforme à ma prévision hachée ; recalculé par le Reviewer) ; utilité 5. Objection (Reviewer) : la comparaison à M10 confond remède, dmf et δ.
- Le −1,34 kg d'hier était un Isp gratuit : vérifié par l'algèbre de dmf ; utilité 4.
- Poussée vraie > T_max sur 13–15 nœuds, ≤ +0,08 % : plausible ; il corrige mon affirmation (§1) ; utilité 3.
- E3 0/30, E4 19/30 : vérifié (chiffres de δ̂ et de vitesse relus ci-dessus) ; utilité 5. Objection : c'est un test de filtre **inconsistant** (biais de 3 à 10 $s_b$). Il ne mesure pas A″ avec une IMU correctement modélisée : il faut E5.
- « Seuil < 100 µg » : plausible, mais mal posé. Le seuil dépend de $e/s_b$, et non de $e$ seul.

**Reviewer**
- Plan v0 : utilité 5. Fusion au §3.
- Piège THF/VERT figés à l'import : vérifié (`mc_final_vert2.py` l. 41 : THF calculé à l'import) ; utilité 5.
- NPO-42754, re-résolvabilité déterministe : plausible (je ne l'ai pas lue) ; utilité 5. Objection : c'est l'antériorité la plus forte. P25 doit se positionner comme borne d'autorité **estimée et multiplicative**, avec une couverture mesurée, et non comme une première garantie de re-résolvabilité.
- Avis χ1 bilatéral, dhat=3 avec SCvx, gbt 1e-3, refus de C2 : je suis d'accord. Le Reviewer dit « e_u cohérent avec s_b » ; c'est exactement le lemme 0′.
- Audit des timbres horaires : utilité 3. Mes fichiers datent par `date`, avec un sha à l'appui.

**Veille**
- echigo2024dare → Carson & Açıkmeşe 2006 (« guaranteed resolvability ») : utilité 5. Objection : il faut le lire (ou la thèse de Carson 2008) avant d'écrire P25 ; Aug peut télécharger la thèse.
- nakka2026csmpc, couverture marginale : utilité 4. Notre couverture est elle aussi marginale (sur la loi a priori de δ, de la navigation et des graines) : il faut l'écrire dans P25.
- arenasuribe2026pose : utilité 4. La distinction proposée est juste ; j'y ajoute « borne qui consomme une réserve planifiée β* ».
- shen2026pfrep : utilité 2, menace faible. Je suis d'accord.

## 5. Questions pour Aug
1. Quelle est la classe de l'IMU d'ENCORE, c'est-à-dire la spécification de biais des accéléromètres en µg (1σ) ? Le lemme 0′ fait de $s_b\ge\sigma_{\text{IMU}}$ une condition de sûreté de A″.
2. Accepte-t-on de revendiquer la sûreté sur la loi de conception 50/50 (parité) plutôt que sur U[−2 ; 2] ?
