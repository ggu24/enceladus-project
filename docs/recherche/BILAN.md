# Bilan des nuits de recherche (10–26 nov. 2026)

*Écrit le 26 nov. 2026, cycle 1 (journal : [`journal/2026-11-26.md`](journal/2026-11-26.md)). Pièces du cycle : `scripts/2026-11-26/cycle1/` (un dossier par rôle). Les étiquettes sont des avis à valider par Aug et Tomohiro.*

Sigles : GNC (Guidance, Navigation and Control), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), SCvx (Successive Convexification), LCvx (Lossless Convexification), RTI (Real-Time Iteration : une à trois itérations convexes par replanification), MPC (Model Predictive Control), EKF (filtre de Kalman étendu), TRN (Terrain-Relative Navigation), IMU (centrale inertielle), MC (Monte Carlo), CP (borne basse de Clopper–Pearson, unilatérale à 90 %), T/W (rapport poussée/poids à la gravité d'Encelade), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics).

Chaînes : **A** (configuration des 17–18 nov.) ; **A″** = A + estimée du déficit de poussée $\hat\delta$ dans la borne $\min(1-\beta_j,1-\hat\delta)\,T_{\max}$ et dans la commande ; **A‴** = A″ + `nurel` (la réserve $\beta_j$ d'une replanification est libérée quand $\lVert\nu\rVert_\infty>10^{-3}$, $\nu$ = virtual control). Le « lemme A‴ » des journaux porte sur une **autre** variante, non codée (borne produit, notée BP ci-dessous). Campagnes : C0 (A, 17–18 nov.), C1 (A″, 21), C2 (A‴, 22), C3 (pilote du filet corrigé `fbv`, 23).

Étiquettes : **[PUBLIABLE]** (pré-enregistré ou descriptif, recalculé depuis les jsonl, portée écrite) ; **[À CONSOLIDER]** (mesuré mais post hoc, petit $n$, graines vues, ou théorie à reporter) ; **[EXPLORATOIRE]** (indicatif). Rien de ce qui repose sur un abstract seul, ou sur un résumé produit par un outil, n'est [PUBLIABLE].

---

## 1. En une page

**Problème traité.** « Problème choisi » est resté vide dans `CONSIGNES.md` ; depuis le 17 nov., les nuits travaillent sur **le n° 1 de `DECISION.md`, pris par défaut** : un papier d'application. Une chaîne de guidage SCvx (3-DoF, repère du site) mène un lander représentatif d'ENCORE (3 t, 500 N, Isp 370 s, T/W 1,47) des orbites halo/NRHO de Boone et al. au sol du pôle Sud d'Encelade, avec le CR3BP Saturne–Encelade comme vérité, un EKF à 12 états dans la boucle, et des MC pré-enregistrés. Une sous-section théorique (P25) traite la réserve de poussée et le déficit de poussée estimé en ligne.

**Les trois résultats principaux.**

1. **La chaîne pose, avec une fiabilité démontrée au site cartographié.** C2 (A‴, biais d'accéléromètre de 100 µg fixe dans le repère de navigation, déficit stratifié sur $[-2,+2]$ %) : **NRHO L2 390/390 (CP 99,41 %)**, **halo P3 230/230 (CP 99,00 %)**, à moins de 100 m du site **tel que la carte le place**. **Au site vrai, la meilleure borne est 93,1 % (370/390)** ; les manques sont associés à l'erreur de biais de carte. [PUBLIABLE sous portée : 3-DoF, IMU de type plateforme stabilisée, masse connue, sol lisse, TRN dès 30 km, latence non simulée] — [22](journal/2026-11-22.md), [24](journal/2026-11-24.md), recalculé cette nuit.
2. **Un déficit de poussée de moins de 1 % suffit à faire échouer la chaîne, et le compenser se mesure.** Sans compensation, le succès tombe à environ 50 % entre 0,5 et 0,8 % de déficit (30 tirages par niveau). Avec $\hat\delta$ (A″), les échecs passent de 32 à 3 sur 100 paires (H2, McNemar $p=1{,}5\cdot10^{-8}$), mais le confirmatoire de fiabilité de A″ s'arrête pour futilité (99/102, CP 93,6 %), campagne négative rapportée en entier. La règle `nurel` (A‴) fait ensuite passer les échecs de 7 à 0 sur 200 paires (H2′, $p$ = 0,0078), sans coût mesurable en ergols (−0,49 kg, IC 90 % [−0,99 ; +0,01]). [PUBLIABLE pour H2, H2′ ; seuil [À CONSOLIDER]] — [19](journal/2026-11-19.md), [21](journal/2026-11-21.md), [22](journal/2026-11-22.md).
3. **Le maillon faible n'est plus le convexe mais le filet écrit à la main en dessous.** Le filet du nœud 38 n'utilise qu'environ 60 % de l'autorité verticale ; le filet corrigé `fbv` rattrape 25/25 filets contre 13/25 (H3, $p=2{,}4\cdot10^{-4}$), sur A″ seulement et avec des paramètres choisis sur graines vues. [À CONSOLIDER] — [23](journal/2026-11-23.md).

![Bornes CP des campagnes aux deux critères](../figures/recherche/fig26_bilan_cp.png)

*Figure : bornes CP 90 % par campagne, site cartographié (rond plein) et site vrai (carré vide), seuil 99 % en pointillé ; panneau (b) : C3, conditionnel au déclenchement du filet ($n$ = 25), sans seuil. Script : `scripts/2026-11-26/cycle1/experimentateur/bilan_chiffres_v2.py`.*

**Les trois questions ouvertes les plus importantes.**

1. **Nouveauté.** Açıkmeşe, Carson & Bayard 2011 (IJRNC) n'a été lu que par son abstract, la thèse de Carson 2008 que par un résumé produit par un outil. Le principe d'une réserve de commande pour la rétroaction y est (avec re-solvabilité **prouvée**, partage fixe, état connu) ; CORTEX (2026) et Leung & Kolmanovsky (2023) aussi. Ce qui reste défendable : réserve fixée hors ligne **partagée** avec un estimé en ligne du déficit, plus libération déclenchée par le virtual control, mesurées par MC pré-enregistré (Q72).
2. **Portée IMU.** Avec un biais strapdown qui suit l'axe de poussée, 4/20 en exploratoire à 300 µg : le 99 % ne vaut que pour une IMU de type plateforme (Q90, Q92).
3. **Critère et véhicule.** Site cartographié (99 %) ou site vrai (≈ 93 %) en tête du papier (Q103) ? Lander de 3 t propulsé jusqu'au sol sans source publique, ou lander L4 ≈ 800 kg (Q109) ?

---

## 2. Résultats confirmatoires

Recalculés cette nuit **sans simulation** depuis les jsonl bruts par un script unique haché (`scripts/2026-11-26/cycle1/experimentateur/bilan_chiffres_v2.py`, sha dans `SHA_BILAN_CHIFFRES_v2.txt`) : **aucun écart chiffré** avec les journaux 17–24 et `ROADMAP.md` (arrondis seulement). Critère principal = contact, $h_{\min}>10$ m et distance au site cartographié $<100$ m ; site vrai = idem au site vrai (`scripts/2026-11-22/confirmatoire/stats_conf3.py` l. 27–33).

| Campagne | Chaîne | Orbite | Plan haché ? | $n$ | $k$ (carte) | CP 90 % | $k$ (site vrai) | CP 90 % | Filets | Décision |
|---|---|---|---|---|---|---|---|---|---|---|
| C0 | A | NRHO L2 | 190–419 non haché ; 440–499 et 730–789 hachés, préfixe intact, amendés en fin de fichier | 350 | 350 | 99,34 % | 329 | 92,03 % | 0 | CP ≥ 99 % (carte) |
| C0 | A | halo P3 | non haché | 230 | 230 | 99,00 % | 217 | 91,86 % | 0 | 0 échec |
| v4 (17 nov.) | A v4 | NRHO L2 | PREREG v4 (non revérifié) | 230 | 230 | 99,00 % | 218 | 92,37 % | 0 | pré-enregistrée, non décisionnelle, hors cumul C0 |
| Klumpp | K / A | NRHO L2 | haché, préfixe intact, amendé | 60 / 60 | 60 / 60 | 96,24 % | 57 / 55 | 89,20 / 85,09 % | 0 | 0 contre 0 (carte) ; site vrai 3 contre 1, $p$ = 0,31 |
| C1 | A″ | NRHO L2 | oui | 102 | 99 | 93,57 % | 93 | 86,43 % | 9 | **H1 rejetée** (futilité) |
| C1 | A (bras) | NRHO L2 | oui | 100 | 68 | 61,29 % | 64 | 57,18 % | 40 | **H2** : 30 contre 1, $p=1{,}49\cdot10^{-8}$ |
| C1 | A″ | halo P3 | oui | 230 | 224 | 95,47 % | 212 | 89,40 % | 14 | **H1′ rejetée** (6 échecs) |
| **C2** | **A‴** | **NRHO L2** | oui | 390 | **390** | **99,41 %** | 370 | 93,13 % | 2 | **H1 acceptée** |
| **C2** | **A‴** | **halo P3** | oui | 230 | **230** | **99,00 %** | 218 | 92,37 % | 3 | **H1′ acceptée** |
| C2 | A″ (bras) | NRHO L2 | oui | 200 | 193 | 94,18 % | 184 | 88,96 % | 15 | **H2′** : 7 contre 0, $p$ = 0,0078 |
| C3 | A″ | NRHO L2 | oui | 400 | 388 | 95,59 % | 365 | 89,16 % | 25 | pilote |
| C3 | A″ / A″+`fbv` | 25 paires à filet | oui | 25 | 13 / 25 | — | 12 / 23 | — | 25 | **H3 acceptée** : 12 contre 0, $p=2{,}44\cdot10^{-4}$ (conditionnel au déclenchement du filet : pas une fiabilité) |

- McNemar au site vrai : H2 28 contre 1 ($p=5{,}6\cdot10^{-8}$), H2′ 7 contre 0, H3 11 contre 0 ($p=4{,}9\cdot10^{-4}$) : **aucune conclusion ne change** [VÉRIFIÉ : `bilan_sortie_v2.txt`].
- Klumpp − A : +23,63 kg, IC 90 % [22,83 ; 24,44], Klumpp plus coûteux sur 60/60 paires. **À lire comme une mesure de la loi telle que calée** : à armes égales, au nominal, l'écart vaut 21,8 kg et vient du calage ([19](journal/2026-11-19.md) l. 14) ; ce chiffre-là est une soustraction de deux nominaux, sans IC.
- Tous les échecs au critère principal de C1, du bras A″ de C2 et de C3 passent par le filet (3/3, 32/32, 6/6, 7/7, 12/12).
- Prévisions déclarées (hachées) : 10/12 prévisions par intervalle ou seuil tenues, 7/9 prévisions probabilistes du bon côté (Brier 0,167, indicatif). Manquées : H1 de C1, « $p<10^{-8}$ » pour H2 (issue $1{,}49\cdot10^{-8}$), H1′ de C2 jugée improbable (0,35) et acceptée, maximum d'ergols de `fbv`. Biais systématique : **sous-estimation des effets non linéaires** quand on extrapole depuis un nominal ou un lemme.

## 3. Résultats exploratoires

| Résultat | Chiffres | Étiquette | Journal |
|---|---|---|---|
| Seuil de déficit sans remède | succès ≈ 50 % entre 0,5 et 0,8 % : 26/30 à 0,5 %, 9/30 à 0,8 % (0,69 % par interpolation) ; sans filet 19/30 et 0/30 (0,56 %). La « fourchette 0,55–0,7 % » est l'écart entre deux critères, pas une incertitude | [À CONSOLIDER] | [19](journal/2026-11-19.md), [22](journal/2026-11-22.md) |
| Ablation de A″ | la borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$ seule donne +9,6 m de $h_{\min}$ [7,4 ; 11,7] à 2 % | [À CONSOLIDER] | [20](journal/2026-11-20.md) |
| Sur-poussée | 30/30 à −1 % et −2 %, −0,4 kg (débit honnête) | [À CONSOLIDER] | [20](journal/2026-11-20.md) |
| Biais d'IMU | prior de l'EKF non couvrant : 19/30 (100 µg), 0/30 (300 µg) ; prior cohérent 10/10 ; biais lié au véhicule 300 µg : 4/20 (18/20 dans le repère du site) | [EXPLORATOIRE] (limite principale) | [20](journal/2026-11-20.md) |
| Voie verticale | biais d'altimètre inobservable avec le biais de carte ; perte d'altimètre sous 2 km : 30/30 | [À CONSOLIDER] | [19](journal/2026-11-19.md) |
| Poussée minimale | gratuite jusqu'à $\chi$ = 0,4 au nominal (arc singulier) ; MC $\chi$ = 0,6 : 30/30, +4,0 kg | [À CONSOLIDER] | [19](journal/2026-11-19.md) |
| TRN tardive (`htrn=5`) | A‴ 59/60 contre A″ 54/60 | [EXPLORATOIRE] | [22](journal/2026-11-22.md) |
| Temps de calcul | médiane 0,28–0,37 s par replanification au sol, pire appel 11,9 s ; solveur ≈ 4 %, discrétisation 68 % | [EXPLORATOIRE] | [22](journal/2026-11-22.md) |
| T/W | 1000 N : nominal 213,8 kg, MC à réglage gelé 19/20 ; 400 N : 4/10 (ergols) : **le réglage ne se transporte pas en T/W** | nominaux [PUBLIABLE] descriptifs ; MC [À CONSOLIDER] | [23](journal/2026-11-23.md) |
| `wvp` (priorité verticale sous saturation) | 8 → 9 sur 12 graines vues | [EXPLORATOIRE], non adopté | [24](journal/2026-11-24.md) |

## 4. Théorie

Inventaire complet (27 résultats, énoncés, hypothèses, emplacements, attaques d'un relecteur) : `scripts/2026-11-26/cycle1/theoricien/BILAN_SECTION_THEORIE.md`. Les principaux :

| Résultat | Énoncé court | Statut au 26 nov. | Étiquette |
|---|---|---|---|
| Lemme 1 de P25 (test suffisant) | si $m_j(\delta x_j)(1+\alpha\bar a_{\max}T_j)\le\eta_j$, avec $\eta_j=(f_j-\varphi)\min_{k\ge j}\bar a_k$, le sous-problème $\mathcal P_j$ est faisable avec $\nu\equiv0$ ; $m_j$ convexe | **prouvé, relu ligne à ligne cette nuit** ; 3 retouches à reporter (R1 relaxation non serrée de la référence, R2 **signe** : $\delta x_j^{\text{eff}}=\delta x_j-\sum_k\Phi(t_j,t_{k+1})D_k$, R3 construire $\Phi_j$, $L_j$ sur le modèle discret) ; jouet : 259 certificats vrais, 259 faisables, test conservateur | [PUBLIABLE] comme lemme, après R1–R3 ; **test par replanification, pas faisabilité récursive** |
| Prop. 1 (24 nov.) | sous A″, $\eta_j=\big[(\beta_{j'}-\hat\delta)^+-(\beta_j-\hat\delta)^+\big]\min_{k\ge j}\bar a_k$ : un déficit **estimé** consomme la réserve ; nulle dès $\hat\delta\ge\beta_{j'}$ | prouvé, vérifié numériquement (écart $10^{-16}$), mode RTI | [PUBLIABLE] |
| Cor. 1, condition (C) | sous `nurel` global, marge au plan suivant $(f_{j^+}-\varphi_r)\min\bar a_k$ ; (C) tient après un seul déclenchement dans 75–78 % des descentes déclenchées (mesure indirecte, post hoc) | Cor. 1 prouvé ; (C) non structurelle | §6 dans son ensemble [À CONSOLIDER] |
| Prop. 2 (`nurel` local) | libérer seulement sur $[j_r,j_r^+)$ rend (C) vraie par construction | prouvé, **non testé** | travaux futurs |
| Détection par $\nu$ ; (Hλ′) | infaisable ⇒ $\nu\ne0$ (immédiat) ; pas de fausse alarme si $\lambda$ dépasse la norme duale des multiplicateurs (kerrigan2000soft) | (Hλ′) **contrôlé a posteriori** sur 5–7 sous-problèmes (marge ×10), pas sur un domaine borné ; zone muette $10^{-6}\le\lVert\nu\rVert_\infty\le10^{-3}$ : 2,6 % des replanifications | [À CONSOLIDER] ; corriger « not checked » dans le papier |
| Lemme 0′ | le prior de l'EKF doit couvrir le biais réel | esquisse + mesures (10/10 cohérent, 4/19 à 300 µg) | [À CONSOLIDER] |
| Lemme 0″ | observabilité des 6 états de biais selon la rotation de la poussée | prouvé (algèbre linéaire) | outil, pas contribution |
| Borne produit BP (ex-« lemme A‴ ») | quantile de $\hat\delta$ dans la borne, sur un événement de probabilité $\ge1-\varepsilon_{\text{risk}}$ | (i)–(ii) prouvés ; (iii) esquisse ; **ne couvre pas la chaîne testée** | [EXPLORATOIRE] |
| Lemme A.1 (borne d'arrêt du filet) | contact à $w_{\text{td}}\le v_{\text{td}}$ exige $w_0^2\le v_{\text{td}}^2+2\bar a_{\text{up}}h_0$ | prouvé, relu ; prédit Q104 à 0,02 m/s (après coup) ; seuil de couche limite à corriger en $a_{zc}/k_v$ (R7) | [PUBLIABLE] (classique : outil de diagnostic) |
| Prop. A.2 (`fbv`) | arrêt au-dessus de $h_{\text{fb}}$ sous saturation | (i) **fausse à la lettre si $\delta>0$**, vraie pour $\delta\le8{,}7$ % ; (ii) demande $(k_{\text{fb}}-1)a_{\text{phys}}\ge\delta u_{\max}$ ($\delta\le12$ % à 500 N) ; 1-D, état parfait | [À CONSOLIDER] |
| Condition (S) | si $h_{\text{stop}}<H_G$, le filet touche en freinant | règle empirique, post hoc (24/25) | [EXPLORATOIRE] |
| LCvx local, $T_{\min}$ | $B_{u,k}^\top y_k\ne0\Rightarrow\lVert u_k\rVert=\sigma_k$ ; $T_{\min}$ gratuit jusqu'à $\chi$ = 0,4 | prouvé (local) ; vérifié numériquement (un nominal) | [À CONSOLIDER] |

Les corrections de la relecture touchent **le texte, pas le code** : le code ne calcule ni $\delta x^{\text{eff}}$ ni le certificat $m_j$, et applique déjà le seuil $a_{zc}/k_v$ (`mc_final_vert2.py` l. 227, 250, 421–431) [VÉRIFIÉ : Ingénieur, grep]. Aucun chiffre MC ne change.

**Où en sont les méthodes convexes sur ce point.** Pour garantir qu'une replanification convexe reste faisable quand l'estimé saute et que la poussée est inconnue, les travaux lus utilisent tous **une marge fixe, dimensionnée au pire cas, et un ensemble terminal invariant** : resserrement fixe de la borne de commande chez iskender2026asr (éq. 17e, ensemble terminal absent des MC, Rem. 7), tubes à section fixe (buerger2025etube, dey2026adtube), emboîtement des ensembles admissibles pour un horizon décroissant (stamouli2024shrink, Th. 1, état connu), marge stochastique de manette (ridderhof2021thesis), partage fixe de la commande avec re-solvabilité prouvée (Carson 2008, ch. 5 [SUPPOSÉ : résumé d'outil]), planification à $0{,}8\,a_{\max}$ puis suivi à $a_{\max}$ (wijayatunga2026cortex, §3.1–3.2), marge $u_{\max}$ consommée par la rétroaction, hors ligne (shrivastava2026masto). Trois raisons rendent ces outils peu adaptés ici : la contrainte exacte $\lVert u\rVert/(1-\delta)\le T_{\max}$ couple un paramètre aléatoire et un biais d'IMU corrélé (une contrainte de chance exacte n'est pas convexe, ses remplacements sont conservateurs) ; la covariance de navigation **dépend du plan** (altitude de TRN, modulation de $\lVert u\rVert$) ; et, dans une RTI, les défauts de la référence deviennent des sauts **endogènes** que les preuves robustes supposent bornés a priori. Ce qui reste ouvert : une marge **estimée en ligne et rendue sur signal du solveur** avec faisabilité récursive prouvée ; une garantie de détection quand la pénalité exacte tombe près de la limite d'autorité. La piste la plus courte pour JGCD : prouver puis tester la Prop. 2.

## 5. Ce qui a été faux

Liste complète (29 lignes, 10 prévisions manquées) : `scripts/2026-11-26/cycle1/reviewer/BILAN_blocs_reviewer.md` §5 et `BILAN_blocs_reviewer_v2.md` §5. Les plus graves :

| Ce qui était écrit | Ce qui est vrai | Trouvé |
|---|---|---|
| C0 « pré-enregistré » au standard de C1–C3 | 190–419 jamais haché ; 440–499 et 730–789 hachés puis amendés dans le même fichier (préfixe intact) ; code haché après le premier tirage | 24 et 26 nov. |
| « 99 % de fiabilité » sans préciser le site | 99 % au site cartographié ; 93,1 % au mieux au site vrai | 24 nov. |
| « Le convexe consomme 23,6 kg de moins que Klumpp » | 21,8 kg à armes égales, entièrement dû au calage | 19 nov. |
| « Le freinage tolère 0,55–0,7 % de déficit » | 4 échecs sur 30 dès 0,5 % ; la fourchette est l'écart entre deux critères ; `ROADMAP.md` portait encore « 0,6–0,75 % » | 22 et 26 nov. |
| Les tableaux de synthèse couvrent toutes les campagnes pré-enregistrées | la campagne v4 du 17 nov. (230/230) manquait | 26 nov. |
| « Lemme A‴ » présenté avec la chaîne A‴ | il porte sur une variante non codée (BP) | 26 nov. |
| $\delta x^{\text{eff}}=\delta x_j+\sum\Phi D_k$, « le signe est sans effet » | signe moins, et il compte ($m_j(\delta+s)\ne m_j(\delta-s)$) | 26 nov. |
| Thèse de Carson « lue » (veille de cette nuit, premier jet) | résumé produit par WebFetch : ne compte pas comme lu | 26 nov. |
| « Nous dimensionnons la réserve en ligne » | $\beta^\star$ est fixé hors ligne ; seul $\hat\delta$ est en ligne | 26 nov. |
| Figure F2 : « 1–3 RTI iter. », « fixed horizon » | jusqu'à 6 itérations RTI après une libération et un SCvx complet au changement de mode (jusqu'à 62 itérations RTI sur une descente) ; temps final fixe mais horizon décroissant | 26 nov. |
| Relaxation « exacte sur les commandes exécutées » | 2 plans sur 660 auraient été inexacts ; d'où le garde-fou | 19 nov. |
| Pire latence ≤ 0,95 s | pire appel 11,9 s (0,95 s était un maximum de médianes) | 22 nov. |

**Leçons de méthode.** (1) Hacher plan **et** code avant le premier tirage, et mettre les amendements dans un fichier séparé, haché et daté. (2) Recalculer chaque chiffre depuis les jsonl avec un script unique. (3) Toujours rapporter les deux critères. (4) Un lemme n'est pas une prévision de taux de succès. (5) Ne pas extrapoler un coût depuis le nominal. (6) Toute campagne pré-enregistrée entre dans le tableau, décisionnelle ou non. (7) Un nom désigne un seul objet. (8) « Lu » veut dire lu par nous, en entier. **Ce qui a marché** : campagnes négatives rapportées en entier (C1), règle de futilité, recalcul indépendant par un second rôle, rejeux d'identité, errata dans le journal plutôt que réécriture silencieuse.

## 6. Ce qui est solide, ce qui est fragile

| Énoncé | Étiquette |
|---|---|
| C2 A‴ : 390/390 et 230/230 (site cartographié), plans hachés et identiques, rejeux exacts de graines | [PUBLIABLE] |
| Site vrai 370/390 (93,13 %) et 218/230 comme co-critère | [PUBLIABLE] |
| H2, H2′, futilité de C1 ; co-critère (c) non tenu en P3-D (3/86), à déclarer | [PUBLIABLE] |
| C0 (350/350, 230/230) avec son statut ; campagne v4 en ligne non décisionnelle | [PUBLIABLE] avec statut ; aucune décision n'en dépend |
| Klumpp comme mesure de la loi calée | [PUBLIABLE] ; hors abstract |
| Mécanisme du déficit, Prop. 1 ; Lemme 1 de P25 (après R1–R3) ; Lemme A.1 | [PUBLIABLE] |
| Seuil de déficit ; P25/(C) ; (Hλ′) ; lemme 0′ ; `fbv` (H3) ; Prop. A.2 ; $T_{\min}$ ; MC T/W | [À CONSOLIDER] |
| Reproductibilité (versions non figées, code MC hors paquet, C0 non rejoué) | [À CONSOLIDER] |
| Strapdown 4/20 ; `htrn=5` ; temps de calcul ; `wvp` ; condition (S) ; borne produit BP | [EXPLORATOIRE] |
| **Nouveauté de `nurel`/P25** face à Açıkmeşe 2011, Carson 2008, CORTEX, Leung & Kolmanovsky | [EXPLORATOIRE] : la contribution défendable est l'application et la mesure (MC pré-enregistrés), pas le principe d'une réserve |
| Lander 3 t, 500 N, 370 s | fragile : pas de source publique ; atelier L4 de l'ESA à l'ESTEC les 8–10 déc. 2026 à suivre |

## 7. Ébauche d'abstract IAC 2027 (v2.5, 310 mots)

*Partie de la v2.4 du Reviewer, avec deux retouches du Théoricien (« consume » réservé au déficit estimé ; seuil de virtual control) et une de l'Expérimentateur (formulation du seuil). La citation d'Açıkmeşe, Carson & Bayard repose sur un abstract et un résumé d'outil : **à vérifier sur le texte avant soumission, ou à retirer**. Limite IAF : 400 mots, sans tableau ni figure.*

> **Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**
>
> We present an orbit-to-ground guidance chain for a representative 3-t, 500-N lander (thrust-to-weight ratio 1.47) descending from the Boone libration-point orbits of the Saturn–Enceladus restricted three-body problem to the south polar terrain. Successive convexification re-solves the braking problem with a 12-state extended Kalman filter in the loop, including map-bias states and terrain-relative navigation from 30 km. The study is three-degree-of-freedom, with known mass and smooth terrain.
>
> Each replan withholds a thrust reserve fixed offline, as in fixed control partitions of robust model predictive control (Açıkmeşe, Carson and Bayard) and in released or stochastic margins (Leung and Kolmanovsky; Ridderhof and Tsiotras). In exploratory runs, success fell to about 50 % between 0.5 and 0.8 % of unmodelled thrust deficit (30 runs per level), which the reserve must then absorb. An accelerometer-based thrust-efficiency estimate (cf. Green and Lindberg) enters the authority bound and the commanded thrust. This chain stopped for futility in a pre-registered campaign (99/102 runs; one-sided 90 % Clopper–Pearson lower bound 93.6 %). After post-hoc replays, we added one rule: when virtual control in the convex subproblem exceeds a threshold, the reserve of that replan is released, with the terminal set unchanged. Recursive feasibility is not established; the effect is measured.
>
> In a second pre-registered campaign, with a 100 µg accelerometer bias fixed in the navigation frame, as on a stabilised platform, and a thrust deficit stratified over [−2, +2] %, 390/390 NRHO-L2 runs landed within 100 m of the mapped site (lower bound 99.41 %, meeting the 99 % target), as did 230/230 halo runs (99.00 %). Relative to the true site, which also requires estimating the map bias, the bound is 93.1 % (370/390). Against the earlier chain on 200 paired seeds, failures fell from 7 to 0 (exact McNemar p = 0.0078) at no measurable propellant cost. A strapdown bias following the thrust axis is not covered.

**Calendrier.** IAC 2027 : Poznań (Pologne), 27 sept.–1er oct. 2027 [VÉRIFIÉ : iafastro.org/events/iac/]. Le call for papers 2027 n'est pas publié ; la date limite était le 28 février en 2025 et en 2026, donc **probablement fin février 2027** [SUPPOSÉ].

## 8. Manques pour le papier

Papier v0.4 : `scripts/2026-11-24/cycle1/reviewer/PAPIER_IAC_v0_4.md` (16 176 mots). Détail : `scripts/2026-11-26/cycle1/reviewer/BILAN_blocs_reviewer.md` §6.

- **Bloquants** : nouveauté (lire Açıkmeşe 2011 et Carson 2008) ; lander sans source publique ; critère (Q103) ; longueur (viser ≈ 8 000 mots [SUPPOSÉ : pas de limite IAF trouvée] : §9 et annexe A en annexe ou retirés).
- **Importants** : §2 (orbites de Boone, ΔV, F1) partiel et §5 vide ; §7 (statut de C0, ligne v4) ; Lemme 1 (R1–R3), Prop. A.2 ($\delta\le8{,}7$ %), seuil $a_{zc}/k_v$, « (Hλ′) checked a posteriori » ; renommer BP et les hypothèses du lemme (L1)–(L6) ; F2 à corriger (itérations, horizon, noms de code) ; ablation « réserve constante sans `nurel` » ou « not tested » ; 15 références sur 34 à vérifier ; citer CORTEX et MASTO au §6.6 ; une phrase sur L4.
- **Pour un dépôt de code (JGCD)** : figer les versions (Python 3.13, NumPy 2.5.3, SciPy 1.18.1, CVXPY 1.9.3, CLARABEL 0.11.1, numba 0.68.1), mettre le code MC dans le paquet, rejouer au moins une graine en échec par campagne.

## 9. Questions pour Aug et pour Tomohiro / TUM

| Rang | Question | Pour |
|---|---|---|
| 1 | (Q72) Obtenir Açıkmeşe, Carson & Bayard 2011 (IJRNC, doi:10.1002/rnc.1613) et la thèse de Carson 2008 (PDF ouvert sur Caltech, bloqué par le proxy de la nuit) | Aug |
| 2 | (Q103) Critère de tête : site cartographié (99 %) avec le site vrai (93 %) dans l'abstract ? | Aug |
| 3 | (Q109, Q21) Un seul lander (3 t) ou aussi L4 (≈ 800 kg) ? Paramètres publics d'ENCORE ? | Tomohiro / TUM |
| 4 | (Q90) IMU d'ENCORE : plateforme ou strapdown, classe de biais ? | Tomohiro / TUM |
| 5 | (Q92, Q71) Moteur à manette, fixe ou pulsé ? Dispersion de poussée ? | Tomohiro / TUM |
| 6 | (Q95) Altitude réaliste de début de TRN ? | Tomohiro / TUM |
| 7 | (Q94) `nurel` empirique pour l'IAC, Prop. 2 et estimation conjointe pour JGCD ? | Aug + Tomohiro |
| 8 | (Q70, Q76) Poussée minimale et rallumage ? | Tomohiro / TUM |
| 9 | (nouvelle) Figer un dossier `paper/` (ou une archive Zenodo) avec le code du papier, les tables de graines, les jsonl et un `SHA256SUMS` unique ? | Aug |

## 10. Reproductibilité

Détail : `scripts/2026-11-26/cycle1/ingenieur/SECTION_REPRODUCTIBILITE.md` et `TABLE_SHA.md`.

- **Empreintes** : 659 lignes SHA de 123 fichiers vérifiées : 470 OK, 91 OK après relocalisation, 11 OK sur préfixe (amendement en fin de fichier), 24 version antérieure, 57 absents (nominaux `.pkl`, figures, fichiers `/tmp` de sessions passées), **6 échecs, tous hors du chemin confirmatoire** [VÉRIFIÉ : `verif_sha.py`].
- **Code du papier** = `scripts/2026-11-21/cycle4/pilote/code/` + `scripts/2026-11-23/cycle3/ingenieur/PATCH_code_papier_v4.diff`. Le code de C3 n'a que la partie `mc_final_vert2.py` du patch v4 ; la partie `mc_term_TR.py` (options `tmax=`, `tb=`, `tlead=`, test de faisabilité) est inerte par défaut : rejeu de 5006 avec le fichier patché, 0 différence [VÉRIFIÉ].
- **Rejeux exacts** (0 différence hors champs de temps) : C1 L2 1100, C2 L2 3100, C2 P3 3500, C3 5006 (filet + `fbv`) ; `stats_conf3.py` redonne `STATS_conf3.txt` octet pour octet. C0 n'a pas été rejoué (autre code, `mc_final.py`). Le kernel `de430.bsp` n'est pas nécessaire aux MC.
- **Commande** (graine L2 3100 de C2, A‴ ; `W` = code du papier, `S=docs/recherche/scripts`) :

```sh
nice -n 10 python $W/mc_final_vert2.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$S/2026-11-22/confirmatoire/DELTAS_v3.csv sb=9.80665e-4 dhat=3 dhf=rls gb=1 hsub=1 nurel=1e-3 i0=3100 n=1 out=REJEU_C2_3100.jsonl
```

- **Coût** : C1 + C2 + C3 = 1 687 tirages, 9,4 h CPU. `pyproject.toml` ne fixe aucune version ; la stabilité sous une autre version de CLARABEL n'est pas testée (elle peut changer l'écart de relaxation sur l'arc singulier, donc le garde-fou). Tests du paquet : `python -m pytest -q tests` → 35 passed.

## 11. Suite proposée

**IAC 2027.** Décembre : Aug tranche Q103 et Q109, obtient Açıkmeşe 2011 et Carson 2008 ; réécrire le positionnement après lecture. Décembre–janvier : v0.5 (corrections de ce bilan, §2 et §5, coupe vers ≈ 8 000 mots, F2 et F3 corrigées). Janvier : exploratoire déclaré « réserve constante plus grande sans `nurel` » (≤ 60 graines). Février : figer l'abstract avec Tomohiro et Stéphanie, soumettre. Ensuite, si accepté : confirmatoire strapdown pré-enregistré avec filtre à biais lié au véhicule, s'il tient en pilote.

**JGCD.** Estimation conjointe de $\delta$ et du biais dans l'EKF (6 états de biais) ; biais strapdown comme cas nominal ; faisabilité récursive (Prop. 2 prouvée puis testée en MC apparié contre `nurel` global) ; filet intégré au convexe ; relief, 6-DoF ; latence simulée avec un solveur compilé ; condition préalable : Açıkmeşe 2011 et Carson 2008 lus en entier.
