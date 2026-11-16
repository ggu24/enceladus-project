# Rapport du Théoricien, 16 nov. 2026, cycle 1 (P25 : allocation convexe de $\beta(t)$, test exact du lemme)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/theoricien/`. Le repo n'a pas été modifié. Deux MC de 40 tirages ont été lancés l'un après l'autre, avec `nice`.

Sigles : MC = Monte-Carlo ; KF = filtre de Kalman (linéaire) ; EKF = filtre de Kalman étendu ; LP = programme linéaire ; TRN = navigation relative au terrain ; CC = contrainte de chance.

**Nouveaux symboles** (absents de ROADMAP.md) :
- $F_j(r)$ : probabilité que le lemme garantisse le nœud $j$ quand on libère la réserve $r$ ;
- $r_j=\beta_{j'}-\beta_j$ : libération de réserve au nœud $j$ (introduite hier dans `l3_prob.py`) ;
- $B_0$ : budget total de réserve, égal à $\beta_0$ ;
- $\lambda$ : multiplicateur de la contrainte de budget.

## (1) Résumé en 5 lignes

1. **Le programme convexe « dur » est infaisable.** Avec $\min\sum\beta$ et une contrainte de chance nœud par nœud au niveau 95 %, il faut libérer $\sum r_j$ = 37 % de la poussée (porte en boîte de 30 m). En gardant seulement les nœuds 28 à 38, il faut encore 11 %. Le budget de V1 est de 3 %.
2. **Allocation à budget fixe.** On garde le budget de V1 ($B_0$ = 3 %) et on maximise $\sum_j\log F_j(r_j)$, qui est concave par Prékopa, sur les nœuds 28 à 38. On obtient le profil $\beta^\star$ : réserve tenue à 3 % jusqu'au nœud 24, puis 2,31 / 1,60 / 0,81 / 0 % aux nœuds 28, 32, 36 et 38.
3. **MC apparié contre V1** (E_orb, graines 0–39) :
   - succès : 40/40 contre 40/40 (Wilson [0,912 ; 1]), McNemar p = 1 ;
   - $\nu>10^{-3}$ au nœud 36 : **8/40 → 2/40** (au niveau des nœuds : 6 discordants pour V1, 0 pour $\beta^\star$, p exact = 0,031) ;
   - ergols : +0,98 kg [+0,62 ; +1,34].

   C'est l'effet prédit avant le MC (`PREDICTION.txt`), mais il ne change pas le succès.
4. **Test exact du lemme** ($\delta r$, $\delta v$, $e_N^r$ tracés) : **0 cas « prédit faisable / observé infaisable »** sur 800 replanifications (V1 et $\beta^\star$). En revanche, le lemme garantit seulement 11/392 replanifications faisables pour V1 et 52/398 pour $\beta^\star$. La référence est toujours au centre de la boîte ($e_N^r=0$), ce qui invalide l'explication d'hier du contre-exemple.
5. **Les quantiles du KF linéaire reproduisent bien les sauts réels** : $q_{95}$ de $\lVert\delta r\rVert_\infty$ à 10–30 % près, sauf au nœud 38. Là, le saut de vitesse est **causé par la commande virtuelle du nœud 36** (les 8 graines concernées). Le saut n'est donc pas exogène, et l'hypothèse « $\delta$ indépendant de $\beta$ » de l'argument de convexité est fausse au nœud 38.

## (2) Affirmations numérotées

**A1. Reproduction de V1.** `mc_ekf.py` a été copié, avec deux ajouts : l'option `bprof` et la trace de $\delta$ et $e_N$. Avec un `nominal.pkl` régénéré par `mc_term_TR.nominal()`, il reproduit V1 du cycle 3 **à l'identique** sur 40/40 graines (mêmes `ok` et `fuel`). [VÉRIFIÉ : `python cmp.py .../cycle3/reviewer/V1.jsonl V1t.jsonl` donne 0 écart, Δergols = 0,000]

**A2. Modèle des sauts.** La covariance du saut $\delta_j$ est calculée par un KF linéaire à 9 états. Il reprend les paramètres exacts de `mc_ekf.py` en E_orb (`l4_alloc.py`, en-tête), y compris `Phi_Q` avec le gradient de gravité et le biais d'accéléromètre. Les termes croisés entre nœuds sont négligés. [SUPPOSÉ : approximation]

Validation contre les sauts réels (`l2_exact_V1t.txt`, colonnes q95, valeur réelle [KF]) :

| nœud | $\lVert\delta r\rVert_\infty$ réel [KF] | $\lVert\delta v\rVert_\infty$ réel [KF] |
|---|---|---|
| 12 | 155 [172] m | 0,36 [0,41] m/s |
| 28 | 48 [57] m | 0,16 [0,18] m/s |
| 36 | 36,4 [40,9] m | 0,110 [0,121] m/s |
| 38 | 27 [22] m | **0,33 [0,07] m/s** |

[VÉRIFIÉ : sortie de script]

**A3. Origine du saut au nœud 38.** Le grand $\delta v$ au nœud 38 vient du résidu de commande virtuelle au nœud 36 : le plan n'est pas dynamiquement réalisable, donc l'état propagé s'en écarte. Les 8 graines où $\nu_{36}>10^{-3}$ ont $\lVert\delta v_{38}\rVert_\infty$ entre 0,095 et 0,47 m/s, et aucune autre graine ne dépasse 0,1 m/s. [VÉRIFIÉ : listing graine par graine, graines 0, 8, 14, 15, 21, 26, 30, 32]

Conséquence : l'hypothèse « $\delta_j$ ne dépend pas de $\beta$ » (A6 d'hier) est fausse dès qu'un nœud précédent est infaisable. La convexité de l'allocation ne vaut que dans le régime où toutes les replanifications sont faisables. [VÉRIFIÉ : mécanisme ; portée générale SUPPOSÉ]

**A4. LP « dur ».** On résout $\min\sum\beta$ sous $\beta_{j'}-\beta_j\ge\sqrt3(1+\gamma_T)q_j(1-\varepsilon)/\rho$, $0\le\beta\le$ 15 %, boîte $w_r$ = 30 m, $\tilde w_r=w_r$. Le statut est **infaisable**. Les libérations requises au niveau 95 % valent 8,4 / 3,5 / 4,2 / 4,4 / 3,3 / 2,6 / 2,3 / 2,4 / 3,8 / 2,5 % aux nœuds 4 à 38, soit **37,4 %** au total. Ce total monte à 47,9 % à 99 % et à 62,2 % à 99,9 %. Sur les seuls nœuds 28 à 38, il faut 11,0 / 15,0 / 21,6 %, et 8,6 / 11,7 / 17,2 % sans le facteur $(1+\gamma_T)$. [VÉRIFIÉ : `l4_alloc.py`, `alloc_eps*_j28.json`]

**A5. Ordre de grandeur physique.** On a $\rho/g_E$ = 0,178 / 0,1135 = 1,57, avec $g_E=GM/R^2$, GM = 7,211·10⁹ m³/s² (`mc_ekf.py:24`) et R = 252,1 km. Une réserve initiale de 37 % laisse $(1-\beta)\rho$ ≈ 0,112 m/s² ≈ $g_E$ : le lander peut à peine tenir un vol stationnaire, il ne peut plus freiner. Une garantie à 95 % par le lemme est donc physiquement exclue, pas seulement coûteuse. [VÉRIFIÉ : calcul ; R = 252 100 m lu dans `M.model.R` (SEMpy)]

**A6. Allocation à budget fixe.** On résout $\max\sum_{j\ge j_{\min}}\log F_j(r_j)$ sous $\sum r_j\le B_0$ = 3 % et $r\ge0$.
- **Concavité.** $F_j(r)=P\big(g_j(\delta)\le r\rho/(\sqrt3(1+\gamma_T))\big)$ est log-concave en $r$ : l'ensemble $\{(\delta,s):g_j(\delta)\le s\}$ est convexe et la densité gaussienne est log-concave (théorème de Prékopa). [SUPPOSÉ : théorème cité de mémoire, voir (6)]
- **Résolution.** Bissection sur $\lambda$ et maximisation nœud par nœud sur une grille de pas 5·10⁻⁵, avec $F_j$ empirique (2·10⁵ tirages) et un plancher log à 10⁻⁷.
- **Variantes** :
  - $j_{\min}$ = 4 : le profil retrouvé est quasi uniforme, ≈ 0,3 % par nœud, c'est-à-dire **V1** ;
  - $j_{\min}$ = 12 : ≈ 0,37 % par nœud à partir du nœud 12 ;
  - $j_{\min}$ = 28 : $r$ = 0,69 / 0,71 / 0,79 / 0,81 % aux nœuds 28, 32, 36 et 38. **C'est ce profil qui a été testé.**
- **Garantie conjointe** (produit des $F_j$ sur les nœuds 28 à 38) : 3,4·10⁻³ pour $\beta^\star$ contre 2,7·10⁻⁸ pour V1.

[VÉRIFIÉ : `alloc_eps0.05_eN0_B0.03_j{4,12,28}.json`]

Le choix $j_{\min}$ = 28 est une décision de modélisation : c'est la zone où le lemme peut garantir quelque chose avec 3 % de réserve, et celle où apparaissent les $\nu>10^{-3}$ (cycles 2–3). Il n'est pas issu de l'optimisation.

**A7. MC apparié de $\beta^\star$ contre V1** (graines 0–39, options V1 du cycle 3, `CMDS.txt`). [VÉRIFIÉ : `cmp_V1_VB.txt`]

| | V1 | $\beta^\star$ |
|---|---|---|
| succès | 40/40, Wilson [0,912 ; 1,000] | 40/40, Wilson [0,912 ; 1,000] |
| écart au contact $r_h$, médiane / p95 / max | 13,8 / 37,8 / 46,2 m | 13,3 / 32,7 / 54,6 m |
| erreur à la porte, médiane | 17,9 m | 13,5 m |
| ergols, moyenne (max) | 220,58 kg (223,47) | 221,56 kg (227,29) |
| $\nu>10^{-3}$ par nœud | nœud 36 : 8 | nœud 36 : 2 (graines 14 et 26) |
| replis | 0 | 0 |

- **McNemar sur le succès** : 0 / 0 discordants, p = 1.
- **McNemar sur « $\nu_{36}>10^{-3}$ »** : V1 seul 6, $\beta^\star$ seul 0, p exact = $2\cdot0{,}5^6$ = 0,031.
- **Ergols** : $\beta^\star$ − V1 = +0,98 kg (écart-type 1,15), IC à 95 % [+0,62 ; +1,34].
- **Nœuds 4 à 24** : avec $\beta^\star$, $\max\nu$ = 6·10⁻⁴ < 10⁻³. Tenir la réserve à 3 % n'y a créé aucune infaisabilité.

**A8. Prédiction faite avant le MC** (`PREDICTION.txt`) : $\beta^\star$ réduit les $\nu>10^{-3}$ au nœud 36 et ne change pas le succès. Elle est **confirmée**. Le lemme ne prédisait rien sur le succès : V1 réussit déjà 40/40 avec $F_{36}$ ≈ 0,014. [VÉRIFIÉ : fichier horodaté avant `VB.jsonl` ; résultats d'A7]

**A9. Test exact du lemme** (`l2_exact.py`). Hier, $\lVert\delta r\rVert_\infty$ était remplacé par la borne 1000·innov et $\lVert\delta v\rVert$ par `err_v`. Ici :
- $\delta=(\delta r,\delta v)$ exacts dans le repère du site, et $e_N^r$ exact ;
- $\mu_j=(\beta_{j'}-\beta_j)\rho$ avec les $\beta$ réellement appliqués (tracés), $\rho$ = 0,178 m/s², $\tilde w_r$ = 30 m − $\lVert e_N^r\rVert_\infty$ ;
- infaisable observé si $\nu>10^{-3}$.

| fichier | facteur | prédit F & obs. F | **prédit F & obs. INF** | non garanti & obs. F | non garanti & obs. INF |
|---|---|---|---|---|---|
| V1t (400) | avec $(1+\gamma_T)$ | 11 | **0** | 381 | 8 |
| V1t (400) | sans | 59 | **0** | 333 | 8 |
| $\beta^\star$ (400) | avec $(1+\gamma_T)$ | 52 | **0** | 346 | 2 |
| $\beta^\star$ (400) | sans | 83 | **0** | 315 | 2 |

Rapport médian membre de gauche / membre de droite au nœud 36 : 3,8 pour V1, 1,3 pour $\beta^\star$. [VÉRIFIÉ : `l2_exact_V1t.txt`, `l2_exact_VB.txt`]

**A10. $e_N^r=0$ partout** : la médiane et le maximum de $\lVert e_N^r\rVert_\infty$ valent 0,0 m sur les 800 replanifications. La pénalité $\ell_1$ (`wg=0.1`) ramène la référence au centre de la boîte. L'hypothèse d'hier (« le contre-exemple de la graine 15 vient de $e_N\neq0$ ») est donc **réfutée pour V1**. Ce contre-exemple venait de R1 avec la borne approchée ; dans le test exact, la graine 15 au nœud 36 ($\nu$ = 1,35·10⁻³) est classée « non garantie », donc ce n'est plus un contre-exemple. La cause la plus probable du faux positif d'hier est la borne approchée sur $\delta v$. [VÉRIFIÉ : traces V1t ; la cause d'hier est SUPPOSÉE, R1 n'a pas été rejoué]

## (3) Résultats et pertinence pour Encelade

- **Allocation $\beta^\star$** : divise par 4 les replanifications infaisables au nœud 36, pour 1 kg d'ergols, sans gain de succès (déjà 40/40). C'est un résultat méthodologique propre (programme log-concave, prédiction pré-enregistrée confirmée), mais pas un gain opérationnel mesurable sur 40 graines. Pertinence **3/5**.
- **Test exact du lemme** : 0 faux « faisable » sur 800 replanifications, mais seulement 2,8 % (V1) à 13 % ($\beta^\star$) de couverture. Le lemme est fiable et très conservateur. Pertinence **3/5**.
- **$\delta$ endogène au nœud 38** (A3) : c'est le point qui limite toute garantie probabiliste par nœud, et c'est un argument pour supprimer ou remplacer la replanification au nœud 38. Pertinence **4/5**.
- **Pourquoi le convexe/CC est limité ici.**
  - **Conservatisme du lemme.** Il garantit 11 replanifications sur 392 faisables pour V1. Au nœud 36, il faudrait libérer 3,8 fois plus de réserve que V1 n'en libère, alors que le SCvx en trouve presque toujours une solution (32/40). La perte vient de trois sources : la correction identique sur les 3 axes (facteur $\sqrt3$), les deux paliers imposés au lieu d'une poussée réorientée, et le facteur de Grönwall $(1+\gamma_T)$, qui vaut 4,7 au nœud 4. Sans ce facteur, la couverture passe de 11 à 59.
  - **Quantiles et saut réel.** Le KF linéaire donne des quantiles corrects, à 10–30 % près, du nœud 4 au nœud 36 (A2). La faiblesse n'est donc pas la statistique, c'est la borne déterministe. Au nœud 38, en revanche, le saut est endogène (A3) : la CC nœud par nœud y est mal posée.
  - **Coût d'une garantie dure.** Pour des sauts gaussiens, une garantie à $\varepsilon\to0$ demande une réserve infinie. Même à 95 % par nœud, il faut 37 % de réserve au total, soit $(1-\beta)\rho\approx g_E$ (A4, A5). C'est physiquement exclu avec T/W ≈ 1,57. Une garantie dure ne peut venir que de sauts bornés (TRN tronqué, rejet d'innovation, porte à 3σ), ou d'un lemme moins conservateur (par axe, avec la rotation de poussée).

## (4) Ce qui n'a pas marché

- **Le LP « coût = Σβ » est infaisable**, ce qui oblige à passer au budget fixe. Le coût « ergols » via la fonction de perturbation n'a pas été évalué : il faudrait un SCvx par point de β, et le temps manquait. Seul le MC donne l'ergol (+0,98 kg).
- **Le premier glouton sur $\log F$ avec un plancher** a placé tout le budget au nœud 4 : $F_j$ est empirique et en escalier, et le plancher le rend plat. Il a été remplacé par la bissection sur $\lambda$.
- **$j_{\min}$ est un choix manuel.** Avec $j_{\min}$ = 4, l'optimum log-concave redonne quasiment V1. Ce n'est pas un défaut de V1, c'est que $F_j$ ≈ 0 partout où les nœuds précoces dominent.
- **Grönwall** : la constante exacte n'est toujours pas rédigée. $\gamma_T=e^{\omega T}-1$ reste une majoration grossière (4,7 au nœud 4).
- **Deuxième orbite et biais de carte de 40 m** : non traités, ils relèvent du rôle du Reviewer.

## (5) Livrables (dossier ci-dessus)

- `mc_ekf.py`, `mc_term_TR.py` : copies, avec `bprof=` et la trace de `dr`, `dv`, `eNr`, `eNv`, `beta`. `nominal.pkl` a été régénéré.
- `l4_alloc.py` : covariance des sauts, LP dur, allocation log-concave à budget. Sorties `alloc_*.json` et `bstar_*.json` ; `bstar.json` est le profil testé.
- `l2_exact.py` : test exact du lemme. Sorties `l2_exact_V1t.txt`, `l2_exact_VB.txt`.
- `cmp.py` : comparaison appariée (Wilson, McNemar exact, ergols, écart au contact, $\nu$ par nœud). Sortie `cmp_V1_VB.txt`.
- `V1t.jsonl` (V1 rejoué avec les traces exactes), `VB.jsonl` ($\beta^\star$), `PREDICTION.txt`, `CMDS.txt`, journaux `log_*.txt`.

## (6) Papiers inaccessibles

- **Boyd & Vandenberghe, *Convex Optimization*** : PDF bloqué par le proxy (403 sur stanford.edu et columbia.edu). L'affirmation « $p^\star(u,v)$ est convexe pour un problème convexe (§5.6.1) ; sensibilité globale par les multiplicateurs (§5.6.2) » reste **[SUPPOSÉ : de mémoire]**. Lien trouvé : https://www-leland.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf
- **Prékopa (1973), « On logarithmic concave measures and functions », Acta Sci. Math. (Szeged) 34, 335–343** : l'existence et le titre sont trouvés par recherche (https://core.ac.uk/download/147063895.pdf), mais le téléchargement est bloqué (403). Le contenu n'a pas été lu. La forme utilisée (log-concavité de $s\mapsto P(g(\delta)\le s)$ pour $g$ convexe et $\delta$ gaussien) reste **[SUPPOSÉ]**. Également cité de mémoire : Prékopa (1971), Acta Sci. Math. 32, 301–316.

## (7) Questions pour Aug

1. Faut-il **supprimer la replanification au nœud 38** ? Son saut est causé par l'infaisabilité au nœud 36 (A3), et $\beta^\star$ y garantit seulement 19 %.
2. Faut-il mettre $\beta^\star$ dans le papier comme « allocation log-concave à budget constant » ? L'effet mesuré porte sur $\nu$ (8 → 2, p = 0,031), pas sur le succès, et coûte 1 kg.
3. Faut-il investir dans un **lemme par axe avec rotation de poussée** pour sortir de la couverture de 3 à 13 % ? Ou accepter que le lemme serve d'explication et non de critère en vol ?
