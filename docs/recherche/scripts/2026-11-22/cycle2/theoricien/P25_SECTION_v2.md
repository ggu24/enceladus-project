# Sous-section P25 du papier, v2 (Théoricien, nuit du 22 nov. 2026, cycle 2)

Cette version remplace `cycle1/theoricien/P25_SECTION_v1.md`. Elle intègre les critiques du cycle 1. Le brouillon est en français ; les phrases destinées au papier sont en anglais quand elles doivent coller au gabarit.

Sigles : RTI (Real-Time Iteration), SCvx (programmation convexe séquentielle), EKF (filtre de Kalman étendu), IMU (centrale inertielle), TRN (navigation relative au terrain), MC (Monte Carlo), CP (Clopper–Pearson), CC (contraintes de chance), JGCD (*Journal of Guidance, Control, and Dynamics*).

## Changements par rapport à la v1

1. **Vocabulaire.** La règle 2 du gabarit interdit « certified / certifié ». Dans le texte du papier, le « certificat » devient un **test de faisabilité suffisant** (*sufficient feasibility test*). Le mot « certificat » ne reste que dans les notes internes.
2. **Collision de noms.** Le gabarit appelle A‴ la chaîne A″ + `nurel` (`GABARIT_RESULTATS_v3.md` l. 9). La variante « borne produit $(1-\beta_k)(1-U_j)$ » de `LEMME_A3P.md` devient donc **BP** (borne produit). Elle ne s'appelle plus jamais A‴.
3. **Pénalité exacte.** La prop. N reçoit une hypothèse (Hλ) sur le poids de la commande virtuelle, écrite sous forme générique. La référence est à confirmer par la Veille.
4. **Jouet 1-D requalifié.** Le classement NL / NS / NG du jouet est **retiré** du papier.
   - Le régime discriminant, une erreur $E_0$ = 2 %, n'existe pas dans nos filets : l'erreur médiane est −0,67 % au nœud 16 (Expérimentateur, cycle 2, rapporté par le coordinateur ; je ne l'ai pas revérifié).
   - Au régime $E_0$ = 1 %, les quatre variantes réussissent 18/18 [VÉRIFIÉ : `cycle1/theoricien/scan_h0b_sortie.txt`].
   - Il ne reste qu'une illustration : la variante globale peut violer (C), la variante locale non.
5. **Ajouts.** Une phrase sur la latence de calcul, avec un tableau de facteurs ; le positionnement face à lishkova2024 et li2025throttle ; le mécanisme latéral du filet (`FILET_LATERAL.md`).
6. **97/100 devient 98/100** pour A″ sur les graines neuves.

## Notations (un symbole, un objet ; celles de la v1, plus deux)

| Objet | Symbole | Remplace |
|---|---|---|
| déficit relatif de poussée | $\delta$ | $\delta_T$ |
| saut d'estimé au nœud $j$ | $\delta x_j$ | $\delta$ du lemme v2 |
| horizon restant | $T_j$ | $T$ |
| fraction de $T_{\max}$ autorisée au nœud $k$ par le plan $j$ | $f_j(k)$ | $a_j$, `TF` |
| replanifications précédente et suivante | $j'$, $j^+$ | — |
| ensemble des nœuds de replanification | $\mathcal R$ | « replan » |
| seuil de `nurel` | $\bar\nu = 10^{-3}$ | — |
| poids de la commande virtuelle | $\lambda$ | — |
| **latence de calcul** | $L$ | nouveau |
| **multiplicateur optimal (dual) du sous-problème sans $\nu$** | $y_j^\star$ | nouveau ; distinct de l'innovation $\tilde y_i$ |
| variante borne produit | BP | « A‴ » de `LEMME_A3P.md` |

## Texte proposé

**Cadre.**
- Le freinage est discrétisé en $N=40$ nœuds de 45 s. Aux nœuds $j\in\mathcal R$, le guidage résout par RTI un sous-problème convexe $\mathcal P_j$ :
  - état initial estimé $\hat x_j$ ;
  - dynamique linéarisée autour du plan précédent ;
  - commande virtuelle $\nu$ pénalisée en $\ell_1$ par $\lambda$ ;
  - boîte terminale dure à la porte ;
  - borne d'autorité $\lVert u_k\rVert\le f_j(k)\,\bar a_k(1-(z_k-\bar z_k))$, avec $\bar a_k=T_{\max}e^{-\bar z_k}$.
- La réserve $\beta_j$ décroît : 3,0 % jusqu'au nœud 24, puis 2,31 / 1,60 / 0,81 / 0 % aux nœuds 28 / 32 / 36 / 38.
- Elle est allouée hors ligne sur le nominal L2, par un programme convexe à budget fixe (lemme v2, prop. 5).
- **La replanification est supposée instantanée** (voir le paragraphe Latence).

**Hypothèses.**
- (H1)–(H5) du lemme v2 (`lemme_P25_v2.md` l. 33–59) :
  - modèle linéarisé à gradient de gravité borné ;
  - référence dynamiquement cohérente ; sinon on remplace le saut par $\delta x_j^{\text{eff}}=\delta x_j+\sum_k\Phi(t_j,t_{k+1})D_k$ (prop. 3) ;
  - autorité de la référence sous la borne précédente ;
  - marges de boîte, de trust region et de plancher.
- (H6), pour la version probabiliste : saut gaussien, centré, exogène, $\delta x_j\sim\mathcal N(0,\Sigma_j)$, de loi indépendante de $\beta$.
- (Hδ) Commande compensée $u/(1-\hat\delta_j)$ et borne $f_j=\min(1-\beta_j,1-\hat\delta_j)$ (A″).
- (Hλ) **Pénalité exacte.** Si le sous-problème sans commande virtuelle ($\nu\equiv0$) est faisable, il admet un multiplicateur optimal $y_j^\star$ des contraintes de dynamique et de porte, et $\lambda>\lVert y_j^\star\rVert_\infty$.
  - Sous cette hypothèse, le minimum pénalisé a $\nu=0$ dès que le problème dur est faisable. C'est le résultat classique de pénalité exacte en $\ell_1$ ; référence à confirmer : Kerrigan & Maciejowski (2000), cherchée par la Veille [SUPPOSÉ].
  - Conséquence : $\nu>\bar\nu$ signale l'infaisabilité du problème dur, **à l'erreur de convergence de la RTI près** (au plus 3 itérations, l'erreur de linéarisation n'est pas bornée).

**Test de faisabilité (rappel ; démontré dans le lemme v2).**
- Posons $\mu_j=(f_j-f_{j'})\min_k\bar a_k$. Si
  $$m_j(\delta x_j)\,(1+\alpha\bar a_{\max}T_j)\le\mu_j,$$
  avec $m_j$ la correction minimale (programme convexe, convexe en $\delta x_j$), alors $\mathcal P_j$ est faisable sans commande virtuelle (lemme 1).
- La borne fermée $g_j\ge m_j$ (corollaire 2) se calcule à bord.
- Sous (H6), $P(\mathcal P_j\text{ faisable})\ge F_j(\mu_j)$, et l'allocation de $\beta$ est un programme convexe (prop. 4–5).
- Le test borne la correction par l'inégalité triangulaire, $\lVert\bar u+\Delta u\rVert\le\lVert\bar u\rVert+\lVert\Delta u\rVert$. Il est donc **exact pour une correction alignée sur la poussée et conservatif pour une correction orthogonale**, dont le coût réel est d'ordre $\lVert\Delta u\rVert^2/(2\lVert\bar u\rVert)$.

**Pourquoi une règle de recouvrement.**
- Avec (Hδ) et $\hat\delta_j<\beta_j$, la réserve sert deux fois : aux sauts de navigation, et au déficit qui n'est pas encore estimé.
- Un $\hat\delta$ sous-estimé crée un défaut d'exécution systématique. Ce n'est **pas** un saut exogène centré : (H6) tombe, et la prop. 4 ne couvre pas ce cas.
- Le lemme 1 déterministe le couvre à travers $\delta x^{\text{eff}}$ (prop. 3), mais seulement si $\mu_j$ suffit. Or $\mu_j$ est nul avant le nœud 28, et faible ensuite : au plus 0,81 % de $\bar a$ entre les nœuds 32 et 38.
- C'est le mode de panne d'A″ : 9 échecs sur 332 tirages du confirmatoire du 21, tous par le filet du nœud 38 [VÉRIFIÉ : journal du 21, cycle 3].
- Dans les filets, le défaut se manifeste par une vitesse latérale non résorbée en fin de freinage. Le cône de poussée la rend coûteuse quand la composante verticale sature (`FILET_LATERAL.md`).

**Règle de recouvrement (`nurel`, chaîne A‴).**
- Si $\nu>\bar\nu$ après les itérations RTI au nœud $j_r$, on remplace $f_{j_r}$ par $1-\hat\delta_{j_r}$ et on relance les itérations.
- Au plan suivant, la queue du plan de recouvrement est une référence admissible pour le test si
  $$\text{(C)}\qquad 1-\frac{\lVert u^{(r)}_k\rVert}{\bar a_k}\ \ge\ 1-f^{\text{A″}}_{j_r}\qquad\forall k\ge j_r^+ .$$
- **Prop. N** (`cycle1/theoricien/NUREL_LOCAL_Q95.md` §1). Libérer la réserve seulement sur $[j_r,j_r^+)$ rend (C) vraie par construction. Le test s'applique alors au nœud $j_r^+$ avec la même marge que sans déclenchement, sous trois conditions :
  - (H1)–(H5) ;
  - (Hλ), qui assure que le plan de recouvrement a $\nu=0$ quand il est faisable ;
  - $\hat\delta_{j_r^+}\le\max(\beta_{j_r},\hat\delta_{j_r})$.
- La règle testée en confirmatoire, globale, n'a pas cette propriété : (C) y est une condition à vérifier en ligne.

**Phrases de résultat.** Mot pour mot dans le gabarit ; on ne remplit que les crochets.
- Slot S1 (`GABARIT_RESULTATS_v3.md` l. 143) : « A second pre-registered Monte Carlo campaign assessed chain A‴, in which the thrust reserve of a replan is released when the convex subproblem needs virtual control, under a navigation-frame-fixed (stabilised-platform-like) 100 µg accelerometer bias and a thrust deficit stratified over [−2, +2] %. »
- ⟨CONF H1 acceptée⟩ (l. 148) : « [390−k_f] of 390 NRHO-L2 runs met the landing criterion (one-sided 90 % Clopper–Pearson lower bound [99.41/99.01] %), meeting the pre-registered 99 % target. »
- ⟨CONF H1 rejetée⟩ (l. 149) : « [n−k_f] of [n] NRHO-L2 runs met the criterion (lower bound [ ] %), below the pre-registered 99 % target. »
- ⟨CONF H2′⟩ et (j) : phrases de R.5 (l. 89–98), y compris « The reserve was released in [ ] of [n] L2 runs ([ ] releases); paired h_min difference (pairs without safety net): minimum [ ] m, 1st percentile [ ] m. »
- Règle 6, phrase obligatoire (en substance, à écrire en R.1) : `nurel` a été conçu **après** le confirmatoire antérieur (21 nov.), sur ses graines en échec, puis testé sur graines neuves (pré-pilote 40, pilote 60).
- Exploratoire, marqué *post hoc (exploratory)* : 100/100 sans filet sur ces graines neuves, contre 98/100 et 8 filets pour A″.
- **Hors gabarit, à marquer *post hoc (exploratory)*** : la prop. N et (C). Ce sont des énoncés théoriques, pas des résultats de campagne. Ils peuvent figurer dans la section Méthode sans marque, puisqu'ils ne s'appuient sur aucun chiffre de campagne.

**Latence (phrase pour le papier).**
> Replanning is modelled as instantaneous. With a computation latency $L$ and latency compensation (the subproblem is posed at the state predicted at $t_j+L$), the feasibility test of Lemma 1 holds with $T_j-L$ in place of $T_j$; the required correction grows by $(T_j/(T_j-L))^2$ in position and $T_j/(T_j-L)$ in velocity:

| $L$ | nœud 28 ($T_j$ = 540 s) | nœud 36 (180 s) | nœud 38 (90 s) |
|---|---|---|---|
| 23 s (pire projection vol, Ingénieur) | ×1,09 / ×1,04 | ×1,31 / ×1,15 | ×1,80 / ×1,34 |
| 45 s (un nœud) | ×1,19 / ×1,09 | ×1,78 / ×1,33 | ×4,0 / ×2,0 |

[VÉRIFIÉ : arithmétique, `cycle1/theoricien/CRITIQUE_CROISEE_T_C1.md`]
- La mise à l'échelle est exacte pour la partie double intégrateur de $g_j$. Le terme de gravité ($\gamma_T$) diminue quand l'horizon raccourcit.
- Temps mesuré au sol : médiane 0,28 s, maximum 0,95 s (Ingénieur, cycle 1, `TEMPS_CALCUL.txt`) [SUPPOSÉ : non relu par moi]. À ces latences, les facteurs sont ≤ 1,02.
- Sans compensation de latence, l'état de départ est faux d'environ $vL$ : le test ne s'applique pas.

**Positionnement (aucun mot interdit).**
- Carson (2008) : re-résolubilité par partition **fixe** de la commande et horizon qui se comprime (éq. 3.5, 5.9–5.10, lemme 5.1) [SUPPOSÉ : non lu en entier]. P25 utilise une partition **décroissante**, dimensionnée par la navigation, et évaluée par MC. Le mécanisme de la marge libérée vient de leung2023tdo (prop. 14, th. 15).
- quan2025prisoft : relaxation par priorité, bornée et décroissante, avec faisabilité récursive si le saut de la contrainte dure est borné (algo. 1, hyp. 9, th. 2) [VÉRIFIÉ par la Veille : lu en entier]. `nurel` en est l'instance pour la descente propulsée ; la borne sur le saut est ici le test de P25, **mesuré** (72,7–97,5 % des sauts des nœuds 28–38) et non supposé.
- lishkova2024 (CDC 2024) : faisabilité d'un divert lunaire avec probabilité $\ge\alpha$, par ensembles commandables stochastiques internes, sous incertitude de **l'état initial seulement**. L'incertitude de dynamique est renvoyée aux travaux futurs (§VII) [SUPPOSÉ : fiche de la Veille, non relu]. C'est l'analogue statique de la prop. 4. Il n'y a ni replanification après un saut d'estimé, ni déficit de poussée.
- li2025throttle (Aerospace 12(3):166) : replanification d'un lanceur réutilisable sous une panne de régulation **connue et diagnostiquée** (§1), avec une probabilité de faisabilité par ensemble commandable [SUPPOSÉ : fiche de la Veille]. Chez nous, le déficit n'est pas modélisé et il est estimé en ligne.
- Phrase EN :
  > Divert feasibility under navigation uncertainty has been assessed with stochastic controllable sets [lishkova2024], without thrust or dynamics uncertainty, and replanning under a throttling fault [li2025throttle] assumes the fault diagnosed. Here the thrust deficit is unmodelled and estimated online, and the reserve that absorbs navigation updates is released by priority when the convex subproblem needs virtual control [quan2025prisoft], within a decreasing reserve partition rather than a fixed one [carson2008thesis].

**Démontré, mesuré, ni l'un ni l'autre.**

| Énoncé | Statut |
|---|---|
| Test de faisabilité (lemme 1, cor. 2) ; version probabiliste sous (H6) ; allocation convexe | démontré (lemme v2) |
| Prop. N : variante locale et (C) par construction, sous (H1)–(H5), (Hλ), $\hat\delta_{j_r^+}\le\max(\beta_{j_r},\hat\delta_{j_r})$ | démontré ; (Hλ) à référencer |
| Défaut dû à $\hat\delta$ couvert par le lemme 1 via $\delta x^{\text{eff}}$, non couvert par la prop. 4 | démontré (lecture directe de (H6) et de la prop. 3) |
| Couverture du test sous A″ : 97,5 / 94,5 / 72,7 % des sauts des nœuds 28–38 à $\delta$ = 0 / 0,8 / 2 % | mesuré (30 graines, `ROADMAP.md` l. 32) |
| Fiabilité d'A‴ | ⟨CONF⟩ campagne pré-enregistrée |
| (C) dans la campagne | mesuré indirectement (redéclenchements, co-critère (j)) |
| Variante locale en MC | **non testée** |
| Latence non nulle, TRN tardive, biais strapdown, T/W ≠ 1,47 | **non testés** (`PORTEE_HYPOTHESES.md`) |

## Amendement v2.1 (03:45) — (Hλ) après Kerrigan & Maciejowski 2000 (lu en entier par la Veille, `cycle2/veille/NOUVEAUTE_v4.md` §2–3)

(Hλ) est remplacée par :

- **(Hλ′)** On fixe un ensemble borné $\Xi_j$ d'états initiaux et de références, qui contient le régime de quasi-saturation où `nurel` agit. Sur $\Xi_j$, le sous-problème dur ($\nu\equiv0$) vérifie une qualification de Slater quand il est faisable. Le poids vérifie $\lambda>\sup_{\Xi_j}\lVert y_j^\star\rVert_\infty$, où $\lVert\cdot\rVert_\infty$ est la norme duale de la pénalité $\ell_1$ du code [VÉRIFIÉ : `mc_term_TR.py` l. 130, `lam * cp.sum(cp.abs(nu))`, $\nu$ en unités réduites par $S_x$, $\lambda=10^3$].

Ce que donne Kerrigan & Maciejowski, Th. 1 :
- la solution pénalisée est la solution dure dès que celle-ci existe ;
- Th. 1 repris d'un manuel pour un QP linéaire ; transposition au SOCP par la dualité forte sous Slater [SUPPOSÉ : je n'ai pas lu le manuel cité, réf. [3]].

**Asymétrie importante, sans hypothèse.** Si le sous-problème dur est infaisable, tout minimiseur pénalisé a $\nu\neq0$, quel que soit $\lambda$. Une infaisabilité n'est donc jamais *manquée* par $\nu$, sauf si $0<\lVert\nu\rVert\le\bar\nu$ (seuil).

(Hλ′) ne sert qu'à exclure les **fausses alarmes** : $\nu>\bar\nu$ alors que le problème dur est faisable. Une fausse alarme libère la réserve inutilement. Sous NL, c'est sans conséquence pour le test des plans suivants (prop. N) ; sous NG, cela expose à (C).

Près de la limite d'autorité, le domaine faisable s'amincit et $\lVert y^\star\rVert$ peut croître sans borne (Kerrigan & Maciejowski §5) : (Hλ′) peut y échouer, dans le sens des fausses alarmes.

**Vérification proposée, sans simulation** : calculer $\lVert y^\star\rVert_\infty$ sur les plans `dumpcert` enregistrés (sous-problème dur résolu hors ligne) et comparer à $10^3$.
