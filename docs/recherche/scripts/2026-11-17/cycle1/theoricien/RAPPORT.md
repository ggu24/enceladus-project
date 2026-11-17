# Rapport du Théoricien, 17 nov. 2026, cycle 1 : sous-section P25 au niveau JGCD

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/theoricien/`. Le repo n'a pas été modifié. Seuls des calculs courts ont tourné (`nice -n 19`, moins de 1 min chacun).

Sigles : RTI (Real-Time Iteration), SCvx (programmation convexe séquentielle), EKF (filtre de Kalman étendu), L&K (Leung & Kolmanovsky 2023), SOCP (programme conique du second ordre).

## (1) Résumé

1. `lemme_P25_v2.md` est écrit, avec les hypothèses H1–H6 numérotées, dont **H2 : la référence vérifie la dynamique linéarisée**. Le résultat principal est un **certificat calculable** $m_j(\delta)$ : un SOCP à 6 variables, convexe en $\delta$, qui exploite la tolérance en position et en vitesse de la boîte. Il est accompagné d'une forme explicite (corollaire 2) avec une **preuve de Grönwall complète** : $\gamma_T=e^{2\chi_T}-1$, $\chi_T=\omega_G^2T^2+2nT$, qui inclut Coriolis. S'y ajoutent une version probabiliste (sauts = innovations de l'EKF, indépendantes entre nœuds) et l'allocation log-concave, avec le théorème de Prékopa énoncé et ses hypothèses vérifiées une à une.
2. **Trou du 16 confirmé dans le code.** La référence de la replanification $j$ est l'état de la solution convexe précédente (`xx.value`), pas une trajectoire propagée : H2 est fausse dès que $\nu_{j'}\ne0$. La proposition 3 transforme ces défauts en saut effectif $\delta^{\text{eff}}$, ce qui donne une forme analytique au saut endogène du nœud 38.
3. **La borne de Grönwall démontrée n'est utilisable qu'au nœud 38** ($14\gamma_T$ = 0,48 ; 1,43 au nœud 36). L'effet exact de la gravité et de Coriolis sur la correction reste faible : 0,5 % au nœud 36 et 3,8 % au nœud 28. L'ancien $(1+\gamma_T)$ = 1,19 n'était pas démontré et surestimait cet effet d'un facteur d'environ 40. Il faut donc publier le certificat exact.
4. **Comparaison avec L&K : non comparable.** Leur Th. 15 est **inapplicable** à notre coût en ergols, car sans coût d'état on a $\gamma=0$. Sur un cas jouet 1-D où il s'applique (coût LQ), il certifie **au plus 2,2 % des sauts par nœud**, même en libérant toute la marge admissible. Le lemme v2 en certifie 98 à 100 % avec 3 % de réserve.
5. **Notations.** Il y a des collisions réelles : $\delta$ (saut d'estimé et déficit de poussée du 12), $\rho_k$ (renommé $\bar a_k$), et les $\beta,\gamma,\lambda,\alpha,\nu,\Omega,\kappa$ de L&K. La liste des nouveaux symboles est au §8 du livrable.

## (2) Affirmations

**A1. H2 est violée par le code.** `sub` renvoie `xx.value`, c'est-à-dire l'état de la solution convexe (`mc_term_TR.py:86`). `mc_ekf.py:164` le reprend comme référence (`Xs = X.copy(); Xs[0] = xhj`). La dynamique de `sub` est affine, construite autour de cette référence, avec `cd` et `+ nu` (`mc_term_TR.py:62`). La référence a donc des défauts $D_k\neq0$ égaux au reste de linéarisation plus $\nu_{j'}$. [VÉRIFIÉ : lecture du code, fichiers de `2026-11-16/cycle4/{theoricien,reviewer}`]

**A2. Proposition 3.** Avec des défauts, le lemme reste vrai pour $\delta^{\text{eff}}=\delta+\sum_k\Phi(t_j,t_{k+1})D_k$. [VÉRIFIÉ : preuve, §4.5 du livrable]

L'explication de l'échec de la boîte de 70 m (défaut de vitesse qui dérive en position) reste [SUPPOSÉ] : les défauts ne sont pas tracés.

**A3. Grönwall.** On a $\lVert\Phi-\Phi^0\rVert_\star\le2(e^{2\chi_T}-1)$ et $\lVert(L^0)^{-1}\rVert_\star\le7$. La correction vraie existe si $14\gamma_T<1$, et sa norme est bornée explicitement (corollaire 2). [VÉRIFIÉ : preuve, §4.1–4.3]

Valeurs de $14\gamma_T$ par nœud : 2309 (nœud 4), 12,7 (28), 5,1 (32), 1,43 (36), 0,48 (38). [VÉRIFIÉ : `calc_p25.txt` (a)]

**A4. Effet exact de la gravité.** Dans un modèle à coefficients constants au sol (gradient $2GM/R^3$, marée et centrifuge $3n^2$, Coriolis $2n$), l'écart relatif entre la correction vraie et celle du double intégrateur vaut 0,346 / 0,209 / 0,038 / 0,017 / 0,0048 / 0,0022 aux nœuds 4, 12, 28, 32, 36 et 38. [VÉRIFIÉ : `calc_p25.txt` (b)]

La représentativité de ce modèle est [SUPPOSÉ] : l'orientation de $\vec\omega$ par rapport au repère local est approchée.

**A5. Tolérance en vitesse de la boîte.** Une construction centrée par axe donne la borne $g_j$. Elle n'est jamais moins bonne que la statistique du 15 : on retrouve celle-ci quand $w_v=0$ (preuve, §4.2).

Le $m_j$ exact (SOCP) vaut :
- **0,50 × $g_j$ en médiane** (0 cas sur 300 où $g_j<m_j$) ;
- **0,30 × la statistique du 15 en médiane**, sur 300 sauts 3-D tirés à $T$ = 180 s.

[VÉRIFIÉ : `check_g.txt`]

**A6. Convexité.** $m_j$ est convexe, par minimisation partielle d'une fonction conjointement convexe [SUPPOSÉ : Boyd & Vandenberghe §3.2.5 cité de mémoire, le livre n'a pas été relu]. En revanche, $g_j$ centré **n'est pas convexe** : le test du point milieu échoue sur 4077 paires sur 20 000. [VÉRIFIÉ : `check_g.txt` (3)]

L'argument de Prékopa doit donc porter sur $m_j$, ou sur la statistique du 15, mais pas sur $g_j$.

**A7. Prékopa.** Énoncé utilisé : « si $p$ est log-concave sur $\mathbb R^{m+n}$, sa marginale est log-concave » (Saumard & Wellner 2014, arXiv:1404.5886, Th. 3.3, §3.1.3, qui l'attribue à Prékopa 1973). [VÉRIFIÉ : énoncé lu ; revue lue seulement aux §2–3.1.3, pas en entier]

Les hypothèses sont vérifiées pour $p(r,\delta)=\mathbf 1_{[0,B_0]}(r)\mathbf 1_{\{m_j(\delta)\le cr\}}\varphi_\Sigma(\delta)$ :
- ensemble convexe ;
- densité gaussienne log-concave ;
- produit log-concave ;
- intégrabilité, assurée par la troncature $[0,B_0]$.

Elles tombent au nœud 38 quand $\nu_{36}\ne0$ : le saut y est endogène, donc dépend de $\beta$ (proposition 3).

**A8. Version probabiliste.** Dans le modèle linéaire-gaussien, $\delta_j=\sum_{i\in(j',j]}\Phi K_i\tilde y_i$. Les fenêtres d'innovations sont disjointes, donc les sauts de deux nœuds sont indépendants, et $\prod_jF_j$ minore la probabilité que toutes les replanifications soient faisables. Cela suppose que les marges de la référence ne dépendent pas des sauts passés [SUPPOSÉ ; $e_N^r=0$ observé le 16]. Sinon, la borne de Boole s'applique.

**A9. L&K, applicabilité.** Leur Th. 15 exige $\beta_k\in(0,(N-k)\gamma]$, avec $\gamma=\alpha\lambda^P_{\min}(Q)$ et $Q\succ0$ (Hyp. 3). Il s'appuie aussi sur le Lemme 5 ($\sqrt V$ lipschitzienne, coût quadratique). Notre coût, $-100\,\Delta z+\lambda\lVert\nu\rVert_1+J_g$ (`mc_term_TR.py:81`), n'a pas de coût d'état : $\gamma=0$, et le théorème est vide. [VÉRIFIÉ : PDF, §3–5 ; code]

**A10. L&K, sens de variation.** En 1-D, pour une descente optimale en ergols, $V=\sqrt{\bar a/(\bar a-g_E)}\sqrt{v^2+2g_Eh}$. La valeur décroît quand le véhicule se révèle plus bas, c'est-à-dire dans la direction dangereuse : une marge sur $V$ ne mesure pas la distance à l'infaisabilité. [VÉRIFIÉ : algèbre, §7a]

**A11. Cas jouet 1-D, budget 3 %, nœuds 28 / 32 / 36 / 38** [VÉRIFIÉ : `calc_p25.txt` (c), (c′)]. Sauts : $\sigma$ du KF du 16, nœud 32 interpolé [SUPPOSÉ].

| méthode | libérations | $F_j$ |
|---|---|---|
| lemme v2 ($g_j$) | 0,84 / 0,96 / 1,14 / 0 % | 0,997 / 0,995 / 0,984 / 0,998 |
| statistique du 15 | 0,53 / 0,62 / 0,90 / 0,95 % | 0,97 / 0,95 / 0,92 / 0,91 |
| L&K (4 jeux $Q,R,\lambda$) | toute la marge $(N-j)\gamma$ libérée au seul nœud $j$ | $P_{\max}$ ≤ 0,022 ; 0 pour $\lambda=10^3$ |

Pour L&K, la tolérance plafonne à 0,11–0,13 fois la médiane de $\lVert w\rVert_W$.

## (3) Résultats et pertinence pour Encelade

| résultat | pertinence |
|---|---|
| Certificat $m_j$ exact, convexe, avec tolérance $w_v$ : un QP 6×6 par replanification, utilisable en vol comme indicateur, et 2 à 3 fois moins conservateur que la statistique du 15 | 4/5 |
| Trou H2 et proposition 3 : explique le saut endogène du nœud 38 et suggère un correctif simple, **re-propager la référence** ($\bar x$ = trajectoire non linéaire sous $\bar u$) avant chaque replanification, ce qui met $D=0$ par construction | 4/5 |
| Grönwall démontré, mais seulement au nœud 38 ; l'effet réel de la gravité est inférieur à 4 % sur les nœuds 28–38 | 3/5 |
| L&K inapplicable et non comparable : un paragraphe du papier, pas une expérience | 3/5 |

## (4) Ce qui n'a pas marché, ou n'a pas été fait

- **La constante de Grönwall est grossière** (facteur 100 environ). Je n'ai pas trouvé en temps limité de borne lisible plus fine. La voie propre est le certificat exact, calculé avec les $A_k,B_k$ du code.
- **Le test exact du 16 n'a pas été rejoué avec $m_j$** (`l2_exact.py` sur les traces V1t et VB). Ce serait la validation 3-D de A5, faisable en moins de 2 min sur les traces existantes, mais je n'ai pas le dossier du 16 sous la main (scratch d'une autre session).
- **Les défauts $D_k$ ne sont pas tracés** dans le MC : A2 n'est donc pas chiffrée.
- **La borne 1-D $\beta(h)$ n'a pas été comparée numériquement** : l'altitude nominale aux nœuds 28–38 n'a pas été relue.
- **Le couplage masse–dynamique dans $A_k$** est négligé (hypothèse SUPPOSÉ annoncée dans le livrable).

## (5) Livrables (dans ce dossier)

- `lemme_P25_v2.md` : la sous-section, avec énoncés, preuves, positionnement par rapport à L&K, comparaison et notations.
- `calc_p25.py`, `calc_p25.txt` : constantes de Grönwall, facteur exact, cas jouet (lemme contre L&K).
- `check_g.py`, `check_g.txt` : $m_j$ exact contre $g_j$, contre la statistique du 15, et test de convexité.
- `pdf/` : texte extrait de L&K (lecture seulement) ; `sw/` : revue de Saumard & Wellner (arXiv).

## (6) Papiers inaccessibles

- **Prékopa (1973), Acta Sci. Math. (Szeged) 34, 335–343** : non relu (403 le 16). Son énoncé a été vérifié dans la source secondaire, Saumard & Wellner 2014, Th. 3.3. À citer avec les deux références.
- **Boyd & Vandenberghe, *Convex Optimization*, §3.2.5** (minimisation partielle) : non relu (403 le 16 sur stanford.edu). Le résultat est standard ; il reste [SUPPOSÉ].

## (7) Questions pour Aug

1. **Re-propager la référence avant chaque replanification**, pour avoir H2 vraie et $D=0$ ? Ce serait un changement de code de quelques lignes (`one_step_TG` sur $\bar u$), qui supprime le saut endogène du nœud 38 par construction. À tester dans un MC post-confirmatoire (pas dans le PREREG de cette nuit).
2. Dans le papier, faut-il faire du **certificat exact $m_j$** le lemme principal, et reléguer la forme fermée de Grönwall au rang de remarque ? C'est ma recommandation.
3. Faut-il **refaire l'allocation $\beta^\star$ avec $m_j$** ? Les exigences seraient environ divisées par 2 : le budget de 3 % garantirait davantage, ou un budget plus petit suffirait, ce qui économise des ergols.
4. Faut-il **renommer le saut $\delta$** ($\delta x_j$) dans le papier, pour éviter la collision avec le déficit de poussée $\delta$ du 12 nov. ?

Faits tirés de la mémoire : aucun (la mémoire n'a pas été consultée).
