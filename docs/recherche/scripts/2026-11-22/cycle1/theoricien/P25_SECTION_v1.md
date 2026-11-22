# Sous-section P25 du papier, v1 (Théoricien, nuit du 22 nov. 2026, cycle 1)

Brouillon en français, à traduire pour l'IAC. Il est écrit pour rester vrai **quel que soit le résultat du confirmatoire v3** : les phrases qui en dépendent sont marquées ⟨CONF⟩ et ont deux formes.

Sigles : RTI (Real-Time Iteration, une itération convexe par replanification), SCvx (programmation convexe séquentielle), EKF (filtre de Kalman étendu), IMU (centrale inertielle), TRN (Terrain-Relative Navigation, navigation par le relief), MC (Monte Carlo), CP (intervalle de Clopper-Pearson), CC (contraintes de chance).

## Notations de la sous-section (un symbole, un objet)

Les notations de `docs/maree-saturne-modele-dynamique.md` font foi. Pour les collisions de la table de `ROADMAP.md`, voici ce que j'ai retenu dans ce texte :

| Objet | Symbole ici | Écrit ailleurs | Pourquoi |
|---|---|---|---|
| déficit relatif de poussée (poussée réelle $=(1-\delta)\times$ commandée) | $\delta$ | $\delta_T$ (19 nov.) | on garde le symbole du 12 nov. |
| saut d'estimé à la replanification $j$, $\hat x_j-\bar x_j$ | $\delta x_j$ | $\delta$ dans `lemme_P25_v2.md` l. 31 | sinon collision avec le déficit |
| horizon restant $t_N-t_j$ | $T_j$ | $T$ (lemme v2) | $T$ est la poussée |
| fraction de $T_{\max}$ autorisée au nœud $k$ par le plan $j$ | $f_j(k)$ | $a_j$ (`NUREL_P25.md` l. 12), TF (code) | $a$ est la distance Saturne–Encelade |
| quantile de la borne de confiance d'A‴ | $k_\varepsilon$ | $k$ (`LEMME_A3P.md`) | $k$ est le facteur de marée de la note et l'indice de nœud |
| indice de nœud | $k$ | — | seul usage de $k$ dans le texte |
| ensemble des nœuds de replanification $\{4,8,\dots,36,38\}$ | $\mathcal R$ | « replan » (code l. 329) | $J$ est réservé (impulsion / coût) et n'apparaît pas |
| replanifications précédente et suivante de $j$ | $j'$, $j^+$ | $j-4$, $j+4$ | gère le nœud 38 |
| poids de la commande virtuelle | $\lambda$ | — | aucun autre $\lambda$ dans le texte |
| risque de la borne d'A‴ | $\varepsilon_{\text{risk}}$ | $\varepsilon$ (`LEMME_A3P.md`) | $\varepsilon$ est le rapport de marée de la note |
| inverse de la vitesse d'éjection | $\alpha$ | — | comme dans le lemme v2 |

Aucun $\tau$ n'est utilisé (le temps normalisé du lemme v2 reste dans l'annexe).

## Texte proposé

**Cadre.** Le freinage est discrétisé sur $t_0<\dots<t_N$ ($N=40$, pas de 45 s). Aux nœuds $j\in\mathcal R$, le guidage résout par RTI le sous-problème convexe $\mathcal P_j$ (lemme v2, §1) : état initial $\hat x_j$ estimé par l'EKF, dynamique linéarisée autour du plan précédent avec commande virtuelle $\nu$ pénalisée par $\lambda$, boîte terminale dure à la porte, et la borne d'autorité
$$\lVert u_k\rVert\ \le\ f_j(k)\,\bar a_k\,(1-(z_k-\bar z_k)),\qquad j\le k<N,$$
avec $\bar a_k=T_{\max}e^{-\bar z_k}$ et $z=\ln m$. Le plan est faisable *sans commande virtuelle* s'il admet un point avec $\nu\equiv0$. La réserve de poussée $\beta_j$ décroît avec $j$ ; son profil $\beta^\star$ (3,0 % jusqu'au nœud 24, puis 2,31 / 1,60 / 0,81 / 0 % aux nœuds 28 / 32 / 36 / 38) est alloué hors ligne à budget fixe (lemme v2, prop. 5) [VÉRIFIÉ : `NUREL_P25.md` l. 6, lu dans `bstar.json`].

**Hypothèses.**
- (H1)–(H5) du lemme v2 (`lemme_P25_v2.md` l. 33–59) : modèle linéarisé à gradient de gravité borné, référence dynamiquement cohérente (sinon le saut est remplacé par $\delta x_j^{\text{eff}}$, prop. 3), autorité de référence sous la borne du plan précédent, marges de boîte, de trust region et de plancher.
- (H6) pour la version probabiliste : saut gaussien et exogène, $\delta x_j\sim\mathcal N(0,\Sigma_j)$.
- (Hδ) Le déficit est compensé par la commande $u/(1-\hat\delta_j)$ (configuration A″), et la borne est $f_j=\min(1-\beta_j,\,1-\hat\delta_j)$.

**Énoncé P25 (rappel, démontré).** Posons $\mu_j=(f_j-f_{j'})\min_{j\le k<N}\bar a_k$, la marge libérée entre deux plans. Si
$$m_j(\delta x_j)\,(1+\alpha\,\bar a_{\max}T_j)\ \le\ \mu_j,$$
où $m_j$ est la correction minimale (un programme convexe, convexe en $\delta x_j$), alors $\mathcal P_j$ est faisable sans commande virtuelle (lemme 1 du lemme v2). Une borne fermée $g_j\ge m_j$ (corollaire 2) rend le certificat calculable à bord. Sous (H6), $P(\mathcal P_j \text{ faisable})\ge F_j(\mu_j)$, et l'allocation de $\beta$ qui maximise $\sum_j\log F_j$ est un programme convexe (prop. 4–5).

**Ce que (Hδ) change, et pourquoi il faut une règle de recouvrement.** Avec $f_j=\min(1-\beta_j,1-\hat\delta_j)$ et $\hat\delta_j<\beta_j$, la réserve $\beta_j$ sert deux fois : aux sauts de navigation, pour lesquels elle est dimensionnée, et au déficit non encore estimé. Un $\hat\delta$ sous-estimé consomme donc une marge que le certificat croit libre. C'est le mécanisme de toutes les pannes A″ observées : 9 échecs sur 332 tirages du confirmatoire, tous par le filet du nœud 38, causés dans ces graines par l'erreur du biais d'accéléromètre le long de la poussée qui passe dans $\hat\delta$ (blocs F1, F5, F6) [VÉRIFIÉ : journal du 21, cycle 3, §1 et §3]. Le plan reste en butée sur toute sa queue et n'utilise jamais $\beta_j$ [VÉRIFIÉ : même journal, §4, `DIAG.jsonl`].

**Règle de recouvrement `nurel`.** Si, après les itérations RTI du nœud $j_r$, on a encore $\nu>\bar\nu$ ($\bar\nu=10^{-3}$), on remplace $f_{j_r}$ par $1-\hat\delta_{j_r}$ et on relance les itérations (code l. 407–416). La règle est **sans garantie au-delà du plan déclenché** : au plan suivant $j_r^+$, la borne $f_{j_r^+}$ revient, et la queue du plan de recouvrement n'est une référence admissible pour P25 que sous la condition

$$\text{(C)}\qquad s_r(k):=1-\frac{\lVert u^{(r)}_k\rVert}{\bar a_k}\ \ge\ 1-f_{j_r}^{\text{A″}}\quad\text{pour tout }k\ge j_r^+,\qquad f_{j_r}^{\text{A″}}=\min(1-\beta_{j_r},1-\hat\delta_{j_r}),$$

c'est-à-dire si le plan de recouvrement n'a dépensé la réserve libérée qu'**avant** la replanification suivante. Sous (C) et si $\hat\delta_{j_r^+}\le 1-f^{\text{A″}}_{j_r}$, le certificat de P25 s'applique au nœud $j_r^+$ avec la même marge $\mu_{j_r^+}$ que sans déclenchement (preuve : `NUREL_LOCAL_Q95.md` §1, prop. N). Si (C) est violée, `nurel` se redéclenche, et à partir de là on est dans le cas $\beta\equiv0$, où le certificat ne certifie plus rien.

- ⟨CONF⟩ *Si H1 du confirmatoire v3 passe* : « Sur $n$ tirages pré-enregistrés à IMU 100 µg et $\delta\in[-2,2]$ %, A″ + `nurel` atteint $k_f$ échecs ($\underline p_{90}$ = …), contre … pour A″ sur les mêmes graines ; `nurel` s'est déclenché dans … tirages, … fois plus d'une fois. »
- ⟨CONF⟩ *Si H1 échoue* : « `nurel` réduit les filets sans les supprimer : … ». Dans les deux cas, publier le taux de déclenchements multiples et le $h_{\min}$ des tirages déclenchés (co-critère (j) du plan v3).
- Résultats exploratoires, à citer comme tels : 100/100 sans filet sur graines neuves (pré-pilote 40 + pilote haché 60), contre 98/100 (39/40 + 59/60) et 8 filets pour A″ ; ergols +0,03 kg [−0,02 ; +0,09] sur 53 paires [VÉRIFIÉ : journal du 21, cycle 4, §1]. (C) a tenu après un seul déclenchement dans 15 cas sur 18 du pré-pilote [VÉRIFIÉ : `NUREL_P25.md` l. 46].

**Situation dans la littérature (sans « guarantees »).**
- Carson (2008) rend un MPC robuste re-résoluble par une partition **fixe** de la commande, $U_o+U_f\subseteq U$, avec un horizon qui se comprime (éq. 3.5, 5.9–5.10, lemme 5.1) [SUPPOSÉ : texte vu par WebFetch, non compté comme lu en entier, `LITTERATURE.md` l. 169]. P25 en est une version à partition **décroissante**, $\beta_j$, dimensionnée par la covariance de navigation et mesurée par MC ; le mécanisme de marge libérée vient de leung2023tdo (prop. 14, th. 15).
- quan2025prisoft relâche en ligne, par priorité, une contrainte ajustable quand une contrainte dure devient infaisable, avec une relaxation **bornée et décroissante**, et obtient une faisabilité récursive si le saut de la contrainte dure est borné (algo. 1, hyp. 9, th. 2) [VÉRIFIÉ : lu en entier par la Veille, `LITTERATURE.md` l. 179]. `nurel` en est l'instance pour la descente : contrainte dure = porte, contrainte ajustable = réserve $(1-\beta_j)T_{\max}$, détecteur = $\nu$. Il lui manque (i) une borne sur le saut, qui est ici le certificat de P25, mesuré et non supposé ; (ii) une règle de retour de la réserve, que la variante locale fournit (§ suivant) ; (iii) un poids $\lambda$ au-dessus du seuil de pénalité exacte, faute de quoi $\nu>\bar\nu$ peut venir de l'erreur de linéarisation du SCvx.
- Phrase proposée : « We use a released-reserve recovery rule in the spirit of priority-driven constraint softening [quan2025prisoft]: the reserve is released only when the convex subproblem needs virtual control. Recursive feasibility of the subsequent replans then holds under condition (C), which we check online and report; we do not claim it in general. »

**Variante locale (proposée, non testée en MC).** Libérer $\beta$ seulement sur la fenêtre $[j_r, j_r^+)$ et garder $f^{\text{A″}}_{j_r}$ au-delà rend (C) vraie par construction, sans hypothèse de plus que P25 (prop. N). Le prix n'est pas la couverture de P25, qui est inchangée aux plans suivants, mais la capacité de recouvrement d'un déclenchement : au plus $\beta_{j_r}\bar a\,\Delta t_r\approx0{,}03\times0{,}167\times180\approx0{,}9$ m/s par fenêtre ($\Delta t_r$ = 180 s), renouvelable à chaque replanification. Sur un jouet 1-D, elle n'est jamais pire que `nurel` global (près de la limite d'autorité, avec $\hat\delta$ sous-estimé de 2 % jusqu'au nœud 20 : 16/18 réussites contre 9/18 pour `nurel` global et 2/18 pour A″ ; (C) violée dans 0 tirage contre 17 sur 18) [VÉRIFIÉ : `scan_h0b_sortie.txt` ; jouet, ne transpose pas les taux].

**Ce qui est démontré / mesuré / ni l'un ni l'autre.**

| | Statut | Source |
|---|---|---|
| Certificat P25 (lemme 1, cor. 2), version probabiliste, allocation convexe | démontré sous (H1)–(H6) | `lemme_P25_v2.md` §3–4 |
| (C) suffit pour que P25 tienne après un déclenchement ; (C) vraie par construction pour la variante locale | démontré (prop. N, deux lignes) | `NUREL_LOCAL_Q95.md` §1 |
| Couverture du certificat sous A″ : 97,5 / 94,5 / 72,7 % des sauts des nœuds 28–38 à $\delta$ = 0 / 0,8 / 2 % ; rien de certifié avant le nœud 28 | mesuré (30 graines) | `ROADMAP.md` l. 32 |
| Taux de succès de A″ + `nurel` | ⟨CONF⟩ mesuré par MC pré-enregistré | plan v3 |
| (C) tient dans le MC | mesuré a posteriori (déclenchements multiples comme indicateur) | `NUREL_P25.md` l. 31–46 |
| Faisabilité des plans *après* une violation de (C) | **ni démontrée ni mesurée à part** | — |
| Robustesse à une TRN tardive (5 km) | **non testée** (configuration `htrn=30`) | Q95, `NUREL_LOCAL_Q95.md` §2 |
| Biais lié au boîtier (strapdown) | **hors portée** (biais fixe dans le site) | Q90 |
