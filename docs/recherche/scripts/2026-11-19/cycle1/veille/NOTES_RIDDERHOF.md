# Ridderhof : marges de manette stochastiques vs notre $\beta^\star$ et le lemme P25

Veille ciblée, nuit du 19 nov. 2026, cycle 1. Sources lues **en entier** :

- **[T]** J. Ridderhof, *Applied Stochastic Optimal Control for Spacecraft Guidance*, thèse de doctorat, Georgia Tech, mai 2021 (`docs/recherche/papiers/RIDDERHOF-DISSERTATION-2021.pdf`, 223 p.). Parties lues en entier : le chapitre 2 (pp. 23–50, PDF pp. 41–68), le §1.1.1 et les §1.2–1.3 (pp. 3–6 et 18–22), le chapitre 6 (pp. 171–178), l'annexe C (p. 190). Parties parcourues : la table des matières et les listes de tableaux et de figures. Les chapitres 3 à 5 n'ont pas été lus.
- **[S]** J. Ridderhof, P. Tsiotras, « Minimum-fuel Powered Descent in the Presence of Random Disturbances », AIAA SciTech 2019, doi:10.2514/6.2019-0646 (`papiers/10107521.pdf`, 17 p.). Lu en entier.

Conventions : la pagination de [T] est celle de la thèse (page imprimée = page PDF − 18). Les citations font moins de 15 mots.

**Collision de notations à signaler.** Chez Ridderhof :
- $\beta$ est la **probabilité maximale de saturation** de la manette ;
- $\delta$ est la **marge de manette** (en newtons) ;
- $\rho_1,\rho_2$ sont les bornes de poussée ;
- $\gamma$ est l'intensité du bruit.

Chez nous, $\beta$ est la **réserve de poussée relative**, $\delta$ le saut d'estimé ou le déficit de poussée, et $\rho$ le rapport du SCvx. Dans le papier, je propose d'écrire $\varepsilon_{\text{sat}}$ pour son $\beta$ et $\delta_R(t)$ pour sa marge (nouveaux symboles, locaux à la section « travaux liés »).

## 1. Correspondance thèse ↔ papiers

[VÉRIFIÉ : lecture de [T]]

- **Chapitre 2.** [T] p. 23 indique que le chapitre est fondé sur les réf. [100] et [101] :
  - [100] = SciTech 2019 (doi:10.2514/6.2019-0646) ;
  - [101] = JGCD 44(3):537–547, 2021 (doi:10.2514/1.G005400), soit ridderhof2021throttle.

  L'annexe C (p. 190) range le papier JGCD en journal n° 1 et le SciTech 2019 en conférence n° 2.
- **La conférence n° 1** est un autre papier : « Uncertainty Quantification and Control During Mars Powered Descent and Landing using Covariance Steering », AIAA GNC (SciTech) 2018, doi:10.2514/6.2018-0611.
  - Notre `PAPIERS_A_TROUVER.md` confond ces deux conférences. La ligne `ridderhof2018` y porte le titre du papier de 2019, et la ligne `ridderhof2019gnc` le titre du papier de 2018. Il faut corriger.
  - D'après [S] §V.C, le papier de 2018 couplait la moyenne et la covariance par une **itération de point fixe**, que [S] remplace par le gain $K=(m/m_\ell)K^\ell$.
- **Le texte du JGCD n'a pas été lu.** J'en suppose le contenu identique au chapitre 2 [SUPPOSÉ : la thèse le déclare « fondé sur », pas « identique à »]. Les titres concordent : le §2.3.3 s'appelle « Mean Throttle Margin », et le titre du JGCD parle de « stochastically derived throttle margins ».

## 2. Ce que fait Ridderhof

### 2.1 Problème [T §2.2]

**Dynamique et commande.**
- Point-masse 3-DoF, gravité constante, frame inertiel lié à la surface.
- Bruit de **processus** : mouvement brownien $\gamma\,dw/m$ (éq. 2.2).
- État initial gaussien $x_0\sim\mathcal N(\bar x_0,P_{x0})$ (éq. 2.1).
- Commande **affine** $u=\bar u+K(t)\tilde x$, avec $\tilde x=x-E(x)$ (éq. 2.3).
- **L'état vrai est supposé connu** pour la rétroaction : il n'y a ni filtre ni erreur de navigation dans le chapitre 2.

**Contraintes.**
- Terminales : moyenne $E(x_{t_f})=\bar x_f$ et covariance $\mathrm{Cov}(x_{t_f})\le P_{xf}$ (éq. 2.6).
- Manette $\Omega=\{\rho_1\le\lVert u\rVert\le\rho_2\}$ (éq. 2.7), imposée **en probabilité, instant par instant** : $P(u(t)\in\Omega)\ge1-\beta$ pour tout $t$ (éq. 2.8).
- En vol, une commande hors de $\Omega$ est **saturée**.
- Pente de descente et cône de poussée, sur la **moyenne** seulement (éq. 2.9–2.11).

**Hypothèse clé (2.4).** On approxime $E\lVert u\rVert\approx\lVert\bar u\rVert$, si bien que la masse est déterministe (éq. 2.5).

### 2.2 Méthode [T §2.3, Fig. 2.2, Algorithme 1 p. 40]

1. **Covariance steering.** On résout le CS (Problème 2.2, coût $\int\mathrm{tr}(RKP_xK^\top+QP_x)$, éq. 2.21) pour la masse minimale $m_\ell(t)=m_0-\rho_2\alpha t$ (éq. 2.19). La solution est en forme fermée : Riccati arrière, avec condition initiale algébrique.
2. **Gain avec retour de masse.** On pose $K=(m/m_\ell)K^\ell$. Le Th. 2.3.2, prouvé par un lemme de comparaison de Riccati (Freiling et al. 1996, Lemme 2.3.1), garantit $P_x(t)\le P_x^\ell(t)$ pour toute masse $m\ge m_\ell$. Le Cor. 2.3.3 borne la covariance de commande par $P_{u,\max}=(m_u^2/m_\ell^2)K^\ell P_x^\ell K^{\ell\top}$ (éq. 2.35).
3. **Marge de manette** (§2.3.3, « Mean Throttle Margin »).
   - On remplace le contrainte de chance par une **contrainte déterministe sur la moyenne**, $\rho_1+\delta\le\lVert\bar u\rVert\le\rho_2-\delta$ (éq. 2.37).
   - $\delta$ est le rayon d'une boule qui contient $\tilde u\sim\mathcal N(0,P_u)$ avec probabilité au moins $1-\beta$. On prend $\sigma_u^2=\lambda_{\max}(P_u)$ et la loi du $\chi$ à 3 degrés de liberté (Lemme 2.3.4, éq. 2.39 ; Th. 2.3.5, éq. 2.45).
   - $\delta(t)$ est la racine unique d'une fonction monotone (Prop. 2.3.6, éq. 2.48). C'est un calcul **ponctuel en $t$**, sans optimisation sur le profil.
   - La marge est **symétrique** (haute et basse) et **variable dans le temps** par l'intermédiaire de $P_{u,\max}(t)$.
4. **Commande moyenne.** On résout le problème PDG déterministe standard (Problème 2.3) avec les bornes resserrées $\rho_1+\delta(t)$ et $\rho_2-\delta(t)$, par LCvx (Açıkmeşe & Ploen 2007), avec recherche linéaire sur $t_f$ (éq. 2.51).
   - **Th. 2.3.7** : la structure max-min-max, sans arc singulier, tient **avec des bornes variables dans le temps**.
   - **Cor. 2.3.8** : réduire la marge sur un intervalle de mesure non nulle diminue **strictement** le coût.
   - **Cor. 2.3.9** : augmenter $\beta$ diminue le coût.
5. **Garantie** (Prop. 2.3.10). La loi $u=\bar u+K(x-\bar x)$ est faisable pour le Problème 2.1 : covariance terminale tenue, et $P(u(t)\in\Omega)\ge1-\beta$ **à chaque instant**.
   - Il n'y a **pas de garantie conjointe** sur la trajectoire, et la saturation n'est pas modélisée dans la garantie.
   - La preuve contient deux coquilles de sens d'inégalité : p. 36, « $P(u\in\Omega)\ge P(\lVert\tilde u\rVert\ge\delta)$ », et p. 41, « $\le1-\beta$ ». Elles sont sans conséquence sur le résultat.

### 2.3 Résultats numériques [T §2.4]

**Scénario.**
- Véhicule de type MSL (Tab. 2.1) : $I_{sp}$ = 210 s, $T_{\max}$ = 16 573 N, manette 30–80 %, $m_0$ = 1 905 kg, 400 kg d'ergols.
- Départ à (1,9 ; 0 ; 1,5) km et (−80 ; 0 ; 40) m/s (éq. 2.56). $\sigma_0$ = 5 m et 5/3 m/s (éq. 2.57).
- $P_{xf}$ : $\sigma$ = 5/3 m et 1 m/s (éq. 2.59).
- $\gamma$ = 5 % de $T_{\max}$.
- Le texte écrit « 2 000 essais » de MC pour le cas $\beta$ = 30 % (p. 43).

**Tableau 2.2 (p. 46).**

| marge | $\beta$ = 10 % | 30 % | 50 % | 70 % | fixe 35/75 % | fixe 33/77 % | fixe 32/78 % | aucune (30/80 %) |
|---|---|---|---|---|---|---|---|---|
| ergols (kg) | 260,7 | 256,3 | 254,0 | 252,4 | 266,0 | 254,7 | 251,8 | 248,3 |
| erreur racine-norme (2.61) | 0,41 | 0,71 | 1,59 | 2,75 | 1,56 | 3,77 | 5,01 | 8,41 |

**Lecture.**
- À erreur de ciblage comparable, la marge dynamique coûte moins que la marge fixe. Pour égaler la marge dynamique à $\beta$ = 50 %, la marge fixe coûte environ **12 kg (4,7 %)** de plus (p. 44).
- La raison avancée : une marge fixe doit couvrir les corrections extrêmes, qui ne sont nécessaires que sur un court segment.
- **Forme du profil** (Fig. 2.8, p. 43) : la variance de manette **croît vers la fin**, car la rétroaction se durcit pour tenir $P_{xf}$. La marge croît donc vers la fin.
- **Hypothèse de masse déterministe validée** par le MC : la dispersion 3σ de la masse finale vaut environ 10 kg, soit 0,6 % (p. 44).
- **Ordre de grandeur des marges** : entre 2 et 5 % de $T_{\max}$ de chaque côté dans les cas fixes du Tab. 2.2. C'est le même ordre que notre budget $B_0$ = 3 %.

### 2.4 Limites déclarées

- **Conclusion du ch. 2 [T §2.5].** Pas de forces aérodynamiques ; bruit brownien d'intensité constante ; gains calculés **avant** la commande nominale, alors qu'une optimisation conjointe pourrait faire mieux.
- **Travaux futurs [T §6.2.1].** Résoudre conjointement la trajectoire nominale et la rétroaction, en un seul programme convexe avec contraintes de chance sur l'état. Le changement de variables de la LCvx gêne l'analyse de covariance linéaire.
- **Borne de magnitude [T §6.2.2].** La borne en norme de la commande est très conservatrice en 3-D. Une approximation heuristique ($\rho-\lVert\mu\rVert\approx3\sigma$, éq. 6.11) est proposée sans garantie.

### 2.5 SciTech 2019 [S] : ce qui diffère de la thèse

**Formulation.**
- Covariance terminale imposée **en égalité**, $P_x(t_f)=P_{xf}$ (éq. 11), au lieu de « ≤ ».
- Contrainte de chance écrite exactement (éq. 17–18). Sa **relaxation** remplace $P_u$ par $\sigma^2I$, avec $\sigma$ issu de la plus grande valeur propre (éq. 23). La probabilité d'être dans la coquille $\Omega$ est alors calculée **exactement** pour une gaussienne isotrope (éq. 27), ce qui donne des bornes **asymétriques** $\rho_1^\sigma(t),\rho_2^\sigma(t)$ (éq. 24, 28–29).
  - La thèse remplace cette construction par la boule du $\chi_3$ (Lemme 2.3.4), qui est conservatrice **et prouvée**.
  - Dans [S], le caractère conservateur du passage à $\sigma^2I$ n'est **pas démontré** (§IV) [VÉRIFIÉ : lecture ; aucun énoncé ni preuve].
- **Th. V.1** : max-min-max avec bornes variables dans le temps. La preuve est renvoyée à Açıkmeşe & Ploen pour le cas constant ; l'argument serait ponctuel.
- **Cor. V.2** : un coût strictement monotone en les bornes.
- **Exemple 1-D (§V.B.1, éq. 34–37)** : la variance de commande en régime permanent passe par un **minimum** quand on varie la variance d'état. C'est la motivation du CS à variance de commande minimale.

**Exemple numérique (§VI).**
- Divert de type MSL : 1 500 m d'altitude, 125 m/s ; cible déplacée de 2 000 m. $t_f$ = 88 s. $\beta$ = 0,001. 2 000 essais de MC.
- **Tableau 2** :

| cas | ergols de référence (kg) |
|---|---|
| sans marge | 355,6 |
| petite marge réglée à la main | 368,0 |
| grande marge constante | 400,3 |
| méthode, $\beta$ = 0,001 | 379,2 |
| méthode, $\beta$ = 0,05 | 366,5 |

- **Résultat honnête et défavorable** (§VI, §VII) : la petite marge réglée à la main tient presque la covariance cible malgré de nombreuses saturations, et elle consomme **moins** que la méthode à $\beta$ = 0,001. Les auteurs concluent qu'il faudrait étudier le contrôle de covariance à commande bornée.
- **Incohérence mineure** : la légende de la Fig. 9 indique $\beta$ = 0,5, le texte et le Tab. 2 indiquent 0,05.

## 3. Comparaison point par point avec nous

Sources de notre côté :
- `scripts/2026-11-17/cycle1/theoricien/lemme_P25_v2.md` (§1–§5) ;
- journal du 16, §3 (allocation) ;
- ROADMAP, table des notations ($\beta^\star$, $r_j$, $F_j$, $B_0$, $m_j$).

| point | Ridderhof ([T] ch. 2, [S]) | nous ($\beta^\star$, P25) |
|---|---|---|
| **Grandeur protégée** | la **non-saturation** de la commande affine $\bar u+K\tilde x$ à chaque instant (éq. 2.8) | la **faisabilité sans commande virtuelle** du sous-problème convexe $\mathcal P_j$ de la **replanification** suivante : boîte terminale dure, plancher, trust region (lemme 1) |
| **Forme de la marge** | $\lVert\bar u\rVert\le\rho_2-\delta(t)$ ; marge haute et basse | $\lVert u\rVert\le(1-\beta_j)\bar a_k$, réserve haute seulement ($T_{\min}$ traité à part) |
| **Dimensionnement** | quantile d'une **boule $\chi_3$** sur la covariance de commande en boucle fermée $P_{u,\max}(t)$ (éq. 2.45–2.48), point par point | **libération** $r_j=\beta_{j'}-\beta_j$ entre deux replanifications, qui doit couvrir la **correction minimale** $m_j(\delta)$, un programme convexe sur les vraies matrices $A_k,B_k$ (lemme 1) |
| **Constante ou variable** | variable ; **croît vers la fin** (Fig. 2.8) | variable par paliers ; **décroît** jusqu'à 0 au nœud 38 (3 % → 2,31 / 1,60 / 0,81 / 0 %) |
| **Choix du profil** | aucun arbitrage entre instants : $\beta$ est le même partout, $\delta(t)$ s'en déduit | **allocation à budget fixe** $\max\sum_j\log F_j(r_j)$ s.c. $\sum_jr_j\le B_0$, convexe par log-concavité (Prékopa, Prop. 5) |
| **Modèle d'incertitude** | bruit de processus brownien + état initial gaussien ; **état parfaitement connu** | **sauts d'estimé** aux replanifications, égaux à la somme des innovations de l'EKF (Prop. 4) ; plus les défauts de référence de la RTI, qui deviennent des sauts endogènes (Prop. 3) |
| **Boucle fermée** | gain affine $K(t)$ sur l'écart, calculé hors ligne par CS ; trajectoire nominale **non** replanifiée | **replanification** RTI (un SOCP par nœud), pas de gain affine |
| **Garantie** | $P(u(t)\in\Omega)\ge1-\beta$ **pour chaque $t$** ; covariance terminale ≤ $P_{xf}$ dans le modèle linéaire | $P(\mathcal P_j\text{ faisable})\ge F_j(r_j)$ par nœud ; produit sur les nœuds (indépendance des innovations) ou Boole |
| **Modèle de dynamique** | gravité constante ; masse déterministe par l'hypothèse (2.4) | LTV de Hill avec gradient de gravité et Coriolis (H1), masse dans la contrainte linéarisée |
| **Validation** | Mars, 1–2 km, 53–88 s, MC de 2 000 tirages sur la dynamique de **leur** modèle | Encelade, chaîne complète orbite CR3BP → sol, EKF 12 états, MC pré-enregistrés (350/350 en L2, 230/230 en P3), effets mesurés sur $\nu_{36}$ et $h_{\min}$ |
| **Coût de la marge** | Cor. 2.3.8 : strictement croissant ; marge dynamique contre fixe : −12 kg (4,7 %) à performance égale | +1 à +1,3 kg pour $\beta^\star$ contre V1 (journal du 16, cycle 2) ; même mécanisme : moins de marge, moins d'ergols |

[VÉRIFIÉ : colonnes Ridderhof, par lecture des sections citées ; colonne « nous », par lecture de `lemme_P25_v2.md` et du journal du 16]

### Lecture : pourquoi les deux profils vont en sens inverse

[SUPPOSÉ : interprétation, non démontrée]

- **Chez Ridderhof**, la marge sert une rétroaction **instantanée**, qui doit avoir de l'autorité à chaque instant. Le CS durcit le gain près de $t_f$ pour tenir $P_{xf}$, d'où une marge maximale à la fin.
- **Chez nous**, une replanification répartit la correction d'un saut sur tout l'horizon restant. L'autorité disponible est la réserve **libérée**, et l'exigence croît comme $1/T_j^2$ (lemme v2, §7a). Libérer tard coûte peu d'ergols, mais une réserve à 0 au dernier nœud ne laisse plus aucune autorité après lui.

Les deux mécanismes sont complémentaires : une réserve résiduelle pour la rétroaction terminale (la phase < 50 m et le filet) relèverait du cadre de Ridderhof.

## 4. Verdict d'antériorité

### Déjà chez Ridderhof (à citer, ne pas revendiquer)

1. **L'idée de réserver une marge de manette dimensionnée par la statistique de l'incertitude en boucle fermée**, avec une interprétation probabiliste de la contrainte. Voir [T §2.1], [T §2.3.3] et [S §IV].
2. **Une marge variable dans le temps vaut mieux qu'une marge constante** à performance égale, avec un chiffre (−12 kg, 4,7 %) [T §2.4, Tab. 2.2]. Notre comparaison V1 (3 % constant) contre $\beta^\star$ est un cas particulier de cette idée.
3. **La monotonie stricte du coût en la marge** et la structure max-min-max avec bornes variables dans le temps [T Th. 2.3.7, Cor. 2.3.8–2.3.9], [S Th. V.1, Cor. V.2]. Si le papier utilise ce fait pour expliquer le +1 kg, il faut citer Ridderhof.
4. **La remarque qualitative selon laquelle la marge protège aussi la re-résolvabilité** quand la trajectoire est recalculée en vol. Elle tient en **une phrase** de [T §2.1], sans énoncé ni preuve. Elle s'appuie sur la réf. [34] (Açıkmeşe, Carson & Bayard 2011, MPC robuste) et la réf. [35] (Lu 2014), citées en [T §1.1.1, p. 6] pour « control margins » et robustesse en re-résolution.
   - **C'est l'antériorité la plus proche de P25.** Açıkmeşe-Carson-Bayard 2011 n'est pas dans notre `LITTERATURE.md` et n'a pas été lu : à trouver.

### Reste nouveau chez nous

[VÉRIFIÉ : absent des parties lues de [T] et de [S] ; SUPPOSÉ pour le texte JGCD non lu et pour Açıkmeşe et al. 2011]

1. **La grandeur protégée** : la faisabilité du sous-problème de **replanification** (contraintes terminales et d'état dures), et non la saturation d'un gain affine. Elle est certifiée par une **correction explicite** $m_j(\delta)$ (lemme 1), calculée avec les matrices du code.
2. **Le modèle d'incertitude** : des **sauts de navigation** discrets, égaux aux innovations de l'EKF, avec indépendance entre nœuds (Prop. 4) ; plus les **défauts de référence** de la RTI, qui deviennent des sauts endogènes (Prop. 3). Chez Ridderhof, l'état est connu et le bruit est un bruit de processus.
3. **Une réserve décroissante dont la libération** entre replanifications fournit l'autorité. Le profil est **optimisé à budget fixe** par un programme log-concave (Prop. 5). Chez Ridderhof, il n'y a aucune allocation entre instants : la marge se déduit point par point d'un $\beta$ uniforme.
4. **La validation en boucle non linéaire avec filtre** (CR3BP Saturne–Encelade, MC pré-enregistrés) et le **résultat négatif chiffré** : 37 % de réserve pour 95 % par nœud.
5. **Mise en garde.** Le mécanisme « marge décroissante libérée entre deux pas » est déjà chez Leung & Kolmanovsky 2023 (sur la fonction valeur) ; voir `lemme_P25_v2.md` §6. Ce qui reste nouveau, c'est la **combinaison** : la grandeur poussée, les sauts EKF et l'allocation. Aucune de ces briques n'est nouvelle à elle seule, sauf peut-être le certificat $m_j$ avec $\delta^{\text{eff}}$.

### Niveau de menace (mise à jour de Q55)

- **Sur l'idée** « réserve de poussée dimensionnée par l'incertitude » : **antériorité établie**. Il faut citer [T]/JGCD et ne pas revendiquer l'idée.
- **Sur $\beta^\star$ tel que défini** (allocation de libérations pour la faisabilité de la replanification sous sauts EKF) : **pas d'antériorité** dans les textes lus.
- **Sur le lemme P25** : antériorité **qualitative** d'une phrase ([T §2.1]) et de la réf. [34] (non lue).

### Proposition de phrase de nouveauté pour l'IAC

> « Ridderhof et Tsiotras [JGCD 2021] dérivent une marge de manette variable dans le temps à partir de la covariance d'une rétroaction affine, pour que la commande en boucle fermée sature avec une probabilité bornée. Nous traitons un autre mécanisme de boucle fermée, la replanification convexe sous sauts d'estimé du filtre de navigation. La réserve de poussée y est libérée entre deux replanifications, et elle est dimensionnée pour que chaque sous-problème reste faisable, certificat explicite à l'appui. Son profil est alloué à budget fixe par un programme log-concave. »

Version courte (une ligne, liste des contributions) : « une réserve de poussée décroissante, allouée pour garantir en probabilité la faisabilité des replanifications sous sauts de navigation (à distinguer des marges de manette contre la saturation de Ridderhof & Tsiotras 2021) ».

## 5. Conclusions à mettre à jour dans le repo

Je propose les changements ci-dessous ; le repo n'a pas été modifié.

| endroit | texte actuel | proposition |
|---|---|---|
| `ROADMAP.md:39` | « menace : ridderhof2021throttle (abstract seulement) » | « lu (thèse ch. 2 = JGCD, et SciTech 2019) : idée de marge stochastique et marge variable antérieures, à citer ; nouveau : faisabilité de la replanification sous sauts EKF, libération entre nœuds, allocation log-concave (veille du 19, `NOTES_RIDDERHOF.md`) » |
| `ROADMAP.md:48` | « Énoncé de nouveauté face à leung2023tdo et ridderhof2021throttle (à lire) » | retirer « (à lire) » ; renvoyer à la phrase du §4 ci-dessus |
| `QUESTIONS.md` Q55 | « titre et abstract seulement… [SUPPOSÉ] » | **close**. Ce qui avait été supposé d'après le résumé et le poster est confirmé : la marge protège la saturation d'une rétroaction affine, pas la faisabilité d'une replanification. Il faut ajouter deux antériorités : la marge variable bat la marge constante, et la phrase de [T §2.1] sur la re-résolvabilité |
| `journal/2026-11-17.md:13, 110, 133, 212` | « abstract seulement », « [À CONSOLIDER] suspendu à la lecture » | note d'erratum dans le journal du 19 (les journaux passés ne se réécrivent pas). Le « poster [SUPPOSÉ] » de la l. 212 est **confirmé**, sauf « $\varepsilon=10^{-3}$ » : ce $\beta$ = 0,001 vient de [S] ; la thèse utilise 10–70 % |
| `DECISION.md:57` | « Antériorité à lever pour $\beta^\star$ : ridderhof2021throttle (Q55) » | « levée le 19 : partielle, voir Q55 » |
| `PROBLEMES.md:28, 278` | « (abstract) », « résumé seulement » | « lu (thèse ch. 2, SciTech 2019) » |
| `PAPIERS_A_TROUVER.md:18` (ridderhof2021throttle) | priorité n° 1 | **trouvé** (contenu couvert par la thèse ch. 2, [T p. 23]) ; garder le lien JGCD payant pour la citation exacte |
| `PAPIERS_A_TROUVER.md:57, 78` | titres croisés 2018/2019 | `ridderhof2018` = « Uncertainty Quantification and Control During Mars Powered Descent and Landing using Covariance Steering », doi:10.2514/6.2018-0611, **non lu** ; `ridderhof2019scitech` = « Minimum-fuel Powered Descent in the Presence of Random Disturbances », doi:10.2514/6.2019-0646, **lu** ; supprimer `ridderhof2019gnc`, doublon mal titré de 2018 |
| nouveau, `PAPIERS_A_TROUVER.md` | — | açıkmeşe2011rmpc : B. Açıkmeşe, J. M. Carson III, D. S. Bayard, « A robust model predictive control algorithm for incrementally conic uncertain/nonlinear systems », Int. J. Robust Nonlinear Control 21(5):563–590, 2011, doi:10.1002/rnc.1613. C'est l'antériorité possible de P25 (faisabilité récursive par marges), citée par [T §1.1.1] |
