# Veille A — cycle 1 (15 nov. 2026, phase FAISABILITÉ)

Sigles en plus de ceux de DECISION.md : SCP (Sequential Convex Programming), SOCP (Second-Order Cone Program), CSIP (Convex Semi-Infinite Program), PWC (Piecewise Constant, commande constante par morceaux), GAUSCOV (Generalized Augmented-State Covariance analysis), SME (Set-Membership Estimation), ISS (Input-to-State Stable), CBF (Control Barrier Function).

## 1. Résumé en 5 lignes
- 3 papiers nouveaux (absents de LITTERATURE.md), publiés en 2025–2026, lus en entier, un par candidat.
- Cand. 1 : **toujours aucune antériorité** de la règle $\Delta_j=\max(\Delta_0,\kappa\lVert S_x^{-1}(\hat x_j-\bar x_j)\rVert_\infty)$. Le plus proche, Buerger & Cannon 2025 (MPC non linéaire à tubes ellipsoïdaux), garde une région de perturbation **fixe** $\mathcal S$ et traite le saut de l'état initial par une **recherche linéaire sur l'état initial nominal**. C'est une alternative à tester contre notre règle, et c'est elle qui fait apparaître ce que coûte un grand $\Delta$ (l'erreur de linéarisation est bornée sur $\mathcal S$).
- Cand. 2 : York, Geller & Woffinden 2025 (NASA JSC, AAS 25-098) donnent les équations LinCov à état augmenté qui couplent filtre de Kalman, replanification (« Estimate Incorporation ») et ciblage. C'est exactement le formalisme qu'il faut pour remplacer notre Gauss–Markov prescrit, et pour présélectionner la grille $\tau\times h_{\text{TRN}}$ avant le MC. Le papier ne contient aucun exemple numérique ni contrainte d'inégalité.
- Cand. 3 : Upadhyay, Ganguly & Chatterjee 2026 (LCvx + commande PWC + CSIP) : pas de poussée dépendant de l'état, pas de masse, et **aucune preuve de l'exactitude après discrétisation** (seulement $|s-\lVert u\rVert|\sim10^{-8}$ constaté sur 3 cas, Fig. 3). Ce n'est ni une antériorité ni un contre-exemple pour P18, mais cela confirme que la question « $n_x-1$ nœuds lâches avec $\rho(z)$ » reste ouverte.
- Aucun calcul lancé (règle des 2 cœurs).

## 2. Affirmations numérotées

1. [VÉRIFIÉ : lu en entier, arXiv:2501.14670v2] Buerger & Cannon linéarisent autour d'une trajectoire nominale et bornent les erreurs d'ordre 0 et 1, $\delta^0_k,\delta^1_k$ (Déf. 1). La borne de $\delta^1_k$ passe par des bornes de jacobiens **sur la région de perturbation** $s\in\mathcal S$, $v\in\mathcal V$ (éq. 7–8). Plus la « trust region » $\mathcal S$ est grande, plus le tube grossit.
2. [VÉRIFIÉ : idem, §V, Problème (19)] L'état mesuré $x^p_t$ n'entre que par la contrainte initiale du tube, $\beta_0\ge\lVert x^0_0+z_0-x^p_t\rVert_V$, et par $\mathcal S\supset z_k+\mathcal E(V,\beta_k^2)$. Un saut de $x^p_t$ plus grand que $\mathcal S$ rend donc le problème infaisable. $\mathcal S$ est **fixe** : dans l'exemple, un simplexe de demi-taille 0,5 (§VIII).
3. [VÉRIFIÉ : idem, Algorithme 1, lignes 6–21] En cas d'infaisabilité, on fait une recherche linéaire par dichotomie : $\alpha\leftarrow\alpha/2$. À la première itération d'un pas de temps, elle porte sur l'état initial nominal, $x^0_0\leftarrow x^0_{0,\text{old}}+\alpha(x^0_0-x^0_{0,\text{old}})$ (l. 10–11) ; ensuite, elle porte sur la séquence de commande. Le Th. 1 garantit qu'au moins une instance est faisable à chaque pas. Le Th. 2 garantit le respect des contraintes et une borne de coût moyen ; la Remarque 3 en tire la stabilité ISS.
4. [VÉRIFIÉ : idem, §VIII, Tab. I] Les essais portent sur des systèmes aléatoires à non-linéarités quadratiques (horizon $N=10$, 10 pas de simulation), avec le véritable état mesuré : il n'y a pas de filtre, et le « saut » n'est qu'une perturbation $w\in\mathcal W$ bornée à 0,01. Temps d'un SOCP : 0,04 s pour $(n_x,n_u,n_\theta)=(2,1,2)$, 50 s pour $(12,4,12)$, en $\propto(n_\theta+1)^{4,2}$.
5. [VÉRIFIÉ : idem, §IX] Ce qui bloque encore selon les auteurs : section du tube invariante dans le temps et gain $K$ fixe. Ils proposent des sections et des gains calculés en ligne, et la convexification par différence de fonctions convexes.
6. [VÉRIFIÉ : lu en entier, NTRS 20250000396, AAS 25-098] York, Geller & Woffinden définissent l'état augmenté $X=[x;\hat x;\check x;u;\hat u;\check u]$ : vrai, estimé, référence et paramètres associés (éq. 14). Sa covariance $C$ donne la dispersion vraie $D$, la dispersion de navigation $\hat D$ et l'erreur de navigation vraie $P$ par projection (éq. 7, 15).
7. [VÉRIFIÉ : idem, § Measurement Update, éq. 41–66] La mise à jour de Kalman est propagée dans $C$ avec le gain du modèle de conception ; le filtre « croit » $\hat P$, alors que la vraie erreur est $P$. On peut donc analyser un filtre désaccordé.
8. [VÉRIFIÉ : idem, § Reference Replanning, éq. 67–109] Le formalisme modélise une replanification en vol par deux événements. « Estimate Incorporation » écrase la référence par l'estimé, $\check x^{r+}=N_x\hat x^{r-}+(I-N_xN_x^\dagger)\check x^{r-}$ (éq. 67). « Reference Planning » applique une correction différentielle au premier ordre (pseudo-inverse de $\partial f^p/\partial\check u$, éq. 95–100), avec un bruit $\eta^p$ qui représente la convergence numérique imparfaite.
9. [VÉRIFIÉ : idem, § Targeting, éq. 110–131 ; § Instantaneous Actuation, éq. 133–156] Le ciblage calcule $\hat u$ ; l'actionnement le réalise plus tard, ce qui permet de quantifier le délai entre calcul et exécution. Le ciblage est une **contrainte d'égalité linéarisée**, $f^\tau=\eta^\tau$ : rien ne traite les contraintes d'inégalité actives ni les changements d'ensemble actif.
10. [VÉRIFIÉ : idem, Conclusions] C'est un document de référence pour l'outil SIGMA (Swift Integrated GN&C and Mission Analysis) : **aucun exemple numérique** et aucune validation contre un MC dans ce papier. La réalisation est renvoyée à AAS 25-099, « Generalized Reference Targeting for Spaceflight », que je n'ai pas lu.
11. [VÉRIFIÉ : lu en entier, arXiv:2607.12109v1] Upadhyay, Ganguly & Chatterjee : la LCvx annulaire $\rho_1\le\kappa(u)\le\rho_2$ (éq. 4–6) est justifiée par le **Th. 2, résultat en temps continu** de leur réf. [23]. L'ensemble d'états admissibles $X$ doit être un **sous-espace linéaire** fixe (4-c), sous l'Hyp. 1 (« friends » / sous-espace fortement contrôlable). La paramétrisation PWC (éq. 7–13) n'est accompagnée d'aucun théorème d'exactitude de la relaxation après discrétisation : l'égalité $\kappa(u)=s$ est seulement constatée numériquement (Fig. 3, $10^{-8}$–$10^{-10}$, 3 cas).
12. [VÉRIFIÉ : idem, Th. 7, 8, 11 ; §3.2] La contribution réelle est l'imposition **exacte des contraintes d'état sur tout $[0,T]$** (CSIP). Elle passe par le choix de $\tilde N=d_uN+N$ instants, obtenus par optimisation globale (évolution différentielle, recuit simulé, ou gradOL, méthode de gradient). C'est réservé au calcul hors ligne : 7,8 à 129 s contre 1,5 s pour DLCvx à 200 points (Tab. 1). Les auteurs le disent eux-mêmes : « not well-suited for online implementations such as MPC » (§1).
13. [VÉRIFIÉ : idem, §4.5, Tab. 1] Ils comparent avec DLCvx (= luo2025dlcvx, leur réf. [27]) en le discrétisant **par Euler**. L'écart d'optimum (1612 contre 1601) vient donc surtout de la discrétisation choisie, pas de DLCvx en soi. Il faut le citer avec prudence.
14. [VÉRIFIÉ : idem, §4.1–4.4] Les exemples utilisent $\dot v=-g+u$ (Mars, $g=3{,}71$), l'accélération comme commande, **sans masse ni débit**, $t_f$ fixé à 21–22 s et une contrainte de « pente » sous forme de sous-espace ($r_1=r_2$). Le §4.4 montre un cas faisable aux 100 nœuds mais infaisable entre les nœuds : le temps critique est $t=17{,}342$ s.
15. [VÉRIFIÉ : recherche] Pour le mot-clé 1, l'API arXiv et WebSearch ont été interrogées avec « real-time iteration » + « trust region / initial state / estimate », et « sequential convex » + « model predictive » + « trust region ». Je n'ai trouvé aucun papier de 2024–2026 qui proportionne la trust region à l'innovation ou au saut de l'estimé. [SUPPOSÉ] Comme le 14, c'est une absence de preuve, pas une preuve d'absence ; le moteur de l'API arXiv répond mal aux expressions entre guillemets (requêtes vides, voir §4).

## 3. Résultats par candidat

### Papier A1 — Buerger & Cannon, « Safe adaptive NMPC using ellipsoidal tubes », arXiv:2501.14670v2 (18 mars 2025)
- **Problème** : MPC non linéaire robuste et adaptatif, avec des paramètres incertains appris par SME et des perturbations bornées. Une seule linéarisation par pas doit suffire, comme pour la RTI.
- **Motivation** : contrôle sûr fondé sur l'apprentissage ; tubes polytopiques [7] trop coûteux.
- **Méthode** : SCP de type RTI ; tubes ellipsoïdaux de forme $V$ fixe ; bornes de linéarisation sur $\mathcal S$ ; recherche linéaire de faisabilité ; ensemble terminal (Alg. 2, LMI).
- **Ce qui bloque (§IX)** : tube et gain fixes ; DC non traité en ellipsoïdal ; coût $\propto(n_\theta+1)^{4,2}$.
- **Ce que ça change pour nous (cand. 1)** :
  - Ce **n'est pas une antériorité** : ici $\mathcal S$ est fixe et on rétrécit le pas, alors que nous agrandissons $\Delta$ avec l'innovation.
  - C'est une **alternative concrète à tester** : la « recherche linéaire sur $\bar x_0$ » (Alg. 1, l. 10–11) incorpore le saut d'estimé progressivement, $\bar x_0\leftarrow\bar x_0+\alpha(\hat x_j-\bar x_0)$, au lieu d'agrandir $\Delta$. Une ablation de quelques dizaines de tirages sur le pire cas RF (TRN à 5/20 km) dirait si notre règle bat cette variante. [SUPPOSÉ] Elle devrait la battre quand le saut est réel (~1 km, l'estimé TRN est meilleur), car la variante retarde la prise en compte de l'information.
  - Leur cadre explicite **le coût d'un grand $\Delta$** : $\mathcal W^1$ croît avec $\mathcal S$ (éq. 7–8), ce qui est cohérent avec le Th. 6 de frey2024asrti (erreur quadratique). Pour le papier : justifier $\kappa=1{,}5$ par un contrôle a posteriori du défaut de linéarisation, en reportant $\lVert\delta^1\rVert$ mesuré sur les replanifications à grand $\Delta$.
  - Formulation suggérée pour le papier : « la faisabilité récursive des SCP à tube exige $\mathcal S\supseteq$ le saut de l'état initial (éq. 19, $\beta_0$) ; notre règle rend cette condition adaptative ».
- Pertinence Encelade : **3/5**. Catégorie `06 MPC et guidage embarque`. Éditeur : préprint arXiv (math.OC), venue finale [SUPPOSÉ : inconnue]. DOI : 10.48550/arXiv.2501.14670. PDF : https://arxiv.org/pdf/2501.14670v2. Lu en entier. Clé proposée : `buerger2025etube`.

### Papier A2 — York, Geller & Woffinden, « Generalized Augmented-State Covariance Analysis for Spaceflight », AAS 25-098 (préprint NTRS, janv. 2025)
- **Problème** : LinCov « centrée navigation » qui ne modélise pas guidage, ciblage, replanification ni délais. Les auteurs la généralisent (GAUSCOV).
- **Motivation** : remplacer ou compléter le MC pour les GNC de vol habité (Orion, SPLICE, Dream Chaser cités dans l'introduction) ; outil SIGMA de la NASA JSC.
- **Méthode** : état augmenté vrai / estimé / référence / paramètres ; événements atomiques (propagation, mise à jour de mesure, incorporation de l'estimé, replanification, ciblage, actionnement) ; matrices de transfert $A,B$ pour chaque événement.
- **Ce qui bloque** : pas d'exemple, pas de validation par MC (Conclusions). Linéarité au premier ordre autour du nominal. Ciblage uniquement par contraintes d'égalité (éq. 110–131).
- **Ce que ça change pour nous (cand. 2, et cand. 1 critère 1)** :
  - Le passage « Gauss–Markov prescrit → vrai filtre » demandé ce cycle a ici sa **structure de référence**. Dans notre RTI, $\bar x_j\leftarrow\hat x_j$ est exactement l'« Estimate Incorporation » (éq. 67), et chaque résolution convexe est un « Targeting ». La distinction $P$ / $\hat P$ (éq. 7, 41–66) permet de reporter honnêtement un filtre RF/TRN désaccordé.
  - Pour Q35 : une LinCov de la chaîne (filtre RF 13 états de `tau_bias.py` + TRN + altimètre, guidage linéarisé autour du nominal de freinage, P21 quasi-affine) donnerait $D$ et $P$ à la porte de 50 m pour chaque case $\tau\times h_{\text{TRN}}$ en quelques secondes. Les 40 tirages par case ne seraient alors nécessaires que là où LinCov et MC divergent.
  - [SUPPOSÉ] Cette divergence est attendue précisément au seuil, à cause du saut TRN de ~1 km et de la saturation de la trust region. La carte « LinCov vs MC » serait en elle-même une figure du papier : là où le guidage cesse d'être linéaire.
  - Limite : pas d'inégalités actives (poussée max, plancher de 40 m). LinCov ne prédit pas un taux de succès à seuil, seulement des covariances.
- Pertinence Encelade : **4/5**. Catégorie `04 Incertitude - robuste, covariance, chance constraints` (ou `07 GNC systeme`). Éditeur : AAS (Univelt), préprint NTRS. DOI : aucun (NTRS ID 20250000396). PDF : https://ntrs.nasa.gov/api/citations/20250000396/downloads/GeneralizedAugmentedStateCov2.pdf. Lu en entier (20 p., théorie). Clé proposée : `york2025gauscov`.

### Papier A3 — Upadhyay, Ganguly & Chatterjee, « Exact Solutions to a Class of Constrained Optimal Control Problems via Lossless Convexification for Digital Control », arXiv:2607.12109v1 (13 juil. 2026, soumis à Automatica)
- **Problème** : problème de commande optimale (OCP) linéaire à contrainte annulaire sur la commande ; imposer les contraintes d'état pour **tout** $t$ et non aux seuls nœuds.
- **Motivation** : atterrissage propulsé, rentrée, atterrissage de quadrirotor ; violations entre les échantillons inacceptables.
- **Méthode** : LCvx continue [23] → commande et variable d'écart (slack) PWC → CSIP résolu exactement par optimisation globale sur $\tilde N$ instants (Th. 8), avec régularisation pour extraire l'optimiseur (Th. 11).
- **Ce qui bloque (§1, note 6)** : coût de l'optimisation globale, calcul hors ligne seulement.
- **Ce que ça change pour nous (cand. 3)** :
  - **Pas d'antériorité** pour P18 : $\rho$ ne dépend ni de l'état ni de la masse ; il n'y a pas de dynamique de masse, et $X$ est un sous-espace linéaire.
  - **Pas de contre-exemple** non plus : aucun comptage de nœuds lâches ; tightness seulement constatée (Fig. 3) sur 3 cas dont un avec borne haute active (§4.3).
  - Remarque utile : la PWC à discrétisation exacte **est** un problème en temps discret, donc la borne de $n_x-1$ nœuds lâches de luo2025dlcvx s'y applique (Th. 20 de Luo). Les auteurs n'invoquent pas ce lien et ne l'exploitent pas. Leurs 3 cas « serrés » sont cohérents avec le fait que les nœuds lâches sont rares génériquement. [SUPPOSÉ : non vérifié chez eux]
  - Retombée cand. 1 : le §4.4 (faisable aux nœuds, infaisable entre eux) justifie notre « critère de surface évalué en continu ». La méthode CSIP pourrait **certifier hors ligne** la trajectoire nominale de freinage (plancher 40 m, cône), pas les replanifications.
- Pertinence Encelade : **2/5**. Catégorie `01 LCvx - atterrissage propulse`. Éditeur : préprint arXiv (math.OC). DOI : 10.48550/arXiv.2607.12109. PDF : https://arxiv.org/pdf/2607.12109v1. Code : https://github.com/v-upadhyay/pow_des_csip (non ouvert). Lu en entier. Clé proposée : `upadhyay2026csip`.

## 4. Ce qui n'a pas marché
- API arXiv (`export.arxiv.org/api/query`) : en http, réponses vides ; en https, les requêtes `abs:"…"` multi-termes renvoient des résultats hors sujet ou vides (motion retargeting, quantum dots). Je suis passé par WebSearch puis `id_list=` pour les abstracts.
- MERL TR2024-174 (guidage de descente propulsée sous contrainte de chance, MERL) : proxy 403, voir §6.
- Mot-clé 3 : je n'ai trouvé aucun préprint 2025–2026 de guidage convexe de descente propulsée avec filtre de Kalman dans la boucle qui soit absent du registre (2512.07043 = kamath2025 et 2606.14776 = déjà listés). D'où le choix de A2 (méthode d'analyse) plutôt qu'un papier de guidage.

## 5. Livrables (`$SCRATCH/cycle1/veilleA/`)
- `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/veilleA/RAPPORT.md` (ce fichier)
- PDF et textes : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/veilleA/dl/p1/2501.14670.pdf`, `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/veilleA/dl/p2/lincov.pdf`, `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/veilleA/dl/p3/2607.12109.pdf` (+ `c.txt` dans chaque dossier)
- Outil : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/veilleA/tools/q.py` (analyse de l'Atom arXiv)

## 6. Papiers inaccessibles ou non lus
- MERL TR2024-174, https://merl.com/publications/docs/TR2024-174.pdf : proxy 403 (merl.com non autorisé). Probablement guidage de descente propulsée sous contrainte de chance (MERL, Di Cairano / Weiss), 2024 ; titre exact non vérifié. Il compte pour le cand. 2 ; à demander à Aug (domaine à autoriser) ou à chercher sur arXiv.
- Geller, Woffinden & York, « Generalized Reference Targeting for Spaceflight », AAS 25-099 (2025) : non cherché faute de temps. C'est la réalisation numérique de A2 ; à lire au prochain cycle, si possible sur NTRS.
- [SUPPOSÉ : abstract seulement] arXiv:2604.12956 (avril 2026), « Output-Feedback Safe Control of Discrete-Time Stochastic Systems with Chance Constraints » : CBF sur la croyance (estimé + covariance), bornes de Jensen. Candidat pour le cand. 2 (contrainte de porte imposée sur l'estimé avec marge de covariance).
- [SUPPOSÉ : abstract seulement] arXiv:2411.18004 (nov. 2024), « Lossless Convexification for Linear Systems with Piecewise Linear Controls » : garanties LCvx pour une commande affine par morceaux. Pertinent pour le cand. 3 (autre discrétisation que la PWC).

## 7. Questions pour Aug
1. Veux-tu une ablation « recherche linéaire sur $\bar x_0$ » (Buerger & Cannon, Alg. 1) contre notre règle $\Delta_j$ ? Elle coûte ~20–40 tirages du pire cas RF ; elle servirait à défendre la règle devant un relecteur.
2. Pour le cand. 2, une LinCov GAUSCOV (York et al.) de notre chaîne, utilisée pour présélectionner $\tau\times h_{\text{TRN}}$ et comparée au MC, te paraît-elle une meilleure section que 40 tirages par case sur toute la grille ?
3. Peux-tu autoriser merl.com, ou récupérer MERL TR2024-174 ?

## 8. Terrain : actus
Hors de mon rôle ce cycle. Aucune actu relevée.

---

## Critique croisée (cycle 1), Veille A, 03:27 heure de Paris

Les rapports reviewer, theoricien et veilleB ont été lus ; pour theoricien, seulement le §P18 en détail. Le rapport terrain n'a pas été lu, faute de temps. Je n'ai rien relancé : les jugements portent sur les fichiers et chiffres cités dans les rapports.

### K1. Conflit central (Reviewer 50–79 % contre Théoricien 100 %)
- **Réconciliation du Reviewer (C1) : vérifié par appariement, chiffres de `R/s_a.txt`, `R/s_b.txt` non relancés par moi. Utilité 5.**
  - Sur les mêmes 20 graines, l'EKF du Reviewer réglé avec les capteurs du Théoricien à 5 s donne 20/20. Les capteurs Orbilander à 5 s donnent aussi 20/20.
  - Le désaccord vient donc de la **cadence et du σ des mesures sous 1 km**, pas du modèle de filtre.
  - Objection : n = 20 par variante, borne basse de Wilson à 83,9 %. Ce n'est pas encore le critère de ≥ 150 tirages.
- **« 100 % du Théoricien » : plausible sous condition, faux comme énoncé général. Utilité 4.**
  - La faille relevée par le Reviewer est réelle : l'erreur d'estimé de `mc_kf.py` ne passe pas par la dynamique vraie, donc le NEES est cohérent par construction.
  - Une TRN à σ = 5 m n'est crédible qu'avec un lidar ou un NDL (Veille B).
- **Point de méthode nouveau, depuis ma perspective [SUPPOSÉ, testable à coût nul].**
  - Notre règle mesure le saut en unités **globales** $S_x$, à l'échelle du km.
  - Un à-coup d'estimé de 10–20 m juste avant les replanifications 36 et 38 (h ≈ 600 et 220 m, horizon de 2 à 4 nœuds) donne donc $\kappa\lVert S_x^{-1}\delta\rVert_\infty\ll\Delta_0$. La règle est **aveugle en fin d'horizon**, alors qu'à cette échelle le saut est grand devant la marge restante.
  - Remède : mettre $S_x$ à l'échelle de l'état restant (altitude, vitesse) ou de la taille de la porte.
  - C'est cohérent avec l'hypothèse du Reviewer : le lissage compte plus que le niveau d'erreur.

### K2. Que dit la littérature lue sur l'infaisabilité de fin d'horizon d'une RTI à contraintes terminales dures ?
- **Buerger & Cannon 2025 (lu en entier). Vérifié, utilité 4.** Leur faisabilité récursive (Th. 1) repose sur trois ingrédients qui manquent tous à notre RTI à horizon décroissant et à égalités terminales dures :
  1. un **ensemble terminal invariant** $\Omega$ avec un coût terminal (§VI, Lemmes 3–5), au lieu d'une égalité terminale ;
  2. un **repli** sur la solution précédente décalée quand le sous-problème est infaisable (Alg. 1, l. 19–21 et 24 : $v^\star\leftarrow0$, $v^0\leftarrow v^0_{\text{old}}$) ;
  3. un tube $\beta_0$ qui absorbe l'écart entre l'état nominal et l'état mesuré, à condition que $\mathcal S$ le contienne.

  Chez nous, avec 2 à 4 nœuds, 6 égalités terminales et un plancher de 40 m, le plan précédent décalé cesse d'être faisable dès que $\hat x$ bouge de 10–20 m : rien ne garantit la faisabilité. C'est une explication structurelle du mode (b) du Reviewer, compatible avec ses données mais non prouvée sur notre code.

  Remèdes que cette littérature soutient, par ordre de coût :
  - (i) **repli sur le plan précédent** quand la commande virtuelle dépasse $10^{-3}$, avec une poussée en boucle ouverte ou suivie. Cela sert aussi l'appel ESA 1-13409 cité par le Reviewer ;
  - (ii) **porte en ensemble terminal** (boîte ou ellipsoïde à 50 m / 1 m/s) au lieu d'égalités. Notre commande virtuelle est déjà une pénalité exacte (« porte molle » implicite). La vraie question est la **priorité** : plancher dur, porte molle, ce qui revient au remède du Reviewer ;
  - (iii) faire **plus d'itérations** aux deux dernières replanifications.
- **frey2024asrti (lu le 14 par d'autres, non relu). Plausible, utilité 3.**
  - Leur Th. 6 dit que l'erreur de la RTI croît comme le carré du saut de l'état initial (DECISION.md §0bis).
  - Leur schéma à plusieurs niveaux (« advanced-step ») justifie de converger les dernières replanifications (SCvx convergé) plutôt que de faire 3 itérations RTI.
  - Objection : aucun de ces papiers ne traite un **horizon décroissant**. Leurs garanties sont celles d'un horizon glissant avec ensemble terminal.
- **York et al. 2025 (GAUSCOV). Vérifié, utilité 3 (je relève de 2 à 3 la note du Reviewer).**
  - Ils ne disent rien sur l'infaisabilité : ciblage par égalités linéarisées, pas d'inégalités. Je suis d'accord avec le Reviewer sur ce point.
  - Mais la variable apparue cette nuit, la **cadence**, est exactement ce que la LinCov calcule à bas coût : $P$ à la porte en fonction de la cadence et de σ(h). C'est utile pour choisir les cases du MC, pas pour prédire le succès.

### K3. Le banc P18 du Théoricien est-il cohérent avec Luo et al. et Upadhyay et al. ?
- **B1, dégénérescence du banc 1-D : vérifié (algèbre directe). Utilité 4.** Elle invalide à juste titre les comptages du 14.
- **B3–B5 : plausible, cohérent avec Luo.** Utilité 2.
  - Plus de $n_x-1$ nœuds lâches n'apparaissent que quand le problème exact est **infaisable** et le relaxé faisable, y compris pour $\rho'=0$. Cela ne contredit pas la borne de Luo, qui suppose un exact faisable. Ce n'est donc pas un contre-exemple, et le Théoricien le dit lui-même.
  - Objection : ni lui ni moi n'avons relu les hypothèses exactes du Th. 20 (normalité, condition de contrôlabilité). Le seuil de $10^{-3}$ sur $\sigma-\lVert u\rVert$ reste un choix numérique.
- **Cohérence avec Upadhyay et al. 2026 (lu en entier).** Leurs 3 cas, dont un avec la borne haute active (§4.3), sont serrés à $10^{-8}$–$10^{-10}$ (Fig. 3), sans comptage de nœuds lâches. Cela va dans le même sens que « 0 nœud lâche quand $\rho(z)$ est active » (B4), mais n'apporte aucune preuve.
- **Mécanisme B6 (« brûler sans pousser » relève $\rho(z)$) : plausible, non observé.** Utilité 2. C'est le bon ingrédient pour une preuve d'extension du Th. 20, mais sans enjeu IAC. Je suis d'accord avec le Reviewer pour ne pas défendre le cand. 3 pour l'IAC 2027.

### K4. Mes propres affirmations, revues
- Ablation « recherche linéaire sur $\bar x_0$ » : je baisse l'utilité de 3 à 2, car le saut d'estimé n'est plus le mode dominant. Je la remplace par le test de K1 ($S_x$ à l'échelle de l'horizon restant) et par le remède (i) de K2 (repli). Les deux sont peu coûteux et visent le mode (b).
- orphee2023glass (Veille B) : je n'ai pas lu le papier. Si l'affirmation est exacte, elle tue l'idée d'un cand. 2 autonome. Elle **renforce** en revanche l'usage de LinCov et de la cadence comme axe propre.
