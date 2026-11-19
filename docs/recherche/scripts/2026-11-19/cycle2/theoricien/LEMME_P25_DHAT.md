# P25 avec $\hat\delta$ — faisabilité des replanifications sous déficit de poussée estimé (Théoricien, cycle 2, 19 nov. 2026)

S'appuie sur `docs/recherche/scripts/2026-11-17/cycle1/theoricien/lemme_P25_v2.md` (cité « v2 », lemme 1, proposition 3, §4.4). Chiffres : `lemme_check.py` → `lemme_check.out`, `dim_dhat.py` → `dim_dhat.out` (exécutés ce cycle).

Sigles : EKF (filtre de Kalman étendu), RLS (moindres carrés récursifs), MC (Monte-Carlo).

**Nouveaux symboles** (à reporter dans ROADMAP) :
- $\hat\delta_k$ : estimé courant au nœud $k$ ;
- $\hat\delta_j^{\text{pl}}$ : valeur gelée dans le plan $j$ ;
- $\Delta\hat\delta_j:=\hat\delta^{\text{pl}}_j-\hat\delta^{\text{pl}}_{j'}$ ;
- $\tilde r_j$, $\tilde\mu_j$ : libération et marge effectives ;
- $e_u$ : erreur de biais projetée (DIM_DHAT) ;
- $\tilde\varepsilon_k$ : erreur « utile » ;
- $\bar m_j$ : correction minimale sans boîte.

$\varepsilon=\delta-\hat\delta$ et $\delta_{\max}$ sont pris comme dans la table du 19.

## 1. Cadre A′

- **Plan $j$** : c'est le sous-problème $\mathcal P_j$ de v2 (§1), où la borne de poussée devient
  $$\lVert u_k\rVert\le\sigma_k\le(1-\beta_j)(1-\hat\delta_j^{\text{pl}})\,\bar a_k\,(1-(z_k-\bar z_k)).$$
- **Exécution entre $t_j$ et la replanification suivante** :
  - commande moteur $u_k/(1-\hat\delta_k)$, plafonnée à $\bar a_k$ ;
  - accélération vraie $(1-\delta)\,u_k/(1-\hat\delta_k)$ ;
  - accéléromètre $a_{\text{mes}}=(1-\delta)u_k/(1-\hat\delta_k)+b_a+\eta_a$ ;
  - l'EKF mécanise $a_{\text{mes}}-\hat b$ (`dimu=1`).
- **Hypothèse (H7)** : δ est constant (ou lentement variable devant 45 s), et la commande compensée **n'est pas plafonnée** :
  $$(1-\beta_j)(1-\hat\delta^{\text{pl}}_j)\le1-\hat\delta_k\quad\text{pour }k\in[j,j+4).$$
  - (H7) est vraie dès que $\hat\delta_k-\hat\delta^{\text{pl}}_j\le\beta_j(1-\hat\delta^{\text{pl}}_j)$.
  - Au nœud 38 ($\beta_{38}=0$), elle exige $\hat\delta_k\le\hat\delta^{\text{pl}}_{38}$. **Recommandation : geler $\hat\delta$ à partir du nœud 38** ; (H7) est alors exacte.
  - [VÉRIFIÉ : algèbre ; sinon la saturation laisse un déficit de l'ordre de $\sigma_w g\,\bar a\cdot90$ s ≈ 3 mm/s]

## 2. Décomposition du saut (le point clé)

On pose $\tilde\varepsilon_k:=\delta-\hat\delta_k-e_u/\lVert u_k\rVert$. D'après DIM_DHAT §1, $\hat\delta_k=\delta-e_u/\lVert u\rVert-(\text{bruit blanc filtré})$, donc $\tilde\varepsilon_k$ = transitoire + bruit blanc filtré.

Au premier ordre en $\delta,\hat\delta$ :
- l'accélération mécanisée vaut $u_k+(b_a-\hat b)_\perp-\tilde\varepsilon_ku_k+\eta_a$ ;
- l'écart vrai − estimé a pour accélération $-(b_a-\hat b)-\eta_a$, **identique à la configuration A**.

**Lemme 0 (saut sous A′).** Sous (H1) de v2 et (H7), le saut $\delta x_j=\hat x_j-\bar x_j$ se décompose en
$$\delta x_j=\delta x_j^{\text{nav}}+\delta x_j^{\tilde\varepsilon},\qquad \delta x_j^{\tilde\varepsilon}=-\int_{t_{j'}}^{t_j}\Phi(t_j,s)\tilde B\,\tilde\varepsilon(s)\,u(s)\,ds .$$
- $\delta x_j^{\text{nav}}$ a la loi des sauts de la configuration A au même état : mêmes innovations, et même dérive en boucle ouverte, à la composante $e_u$ près, qui disparaît.
- **La partie biais de $\varepsilon$ ne crée aucun saut.**

*Preuve.* Il suffit de soustraire la dynamique de référence $\dot{\bar x}=f(\bar x)+\tilde Bu$ (plan $j'$) de celle de l'estimé entre deux mises à jour. On obtient $\dot{\Delta}=G\Delta-2[\omega\times]\Delta_v+\tilde B\big((b_a-\hat b)_\perp+\eta_a-\tilde\varepsilon u\big)$, puis on ajoute les corrections $K_i\tilde y_i$. Les innovations dépendent de l'écart vrai − estimé, dont la dynamique ne contient ni $\delta$ ni $\hat\delta$. ∎ [VÉRIFIÉ : algèbre sur `mc_final_vert2.py` l. 56-65 (diff) et 293 ; SUPPOSÉ : $\lVert u\rVert$ constant sur un nœud, termes en $\delta\varepsilon$ négligés]

**Grandeurs** :
- Avec $\lvert\tilde\varepsilon\rvert\le\bar\varepsilon$ sur $[t_{j'},t_j]$ ($\Delta_{jj'}=t_j-t_{j'}$), double intégrateur :
  $$\lVert\delta v^{\tilde\varepsilon}\rVert\le\bar\varepsilon\,\bar a\,\Delta_{jj'},\qquad\lVert\delta r^{\tilde\varepsilon}\rVert\le\tfrac12\bar\varepsilon\,\bar a\,\Delta_{jj'}^2 .$$
- En régime avec $g=0{,}5$, à $3\sigma$ : 0,014 m/s et 1,3 m sur 180 s, contre une boîte $w_v$ = 0,5 m/s et $w_r$ = 30 m (`mc_term_TR.py:73`). [VÉRIFIÉ : lemme_check.out]
- Pendant le transitoire (premiers nœuds poussés) : $\bar\varepsilon=\delta$.

## 3. Énoncé

**Lemme 1-δ̂ (certificat).** Sous (H1)–(H5) de v2 et (H7), avec la référence vérifiant $\lVert\bar u_k\rVert\le\bar\sigma_k\le(1-\beta_{j'})(1-\hat\delta^{\text{pl}}_{j'})\bar a_k$, on pose
$$\tilde r_j:=(1-\beta_j)(1-\hat\delta^{\text{pl}}_j)-(1-\beta_{j'})(1-\hat\delta^{\text{pl}}_{j'})=r_j\,(1-\hat\delta^{\text{pl}}_{j'})-(1-\beta_j)\,\Delta\hat\delta_j,\qquad\tilde\mu_j:=\tilde r_j\min_k\bar a_k .$$
Si
$$\big[m_j(\delta x_j^{\text{nav}})+\bar m_j(\delta x_j^{\tilde\varepsilon})\big]\,(1+\alpha\bar a_{\max}T_j)\le\tilde\mu_j,\qquad\bar m_j(\xi):=\lVert L_j^{-1}\Phi_j\xi\rVert_\star/T_j^2,$$
alors $\mathcal P_j$ est faisable sans commande virtuelle. On peut aussi écrire la condition plus fine $m_j(\delta x_j)(1+\alpha\bar a_{\max}T_j)\le\tilde\mu_j$.

*Preuve.*
- **(i) Sous-additivité.** Soit $(\alpha^a,d,e)$ optimal pour $m_j(\delta x^{\text{nav}})$, et $\alpha^b=-L_j^{-1}\Phi_j\xi^{\tilde\varepsilon}$, qui annule exactement l'écart terminal dû à $\delta x^{\tilde\varepsilon}$. Alors $(\alpha^a+\alpha^b,d,e)$ est admissible pour $m_j(\delta x_j)$, par linéarité de $\Phi_j\xi_0+L_j\alpha$. L'inégalité triangulaire donne $m_j(\delta x)\le m_j(\delta x^{\text{nav}})+\bar m_j(\delta x^{\tilde\varepsilon})$.
- **(ii)** On applique v2 §4.4 mot pour mot, en remplaçant la borne $(1-\beta)\bar a_k$ par $(1-\beta)(1-\hat\delta^{\text{pl}})\bar a_k$. L'étape 2 devient
  $$\lVert u_k\rVert\le(1-\beta_{j'})(1-\hat\delta^{\text{pl}}_{j'})\bar a_k+\lVert a\rVert\le(1-\beta_j)(1-\hat\delta^{\text{pl}}_j)\bar a_k(1-\alpha T\lVert a\rVert),$$
  vraie dès que $\lVert a\rVert(1+\alpha\bar a_{\max}T)\le\tilde r_j\bar a_k$. Les étapes 1, 3 et 4 sont inchangées.
- **(iii) Masse.** Le débit réel suit la commande, $\dot m=-\alpha\lVert u\rVert m/(1-\hat\delta)$. La masse vraie, connue de l'EKF (`xh[6] = xn_[6]`, l. 285), est donc **plus faible** que celle du plan, $\delta z<0$. Cela **élargit** la borne $(1-(z-\bar z))$ et ne retire rien à la faisabilité ; seul le budget d'ergols est affecté. On peut aussi planifier avec $\alpha/(1-\hat\delta^{\text{pl}}_j)$ pour que le coût prévu soit exact.

∎ [VÉRIFIÉ : algèbre ; SUPPOSÉ : comme v2, couplage de masse dans $A_k$ négligé]

### Corollaire A (régime : P25 inchangé)

Si $\hat\delta$ a convergé avant $t_{j'}$, alors :
- $\Delta\hat\delta_j$ est réduit à sa partie blanche, car le biais $e_u$ est constant et s'annule dans l'incrément ;
- $\delta x^{\tilde\varepsilon}$ est absorbé par la boîte (§2).

La condition devient
$$m_j(\delta x^{\text{nav}}_j)\,(1+\alpha\bar a_{\max}T_j)\le\big[r_j(1-\hat\delta^{\text{pl}}_{j'})-(1-\beta_j)\lvert\Delta\hat\delta_j\rvert\big]\min_k\bar a_k .$$
C'est le lemme 1 de v2 avec $\bar a\to(1-\hat\delta)\bar a$, et une **consommation de libération** $\lvert\Delta\hat\delta_j\rvert$.

Pour β* et un quantile à 99,7 % de $\lvert\Delta\hat\delta_j\rvert$ (lemme_check.out), aux nœuds 28–38 :

| filtre | quantile de $\lvert\Delta\hat\delta_j\rvert$ | part de $r_j$ consommée |
|---|---|---|
| $g$ = 0,5 | $1{,}0\cdot10^{-3}$ | 11–15 % |
| RLS, $g_{\min}$ = 0,3 | $6{,}7\cdot10^{-4}$ | 7–10 % |
| RLS, $g_{\min}$ = 0,1 | $2{,}5\cdot10^{-4}$ | 2–4 % |

[VÉRIFIÉ : lemme_check.out ; SUPPOSÉ : bruit blanc gaussien $\sigma_w=4{,}4\cdot10^{-4}$ par nœud, partie blanche indépendante de l'EKF comme dans le code]

### Corollaire B (transitoire : non certifié par β*)

Au premier plan $j_1$ après l'allumage, on a $\Delta\hat\delta_{j_1}\approx\delta$. Donc $\tilde r_{j_1}=r_{j_1}-(1-\beta)\delta<0$ dès que $r_{j_1}<\delta$.

Avec β*, $r_j=0$ pour $j\le24$ : le lemme **ne certifie aucun plan avant le nœud 28**. C'est déjà le cas sans δ pour les sauts de navigation, puisque $\mu_j=0$ pour $j\le24$ dans v2.

**Ce qui coûte, ce n'est pas le Δv du transitoire, c'est la marche de $\hat\delta^{\text{pl}}$.**
- Le déficit vrai pendant la convergence est faible : $\Delta V_\varepsilon=\bar a\Delta t\,\delta/g$ vaut 0,31 m/s ($g$ = 0,5) ou 0,15 m/s (RLS) à 2 %.
- Mais le plan $j_1$ doit replanifier **tout l'arc restant** avec une borne abaissée de $(1-\beta)\delta$ par rapport à la référence. En budget de Δv sur un arc saturé, la capacité planifiée perdue vaut
  $$(1-\beta)\,\delta\int_{t_{j_1}}^{t_N}\bar a\,dt\approx0{,}97\cdot0{,}02\cdot0{,}17\cdot1260\ \text{s}\approx4{,}2\ \text{m/s}\quad(j_1=12).$$
- Elle ne peut être absorbée que par le jeu du plan, c'est-à-dire par sa liberté de remodeler la trajectoire, non couverte par (H3).

**Conséquence importante (corrige ma CRITIQUE du cycle 1)** :
- Avec la borne $(1-\beta_j)(1-\hat\delta)$ et la commande compensée, la poussée **maximale exécutée** vaut $(1-\beta_j)(1-\hat\delta)\cdot\frac{1-\delta}{1-\hat\delta}\bar a=(1-\beta_j)(1-\delta)\bar a$. C'est **la même capacité que sans remède**.
- A′ est **exact** (exécuté = plan), mais il n'est **faisable** que si le plan peut se remodeler sous la borne réduite. Le déficit « mange » la réserve : la marge physique restante est $\beta_j-\delta$, pas $\beta_j$.
- Mon affirmation du cycle 1, « seule la planification avec $(1-\beta_j)(1-\hat\delta)T_{\max}$ est exacte », reste vraie, mais **elle omettait la faisabilité de la transition**.

**Données disponibles** :
- [VÉRIFIÉ : `cycle2/ingenieur/CHK_FEAS.txt`] Depuis l'état d'allumage, le plan reste faisable avec $(1-\beta)(1-\delta)T_{\max}$, pour $\delta\le3$ % ($\nu\sim10^{-11}$, +1,6 / +6,7 / +16,2 kg à 1 / 2 / 3 %). Il y a donc du jeu **tant que l'on peut encore remodeler les nœuds 0–8**.
- [VÉRIFIÉ : VERT_vii.jsonl, graine 1000, `trace`] Sans remède, le jeu absorbe ≈ 0,6 m/s au nœud 12 sans $\nu$ ($\nu_{12}=1{,}8\cdot10^{-11}$, $\nu_{16}=5{,}4\cdot10^{-4}$).
- L'Ingénieur a fait le même constat sur ses tirages R1 (AMENDEMENT 1 de son PLAN.txt).

**Condition nécessaire en budget pour A′ avec $\hat\delta_0=0$** (arc saturé, sans remodelage) :
$$(1-\beta)\,\delta\int_{t_{j_1}}^{t_N}\bar a\,dt\ \lesssim\ S_{j_1},$$
où $S_{j_1}$ est le jeu du plan au premier nœud de replanification après convergence ($\gtrsim$ 0,6 m/s empiriquement au nœud 12). Cela donne $\delta\lesssim0{,}3$ % sans remodelage.

Au-delà, la réussite de A′ dépend du remodelage possible après l'allumage : c'est **empirique**, et c'est le MC de l'Ingénieur qui en juge. [SUPPOSÉ : $S_{j_1}$ non mesuré directement]

**Remède certifié = proposition C**, avec $\hat\delta^{\text{pl}}_0=\delta_{\text{prior}}$ connu **avant les nœuds 0–8**. C'est exactement le cas R4′ de l'Ingénieur (`dh0=0.02`, calibration de la poussée pendant la désorbitation).

**Test a posteriori** (exploratoire, vu APRÈS le hachage de mes prévisions ; `split_r1.py` → `split_r1.out`, sur les 13 premiers tirages R1 de l'Ingénieur, A′ à δ = 2 %) :
- On sépare les tirages selon que $\hat\delta^{\text{pl}}_4>0$ ou non. $\hat\delta^{\text{pl}}_4>0$ signifie que la 1re poussée (nœuds 0–2) a déjà donné un estimé au plan $j=4$, de sorte que l'arc balistique peut encore être remodelé.

| groupe | n | réussis (champ `ok`) | filet | ν_max médian |
|---|---|---|---|---|
| $\hat\delta^{\text{pl}}_4>0$ | 6 | 5 | **0** | $8{,}7\cdot10^{-4}$ |
| $\hat\delta^{\text{pl}}_4=0$ | 7 | 4 | **7** | $6{,}0\cdot10^{-2}$ |

- C'est la signature prévue par le corollaire B : c'est la marche tardive de $\hat\delta^{\text{pl}}$ qui consomme la réserve, pas l'erreur $\varepsilon$.
- [VÉRIFIÉ : split_r1.out ; n petit, groupes non randomisés (ils dépendent de la poussée aux nœuds 0–2, propre à chaque graine)]

### Proposition C (transitoire certifié : $\hat\delta^{\text{pl}}$ non croissant)

Si la planification utilise un estimé **non croissant**
$$\hat\delta^{\text{pl}}_j:=\min\big(\hat\delta^{\text{pl}}_{j'},\ \hat\delta_j+\kappa\,\sigma_\varepsilon\big),\qquad\hat\delta^{\text{pl}}_0:=\delta_{\text{prior}}\ (\text{borne a priori du déficit}),$$
alors :
- $\Delta\hat\delta_j\le0$, donc $\tilde r_j\ge r_j(1-\hat\delta^{\text{pl}}_{j'})\ge0$ pour tout $j$ : la décroissance de $\hat\delta^{\text{pl}}$ est **elle-même une libération** ;
- tant que $\delta\le\hat\delta^{\text{pl}}_k$, la commande compensée par $\hat\delta^{\text{pl}}$ ne fournit jamais moins que le plan, et $\tilde\varepsilon\le0$ ;
- le lemme 1-δ̂ s'applique alors à toutes les replanifications où v2 s'appliquait.

*Preuve.* Immédiate à partir de la définition de $\tilde r_j$ et du lemme 1-δ̂. ∎

**Coût** : c'est exactement **ajouter $\delta_{\text{prior}}$ à $\beta_0$** et le libérer quand $\hat\delta$ a convergé, c'est-à-dire réallouer β* à budget plus grand. Le coût en ergols et la faisabilité du plan initial avec $\beta_0+\delta_{\text{prior}}\approx5$ % ne sont pas chiffrés. [SUPPOSÉ : non testé ; le plan nominal est saturé sur 9–39, donc un plan initial à 5 % pourrait exiger une poussée plus longue]

## 4. Faut-il réallouer β* (budget fixe $B_0$) ?

- **Partie biais de $\varepsilon$** (dominante : $\sigma\approx7{,}4\cdot10^{-4}$) : **non**. Elle ne crée pas de saut (lemme 0). L'ajouter à $\Sigma_j$ serait un double comptage avec le biais d'accéléromètre de l'EKF.
- **Partie blanche** : elle se paie par une consommation $\lvert\Delta\hat\delta_j\rvert$ à chaque libération. Dans la proposition 5 de v2, il suffit de remplacer $F_j(r)$ par
  $$P\big(m_j(\delta x^{\text{nav}})(1+\alpha\bar a T)\le(r-\lvert\Delta\hat\delta_j\rvert)\min\bar a\big).$$
  - C'est une convolution de $F_j$ par la loi de $\lvert\Delta\hat\delta_j\rvert$. La log-concavité est conservée si la loi de $\Delta\hat\delta_j$ est log-concave (gaussienne : oui ; théorème de Prékopa comme en v2 §4.5, sous les mêmes réserves de lecture).
  - En pratique, le déplacement vaut ≈ $10^{-3}$ par libération pour $g$ = 0,5, contre $r_j\approx7\cdot10^{-3}$. Le remède le moins cher n'est pas de réallouer mais de **baisser le gain après convergence** : RLS avec $g_{\min}$ = 0,1 donne 2–4 % de consommation.
- **Transitoire, terme dominant** : β* ne le couvre pas (corollaire B). La marche $\Delta\hat\delta\approx\delta$ coûte ≈ 4 m/s de capacité planifiée à δ = 2 %, contre ≈ 1,5 m/s de libération totale. **Aucune réallocation de β* à budget fixe 3 % ne peut couvrir δ = 2 % au-delà du remodelage.** Deux voies :
  - (a) connaître $\hat\delta$ avant ou pendant la 1re poussée (nœuds 0–2) et le mettre dans le plan $j=4$, voire dans un plan supplémentaire juste après la 1re poussée, pendant que l'arc balistique est remodelable ;
  - (b) la proposition C ($B_0\to B_0+\delta_{\text{prior}}$, libéré quand $\hat\delta$ converge).

## 5. Ce qui est démontré, et phrase pour le papier

**Démontré** (modèle linéarisé de v2, déterministe) :
- le lemme 0 ;
- le lemme 1-δ̂ ;
- les corollaires A et B ;
- la proposition C.

**Non démontré** :
- la faisabilité des plans antérieurs au nœud 28 (jeu du plan) ;
- l'effet du couplage $\delta\cdot\varepsilon$ au second ordre ;
- la version probabiliste avec dépendance des $\Delta\hat\delta_j$ consécutifs : ils partagent un estimé. La borne de Boole reste valable.

**Phrase proposée** : « Lorsque le déficit de poussée est estimé par l'accéléromètre et injecté dans la borne de planification $(1-\beta_j)(1-\hat\delta_j)T_{\max}$, avec une commande compensée non saturée, le certificat P25 s'applique à chaque replanification avec la libération effective $r_j(1-\hat\delta_{j'})-(1-\beta_j)\Delta\hat\delta_j$. L'erreur d'estimation due au biais résiduel d'accéléromètre n'engendre aucun saut supplémentaire ; le bruit de l'estimé consomme environ 10 % de chaque libération. En revanche, toute hausse de $\hat\delta$ après l'allumage est prélevée sur la réserve : le déficit consomme la marge β* une pour une. Le certificat ne couvre donc le déficit que si celui-ci est connu avant la phase où la trajectoire peut encore être remodelée, par exemple calibré pendant la désorbitation. »

Cette phrase est à conditionner au MC de l'Ingénieur (A′, δ = 2 %, 1000–1029).
