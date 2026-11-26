# BILAN.md — blocs du Reviewer, v2 (26 nov. 2026, cycle 1, après critique croisée)

Ce fichier remplace, pour les sections 3bis, 4 et 5, `BILAN_blocs_reviewer.md`. Les sections 1, 6, 7 et 9 de la v1 restent valables ; les seuls ajouts sont listés en fin de fichier. Sources des autres rôles : `../DIGEST_RAPPORTS.md` et les dossiers `../experimentateur/`, `../ingenieur/`, `../theoricien/`, `../veille/`.

Sigles : MC (Monte Carlo), CP (borne de Clopper–Pearson unilatérale à 90 %), EKF (filtre de Kalman étendu), TRN (Terrain-Relative Navigation), IMU (centrale inertielle), MPC (Model Predictive Control).

**Collision de nom à corriger partout.** « A‴ » désigne deux choses dans le dossier :
- la chaîne testée, A″ + `nurel` (journal/2026-11-21.md l. 292) ;
- la variante « δ dans l'EKF + borne produit », qui n'est ni codée ni testée (même journal, l. 281).

Le « lemme A‴ » porte sur la seconde. Je propose de garder A‴ pour la chaîne testée et de renommer la variante **A⁗-EKF** (ou « variante conjointe ») [VÉRIFIÉ : lecture des deux lignes].

---

## 0. Critique croisée (Reviewer sur les 4 autres rôles)

Colonnes : V = vérifié, P = plausible, F = faux ; utilité de 1 à 5.

| Rôle | Affirmation | Jugement (preuve) | Util. | Objection principale |
|---|---|---|---|---|
| Expé | Script unique haché, aucun écart avec les journaux 17–24 | P (je n'ai pas relancé `bilan_chiffres.py` ; les 8 bornes CP que j'ai recalculées concordent) | 5 | Le script doit être versionné à côté de `BILAN.md`, avec son sha, sinon il ne sert à rien |
| Expé | C3 `fbv` 25/25 → CP 91,20 % | V ($0{,}1^{1/25}$ = 0,9120, recalculé) | 2 | **À ne pas publier comme fiabilité** : c'est une borne conditionnelle à « filet déclenché », sur des paires sélectionnées. Écrire seulement « 25/25 vs 13/25, p = 2,4e-4 » |
| Expé | PREREG de C0 (440–499, 730–789) et Klumpp : hachage actuel ≠ hachage enregistré | V (`bilan_sortie.txt` l. 3–5) ; **expliqué par l'Ingénieur** : le contenu haché est un préfixe du fichier actuel, les amendements sont en bas | 5 | Statut à écrire : « haché puis amendé en fin de fichier ; préfixe intact ». Il faut encore dater chaque amendement par rapport au premier tirage, sinon Klumpp perd aussi son « figé avant tout tirage neuf » |
| Expé | Campagne v4 (500–729, 230/230, configuration à poids de ν, 17 nov.) absente des tableaux | V (journal/2026-11-17.md l. 27) | 5 | **Tiroir à fichiers** : une campagne pré-enregistrée doit apparaître, même si elle n'est pas décisionnelle. Ajouter une ligne au tableau §8.0 avec son statut |
| Expé | Prévisions : 10/12 tenues par intervalle, Brier 0,167 sur 9 | P | 2 | n = 9 : chiffre anecdotique. Il cache le biais systématique du §5.2 (sous-estimation des effets non linéaires avant C2) |
| Ingé | Rejeux exacts de 4 graines (1100, 3100, 3500, 5006), `stats_conf3.py` octet pour octet | V pour 3100 (`log_rejeu_C2.txt` : EXIT 0, i = 3100, ok, 221,631 kg) ; P pour les autres | 5 | 4 graines sur ≈ 1 400 tirages confirmatoires : la reproductibilité est montrée, pas l'absence de dérive. Ajouter le rejeu d'au moins une graine en échec par campagne |
| Ingé | Versions non figées (Python 3.13, CVXPY 1.9.3, CLARABEL 0.11.1), chaîne MC hors paquet | V (déclaré, `pytest.txt`) | 4 | Bloquant pour un dépôt de code JGCD : fichier de verrou (`requirements.lock`) et code MC dans le paquet |
| Ingé | C0 non rejoué (autre code, `mc_final.py`) | V (déclaré) | 4 | C0 devient le résultat le moins reproductible : une raison de plus de ne fonder aucune décision sur C0 |
| Ingé | `mc_term_TR.py` non patché en C3 | P | 3 | Préciser au §7 quel fichier de code porte chaque campagne (table code → campagne) |
| Ingé | 57 SHA « ABSENT », 6 « ÉCHEC » hors confirmatoire | P | 3 | Lister les 6 échecs dans le bilan ; aucun ne doit toucher un chiffre du papier |
| Théo | Prop. A.2 (i) fausse à la lettre si δ > 0, vraie pour δ ≤ 8,7 % ; (ii) demande $(k_{\rm fb}-1)a_{\rm phys}\ge\delta u_{\max}$ | P (raisonnement relu dans `BILAN_SECTION_THEORIE.md` l. 83–84, pas refait) | 4 | Sans effet sur nos tirages (δ ≤ 2 %), mais l'énoncé du papier doit porter l'hypothèse |
| Théo | Signe de $\delta x^{\rm eff}$ faux (LV2 l. 203, ROADMAP l. 220 : « + Σ Φ D_k ») | P (ROADMAP l. 220 porte bien « + » [VÉRIFIÉ] ; la dérivation n'est pas refaite) | 4 | Le Théoricien doit dire si le certificat codé utilise le bon signe ; sinon, les 0 faux positifs sur 800 sont à revérifier |
| Théo | « Lemme A‴ » ≠ chaîne A‴ testée | V (J21 l. 281 contre l. 292) | 5 | Le papier ne doit présenter aucune théorie comme couvrant `nurel` ; seuls P25/(C) post hoc s'y appliquent |
| Théo | (Hλ′) écrit « not checked » dans le papier, alors qu'il est vérifié a posteriori sur 5 sous-problèmes | V (J22 l. 148–150 : ν ≈ 1e-11, marge ×10) | 3 | Écrire « checked a posteriori on 5 feasible subproblems », pas « verified » : 5 cas sur des milliers |
| Théo | Jouet P25 : 259 certificats vrais, conservateur (~60 % des non-certifiés faisables) | P | 3 | C'est un jouet : [À CONSOLIDER], pas un argument pour la chaîne |
| Théo | 16 collisions de notation | P | 3 | Utile pour la v0.5 ; priorité aux collisions δ / δx_j et A‴ |
| Veille | 3 papiers lus en entier (shrivastava2026hsk, shrivastava2026masto, wijayatunga2026cortex) | V (PDF et texte présents dans `veille/dl/` ; en-têtes arXiv:2610.12906v1 et 2611.30244v1 lus) | 4 | MASTO (23 nov. 2026) est très récent : il faut le citer pour la marge $u_{\max}$ « consommée par la rétroaction », qui est notre mécanisme dans un autre contexte |
| Veille | HSK sur NRHO L1 Saturne–Encelade | V (`h.txt` l. 21, 110) ; « cite Boone » non vérifié | 3 | Bonne référence de contexte pour §2 |
| Veille | CORTEX : planifie à 0,8 $a_{\max}$, suit à $a_{\max}$ | V (`c.txt` l. 650, 769) | 4 | Troisième antériorité de « réserve fixe libérée » : la règle `nurel` est une pratique connue appliquée à la re-solvabilité, pas une idée nouvelle |
| Veille | Thèse de Carson 2008 « lue » (partage fixe $u_o/u_f$, 10 % d'erreur de poussée) | **F comme « lu en entier »** (WebFetch = résumé d'un petit modèle, pas le texte ; règle du CONTEXTE) ; contenu P | 5 | Tag [SUPPOSÉ : résumé d'outil]. Rien de tiré de Carson ne peut être [PUBLIABLE] |
| Veille | Formulation : « Carson réserve une autorité fixe ; nous la dimensionnons en ligne par l'estimé et la libérons » | **Partiellement F** : notre profil $\beta_j=\beta^\star$ est fixé hors ligne ; seul $\hat\delta$ est en ligne, dans la borne $\min(1-\beta_j,1-\hat\delta)$ | 4 | Formulation proposée : « a reserve fixed offline, shared with an online deficit estimate, and released for one replan when virtual control is needed » |

---

## 3bis. Ce qui est solide / ce qui est fragile (v2)

| Énoncé | Étiquette | Pourquoi (v2 : changements en gras) | Journal |
|---|---|---|---|
| C2 A‴ : L2 390/390 (CP 99,41 %), P3 230/230 (99,00 %), site cartographié | [PUBLIABLE] | Plans C1–C3 hachés et identiques (Expé) ; **rejeu exact de 3100 et 3500, `stats_conf3.py` redonne `STATS_conf3.txt` octet pour octet (Ingé)** ; versions logicielles non figées, à déclarer | [22](journal/2026-11-22.md), [24](journal/2026-11-24.md) |
| Site vrai : 370/390 (93,13 %), P3 218/230 (92,37 %) | [PUBLIABLE] comme co-critère | Recalculé trois fois (Expé, Ingé, Reviewer) | [24](journal/2026-11-24.md) |
| H2′ (7–0, p = 0,0078) ; H2 C1 (30–1, p = 1,5e-8 ; marges 32 → 3) ; futilité C1 | [PUBLIABLE] | **Rejeu exact de 1100 (C1)** | [21](journal/2026-11-21.md), [22](journal/2026-11-22.md) |
| Co-critère (c) non tenu en P3-D (3/86) | [PUBLIABLE] (à déclarer) | Issue négative pré-enregistrée | [23](journal/2026-11-23.md) |
| C0 configuration A : 350/350, 230/230 | [PUBLIABLE] avec statut | **190–419 jamais haché ; 440–499 et 730–789 hachés puis amendés en fin de fichier (préfixe intact) ; non rejoué (autre code)**. Aucune décision ne repose sur C0 | [17](journal/2026-11-17.md), [24](journal/2026-11-24.md) |
| **Campagne v4 (17 nov., 500–729, poids de ν, 230/230)** | [PUBLIABLE] comme ligne du tableau, non décisionnelle | **Pré-enregistrée, absente des synthèses : à reporter** (ν déplacé vers les nœuds 16–24) | [17](journal/2026-11-17.md) |
| Klumpp : 60/60 contre 60/60, +23,63 kg [22,83 ; 24,44] ; site vrai K 3 contre A 1 (p = 0,31) | [PUBLIABLE] comme mesure de la loi mise en œuvre | 21,8 kg viennent du calage ; **le hachage du PREREG est amendé : dater l'amendement A2 avant de garder « figé avant tout tirage neuf »** | [18](journal/2026-11-18.md), [19](journal/2026-11-19.md) |
| Mécanisme « déficit < 1 % consomme la réserve » ; Prop. 1 | [PUBLIABLE] (mécanisme, algèbre) ; seuil 0,55–0,7 % [À CONSOLIDER] | Inchangé | [19](journal/2026-11-19.md), [24](journal/2026-11-24.md) |
| Lemme P25 v2 / condition (C) | [À CONSOLIDER] | **Relu par le Théoricien : juste, mais 6 retouches, dont le signe de $\delta x^{\rm eff}$ (= $\delta x_j-\sum\Phi D_k$) et une relaxation serrée supposée (effet ~5e-5)** ; vérifier le signe dans le certificat codé | [17](journal/2026-11-17.md), [24](journal/2026-11-24.md) |
| **« Lemme A‴ » (variante borne produit)** | [EXPLORATOIRE] pour le papier IAC | **Ne porte pas sur la chaîne testée** ; point (iii) seulement esquissé | [21](journal/2026-11-21.md) |
| (Hλ′) pénalité exacte (pas de fausse alarme de `nurel`) | [À CONSOLIDER] | **Vérifié a posteriori sur 5 sous-problèmes faisables (ν ≈ 1e-11)** ; corriger « not checked » | [22](journal/2026-11-22.md) |
| Lemme 0′ | [À CONSOLIDER] | Inchangé | [20](journal/2026-11-20.md) |
| Pilote `fbv` (H3 : 25/25 contre 13/25) | [À CONSOLIDER] | Graines vues pour les paramètres, A″ seulement ; **rejeu exact de 5006 (filet + `fbv`)** ; **ne pas publier la CP 91,2 %** | [23](journal/2026-11-23.md) |
| Prop. A.2 (filet `fbv`) | [À CONSOLIDER] | **(i) vraie seulement pour δ ≤ 8,7 % ; (ii) sous $(k_{\rm fb}-1)a_{\rm phys}\ge\delta u_{\max}$ ; seuil de couche limite $a_{zc}/k_v$** | [23](journal/2026-11-23.md) |
| Lemme du filet 1-D, condition (S), Lemma 2 | [À CONSOLIDER] / Lemma 2 [EXPLORATOIRE] (esquisse, hypothèse de suivi violée) | Théoricien T19 | [23](journal/2026-11-23.md) |
| Strapdown 4/20 ; `htrn=5` ; temps de calcul ; `wvp` | [EXPLORATOIRE] | Inchangé | [20](journal/2026-11-20.md), [22](journal/2026-11-22.md), [24](journal/2026-11-24.md) |
| **Nouveauté de `nurel`/P25** | [EXPLORATOIRE] | **IJRNC 2011 : abstract seulement ; thèse de Carson : résumé d'outil seulement ; trois antériorités pratiques de « réserve fixe libérée » (Leung & Kolmanovsky, Carson, CORTEX) ; MASTO, marge consommée par la rétroaction.** La contribution défendable est l'application et la mesure (MC pré-enregistrés), pas le principe | [24](journal/2026-11-24.md) ; `veille/RAPPORT_VEILLE.md` |
| **Reproductibilité** | [À CONSOLIDER] | **470/659 SHA OK + 102 relocalisés ou préfixes ; 57 absents, 6 échecs hors confirmatoire ; versions non figées ; code MC hors paquet** | `ingenieur/SECTION_REPRODUCTIBILITE.md` |
| Lander (3 t, 500 N, 370 s) | fragile, hors étiquette | Inchangé ; atelier L4 de l'ESA à l'ESTEC (8–10 déc. 2026, Veille) : à suivre | Q109 |

---

## 4. Abstract v2.4 (`abstract_v2_4.txt`, 296 mots hors titre [VÉRIFIÉ : wc -w], 0 mot interdit [VÉRIFIÉ : grep -c])

Changements depuis la v2.3 :
- (a) La réserve est dite « fixed offline », ce qui corrige la formulation de la Veille.
- (b) Le positionnement cite les partitions fixes du MPC robuste (Açıkmeşe, Carson et Bayard) à côté de Leung & Kolmanovsky et de Ridderhof & Tsiotras. Cette citation repose sur l'abstract IJRNC 2011 et sur un résumé d'outil de la thèse : [SUPPOSÉ]. **Aug doit vérifier la phrase sur le texte avant soumission**, ou la retirer.
- (c) La phrase Ménou / Blackmore est retirée pour la longueur ; seul « with the terminal set unchanged » est gardé. Elle reste au §1 du papier.
- (d) Rien sur `fbv`, Klumpp ou le lemme A‴.

**Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**

We present an orbit-to-ground guidance chain for a representative 3-t, 500-N lander (thrust-to-weight ratio 1.47) descending from the Boone libration-point orbits of the Saturn–Enceladus restricted three-body problem to the south polar terrain. Successive convexification re-solves the braking problem with a 12-state extended Kalman filter in the loop, including map-bias states and terrain-relative navigation from 30 km. The study is three-degree-of-freedom, with known mass and smooth terrain.

Each replan withholds a thrust reserve fixed offline, as in fixed control partitions of robust model predictive control (Açıkmeşe, Carson and Bayard) and in released or stochastic margins (Leung and Kolmanovsky; Ridderhof and Tsiotras). In exploratory runs, braking tolerated only 0.55–0.7 % of unmodelled thrust deficit, which silently consumes this reserve. An accelerometer-based thrust-efficiency estimate (cf. Green and Lindberg) enters the authority bound and the commanded thrust. This chain stopped for futility in a pre-registered campaign (99/102 runs; one-sided 90 % Clopper–Pearson lower bound 93.6 %). After post-hoc replays, we added one rule: when the convex subproblem needs virtual control, the reserve of that replan is released, with the terminal set unchanged. Recursive feasibility is not established; the effect is measured.

In a second pre-registered campaign, with a 100 µg accelerometer bias fixed in the navigation frame, as on a stabilised platform, and a thrust deficit stratified over [−2, +2] %, 390/390 NRHO-L2 runs landed within 100 m of the mapped site (lower bound 99.41 %, meeting the 99 % target), as did 230/230 halo runs (99.00 %). Relative to the true site, which also requires estimating the map bias, the bound is 93.1 % (370/390). Against the earlier chain on 200 paired seeds, failures fell from 7 to 0 (exact McNemar p = 0.0078) at no measurable propellant cost. A strapdown bias following the thrust axis is not covered.

IAC 2027 : Poznań, du 27 sept. au 1er oct. 2027 [VÉRIFIÉ : iafastro.org]. Date limite probable des abstracts : fin février 2027 [SUPPOSÉ : 28 février en 2025 et en 2026 ; call 2027 non publié] ; 400 mots au plus.

---

## 5. Ce qui a été faux (v2)

Le §5.1 de la v1 (lignes 1–20) est conservé. On ajoute :

| # | Ce qui était écrit | Ce qui est vrai | Trouvé par | Gravité |
|---|---|---|---|---|
| 21 | PREREG de C0 (440–499, 730–789) et de Klumpp « hachés » | Hachés **puis amendés** dans le même fichier (préfixe intact) ; 190–419 jamais haché | Expé + Ingé, ce cycle | haute (§7 du papier) |
| 22 | Les tableaux de synthèse couvrent toutes les campagnes pré-enregistrées | La campagne v4 du 17 nov. (500–729, 230/230) manque | Expé, ce cycle | haute (tiroir à fichiers) |
| 23 | $\delta x^{\rm eff}=\delta x_j+\sum\Phi D_k$ (LV2 l. 203, ROADMAP l. 220) | Signe moins | Théo, ce cycle | moyenne : vérifier le certificat codé |
| 24 | Prop. A.2 (i) : « saturation and $k_{\rm fb}\ge1$ give $a\ge\min(a_{\rm req},a_{\rm phys})$ » | Vrai pour δ = 0 ; sous (A3), seulement pour δ ≤ 8,7 % | Théo | faible en pratique, à corriger dans l'énoncé |
| 25 | « Lemme A‴ » présenté avec la chaîne A‴ | Il porte sur une variante non codée (collision de nom) | Théo, vérifié Reviewer | haute (risque de survente de la théorie) |
| 26 | (Hλ′) « not checked » (papier v0.4) | Vérifié a posteriori sur 5 sous-problèmes (J22 l. 150) | Théo | faible (dans l'autre sens : sous-vente) |
| 27 | Thèse de Carson « lue » | Résumé d'outil seulement : ne compte pas comme lu | Reviewer, ce cycle | haute pour la nouveauté |
| 28 | « Nous dimensionnons la réserve en ligne » (formulation de nouveauté proposée) | $\beta^\star$ est fixé hors ligne ; seul $\hat\delta$ est en ligne | Reviewer, ce cycle | moyenne |
| 29 | CP 91,2 % pour `fbv` (tableau Expé) | Borne conditionnelle sur paires sélectionnées : ce n'est pas une fiabilité | Reviewer, ce cycle | moyenne |

Leçons ajoutées :
9. Un hachage n'a de valeur que si le fichier haché reste figé. Les amendements vont dans un **fichier séparé**, haché et daté.
10. Toute campagne pré-enregistrée entre dans le tableau de synthèse, décisionnelle ou non.
11. Un nom (A‴) désigne un seul objet. Le texte doit dire quel lemme couvre quel code.
12. « Lu » veut dire lu par nous, en entier. Un résumé produit par un outil reste [SUPPOSÉ].

---

## Ajouts aux sections 6 (manques) et 9 (suite) de la v1

- Bloquant JGCD, important IAC : verrou des versions, code MC dans le paquet, rejeu d'une graine en échec par campagne (Ingé).
- Important : ligne v4 au tableau §8.0 ; statut « haché puis amendé » au §7 ; signe de $\delta x^{\rm eff}$ ; hypothèse δ ≤ 8,7 % dans la Prop. A.2 ; renommer la variante A‴ ; (Hλ′) « checked a posteriori on 5 subproblems » ; citer MASTO et CORTEX au §6.6.
- Question pour Aug : la thèse de Carson 2008 (Caltech, PDF ouvert mais bloqué par le proxy) peut-elle être déposée dans `papiers/` ? Avec l'IJRNC 2011, c'est la lecture prioritaire avant l'abstract.
