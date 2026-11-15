# Rapport du Théoricien, cycle 2 (nuit du 15 nov. 2026, approfondissement)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle2/theoricien/`. Le repo n'a pas été modifié. Consigne reçue tard : MC lancé à 04:09, arrêté à 04:23. **$n$ = 15 par case** (et non 20–30).

## (1) Résumé en 5 lignes

1. **T1, marche sous 5 km.** Avec une TRN réaliste ($\sigma=\max(20\text{ m};0{,}5\%h)$), mes capteurs, $\tau$ = 0 et les mêmes graines, le succès décroît sans marche franche : ~100 % à 5 km (référence de la case carte 50 m), **73 % à 3 km, 53 % à 2 km, 40 % à 1 km** ($n$ = 15 ; 3 km contre 1 km : McNemar $p$ = 0,031). C'est le même ordre que GLASS (≈ 87 % à 3 km, ≈ 25 % à 1,8 km).
2. Les échecs changent de nature : phase verticale ($v_z$/$v_h$) à 3 km, **passage sous la surface pendant le freinage** à 1 km. Ce second mode est P25 : une grosse correction tardive alors que l'autorité est épuisée.
3. **T2, biais de carte.** Il ne casse pas le guidage : 15/15 (50 m) et 14/15 (300 m) au critère « terrain vu », écart au site vu ≤ 8,6 m. Mais il passe **en entier** dans la position vraie : à 300 m, 0/15 à moins de 100 m du site vrai, 14/15 à moins de 1 km. La précision de 100 m n'a de sens que dans le repère de la carte.
4. **T3, lemme de faisabilité (condition suffisante, correction constante sur deux paliers).** Une replanification au nœud $j$ est faisable sans commande virtuelle si $4(\lVert\delta r\rVert_\infty-w_r)_+/T^2+3(\lVert\delta v\rVert_\infty-w_v)_+/T\le\mu_j/\sqrt3$. Sur notre nominal, la poussée est **maximale du nœud 12 à la fin** ; la marge se réduit donc à la réserve $\beta_j$ décroissante, et le saut absorbable garanti n'est que de **2,5 m au nœud 36 et 0,3 m au nœud 38** (20 m au nœud 32). C'est l'explication quantitative de P25.
5. Le lemme se prouve proprement pour le sous-problème convexifié (construction explicite, hypothèses listées). En boucle fermée, il ne se prouve pas : les sauts d'un filtre de Kalman ne sont pas bornés, on n'a qu'une borne probabiliste. Remède suggéré par le lemme : marge d'autorité constante en fin d'horizon ($\beta$ = 3 % constant : 25 m au nœud 36), plus une porte en boîte.

## (2) Affirmations numérotées

**Montage (T1, T2).** `mc_kf.py` (copie du cycle 1) avec :
- mes capteurs : mesures toutes les 5 s, altimètre $\max(1\text{ m}, 0{,}2\%\,h)$ dès l'allumage ;
- une TRN plus réaliste : $\sigma_{\text{TRN}}=\max(20\text{ m}, 0{,}5\%\,h)$ par axe (Veille B) ;
- covariance RF à l'allumage pour $\tau$ = 0, coupure 1 h (2,2 km en 3-D) ; scénario B ; règle de trust region $\Delta_0$ = 0,5, $\kappa$ = 1,5 ; porte 50 m / 1 m/s ; plancher 40 m ; phase verticale.

Les 5 cases sont entrelacées par graine (mêmes $i$) : $h_{\text{TRN}}$ ∈ {3, 2, 1} km sans biais de carte, et $h_{\text{TRN}}$ = 5 km avec un biais de carte de 50 ou 300 m. [VÉRIFIÉ : `c2.log`, `c2.jsonl`]

**Biais de carte (T2).** $b\sim\mathcal N(0,\sigma_{\text{carte}}^2 I_3)$, tiré une fois par tirage (graine 66600+$i$), constant, ajouté aux seules mesures TRN. Le filtre ne le connaît pas. L'altimètre mesure la hauteur vraie, si bien que la composante verticale de $b$ entre en conflit avec lui. Trois critères :
- « succès » : le critère actuel appliqué à la position vraie, rayon < 100 m ;
- « critère carte » : le même, appliqué à la position vraie décalée de $b$ (succès par rapport au terrain vu) ;
- « critère 1 km » : vitesses, hauteur et ergols inchangés, écart vrai au site < 1 km.

[VÉRIFIÉ : code `kf_adv`, champs `ok_map`, `ok_1km`]

## (3) Résultats

### T1 et T2

Toutes les cases ont $n$ = 15 tirages sur les mêmes graines ($i$ = 0–14). Les cases avec biais de carte sont à $h_{\text{TRN}}$ = 5 km.

| case | succès | Wilson 95 % | critère carte | critère 1 km | causes d'échec | écart à la porte (méd.) |
|---|---|---|---|---|---|---|
| $h_{\text{TRN}}$ = 3 km | 11/15 = 73 % | [48,0 ; 89,1] | 11/15 | 11/15 | $v_z$ 4, $v_h$ 3, $r_h$ 3 (phase verticale) | 8,2 m |
| $h_{\text{TRN}}$ = 2 km | 8/15 = 53 % | [30,1 ; 75,2] | 8/15 | 8/15 | surface 3, $v_z$ 3, $v_h$ 3 | 15,5 m |
| $h_{\text{TRN}}$ = 1 km | 6/15 = 40 % | [19,8 ; 64,3] | 6/15 | 6/15 | **surface 6**, $v_z$ 3, $v_h$ 3 | 26,7 m |
| carte 50 m | 12/15 | [54,8 ; 93,0] | **15/15** [79,6 ; 100] | 15/15 | $r_h$ 3 (écart vrai > 100 m) | 60,5 m |
| carte 300 m | 0/15 | [0 ; 20,4] | **14/15** [70,2 ; 98,8] | 14/15 | $r_h$ 14 ; 1 surface | 340 m |

McNemar exact apparié (discordants dans un sens / dans l'autre) : 3 km contre 2 km : 4/0, $p$ = 0,125 ; 2 km contre 1 km : 2/0, $p$ = 0,5 ; **3 km contre 1 km : 6/0, $p$ = 0,031**. Avec le biais, l'écart au site *vu* reste ≤ 8,6 m. [VÉRIFIÉ : `stats_c2.txt`, sortie du script de test apparié]

**Lecture de T1.** La case « carte 50 m, critère carte » (15/15) sert de référence à 5 km. Il n'y a **pas de marche franche** : la courbe décroît de façon monotone, 100 % → 73 % → 53 % → 40 % entre 5 et 1 km. Les échecs changent de nature en descendant. À 3 km, ce sont des échecs de phase verticale ($v_z$, $v_h$ : le biais tenu vient d'une convergence tardive). À 1 km, ce sont des passages sous la surface pendant le freinage, signature du mode P25 (grosse correction tardive, autorité nulle ; cf. T3).

**Comparaison à orphee2023glass**, Fig. 21 lue par la Veille B : ≈ 87 % pour une TRN accrochée ~10 km en amont (≈ 3 km d'altitude), ≈ 25 % ~5 km en amont (≈ 1,8 km). Nous avons 73 % [48–89] à 3 km et 53 % [30–75] à 2 km : même ordre de grandeur, pente un peu plus douce. Notre seuil de quasi-certitude est vers 5 km, le leur vers 6,5 km (30 km en amont). [PLAUSIBLE : $n$ = 15 ; la conversion amont → altitude est celle de la Veille B]

**Lecture de T2.** Le biais de carte se transmet **entièrement** à la position d'atterrissage : écart vrai médian ≈ $\lVert b\rVert$, le filtre convergeant vers la carte. Il **ne casse pas le guidage** : 15/15 et 14/15 au critère carte, la seule exception à 300 m étant un passage sous la surface. Le seul effet est donc géodésique : avec $\sigma_{\text{carte}}$ = 300 m, 0/15 sont à moins de 100 m du site vrai et 14/15 à moins de 1 km. **La spécification « 100 m » n'a de sens que dans le repère de la carte**, ou impose $\sigma_{\text{carte}}\lesssim$ 30 m. [VÉRIFIÉ : champs `rh_map`, `ok_map`, `ok_1km` de `c2.jsonl`] Le biais vertical (même $\sigma$) entre en conflit avec l'altimètre. Il pourrait expliquer l'unique passage sous la surface à 300 m. [SUPPOSÉ : non diagnostiqué]

### T3 : condition suffisante de faisabilité d'une replanification (P25)

**Cadre.** Replanification au nœud $j$, horizon restant $T=t_N-t_j$, saut d'estimé $\delta=(\delta r,\delta v)=\hat x_j-\bar x_j$. Dynamique du sous-problème convexifié : affine (double intégrateur + gravité, gradient négligé ; P21). Le plan de référence $u^{\text{nom}}$ laisse une marge d'autorité $\mu_j=\min_{k\ge j}\big(\rho_{\max,k}-\lVert u^{\text{nom}}_k\rVert\big)$ (nouveau symbole). La porte est une boîte de demi-largeurs $(w_r,w_v)$ ; la porte dure correspond à $w=0$.

**Lemme (condition suffisante).** On cherche une correction $\Delta a$ constante sur deux paliers, $[t_j,t_j+T/2]$ puis $[t_j+T/2,t_N]$, alignés sur les nœuds, donc $N-j\ge2$ et pair. Pour annuler l'écart terminal, il faut, axe par axe :
$$a_1=-\tfrac{4\,\delta r}{T^2}-\tfrac{3\,\delta v}{T},\qquad a_2=\tfrac{4\,\delta r}{T^2}+\tfrac{\delta v}{T}.$$
Le sous-problème admet donc une solution avec $\nu=0$ si :
$$\frac{4\,(\lVert\delta r\rVert_\infty-w_r)_+}{T^2}+\frac{3\,(\lVert\delta v\rVert_\infty-w_v)_+}{T}\ \le\ \frac{\mu_j}{\sqrt3},$$
et si, de plus, deux conditions de forme tiennent :
- (ii) la trust region contient la correction : $\Delta_j\ \ge\ \big(\lVert\delta r\rVert+T\lVert\delta v\rVert+\mu_jT^2/2\big)/S_r$ ;
- (iii) le plancher garde une garde : $h^{\text{nom}}(t)-h_{\text{plancher}}\ \ge\ \lVert\delta r\rVert+T\lVert\delta v\rVert+\mu_jT^2/2$.

Le facteur $\sqrt3$ passe du max par axe à la norme. Avec la porte en boîte, $(\cdot)_+$ suppose que la boîte absorbe la part de l'écart correspondante. [VÉRIFIÉ : algèbre du double intégrateur, à relire ; $a_1+a_2=-2\delta v/T$ et $3a_1+a_2=-8(\delta r+T\delta v)/T^2$]

**Application au nominal** (`t3_marge.py`, `t3_marge.txt`). Le nominal est à poussée **maximale** ($\lVert u\rVert/\rho$ = 1,000) du nœud 12 à la fin. La seule marge est donc la réserve $\beta_j=3\%\,(1-j/N)$ du planificateur. Saut de position absorbable **garanti** avec $\delta v$ = 0 et une porte dure :

| nœud | 20 | 24 | 28 | 32 | 36 | 38 |
|---|---|---|---|---|---|---|
| $T$ (s) | 900 | 720 | 540 | 360 | 180 | 90 |
| $\lVert\delta r\rVert_{\max}$ | 302 m | 156 m | 66 m | 20 m | **2,5 m** | **0,3 m** |

C'est la forme quantitative de P25 : aux deux dernières replanifications, aucune correction de plus de quelques mètres n'est garantie absorbable. Les sauts de 10–20 m de la navigation réaliste y paient donc en commande virtuelle $\nu$ (Reviewer, cycle 1 ; C0 de mon cycle 1). [VÉRIFIÉ : sortie de `t3_marge.py` ; condition suffisante, pas nécessaire]

**Affinement (direction).** À poussée maximale, une correction *latérale* reste possible en tournant la poussée d'un angle $\theta$. On gagne $\rho\sin\theta$ latéralement et on perd $\rho(1-\cos\theta)\approx\rho\theta^2/2$ verticalement, perte qui doit tenir dans $\mu$, d'où $\theta\le\sqrt{2\mu/\rho}$. Au nœud 36, cela donne ≈ 0,014 m/s² latéraux, soit ≈ 65 m absorbables latéralement contre 2,5 m verticalement. **La direction critique est la verticale** : un estimé trop haut fait plonger le véhicule réel, que la poussée déjà maximale ne peut plus retenir. C'est cohérent avec les échecs « surface pendant le freinage » observés en T1 et au cycle 1. [SUPPOSÉ : estimation au premier ordre, non vérifiée par MC]

**Est-ce prouvable proprement ?**
- **Oui pour le sous-problème**, avec des hypothèses explicites : dynamique affine sur l'horizon (gradient de gravité borné par Grönwall : $\omega=\sqrt{2GM/R^3}\approx9{,}5\cdot10^{-4}$ s⁻¹, $e^{\omega T}$ − 1 ≈ 0,19 à $T$ = 180 s, corrigeable) ; paliers alignés sur les nœuds (ZOH) ; linéarisation de $\rho(z)$ ; conditions (ii)–(iii). C'est une construction explicite d'un point admissible. [VÉRIFIÉ : calcul avec $GM$ = 7,21·10⁹ m³/s², $R$ = 252 km]
- **Non pour la boucle fermée** (faisabilité récursive) : il faudrait borner les sauts d'estimé futurs, alors qu'un filtre de Kalman ne donne que des sauts gaussiens, non bornés. On n'obtient qu'une version probabiliste : $P(\text{faisable au nœud }j)\ge P\big(4\lVert\delta r\rVert/T^2+3\lVert\delta v\rVert/T\le\mu_j/\sqrt3\big)$, calculable avec la covariance d'innovation du filtre.

**Conséquence pratique.** Trois remèdes en découlent :
1. garder une marge d'autorité **non décroissante** en fin d'horizon : $\beta_j$ constant (option `bconst=1`, déjà dans le code), voire $\beta$ plus grand sur les 4 derniers nœuds ;
2. une porte molle, qui donne $w_r,w_v>0$ ;
3. pas de replanification au nœud 38, ou bien une replanification qui accepte $x_N$ dans la boîte.

D'après la table, avec $\beta$ = 3 % constant, le nœud 36 garantirait ~25 m au lieu de 2,5 m, et le nœud 38 ~6 m au lieu de 0,3 m ($\mu$ = 0,03 × 0,178 m/s²). [VÉRIFIÉ : calcul ; SUPPOSÉ : $\beta$ constant non testé par MC ce cycle]

## (4) Ce qui n'a pas marché

- J'ai démarré à 04:08 (consigne reçue tard), d'où **15 tirages par case au lieu de 20–30**. Les intervalles sont larges.
- Il manque la case de référence $h_{\text{TRN}}$ = 5 km sans biais avec $\sigma_{\text{TRN}}$ ≥ 20 m. Le « critère carte » de la case 50 m en tient lieu (biais petit devant les erreurs RF).
- Un premier lancement a planté : bug de parsing des cases, corrigé.

## (5) Livrables (`/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle2/theoricien/`)

- `mc_kf.py` : options `trnfloor=`, cases `tau:h_TRN:sigma_carte_m`, biais de carte et critères `ok_map` / `ok_1km`.
- `c2.jsonl`, `c2.log` : sorties du MC.
- `stats_c2.py` → `stats_c2.txt` : statistiques.
- `t3_marge.py` → `t3_marge.txt` : marge d'autorité et saut absorbable garanti.
- `RAPPORT.md` : ce rapport.

## (6) Papiers inaccessibles

Aucun papier ouvert. La comparaison à orphee2023glass s'appuie sur les chiffres de la Veille B (Fig. 21 : ≈ 87 % à 10 km en amont, ≈ 25 % à 5 km).

## (7) Questions pour Aug

1. Faut-il adopter tout de suite $\beta_j$ constant, voire plus grand en fin d'horizon ? Le lemme T3 dit que c'est le levier qui rend les dernières replanifications garanties. À tester contre la porte molle du Reviewer.
2. Le biais de carte : faut-il que le critère du papier se rapporte au terrain vu (la carte, comme les missions qui visent un site sur une carte) ou au site vrai ?
3. Faut-il rédiger le lemme T3 proprement (une page, hypothèses (i)–(iii)) pour la section guidage du n° 1 ?

## (8) Terrain : actus

Sans objet.

## Critique croisée du cycle 2 (ajoutée à 04:35, heure de Paris)

### (a) Les affirmations du Reviewer (`cycle2/reviewer/RAPPORT.md`)

| # | affirmation | verdict | utilité | objection |
|---|---|---|---|---|
| R0 | contrôle de base : code modifié = référence quand les remèdes sont désactivés (graine 0) | **plausible** : sa propre vérification, je ne l'ai pas refaite | 5 | une seule graine contrôlée |
| R1 | porte molle (boîte de ±30 m / ±0,5 m/s, ℓ1, $w_g$ = 0,1) : 37/40 contre 33/40, +4/−0, $p$ = 0,125 ; 0 passage sous la surface (6 → 0) | **plausible**, et cohérent avec T3 (voir (b)) | 5 | non significatif ($p$ = 0,125) ; aucun balayage de $w_g$, $B_r$, $B_v$ ; la boîte *déplace* l'erreur vers la phase verticale au lieu de l'annuler |
| R1′ | non-régression sur le cas bon : 20/20, 0/0 apparié ; erreur de porte max 8,2 m contre 35,6 m | **plausible** | 4 | à $n$ = 20, n'exclut pas une régression < 15 % |
| R2 | le repli sur le plan précédent est nuisible (2 passages sous la surface) | **plausible** ; mécanisme convaincant (exécuter un plan fait sur un estimé périmé à 200–650 m d'altitude) | 4 | aucune |
| R3 | 10 itérations aux nœuds 36/38 ne changent rien, donc l'infaisabilité est structurelle | **plausible** | 5 | voir ci-dessous |
| R4 | les 3 échecs restants sont des $v_h$ > 0,5 m/s dus à la loi verticale (kp = 0,02, kv = 0,3), avec 45–50 m d'écart horizontal à la porte | **plausible**, mécanisme reproduit analytiquement en (b) | 5 | l'altitude de la porte dans ces échecs n'est pas donnée ; c'est elle qui fixe la durée de la phase verticale |

**R3 confirme-t-il le lemme T3 ?** Il le **corrobore** sans le prouver. T3 est une condition *suffisante* : elle dit que, au-delà de quelques mètres de saut, *rien ne garantit* la faisabilité au nœud 36 ou 38. R3 montre qu'en pratique le sous-problème linéarisé est effectivement infaisable, et non mal résolu (10 itérations donnent le même $\nu$). Ces deux résultats vont dans le même sens : le manque est d'autorité (poussée max + $\beta_j\to0$), pas de convergence.

Test décisif, faisable sans CPU sur les traces existantes : comparer, pour les 12 replanifications à $\nu$ > 1e-3, le saut $\lVert\delta r\rVert_\infty$, $\lVert\delta v\rVert_\infty$ (champ `innov` des traces, en unités $S_x$) au seuil de T3 avec la boîte. Si tous dépassent le seuil et que les replanifications à $\nu$ ≈ 0 sont en dessous, le lemme est serré sur ce cas. [SUPPOSÉ : non fait]

### (b) Prédiction du lemme avec la boîte du Reviewer ($w_r$ = 30 m, $w_v$ = 0,5 m/s)

Le saut absorbable garanti vaut $w_r+\mu_jT^2/(4\sqrt3)$ en position (avec $\delta v$ = 0) et $w_v+\mu_jT/(3\sqrt3)$ en vitesse (avec $\delta r$ = 0). Calcul : `t3_box.txt`, $\rho$ = 0,178 m/s².

| nœud | $T$ | $\beta_j$ décroissant : $\delta r$ / $\delta v$ | $\beta$ = 3 % constant : $\delta r$ / $\delta v$ |
|---|---|---|---|
| 36 | 180 s | **32,5 m / 0,52 m/s** | 55,0 m / 0,69 m/s |
| 38 | 90 s | **30,3 m / 0,51 m/s** | 36,2 m / 0,59 m/s |

**Lecture.**
1. Avec une porte dure, la marge garantie au nœud 36 était de 2,5 m. Avec la boîte, elle passe à ~32 m, ce qui couvre la plupart des sauts de 6–20 m de la navigation à 45 s. Cela explique que R1 supprime les 6 passages sous la surface. [PLAUSIBLE]
2. Les replanifications du nœud 36 restées à $\nu$ ≈ 3–4·10⁻³ (graines 14 et 26) doivent alors combiner les deux termes. Par exemple, $\delta r$ ≈ 20 m avec $\delta v$ ≈ 0,3 m/s dépasse le seuil, puisque les deux termes se cumulent. Autre explication possible : le plancher de 40 m aux nœuds intermédiaires limite les corrections vers le bas. [SUPPOSÉ : à confronter aux traces]
3. **R1 ne suffit pas en théorie**, pour deux raisons :
   - le terme de marge ($\mu_jT^2/(4\sqrt3)$ ≈ 2,5 m) est négligeable devant la boîte. C'est la boîte, pas l'autorité, qui absorbe le saut ; le résidu est donc *transféré* à la porte (jusqu'à 30 m et 0,5 m/s) ;
   - c'est la phase verticale qui doit ensuite l'absorber.

   $\beta$ constant à 3 % double à peu près le saut absorbable au-delà de la boîte au nœud 36 (+25 m) et rend le résultat moins dépendant de la boîte. Je recommande R1 **+** $\beta$ constant (ce que teste le Reviewer).

**Pourquoi la loi verticale actuelle produit $v_h$ > 0,5 m/s.** Horizontalement, la loi est $\ddot x=-k_v\dot x-k_p x$ avec $k_p$ = 0,02 s⁻² et $k_v$ = 0,3 s⁻¹. Elle est presque critiquement amortie ($\omega$ = 0,14 s⁻¹, $\zeta$ = 1,06). Depuis 45 m d'écart, elle **accélère vers le site** : $v_h$ atteint ≈ 2,2 m/s vers 5 s, vaut 1,5 m/s à 15 s, 1,0 m/s à 20 s, 0,64 m/s à 25 s, et ne passe sous 0,5 m/s qu'après ~28 s (`t3_box.txt`). La boîte autorise une porte à 50 − 30 = 20 m (elle s'applique au nœud final ; le plancher de 40 m ne vaut qu'aux nœuds intermédiaires). La phase verticale peut alors durer ~20 s à 1 m/s. On touche donc pendant la poursuite horizontale, avec $v_h$ ≈ 1–1,5 m/s : ce sont exactement les valeurs du Reviewer (1,10 et 1,50 m/s). [PLAUSIBLE : modèle linéaire non saturé ; à vérifier sur l'altitude de porte des graines 14 et 26]

### Ce que je proposerais de coder la nuit prochaine (par ordre de simplicité)

1. **Loi verticale « atterrir où l'on est »**, une ligne : $k_p$ = 0 sous la porte, et $k_v$ tue la vitesse horizontale ($\dot x\to0$ en ~10 s). L'écart au contact reste celui de la porte, ≤ 30–50 m, donc < 100 m (critère tenu). La vitesse horizontale décroît comme $|v_0|e^{-k_vt}$ : 0,5 m/s → 0,02 m/s en 10 s. **Prédiction : les 3 échecs $v_h$ de R1 disparaissent.** [SUPPOSÉ : à tester sur les mêmes graines]
2. **Variante à divert limité**, si l'on tient à recentrer : consigne de vitesse horizontale $v_{h,\text{cmd}}=-\text{sat}(k\,x_h,\ 0{,}3\text{ m/s})$, forcée à 0 sous $h$ = 10 m. La vitesse horizontale reste ≤ 0,3 m/s par construction, donc < 0,5 m/s au contact, et l'on récupère ~0,3 m/s × (durée de la phase − 10 s) de divert.
3. **Divert LCvx à la porte** (plus propre pour le papier) : un SOCP 3-DoF depuis l'état estimé à la porte jusqu'au contact, avec $\lVert v_h(t_f)\rVert\le0{,}2$ m/s, $|v_z(t_f)|\le1{,}2$ m/s, cône d'approche, $T_{\min}\le\lVert T\rVert\le T_{\max}$ (LCvx sans perte en temps continu ; en discret, ≤ $n_x-1$ nœuds lâches d'après mes bancs P18) et un coût ergols + $w\lVert r_h(t_f)\rVert$. Recherche 1-D sur $t_f$. Il remplace la loi ad hoc par la même famille de méthodes que le freinage, ce qui renforce la cohérence du candidat 1.

Ordre de test proposé, sur le cas dégradé E_orb (graines 0–39, appariées) : R1 + (1), puis R1 + $\beta$ constant + (1), puis R1 + (3). Critère : ≥ 95 % avec une borne de Wilson ≥ 87 % sur 40 tirages.
