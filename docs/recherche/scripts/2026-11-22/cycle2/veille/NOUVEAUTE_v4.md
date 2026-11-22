# Énoncé de nouveauté v4 (Veille, 22 nov., cycle 2)

Ce texte remplace `docs/recherche/scripts/2026-11-21/cycle1/theoricien/NOUVEAUTE_v3.md` pour les antériorités et la phrase. Il reste **[À CONSOLIDER]** sur deux points : Açıkmeşe et al. 2011 n'est toujours pas lu, et les chiffres du confirmatoire v3 restent sous la forme ⟨CONF⟩.

Sigles :
- SCvx : Successive Convexification ;
- MPC : Model Predictive Control ;
- EKF : filtre de Kalman étendu ;
- IMU : centrale inertielle ;
- RLS : moindres carrés récursifs ;
- MC : Monte Carlo ;
- KKT : conditions de Karush-Kuhn-Tucker ;
- CR3BP : problème restreint circulaire à trois corps.

## 1. Phrase de nouveauté

**EN.**

> *Within a re-solved sequential convex landing guidance with the navigation filter in the loop, we combine (i) a decreasing thrust reserve $\beta_j$ sized from navigation statistics, (ii) an IMU-based recursive estimate $\hat\delta$ of an unmodelled thrust deficit, inserted in the thrust-authority bound, and (iii) a recovery rule that releases the reserve when the SCvx virtual control becomes nonzero, used as an infeasibility detector whose reliability rests on the exact-penalty condition of Kerrigan and Maciejowski [2000]. Released margins [Leung & Kolmanovsky 2023], stochastic throttle margins [Ridderhof & Tsiotras 2021], fixed robust control partitions [Carson 2008; Açıkmeşe et al. 2011], priority-driven constraint softening [Quan et al. 2025] and in-flight engine-efficiency estimation [Green & Lindberg 2018] are prior work; fault-tolerant replanning [Soldati 2025; Li et al. 2025] assumes a diagnosed fault. The effect is measured, not proven, on pre-registered paired Monte Carlo campaigns with Clopper–Pearson bounds: ⟨CONF⟩.*

**FR.**

> *Dans un guidage convexe séquentiel re-résolu, avec le filtre de navigation dans la boucle, nous combinons trois éléments :*
> *(i) une réserve de poussée décroissante $\beta_j$, dimensionnée sur les statistiques de navigation ;*
> *(ii) un estimé récursif $\hat\delta$, tiré de l'IMU, d'un déficit de poussée non modélisé, placé dans la borne d'autorité ;*
> *(iii) une règle de recouvrement qui libère la réserve dès que la commande virtuelle du SCvx devient non nulle. Cette commande virtuelle sert de détecteur d'infaisabilité, et sa fiabilité repose sur la condition de pénalité exacte de Kerrigan et Maciejowski [2000].*
> *Les marges libérées, les marges de manette stochastiques, les partitions robustes fixes de la commande, le relâchement priorisé de contraintes et l'estimation en vol de l'efficacité moteur sont antérieurs. La replanification après une panne de poussée suppose, elle, la panne diagnostiquée. L'effet est mesuré, et non démontré, sur des campagnes MC appariées et pré-enregistrées avec bornes de Clopper-Pearson : ⟨CONF⟩.*

Expressions interdites : « first », « novel », « guarantee(s) / guaranteed », « recursive feasibility » appliqué à notre schéma, « stochastic throttle margin » sans citer Ridderhof.

## 2. Antériorités : ce que chacune fait, ce qu'elle ne fait pas

| Réf. | Fait | Ne fait pas (ce qui reste à nous) | Statut de lecture |
|---|---|---|---|
| **Carson 2008** (thèse Caltech) | MPC robuste re-résoluble par une partition **fixe** de la commande $U_o+U_f\subseteq U$ (éq. 3.5, 5.9–5.10). L'horizon se comprime, la preuve est par induction (lemme 5.1). Mode de sûreté réactif. | La section de tube reste fixe et l'auteur la juge conservatrice (§7.3). Pas d'incertitude de mesure dans la théorie (§7.3). Un seul scénario d'astéroïde, sans MC (§6.2). Chez nous : la réserve est libérée, nourrie par l'EKF, et mesurée par MC. | Vu par WebFetch le 21 nov., **non compté comme lu** ; nouvel essai le 22 nov. : demande d'accès expirée |
| **Açıkmeşe, Carson, Bayard 2011** (IJRNC 21(5)) | [SUPPOSÉ : résumés NTRS des rapports précurseurs 20080036075 (2005) et 20060044308 (ACC 2006)] Commande = anticipation nominale résolue en ligne + rétroaction conçue hors ligne sur une borne d'incertitude. Re-résolvabilité : faisable au départ, donc faisable ensuite. Termes incertains ou non linéaires « incrementally conic ». | Inconnu sans le texte. Il faut savoir si l'incertitude peut porter sur la commande, type $(1-\delta)u$, et si l'état est mesuré. | **Non lu** (Wiley, aucune version ouverte trouvée) |
| **quan2025prisoft** | Relâchement en ligne, par priorité, de contraintes ajustables, borné et décroissant ($\Delta_h^+=M_h\Delta_h$, Algo. 1). Faisabilité récursive si le saut de la contrainte dure est borné (Hyp. 9, Th. 2). | Linéaire, une seule contrainte inconnue, exemple 1D de conduite automobile. **Antériorité de principe du `nurel` local** : notre (Hδ⁺) joue le rôle de leur Hyp. 9. Chez nous, le déclencheur est $\nu$ du SCvx et l'objet relâché est une réserve de poussée. | Lu en entier (21 nov.) |
| **Kerrigan & Maciejowski 2000** | Pénalité exacte (Th. 1 du papier, repris d'un manuel, réf. [3], Th. 14.3.1) : si $\rho>\lVert\lambda^*\rVert_D$, la solution souple égale la solution dure dès que celle-ci existe. Une pénalité $\ell_1$ demande $\rho>\lVert\lambda^*\rVert_\infty$ ; une pénalité quadratique seule n'est **pas exacte** (§3.2). Borne calculée hors ligne par des LP sur un polytope d'états $\Xi_0$ (§4.2–4.3, éq. 15–16). | Cadre QP linéaire nominal, sans robustesse (§2.2, §6). La borne n'est valable que sur un $\Xi_0$ borné, et les multiplicateurs peuvent croître sans limite (§4.2, §5). | **Lu en entier** cette nuit |
| **Ridderhof & Tsiotras 2021** | Marge de manette stochastique variable dans le temps, tirée de la covariance de commande (lemme 2.3.4, th. 2.3.5) : −12 kg face à une marge fixe (tab. 2.2). | État connu, pas de filtre ni de replanification (§2.2, §2.5). Re-résolvabilité affirmée sans preuve (§2.1). | Lu en entier (19 nov.) |
| **Green & Lindberg 2018** | Estimation en vol de l'efficacité de chaque moteur par l'IMU, réinjectée dans l'allocation et le guidage (§IV, éq. 10–17). Il faut une manœuvre d'excitation (§IV.C). | Pas d'optimisation convexe ni de garantie. Lissage au lieu d'un filtre de navigation (§VII). | Lu en entier (19 nov.) |
| **Gao et al. 2026** | Guidage convexe robuste au pire cas aux incertitudes de masse et d'Isp : cône et point terminal resserrés (éq. 52–64). | Bornes de poussée non robustifiées, pas d'estimation en ligne. Si le problème est infaisable, le temps est allongé sans certificat (Alg. 3). MC sans statistique. | WebFetch, **non compté comme lu** |
| **leung2023tdo** | **Mécanisme de la marge libérée** : $\beta_k-\beta_{k+1}$ absorbe une perturbation bornée sous horizon décroissant (Prop. 14, Th. 15, Rem. 17). | LTI, contraintes d'entrée seules, état mesuré, perturbation bornée (Hyp. 2, 18). | Lu en entier (16 nov.) |
| **li2025throttle** | Replanification SCvx d'un lanceur réutilisable sous panne de régulation de poussée. Ensemble commandable et réseau de neurones (§3–5). Faisabilité MC 100 / 97,7 / 67,3 % (§6.2). | La panne est **supposée connue et diagnostiquée** (§1). Aucune estimation du déficit, aucune réserve. | Lu en entier (22 nov., cycle 1) |
| **zaragoza2025dhmpc** | MPC convexe d'atterrissage à horizon décroissant contre le vol stationnaire (§3.2, Alg. 1). | Un problème infaisable est simplement compté comme un échec (§4.2.1). Aucune incertitude de poussée. Panne moteur renvoyée aux travaux futurs (§5). | Lu en entier (22 nov., cycle 1) |
| **lishkova2024** | Ensembles commandables stochastiques internes sous bruit de navigation, sur un atterrissage au pôle Sud lunaire (OCP 2–3, Th. 1–2). | Incertitude sur l'état initial seulement ; dynamique renvoyée aux travaux futurs (§VII). | Lu en entier (22 nov., cycle 1) |
| Soldati 2025, Kuran 2025 | Replanification après une panne connue ou idéalement détectée. Soldati : FDI idéale (tab. 6.5, §8.1). | Pas d'estimation du déficit. | Soldati lu ; Kuran inaccessible |

## 3. Conséquence pour la prop. N (`nurel`) — à transmettre au Théoricien

1. Le SCvx pénalise $\nu$ par $w_\nu\lVert\nu\rVert_1$. Par le Th. 1 de Kerrigan & Maciejowski, si $w_\nu>\lVert\mu^*\rVert_\infty$ (multiplicateurs de la dynamique linéarisée du sous-problème dur), alors $\nu=0$ dès que le sous-problème dur est faisable.
   - Dans ce cas, « $\nu\neq0$ » équivaut à l'infaisabilité.
   - Sinon, `nurel` peut libérer la réserve alors que le problème dur est faisable.
   - **Il faut ajouter cette hypothèse à la prop. N.** [SUPPOSÉ : transposition d'un QP à un SOCP. Le théorème cité vaut pour une optimisation convexe générale, mais je n'ai pas vérifié le manuel, réf. [3].]
2. Les multiplicateurs grossissent près de la limite d'autorité. C'est ce que montre l'exemple du §5, où $\lambda$ n'est pas borné quand $\xi\to\infty$. La borne doit donc être prise sur un $\Xi_0$ explicite, qui couvre le régime de quasi-saturation où `nurel` agit.
3. Une pénalité quadratique seule sur $\nu$ n'est pas exacte (§3.2). Il faut vérifier que le code utilise bien une norme $\ell_1$ ou $\ell_\infty$.
   - Le seul endroit trouvé est `autonomy/apoapsis_scvx.py:157` : `lam * cp.sum(cp.abs(nu))`, soit une norme $\ell_1$ avec `lam = 1e3` en unités réduites (l. 112).
   - Je n'ai pas localisé la pénalité du replanificateur d'atterrissage utilisé par le v3. L'Ingénieur doit le confirmer.
4. $\nu\neq0$ détecte l'infaisabilité du **sous-problème convexifié**, région de confiance comprise, et non celle du problème non linéaire. Une infaisabilité artificielle due à la région de confiance reste possible, et le seuil de Q95 doit l'absorber. [SUPPOSÉ : raisonnement de ma part.]
