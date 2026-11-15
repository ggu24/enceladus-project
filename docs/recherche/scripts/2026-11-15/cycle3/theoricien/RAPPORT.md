# Rapport du Théoricien, cycle 3 (nuit du 15 nov. 2026, approfondissement de P25)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/theoricien/`. Repo intact. Aucun MC lourd : seulement des post-traitements des traces du Reviewer et des calculs de covariance, en quelques secondes CPU.

## (1) Résumé en 5 lignes

1. **L1.** Le lemme est rédigé (`lemme_P25.md`) : énoncé, hypothèses (i)–(iii), preuve par construction sur deux paliers, marge corrigée $\mu_j=(\beta_{j'}-\beta_j)\rho$, facteur de Grönwall $(1+\gamma_T)$. Une seule étape reste à l'état d'esquisse : la constante exacte du facteur de gravité.
2. **L2, test décisif.** Avec porte dure (E_orb, 819 replanifications), il n'y a **aucun cas « prédit faisable et observé infaisable »** (0/5 en variante B, 0/335 en variante A). En revanche, la forme « boîte » du cycle 2 est **fausse** : R1 donne 4 contre-exemples, R1B en donne 17. On ne peut pas soustraire $w_v$ à $\delta v$, car un résidu de vitesse dérive de $T\epsilon_v$ en position. Avec la forme corrigée, il reste **1 contre-exemple sur 360** (graine 15, nœud 36, $\nu$ = 1,35·10⁻³, à la limite), attribuable au décalage de la référence dans la boîte ($e_N$, non tracé).
3. Le lemme est **très conservateur** : il ne garantit que 5 des 739 replanifications observées faisables. Il explique bien les échecs, mais ne prédit pas la faisabilité.
4. **L3, version probabiliste.** Avec la covariance des sauts d'un filtre de Kalman à 45 s (capteurs E_orb), et avec porte dure :
   - β décroissant donne $P$ ≥ 0,9 aux nœuds 12–20, mais **0,01 au nœud 36 et 0 au nœud 38** ;
   - β constant donne $P$ = 0 partout ;
   - β libéré au nœud 32 donne **0,96 au nœud 36** et 0 ailleurs.

   Avec la boîte (forme corrigée), le profil décroissant monte à 0,61 au nœud 36 et 0,10 au nœud 38 ; le profil libéré au nœud 32 donne 1,00 au nœud 36 et 0 au nœud 38.
5. **Choix du profil $\beta(t)$.** C'est un problème convexe, et même un programme linéaire contrainte par contrainte. Posé nœud par nœud, la contrainte de chance équivaut à une libération minimale linéaire, $r_j\ge\sqrt3\,q_j(1-\varepsilon)/\rho$. Posée conjointement, elle est log-concave par Prékopa. Pour garantir chaque nœud à 95 % avec porte dure, il faudrait $\beta_0$ ≈ 12,5 % (15,8 % à 99 %), dont 2,9 % + 5,9 % aux seuls nœuds 36 et 38. **La porte dure en fin d'horizon est donc intenable par la seule réserve ; la boîte, ou la suppression de la replanification au nœud 38, est nécessaire.**

## (2) Affirmations numérotées

A1. L'énoncé, les hypothèses et la preuve sont dans `lemme_P25.md`. La vérification algébrique des paliers donne $\Delta v(T)=0$ et $\Delta r(T)=0$ pour $a_1=-4\delta r/T^2-3\delta v/T$ et $a_2=4\delta r/T^2+\delta v/T$. [VÉRIFIÉ : calcul, refait au cycle 2 et ici] L'étape de Grönwall (constante exacte) est [SUPPOSÉ : esquisse].

A2. Correction de la forme « boîte » du cycle 2. La condition correcte est $4(\lVert\delta r\rVert_\infty-\tilde w_r)_+/T^2+3\lVert\delta v\rVert_\infty/T\le\mu_j/(\sqrt3(1+\gamma_T))$ : il n'y a pas de terme en $(\cdot)_+$ sur $\delta v$, et $\tilde w_r=w_r-\lVert e_N^r\rVert_\infty$. [VÉRIFIÉ : argument de dérive, et L2, où l'ancienne forme donne 4 contre-exemples (R1) et 17 (R1B), la nouvelle 1 et 0]

A3. Méthode de L2 (`l2_test.py`, `l2_test_corr.py`). Pour chaque replanification tracée avec $j\ge8$ :
- $T=(40-j)\cdot45$ s ; $\mu_j=(\beta_{j'}-\beta_j)\,\rho$ avec $\rho$ = 0,178 m/s², ou 0 si β est constant ;
- $\lVert\delta r\rVert_\infty\le1000\cdot$`innov` m. C'est une **borne supérieure**, puisque `innov` = $\lVert S_x^{-1}\delta\rVert_\infty$ avec $S_x$ = 1 km pour la position ;
- $\lVert\delta v\rVert_\infty$ : variante A = 0 (optimiste), variante B = `err_v`, l'erreur d'estimé courante (proxy [SUPPOSÉ] : le saut de vitesse n'est pas tracé) ;
- observé infaisable si $\nu$ > 10⁻³. Le facteur $(1+\gamma_T)$ n'est pas appliqué, ce qui rend la prédiction légèrement optimiste.

Matrices (prédit faisable / observé infaisable) [VÉRIFIÉ : `l2_test.txt`, `l2_test_corr.txt`] :

| fichier | forme | prédit F & obs. F | **prédit F & obs. INF** | non garanti & obs. F | non garanti & obs. INF |
|---|---|---|---|---|---|
| E_orb (porte dure), variante A | – | 335 | **0** | 404 | 80 |
| E_orb (porte dure), variante B | – | 5 | **0** | 734 | 80 |
| R1 (boîte), ancienne forme | B | 314 | **4** | 38 | 4 |
| R1 (boîte), forme corrigée | B | 23 | **1** | 329 | 7 |
| R2 (boîte + repli), forme corrigée | B | 23 | **1** | 325 | 11 |
| R1B (β constant), ancienne forme | B | 62 | **17** | 89 | 12 |
| R1B (β constant), forme corrigée | B | 0 | **0** | 151 | 29 |

Le contre-exemple restant est la graine 15, nœud 36, saut ≤ 19 m, $\nu$ = 1,35·10⁻³. Il peut venir de $e_N\ne0$ : la porte molle laisse la référence ailleurs qu'au centre de la boîte. Il peut aussi venir de (ii) ou (iii), non tracés. [SUPPOSÉ]

A4. Méthode de L3 (`l3_prob.py` → `l3_prob.txt`). Le saut de replanification d'un filtre de Kalman linéaire vaut $\delta_j=\sum_{k\in(j',j]}\Phi(j,k)K_k\nu_k$, de covariance $\Sigma_j=\sum\Phi K S K^\top\Phi^\top$, la référence étant l'estimé précédent propagé avec la commande. Paramètres :
- capteurs « E_orb » : mesures aux nœuds (45 s), TRN dès 30 km avec $\sigma=\max(20\text{ m};0{,}5\%h)$, altimètre sous 20 km avec $\sigma$ = 1 m + 1 % $h$ ;
- a priori RF à $\tau$ = 0, sans coupure ; $q_a$ = 5·10⁻⁷ [SUPPOSÉ] ; hauteurs du nominal.

$P$ est estimé sur 2·10⁵ tirages gaussiens. Écarts-types de $\lVert\delta r\rVert_\infty$ : 120 m (nœud 8) → 9 m (nœud 36) → 5 m (nœud 38). [VÉRIFIÉ : sortie]

| $j$ | porte dure : décr. / const. / libéré au nœud 32 | boîte 30 m (corrigée) : décr. / const. / libéré au nœud 32 |
|---|---|---|
| 12 | 0,93 / 0 / 0 | 0,98 / 0 / 0 |
| 20 | 0,91 / 0 / 0 | 0,99 / 0 / 0 |
| 28 | 0,49 / 0 / 0 | 0,97 / 0 / 0 |
| 32 | 0,20 / 0 / 0 | 0,92 / 0 / 0 |
| 36 | **0,01** / 0 / **0,96** | 0,61 / 0 / **1,00** |
| 38 | **0** / 0 / **0** | 0,10 / 0 / **0** |

A5. **Prédiction pour le test en cours du Reviewer** (β = 3 % jusqu'au nœud 32, puis 0). Le nœud 36 devient garanti à ~100 %, mais le nœud 38 ne l'est plus du tout, car $\beta_{36}=\beta_{38}=0$. Il faut donc s'attendre à ce que les $\nu$ > 10⁻³ résiduels se concentrent au nœud 38. La boîte devra les absorber, sinon il faut supprimer cette replanification. [SUPPOSÉ : prédiction, à confronter à son MC]

A6. **Convexité du choix de $\beta(t)$.**
- **Variables** : les libérations $r_j=\beta_{j'}-\beta_j\ge0$ aux replanifications, donc $\beta_0=\beta_{40}+\sum_jr_j$.
- **Coût** : surcoût d'ergols $J(\beta)$. C'est la fonction de perturbation (valeur optimale) d'un programme convexe dont $\beta$ entre dans le second membre de la contrainte de poussée, $\sigma\le(1-\beta)\rho$. Elle est donc convexe en $\beta$ (fonction de perturbation d'un programme convexe ; résultat classique, Boyd & Vandenberghe §5.6.1).
- **Contrainte de chance nœud par nœud** : $P(g_j(\delta_j)\le r_j\rho/\sqrt3)\ge1-\varepsilon_j$. Comme $\delta_j$ ne dépend pas de $\beta$ (modèle linéaire, la réserve ne change pas la navigation), c'est $r_j\ge\sqrt3\,q_j(1-\varepsilon_j)/\rho$, avec $q_j$ le quantile de $g_j(\delta_j)$ : une contrainte **linéaire**, exacte.
- **Contrainte de chance conjointe** : $P(\forall j:\ g_j(\delta_j)\le r_j\rho/\sqrt3)\ge1-\varepsilon$. L'ensemble $\{(\delta,r): g_j(\delta_j)-r_j\rho/\sqrt3\le0\ \forall j\}$ est convexe, car $g_j$ est convexe en $\delta$ (somme de parties positives de normes). La densité gaussienne de $\delta$ est log-concave. Par le théorème de Prékopa, $r\mapsto P(\cdot)$ est log-concave, et $\log P\ge\log(1-\varepsilon)$ est une contrainte convexe.

[VÉRIFIÉ : raisonnement ; repose sur l'indépendance de $\delta$ vis-à-vis de $\beta$, vraie en linéaire, [SUPPOSÉ] au-delà] Le problème est donc **convexe**, et LP en Bonferroni. Libérations requises (porte dure) : `l3_prob.txt`, $\sum r_j$ = 12,5 % ($\varepsilon$ = 5 %) et 15,8 % ($\varepsilon$ = 1 %).

## (3) Résultats et pertinence

- **Section « guidage » du n° 1** : le lemme, la correction de la boîte, le test L2 et l'allocation convexe de la réserve forment un paragraphe théorique propre. Il explique P25 (réserve décroissante, porte dure) et le remède (boîte + libération ciblée). Pertinence Encelade **4/5** : T/W 1,47 et poussée maximale en fin de freinage, la marge est structurellement nulle.
- **Comme problème de recherche** : 2/5. L'outil (paliers, Prékopa) est classique ; l'apport est l'application et la mesure.

## (4) Ce qui n'a pas marché

- Les traces ne contiennent ni $\delta v$ ni $e_N$. L2 utilise donc une borne supérieure en position et un proxy en vitesse. La matrice n'est pas un test exact.
- Le lemme est trop conservateur pour *prédire* la faisabilité : seuls 5 cas sont garantis sur 739 faisables. Pour un critère utilisable en vol, il faudrait une version par axe, avec la rotation de poussée (cf. cycle 2, ~65 m latéraux au nœud 36).
- L3 suppose un filtre linéaire et des capteurs [SUPPOSÉ] ; le facteur $(1+\gamma_T)$ y est omis.

## (5) Livrables

- `lemme_P25.md` : le lemme rédigé.
- `l2_test.py` → `l2_test.txt` (ancienne forme), `l2_test_corr.py` → `l2_test_corr.txt` (forme corrigée).
- `l3_prob.py` → `l3_prob.txt` : probabilités et libérations requises.
- `nominal.pkl`, `P0_tau0_cut0.npy` : copies des entrées.

## (6) Papiers inaccessibles

Aucun papier ouvert. Prékopa (théorème de log-concavité) et Boyd & Vandenberghe (§5.6) sont cités de mémoire. [SUPPOSÉ : à référencer précisément]

## (7) Questions pour Aug

1. Faut-il garder la replanification au nœud 38 ? Le lemme et L3 la donnent infaisable dans presque tous les profils. La supprimer, ou la remplacer par la phase verticale, coûte peu.
2. Faut-il mettre l'allocation convexe de $\beta(t)$ (LP de libérations) dans le papier, avec un MC qui la valide ? C'est le seul « résultat méthodologique » propre que P25 offre.
3. Faut-il demander au Reviewer de tracer $\delta v$ et $e_N$ pour un L2 exact ?

## (8) Terrain : actus

Sans objet.
