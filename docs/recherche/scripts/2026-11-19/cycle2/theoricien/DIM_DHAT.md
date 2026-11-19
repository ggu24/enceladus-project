# DIM_DHAT — dimensionnement du filtre de $\hat\delta$ (Théoricien, cycle 2, 19 nov. 2026, 03:50)

Pour l'Ingénieur (implémentation A′ en parallèle). Script : `cycle2/theoricien/dim_dhat.py`, sortie `dim_dhat.out` [VÉRIFIÉ : exécuté 03:42].
Sigles : EKF (filtre de Kalman étendu), VRW (marche aléatoire de vitesse, bruit blanc d'accéléromètre), RLS (moindres carrés récursifs).
Nouveaux symboles (à reporter dans la table de ROADMAP) : $g_k$ (gain du filtre de $\hat\delta$ au $k$-ième nœud poussé), $g_{\min}$ (plancher du gain), $\sigma_w$ (bruit blanc de l'observation de $\delta$ par nœud), $e_u$ (erreur de biais accéléromètre projetée sur la poussée), $\sigma_\varepsilon$ (écart-type de $\varepsilon=\delta-\hat\delta$ en régime), $\Delta V_\varepsilon$ (déficit de Δv non compensé dû au transitoire).

## 1. Observation (celle de `dhat.diff`, `cycle1/ingenieur/dhat/mc_final_vert2.py:56-61`)

Au nœud poussé $k$, avec $u_k$ la commande moteur (déjà divisée par $1-\hat\delta$), $a_{\text{mes}}=(1-\delta)u_k+b_a+\eta_a$ et $\hat b$ le biais estimé par l'EKF :
$$y_k:=1-\frac{\langle a_{\text{mes}}-\hat b,\,u_k\rangle}{\lVert u_k\rVert^2}=\delta-\frac{e_u}{\lVert u_k\rVert}-\frac{\langle\eta_a,u_k\rangle}{\lVert u_k\rVert^2},\qquad e_u:=\Big\langle b_a-\hat b,\frac{u_k}{\lVert u_k\rVert}\Big\rangle .$$
- **Bruit blanc** : $\eta_a$ moyenné sur un nœud, $\sigma(\eta_a)=\sqrt{Q_A/45\ \text{s}}=7{,}45\cdot10^{-5}$ m/s² ($Q_A=2{,}5\cdot10^{-7}$, `mc_final_vert2.py:31,45`). Avec $\lVert u\rVert\approx\bar a\approx0{,}17$ m/s² : $\sigma_w=4{,}4\cdot10^{-4}$ par nœud. [VÉRIFIÉ : dim_dhat.out]
- **Biais** : $e_u$ est l'erreur de l'EKF sur $b_a$ (a priori $\sigma=3\cdot10^{-4}$ m/s², `sb`, l. 31 ; marche $Q_B=10^{-12}$ quasi nulle) : **quasi constante sur tout le vol**, donc non filtrable par $g$. Sur les 5 traces du cycle 1 (δ = 2 %), l'écart tardif $0{,}02-\hat\delta$ vaut $(0{,}8\ ;-4{,}0\ ;14{,}8\ ;-4{,}3\ ;1{,}3)\cdot10^{-4}$, écart-type $7{,}8\cdot10^{-4}$, dont $\approx7{,}4\cdot10^{-4}$ de biais, soit $\lvert e_u\rvert\sim1{,}3\cdot10^{-4}$ m/s². [VÉRIFIÉ : DHAT_1000_1004.jsonl, n = 5 seulement ; SUPPOSÉ : représentatif]
- Seuil d'activation $\lVert u\rVert\ge0{,}05\,\bar a$ (l. 58) : à garder (au-dessous, $\sigma_w$ explose en $1/\lVert u\rVert$).

## 2. Gain, initialisation, bornes — recommandation

| Choix | $\sigma$ blanc en régime | nœuds pour 5 % du transitoire | $\Delta V_\varepsilon$ à δ = 2 % |
|---|---|---|---|
| $g=0{,}5$ constant (code actuel) | $2{,}5\cdot10^{-4}$ | 4,3 | 0,31 m/s |
| $g=0{,}3$ | $1{,}9\cdot10^{-4}$ | 8,4 | 0,51 m/s |
| **$g_k=\max(1/k,\,g_{\min}=0{,}3)$ (RLS plancher)** | $\le1{,}9\cdot10^{-4}$ (puis plancher) | **1** | **0,15 m/s** |

$\Delta V_\varepsilon=\bar a\,\Delta t\,\delta\sum_{k\ge0}(1-g)^k=\bar a\,\Delta t\,\delta/g$ ($\Delta t$ = 45 s) : la commande du nœud $k$ utilise le $\hat\delta$ d'avant sa mise à jour, le premier nœud poussé est donc toujours non compensé (plancher $\bar a\Delta t\delta$ = 0,15 m/s à 2 %).

- **Recommandation** : $\hat\delta_0=0$ ; $g_k=\max(1/k,0{,}3)$, $k$ = rang du nœud poussé ; bornes **symétriques $[-0{,}05\ ;0{,}10]$**. Le plancher 0,3 permet de suivre une dérive lente de $\delta$ sur ~3 nœuds.
- **Pourquoi pas $[0\ ;0{,}2]$** (code actuel) : à δ = 0, la borne basse rabote les tirages négatifs et biaise $\hat\delta$ de $+2{,}0\cdot10^{-4}$ (contre $+0{,}6\cdot10^{-5}$ avec des bornes symétriques). L'effet est bénin (sur-poussée de 0,02 %, ≈ 0,05 kg), mais il est systématique. [VÉRIFIÉ : dim_dhat.out]
- **Si l'Ingénieur n'a pas le temps** : garder $g$ = 0,5 et $[0\ ;0{,}2]$, déjà testés 5/5. La différence attendue sur le critère est nulle ; seul le transitoire est 2 fois plus long.
- **Gel en phase terminale** : à garder. Le filet et la phase < 50 m n'ont pas de borne P25.

## 3. $\varepsilon$ en régime et temps de convergence

- **Convergence**
  - RLS : dès le 1er nœud poussé, $\lvert\varepsilon\rvert\le\sigma_\varepsilon$.
  - $g$ = 0,5 : il faut 4 à 5 nœuds (3–4 min). C'est conforme aux traces : $\hat\delta$ = 0,008–0,010 au 1er échantillon, puis 0,016–0,020 quatre nœuds plus tard.
- **Écart-type en régime** :
  $$\sigma_\varepsilon\approx\sqrt{\sigma_{e_u}^2/\bar a^2+\sigma_w^2\,g/(2-g)}\approx\sqrt{(7{,}4)^2+(2{,}5)^2}\cdot10^{-4}\approx8\cdot10^{-4}.$$
  Ce terme est **dominé par le biais d'accéléromètre résiduel** : ni le gain ni la durée ne le réduisent.
- **Ordre de grandeur utile** :
  - $\sigma_\varepsilon\approx0{,}08$ % ≪ $\delta_{\max}\approx0{,}6$ % ≪ $\beta_0$ = 3 % ;
  - en Δv sur l'arc saturé (≈ 31 nœuds, $\int\bar a\,dt\approx240$ m/s) : $1\sigma$ ≈ 0,19 m/s.

## 4. Corrélation avec le biais accéléromètre de l'EKF : y a-t-il double comptage ?

**Corrélation.** On a $\varepsilon\approx e_u/\bar a+$ bruit filtré, d'où $\operatorname{corr}(\varepsilon,\,e_u)\approx0{,}95$ ($7{,}4/7{,}8$). Les deux erreurs sont presque la même variable aléatoire.

**Conséquence : pas de double comptage dans la boucle**, à condition que $\hat\delta$ ne serve *qu'au guidage*. Avec la commande compensée $u/(1-\hat\delta)$ :
- l'accélération **vraie** vaut $(1-\varepsilon)u$ ;
- l'accélération **mécanisée par l'EKF** vaut $a_{\text{mes}}-\hat b=(1-\varepsilon)u+(b_a-\hat b)+\eta_a\approx u+e_\perp+\eta_a-\eta_{a,\parallel}^{\text{filtré}}$, où $e_\perp$ est la composante de $b_a-\hat b$ orthogonale à $u$.
  - L'estimé suit donc le plan **le long de $u$**. La dérive en boucle ouverte estimé − plan perd sa composante $e_u$.
  - L'écart vrai − estimé a pour accélération $-(b_a-\hat b)-\eta_a$ : **c'est exactement celle de la configuration A**. Les innovations, les corrections de Kalman et l'erreur de navigation finale sont donc statistiquement inchangées.
- **Il ne faut donc pas ajouter $\sigma_\varepsilon$ en quadrature aux sauts de navigation $\Sigma_j$ de P25** pour la partie biais : ce serait la compter deux fois.
  - Seuls s'ajoutent, comme sauts « nouveaux », le **transitoire** $(\delta-\hat\delta_k)$ avant convergence et la petite partie blanche, indépendante dans le code : flux `RD` séparé, l. 209 du diff.
  - [VÉRIFIÉ : algèbre ci-dessus, sur les équations du code l. 56-65 et 293 ; SUPPOSÉ : linéarité, $\lVert u\rVert$ connu]
- **Seul vrai risque de double comptage** : réinjecter $\hat\delta$ dans l'EKF, c'est-à-dire mécaniser avec $(1-\hat\delta)u_{\text{cmd}}$ au lieu de $a_{\text{mes}}$ ($d_{\text{imu}}=0$), ou ajouter un état δ à l'EKF à côté de $b_a$.
  - La composante de $b_a$ le long de $u$ et δ sont alors **non séparables** quand $u$ garde une direction fixe, ce qui est le cas sur l'arc saturé.
  - Il faut l'éviter : garder `dimu=1`, et garder $\hat\delta$ hors de l'EKF.
- **Remarque de modélisation** : dans le code, le bruit $\eta_a$ de l'observation de $\hat\delta$ est tiré d'un flux indépendant de celui de l'EKF. En réalité c'est le même capteur.
  - Avec le même bruit, la partie blanche de $\varepsilon$ serait elle aussi absorbée comme ci-dessus.
  - Le code est donc **légèrement pessimiste** sur ce point, ce qui est sans conséquence.
