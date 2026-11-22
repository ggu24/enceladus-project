# `nurel` local, règle de retour, Q95 (TRN), limites du convexe et des CC (Théoricien, 22 nov., cycle 1)

Sigles : voir `P25_SECTION_v1.md`. Notations : celles de la table de `P25_SECTION_v1.md` ($f_j(k)$, $\delta x_j$, $T_j$, $j'$, $j^+$, $\mathcal R$, $k_\varepsilon$). Aucun tirage `mc_final_vert2.py` ; deux jouets (< 1 min CPU chacun, `nice -n 19`).

## 1. `nurel` local et règle de retour

### Trois variantes

Au nœud $j_r\in\mathcal R$, on a encore $\nu>\bar\nu$ après les itérations RTI, avec la borne A″ $f^{\text{A″}}_{j_r}=\min(1-\beta_{j_r},1-\hat\delta_{j_r})$. On note $W_r=\{j_r,\dots,j_r^+-1\}$ la fenêtre exécutée avant la replanification suivante.

| Variante | Borne du plan de recouvrement | Code |
|---|---|---|
| NG (`nurel` global, celle du confirmatoire) | $f(k)=1-\hat\delta_{j_r}$ pour tout $k\ge j_r$ | l. 407–416 |
| NL (local) | $1-\hat\delta_{j_r}$ sur $W_r$ ; $f^{\text{A″}}_{j_r}$ pour $k\ge j_r^+$ | `nurl_local.diff` (copie) |
| NS (local doux) | $1-\hat\delta_{j_r}$ partout, plus la pénalité $w_s\sum_{k\ge j_r^+}\big(\lVert u_k\rVert-f^{\text{A″}}_{j_r}\bar a_k\big)_+$, de priorité inférieure à $\nu$ ($w_s<\lambda$) | jouet seulement |

**Règle de retour.** Pour NL et NS, la réserve revient **dès le plan suivant**, $f_{j_r^+}=f^{\text{A″}}_{j_r^+}$, sans état à mémoriser. Pour NG, un retour immédiat est précisément ce qui viole (C). Une règle de retour sûre pour NG serait $\tilde\beta_{j}=\min\big(\beta_j,\ \min_{k\ge j}s_{j'}(k)\big)$ (on ne rend que ce que le plan précédent a laissé) ; elle rend aussi (C) vraie par construction, mais si le plan de recouvrement est en butée ($s\approx\hat\delta$), elle donne $\tilde\beta\approx0$ jusqu'à la fin, c'est-à-dire le cas $\beta\equiv0$ de `NUREL_P25.md` l. 22, rendu explicite. C'est pourquoi je propose NL ou NS plutôt qu'une règle de retour sur NG.

### Proposition N (démontrée)

*Hypothèses* : (H1)–(H5) de `lemme_P25_v2.md` aux nœuds $j_r$ et $j_r^+$ ; le plan de recouvrement NL est faisable avec $\nu=0$ (sinon (H2) est remplacée par les défauts $D_k$, prop. 3 du lemme v2) ; et
$$\text{(Hδ}^+\text{)}\qquad \hat\delta_{j_r^+}\ \le\ 1-f^{\text{A″}}_{j_r}=\max(\beta_{j_r},\hat\delta_{j_r}).$$

*Énoncé* : la queue du plan NL vérifie (C) par construction, et le certificat de P25 au nœud $j_r^+$ s'applique avec la marge $\mu_{j_r^+}=(f^{\text{A″}}_{j_r^+}-f^{\text{A″}}_{j_r})\min_k\bar a_k\ge0$, **la même que si `nurel` ne s'était pas déclenché**.

*Preuve.* Sur $k\ge j_r^+$, la contrainte du plan NL est $\lVert u_k\rVert\le f^{\text{A″}}_{j_r}\bar a_k(\cdots)$ : c'est (C). Comme $\beta_{j_r^+}\le\beta_{j_r}$ et par (Hδ⁺), $f^{\text{A″}}_{j_r^+}=\min(1-\beta_{j_r^+},1-\hat\delta_{j_r^+})\ge f^{\text{A″}}_{j_r}$. La queue décalée vérifie donc (H3) du lemme v2 avec $\mu_{j_r^+}\ge0$, et le lemme 1 s'applique tel quel. ∎

*Ce que ça veut dire.* (C) n'est pas « vraie » sans condition : elle se ramène exactement aux hypothèses de P25 sans `nurel`, plus (Hδ⁺). NL n'ajoute aucune hypothèse au certificat ; NG en ajoute une, (C), qui n'est pas vérifiée par construction.

*Limite (Hδ⁺).* Elle échoue si $\hat\delta$ remonte au-dessus de $\max(\beta_{j_r},\hat\delta_{j_r})$ entre deux plans. Avec $\delta\le2$ % et $\beta$ = 3 % jusqu'au nœud 24, cela ne peut arriver qu'à partir du nœud 28 ($\beta$ = 2,31 %) [VÉRIFIÉ : profil $\beta^\star$, `NUREL_P25.md` l. 6]. C'est le défaut d'A″ (« $\beta$ sert deux fois »), indépendant de `nurel`. Seul le minimum courant $U_j$ d'A‴ le supprime (`LEMME_A3P.md` §2, (ii)).

**Prix.**
- La couverture de P25 aux plans suivants est inchangée par rapport à A″, à état égal (prop. N).
- Le prix est la **capacité d'un déclenchement** : au plus $\beta_{j_r}\bar a\,\Delta t_r\approx$ 0,9 m/s de freinage en plus par fenêtre ($\Delta t_r$ = 180 s ; `NUREL_P25.md` l. 49). NG peut en théorie promettre $\beta\,\bar a\,T_j$ (≈ 5,4 m/s au nœud 16, $T_j$ = 1080 s), mais seulement en empruntant sur la queue, donc en violant (C).
- Comme NL se redéclenche à chaque replanification tant que $\nu>\bar\nu$, la réserve est utilisée sur tous les nœuds **exécutés** qui en ont besoin, jamais sur les nœuds **promis**. Le freinage manquant estimé au cycle 2 (≈ 0,8 m/s) est de l'ordre d'une fenêtre : NL est à la limite pour les pires cas et doit être piloté. [SUPPOSÉ : transposition du jouet et de l'ordre de grandeur]

### Jouet 1-D (`nurel_jouet.py`, `scan_h0b.py`, sortie `scan_h0b_sortie.txt`)

Freinage vertical, $N$ = 40 pas de 10 s, $T_{\max}/m$ = 0,167 m/s², $g_0$ = 0,113 m/s², $v_0$ = −15 m/s, $\beta^\star$ du code ramené à 40 nœuds, replanification aux nœuds de $\mathcal R$. $\hat\delta=\delta-E_0$ jusqu'au nœud 20 puis exact ; saut d'altitude estimée de $\Delta h$ au nœud 28 (TRN). Coût : ergols avec une préférence faible pour la poussée tardive, pour obtenir un plan en butée comme dans le code [SUPPOSÉ]. $h_0$ balayé de 2298 à 2390 m (la limite d'autorité à 0,97 $T_{\max}$ est 2296 m). Succès : $\lvert h_N\rvert<1$ m et $\lvert v_N\rvert<0{,}1$ m/s.

| Cas ($\delta$ = 2 %) | A″ | NG | NL | NS | (C) violée : NG / NL / NS |
|---|---|---|---|---|---|
| $E_0$ = 1 %, $\Delta h$ = 0 ou 10 m | 18/18 | 18/18 | 18/18 | 18/18 | 0 / 0 / 0 (pas de déclenchement avant le nœud 28) |
| $E_0$ = 2 %, $\Delta h$ = 0 | 1/9 | 7/9 | **9/9** | 9/9 | 9 / **0** / 6 tirages |
| $E_0$ = 2 %, $\Delta h$ = 10 m | 1/9 | 2/9 | 7/9 | **8/9** | 8 / **0** / 6 tirages |

[VÉRIFIÉ : comptage automatique de `scan_h0b_sortie.txt`]

- NL ne viole jamais (C), comme le dit la prop. N : le jouet vérifie le code de la proposition, pas sa portée.
- NG viole (C) dans 17 tirages sur 18 où il se déclenche tôt, et perd 9 tirages que NL réussit. Mon interprétation [SUPPOSÉ, non instrumentée] : NG place la réserve libérée sur la fin de la queue (poussée tardive moins chère), alors que la sous-estimation de $\hat\delta$ y prélève aussi. Il emprunte au futur. NL force à freiner **maintenant**.
- NS fait au moins aussi bien que NL (17/18 contre 16/18). Il viole (C) seulement quand la fenêtre ne suffit pas, et alors de façon minimale en $\ell_1$. C'est la structure par priorité de quan2025prisoft : porte avant réserve future.
- **Portée** : 1-D, $\hat\delta$ en marche, une seule forme de coût. Les taux ne se transposent pas. Le jouet montre seulement que la variante locale ne coûte pas forcément en recouvrement.

### Patch pour le cycle 2 (non lancé)

`nurl_local.diff` (49 lignes) a été appliqué sur des **copies** de `mc_term_TR.py` et `mc_final_vert2.py`, dans `patch/b/`. Il fait trois choses :
- il ajoute `TFV` (borne par nœud) au sous-problème `sub` ;
- il ajoute l'option `nurl=1`, qui libère la réserve sur $[j_r, j_r^+)$ et garde la borne A″ au-delà ;
- il remet `TFV` à `None` après le plan de recouvrement.

Avec `nurl=0` (défaut), `TFV` reste `None` et le code est identique. Les deux fichiers compilent [VÉRIFIÉ : `py_compile`]. **Non exécuté**, défaut non rejoué [SUPPOSÉ : à vérifier par rejeu champ par champ, comme au cycle 4]. NS demanderait en plus un terme de pénalité dans `sub`.

## 2. Q95 : la TRN dès 30 km, et le lemme 0″

**Ce que la TRN apporte, formellement.** Avec `dimu=1`, $\delta$ n'entre pas dans la dynamique d'erreur de navigation (lemme 0″, point 3). La TRN mesure la position, donc observe $\varepsilon_a$ par double intégration. $\delta$ ne se sépare du biais que par le canal poussée, $y_T=\delta\lVert u\rVert-\hat u^\top\varepsilon_a$. Dans le modèle du confirmatoire (biais fixe dans le site, aucun biais axial), on a donc :
$$\sigma_{\hat\delta}(j)\ \approx\ \frac{\sigma\big(\hat u_j^\top(b_s-\hat b_s)\mid\text{navigation}\big)}{\lVert u_j\rVert}.$$
La TRN agit **seulement** en réduisant l'erreur du biais projetée sur la poussée. Son efficacité est limitée par $\sigma_{\text{TRN}}(h)=\max(20\text{ m},\,0{,}005\,h)$ de la configuration C (`run_mc.sh:6` du 18 nov., `htrn=30 ptrn=0.005`), qui vaut 150 m à 30 km et 50 m à 10 km. Dans le modèle strapdown axial, $b_{v,\parallel}$ s'ajoute au numérateur ; la TRN l'observe aussi, car il entre dans $\varepsilon_a$.

**Jouet** (`q95_htrn.py`, dérivé de `obs6.py` du 21 : mêmes profils d'angle, de $\lVert u\rVert$ et de $h$, mêmes bruits, priors $b$ 100 µg et $\delta$ 1 %, profil en butée) [VÉRIFIÉ : `q95_htrn_sortie.txt`] :

| $h_{\text{TRN}}$ | (J) filtre conjoint optimal, $\sigma_{\hat\delta}$ au nœud 16 (8,2 km) | (S) estimé séparé (navigation seule, puis projection) | idem, strapdown axial (J) / (S) |
|---|---|---|---|
| 5 km (défaut du code) | 0,41 % | 0,49 % | 0,51 / 0,68 % |
| 10 km | 0,34 % | 0,37 % | 0,42 / 0,48 % |
| 30 km (configuration C) | **0,26 %** | **0,26 %** | 0,33 / 0,35 % |
| 30 km, TRN à 20 m sans terme en $h$ | 0,17 % | 0,18 % | — |

Avec un prior moteur à $h_{\text{TRN}}$ = 30 km, $\sigma_{\hat\delta}$ vaut 0,14 % si $\sigma_{\delta,0}$ = 0,16 % et 0,23 % si $\sigma_{\delta,0}$ = 0,5 %.

- **La TRN dès 30 km divise $\sigma_{\hat\delta}$ au nœud 16 par 1,6 à 1,9, sans l'annuler.** Le facteur limitant est la précision de la TRN en altitude (0,5 % de $h$), pas sa date de début.
- **Le $\hat\delta$ faux aux nœuds 8–16 avec la TRN active est cohérent avec le jouet.** Les filets ont des erreurs de −0,4 à −1,3 % (journal du 21, cycle 3, §4). Cela fait 1,5 à 5 $\sigma_{\hat\delta}$ du jouet à 30 km : des queues, compatibles avec 23 filets sur 332 tirages. Le RLS du code (gain plancher 0,3) moyenne en plus des erreurs de biais passées, plus grandes [SUPPOSÉ : non quantifié].
- **Les chiffres « avant la TRN » du lemme 0″ (0,46–0,62 % aux nœuds 12–24) supposaient $h_{\text{TRN}}$ = 5 km**, comme `obs6.py` l. 39. Pour la configuration C, il faut lire 0,37 / 0,26 / 0,13 % aux nœuds 12 / 16 / 24 (biais fixe dans le site) : **correction à reporter dans le lemme 0″ et dans Q95**.

**Faut-il un mini-pilote `htrn=5` pour le papier ?** Pas pour le confirmatoire v3, ni pour un papier dont la portée écrit « TRN active sous 30 km, $\sigma$ = max(20 m, 0,5 % h) ». Il en faut un si Tomohiro dit que la TRN d'ENCORE commence vers 5 km, et ce n'est alors pas seulement un mini-pilote :
- avec $h_{\text{TRN}}$ = 5 km, la TRN commence au nœud 25 ($h_{24}$ = 5,07 km). Son premier saut arrive donc juste quand $\beta^\star$ commence à se libérer (nœud 28) ;
- $\sigma_{\hat\delta}$ au nœud 16 est 1,6 fois plus grand, ce qui donnera plus de déclenchements de `nurel` avant la TRN : c'est le pire cas de `NUREL_P25.md` §1, exactement ;
- la loi des sauts $\delta x_j$, donc $\beta^\star$ et la couverture de P25 (97,5 / 94,5 / 72,7 %), changent. Il faudrait **réallouer $\beta^\star$** avant de piloter [SUPPOSÉ : $\beta^\star$ a été alloué avec la covariance de la configuration C ; à vérifier dans `bstar.json` et sa génération].

Ma recommandation : écrire la portée dans le papier. Ajouter un bras exploratoire de 20 tirages `htrn=5` (avec $\beta^\star$ inchangé, déclaré comme test de stress, prévisions hachées avant) seulement si la fenêtre de calcul le permet après le confirmatoire.

## 3. Pourquoi le convexe et les CC sont limités ici (une page)

- **Le conservatisme d'A‴ vient de la borne de l'union, pas du convexe.** A‴ protège *a priori* chaque replanification :
  - $k_\varepsilon=\Phi^{-1}(1-\varepsilon_{\text{risk}}/N_r)$ = 2,58 pour $\varepsilon_{\text{risk}}$ = 5 %, $N_r$ = 10 ;
  - cela retire $k_\varepsilon\sigma_{\hat\delta}$ = 0,4 à 1,4 % d'autorité avant la TRN, et 5,4 à 6 % au total à $\delta$ = 2 % [VÉRIFIÉ : `LEMME_A3P.md` §3, chiffres de `sig_dhat_sortie.txt`] ;
  - avec la TRN dès 30 km, le $\sigma_{\hat\delta}$ du §2 ramène le $k_\varepsilon\sigma$ du nœud 16 à ≈ 0,7 % avec un prior sur $\delta$ de 1 à 3 % (0,26 % × 2,58) [SUPPOSÉ : je combine le jouet du §2 et la formule d'A‴].
  - `nurel` ne paie que sur les trajectoires où $\nu>\bar\nu$ (20 graines sur 60 au pilote), d'où +0,03 kg mesuré. La raison de fond est que **l'événement redouté est rare et détectable en ligne** : $\nu>0$ est un détecteur exact d'infaisabilité du sous-problème convexe. Une marge a priori (CC, tube) paie pour toutes les réalisations ; une règle de détection et de recouvrement ne paie que pour celles qui en ont besoin, à condition qu'il reste de l'autorité au moment de la détection. C'est ce que (C) et la prop. N encadrent.
- **Ce que le convexe ne sait pas faire ici.**
  - (i) La contrainte exacte est $\lVert u\rVert/(1-\delta)\le T_{\max}$ avec $\delta$ et $b$ aléatoires et corrélés (+0,6 à +1,0, lemme 0″ et §2). C'est un produit non gaussien : une CC exacte n'est pas convexe, on la remplace par un quantile scalaire (A‴) ou une borne de Boole, toutes deux conservatrices.
  - (ii) La covariance de navigation **dépend du plan** : l'altitude au début de la TRN, et la modulation de $\lVert u\rVert$ qui rend $\delta$ observable (lemme 0″, rampe : 0,15 % contre 0,65 %). Le covariance steering à retour de sortie suppose une covariance d'estimation indépendante de la commande (ridderhof2020csof, après l'éq. 19 ; `LITTERATURE.md` l. 57). Optimiser l'observabilité de $\delta$ est un problème de commande duale, non convexe.
  - (iii) Ridderhof 2021 tire sa marge de manette de la covariance de commande, avec un état connu, sans filtre ni replanification (`LITTERATURE.md` l. 50). La re-résolubilité y est affirmée sans preuve. P25 donne cette preuve pour les sauts d'état, pas pour un paramètre mal estimé.
  - (iv) La faisabilité récursive d'un MPC à CC n'est en général que probabiliste. Celle de quan2025prisoft exige une borne sur le saut de la contrainte dure (hyp. 9), qui est ici le certificat de P25, mesuré à 72,7–97,5 % et non supposé.
- **Phrase pour le papier** : « A chance-constrained margin on the thrust deficit (our variant A‴) is convex but pays a union-bound premium of 0.4–1.4 % authority on every trajectory; the online release rule pays only when the convex subproblem detects infeasibility, at a measured cost of +0.03 kg. The two are complementary; we report the latter as an empirical rule. »
