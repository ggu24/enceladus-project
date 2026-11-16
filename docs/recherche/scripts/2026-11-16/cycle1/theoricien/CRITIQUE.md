# Critique croisée du Théoricien (16 nov. 2026, cycle 1)

Dossier : `T/` = `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/theoricien/`. J'ai lancé un MC court (12 tirages, `nice`, `T/VBR70.jsonl`) et 5 SCvx nominaux (`T/floor_cost.py`). Les commandes sont ajoutées dans `T/CMDS.txt`.

Sigles : CC = contrainte de chance ; MC = Monte-Carlo ; SCvx = programmation convexe séquentielle ; SHMPC = MPC à horizon décroissant.

## (a) $h_{\min}$ = 0,87 m et 3,25 m : mécanisme, et le plancher en CC est-il la bonne réponse ?

**Le Reviewer a déjà corrigé son affirmation 8** (`reviewer/CRITIQUE.md` §0). Le $h_{\min}$ bas ne vient pas de l'erreur verticale de navigation : $|e_z|$ ≤ 6,9 m à la porte. Il vient de $\nu_{36/38}>10^{-3}$, dans 5 cas sur 6. **Verdict : vérifié sur mes traces.**

| fichier | $h_{\min}$ médian, graines avec $\nu_{36}>10^{-3}$ | graines sans |
|---|---|---|
| V1t | 27,4 m (n = 8) | 46,6 m |
| VB | 24,2 m (n = 2) | 48,8 m |

[VÉRIFIÉ : script sur `T/V1t.jsonl` et `T/VB.jsonl`]

**Mécanisme.** Il comporte trois éléments.

1. **Le plancher de 40 m n'agit qu'aux nœuds intérieurs $j<k<N$** (`mc_term_TR.py:67`), et il n'est **pas actif** dans le nominal. Le nominal passe à 119,9 m au nœud 39, puis à la porte de 50 m au nœud 40. En montant le plancher de 40 à 52, 65 puis 80 m, les ergols de freinage restent à 216,434 kg (le plancher reste inactif jusqu'au moins 80 m). [VÉRIFIÉ : `T/floor_cost.txt`]
2. **Le creux se produit entre le nœud 38 et la porte**, pendant 90 s d'exécution en boucle ouverte d'un plan qui contient une commande virtuelle $\nu\neq0$. L'état vrai suit la dynamique sans $\nu$. Il arrive donc à la porte « estimée de 50 m » avec un défaut vertical et une vitesse de descente que la loi verticale ne rattrape pas. [SUPPOSÉ : cohérent avec $t_{\text{term}}\approx h_{\min}$/(1 m/s) chez le Reviewer ; la trajectoire continue n'a pas été tracée]
3. **Le plancher est imposé sur la trajectoire planifiée**, et pas seulement sur l'estimé. Sa violation vient de l'écart entre le plan et sa réalisation, qui vaut $\nu$, et pas de l'écart entre l'estimé et le vrai.

**Un plancher en CC resserré par $\sigma_z$ n'est donc pas la bonne réponse.** Il est convexe : pour un saut gaussien indépendant de la décision, $P(h_k\ge h_f)\ge1-\varepsilon$ équivaut à la contrainte linéaire $\bar g_k^\top x_k\ge h_f+\Phi^{-1}(1-\varepsilon)\,\sigma_{z,k}$. Il est gratuit : $\sigma_z$ ≈ 1 m + 1 % $h$ donne une marge d'environ 12 m à 440 m pour $\varepsilon$ = 1 %, soit 0 kg puisque le plancher est inactif jusqu'au moins 80 m. Mais il est inutile, pour trois raisons :
- il porte sur des nœuds où l'on est déjà 80 m au-dessus ;
- il ne contraint pas la fin de trajectoire, entre le nœud 39 et la porte ;
- il ne traite pas la cause, qui est $\nu$.

**Les bonnes réponses**, dans l'ordre :
- **rendre $\nu=0$ aux nœuds 36 et 38.** $\beta^\star$ le fait : $h_{\min}$ minimal de 17,97 → 23,9 m sur les graines 0–39, et la graine 98 du Reviewer passe de 3,25 → 20,7 m ;
- **imposer le plancher et la porte sur la trajectoire continue**, par points intermédiaires, jusqu'à l'instant de la porte ;
- **critère de succès avec une marge** $h_{\min}$ > 10 m, comme le propose le Reviewer.

Le pendant « robuste » correct du plancher est l'hypothèse (iii) du lemme : marge ≥ $\lVert\delta r\rVert_\infty+T\lVert\delta v\rVert_\infty+\mu T^2/2$. Au nœud 36, avec les $q_{95}$ (41 m, 0,12 m/s, $T$ = 180 s), cela fait environ 63 m. Le nominal a cette marge aux nœuds 37–39 (≥ 80 m au-dessus du plancher), mais pas jusqu'à la porte.

**Utilité 5/5** : P25 devient un mode de sûreté et plus seulement un problème de précision. C'est le meilleur argument du papier.

## (b) Formule 1-D de la Veille B : $\beta(h)=(1-1/N_0)\Delta h/h$

**Vérification de la dérivation** [VÉRIFIÉ : algèbre]. On écrit l'arrêt à décélération constante, en 1-D vertical, avec $g$ et la masse constants :
- planifié avec réserve : $v^2=2\,((1-\beta)N_0-1)\,g\,h$ ;
- à poussée maximale après la correction : $v^2=2\,(N_0-1)\,g\,(h-\Delta h)$.

En égalant les deux, on obtient $\beta N_0h=(N_0-1)\Delta h$, d'où $\beta=(1-1/N_0)\Delta h/h$. **Correct.**

Deux remarques :
- C'est une condition **nécessaire** en 1-D (énergie), et elle est suffisante si l'on laisse libre l'instant d'arrêt.
- Avec $N_0=\rho/g_E$ = 1,57, le coefficient vaut 0,36 et non 0,32. La valeur 0,32 correspond à $N_0$ = 1,47, le T/W à l'allumage, pour m = 3000 kg.

**Comparaison**, avec $\Delta h$ = $q_{95}$ de $\lVert\delta r\rVert_\infty$ (modèle KF, `T/alloc_eps0.05_eN0_B0.03_j28.json`) :

| nœud | $h$ | Veille B : sans boîte / boîte 30 m | lemme, terme position : sans boîte / boîte 30 m | lemme, terme vitesse | $\beta^\star$ libéré |
|---|---|---|---|---|---|
| 28 | 2732 m | 0,75 / 0,35 % | 1,26 / 0,60 % | 1,67 % | 0,69 % |
| 32 | 1463 m | 1,17 / 0,43 % | 2,00 / 0,74 % | 1,72 % | 0,71 % |
| 36 | 440 m | 3,36 / 0,90 % | 5,83 / 1,55 % | 2,33 % | 0,79 % |
| 38 | 120 m | 6,65 / 0 % | 11,5 / 0 % | 2,47 % | 0,81 % |

**Lecture.**
- Sur le terme position, **le lemme est 1,7 fois plus conservateur que la formule 1-D**, constamment. Ce facteur vient de la correction à deux paliers à durée fixe, du $\sqrt3$ et de $(1+\gamma_T)$.
- Mais avec la boîte, **c'est le terme vitesse qui domine** : sa part médiane vaut 1,00 au nœud 36. La formule de la Veille B l'ignore. Son équivalent $\Delta h_{eq}=v\,\delta v/a_{net}$ (affirmation 17 de la Veille B) le réintroduit, sans être chiffré par nœud.
- La forme en $1/h$ est **confirmée** par le lemme et par l'allocation optimale : $\beta^\star$ libère davantage vers la fin.
- Avec la boîte, la formule 1-D au nœud 36 (0,90 %) est proche de la libération de $\beta^\star$ (0,79 %). C'est une coïncidence partielle, puisque $\beta^\star$ est fixé par le budget de 3 %.

**Utilité 4/5** : c'est une borne analytique simple pour le papier, à présenter comme borne inférieure 1-D. **Objection** : elle ne couvre ni la vitesse ni les 3 axes, et ce sont eux qui dominent en fin d'horizon.

## (c) Schitz 2026 : un ensemble terminal par atteignabilité arrière peut-il remplacer la boîte ?

**Sur le principe : oui, et c'est la bonne formulation.** L'ensemble terminal est l'ensemble des états d'où le contrôleur de toucher (« atterrir où l'on est », $k_p$ = 0) pose avec $r_h$ < 100 m, $|v_z|$ ≤ 1,5 m/s et $v_h$ ≤ 0,5 m/s.
- Cet ensemble est **anisotrope** : large en position horizontale (≈ 100 m − dérive − marge de carte), mais étroit en hauteur, parce que la porte doit rester au-dessus du sol avec la marge de $h_{\min}$.
- Il tolère une vitesse résiduelle, que la boucle verticale et l'amortissement de $v_h$ absorbent.
- Le lemme se généralise directement : on remplace la condition « résidu dans la boîte » par « résidu dans $\mathcal X_T$ ».

**Gain mesuré en tenant compte de la tolérance en vitesse.** La boîte actuelle tolère déjà $|v|\le$ 0,5 m/s par axe, ce que le lemme ignorait. J'ajoute donc l'option « aucune correction » : $(1+\gamma_T)(\lVert\delta r\rVert_\infty+T\lVert\delta v\rVert_\infty)\le\tilde w_r$ et $\lVert\delta v\rVert_\infty\le w_v$.

| fichier | couverture (prédits faisables / faisables observés) | faux positifs |
|---|---|---|
| V1t | 11/392 → **55/392** | 0 |
| VB | 52/398 → **84/398** | 0 |

[VÉRIFIÉ : `T/cover.py`, boîte réelle $w_r$ = 30 m, $w_v$ = 0,5 m/s] C'est un **gain gratuit et valide** du lemme, mesuré sur les traces.

**Le test d'un ensemble plus large réfute ma prédiction.** Avec $w_r$ = 70 m, le lemme généralisé « prédisait faisables » 7 des 8 replanifications infaisables au nœud 36. MC court, boîte de 70 m (`br=0.070`), graines 0, 8, 14, 15, 21, 26, 30, 32, 1, 2, 3, 4 [VÉRIFIÉ : `T/VBR70.jsonl`] :
- **$\nu_{36}$ reste > 10⁻³ pour 7 graines sur 8** (2,0e-3 à 4,2e-3). Le lemme généralisé est donc **faux** pour ces cas. Ce que l'option « aucune correction » néglige est soit la trust region (ii), soit le défaut de linéarisation de la référence. Le lemme suppose que $\bar x$ vérifie exactement la dynamique linéarisée, ce qui n'est pas vrai après l'exécution en boucle ouverte avec poussée tenue. [SUPPOSÉ : cause non isolée]
- **Une boîte isotrope de 70 m est dangereuse** : elle laisse la porte descendre jusqu'à 70 m sous la consigne verticale.
  - graine 26 : $h_{\min}$ = −0,9 m, **échec**, 241,6 kg ;
  - graine 21 : $h_{\min}$ = 0,6 m ;
  - graine 14 : 18,8 → 10,3 m.
- Les écarts $r_h$ ne changent presque pas ; les ergols restent dans ±1,6 kg, hors la graine 26 en échec.

**Verdict.**
- L'ensemble de Schitz est la bonne formulation, à condition de **le construire anisotrope** (vertical serré, horizontal large) et de l'obtenir par atteignabilité de la loi verticale réelle.
- Il ne rend pas à lui seul les nœuds 36 et 38 faisables. L'infaisabilité résiduelle n'est **pas** la boîte.
- **Le lemme a un trou à combler : le défaut dynamique de la référence.** Il faut ajouter un terme $\lVert\bar x_{k+1}-A_k\bar x_k-B_k\bar u_k-c_k\rVert$ dans la condition. C'est le résultat le plus important de cette critique pour P25.
- **Utilité 4/5. Objection principale** : Schitz suppose l'état connu ; la porte doit en plus absorber le saut d'estimé.

## Autres rapports (verdict, utilité 1–5, objection principale)

| affirmation | verdict | utilité | objection |
|---|---|---|---|
| Reviewer : V1 + carte 73/80 au vrai, 80/80 carte | vérifié par sa sortie (pas refait) | 5 | Le critère au site vrai mesure la carte, pas le guidage : publier les deux |
| Reviewer : prédiction 93,0 % ($1-e^{-100^2/(2\cdot40^2)}$ = 0,956 pour le biais seul) | vérifié (calcul refait de tête : $e^{-3{,}125}$ = 0,044) | 4 | — |
| Reviewer : L1 ≈ miroir de L2 (Δv 6,50 contre 6,58 m/s) | plausible | 4 | Juste : P3 et Butterfly sont indispensables pour parler des « 4 orbites » |
| Reviewer §6 P25-5 : « la boîte, non le lemme, porte la faisabilité » | **en partie faux** | 4 | La boîte de 70 m ne rend pas faisable le nœud 36 (MC ci-dessus) ; la réserve libérée y suffit (8 → 2) |
| Veille A : Schitz, Doodeman, « même mode d'échec » | plausible (non relu) | 4 | Doodeman perd la faisabilité hors de $\mathcal W$ : c'est notre saut gaussien non borné |
| Veille B : plan de Hanson (≥ 77/80 pour Wilson ≥ 88 %) | vérifié (Wilson 77/80 donne une borne basse ≈ 0,896) | 5 | — |
| Veille B, affirmation 15 : vitesse au contact 2,06 m/s pour 40 m | plausible en 1-D, non observé | 3 | Dans V1, l'effet se traduit en perte de $h_{\min}$, pas en vitesse au contact (Reviewer) |
| Terrain : HAKUTO-R M1 (mesure rejetée), ispace M2 (correction trop tardive) | plausible (sources de presse et communiqué) | 5 | M2 ne devient un vrai cas P25 que si la poussée est connue (Terrain, affirmation 4) |
| Terrain : IM-1/IM-2, « pas de correction » plutôt que « correction tardive » | plausible (lu par extraits) | 4 | Bon contrepoids : P25 n'est pas le mode d'échec dominant observé en vol |
