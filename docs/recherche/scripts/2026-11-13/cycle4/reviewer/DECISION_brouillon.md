# DECISION — les 3 meilleurs problèmes, côte à côte (BROUILLON)

*Brouillon écrit par le Reviewer, cycle 4 de la nuit du 13 nov. 2026 (v2 après la critique croisée de 04:35 : O9 rempli, antériorités corrigées, **le recommandé est numéroté n° 1** ; dans ce brouillon, les colonnes et sections restent dans l'ordre 2, 1, 3, à réordonner par la nuit du 14), pour que la nuit du 14 nov. le finalise en `docs/recherche/DECISION.md`. Rien ici n'est décidé : chaque verdict est un **avis à valider par Aug et Tomohiro**. Les liens sont relatifs à `docs/recherche/`.*

**Sigles** (définis une fois) : GNC (Guidance, Navigation and Control), LCvx (Lossless Convexification, convexification sans perte), SCvx (Successive Convexification), SOCP (Second-Order Cone Program), RTI (Real-Time Iteration, une résolution convexe par pas), MPC (Model Predictive Control), RL (Reinforcement Learning), BO (optimisation bayésienne), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), KKT (conditions de Karush-Kuhn-Tucker), IPOPT (Interior Point OPTimizer), MC (Monte Carlo), TCM (Trajectory Correction Maneuver), HDA (Hazard Detection and Avoidance), FDIR (Fault Detection, Isolation and Recovery), DDTO (Deferred-Decision Trajectory Optimization), PMP (principe du maximum de Pontryagin), T/W (rapport poussée/poids à la gravité d'Encelade), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics), L-CSS (IEEE Control Systems Letters).

**Légende des verdicts** : [PISTE SÉRIEUSE] = preuves mesurées sur notre code ou tirées de sources lues en entier ; [À CREUSER] = plausible, mais une antériorité ou une mesure clé manque ; [ÉCARTÉ] = mort, avec la raison. Rien de ce qui repose sur un abstract seul n'est classé [PISTE SÉRIEUSE].

---

## 0. En une minute

- Après trois nuits d'exploration (11, 12, 13 nov.), **aucun problème de recherche ouvert n'a survécu** : une vingtaine de candidats se sont tous ramenés à un réglage scalaire (voir §6) ([journal du 13](journal/2026-11-13.md), « Résumé de la nuit » ; [PROBLEMES.md](PROBLEMES.md), « Classement »).
- Ce qui reste est **un papier IAC 2027 d'application, solide et chiffré** : guidage convexe, en chaîne vérifiable, depuis les orbites halo/NRHO de Boone, Sánchez & Lizy-Destrez (ASR 2026, arXiv:2510.12421) jusqu'au repos au pôle Sud d'Encelade. Aucune chaîne d'optimisation **convexe** « orbite CR3BP → sol » n'a été trouvée (arXiv, NASA, hors arXiv par la Veille A au cycle 4). Mais l'**architecture** existe : Orbilander descend déjà directement d'une halo L1 de période 3 par une désorbitation à l'apoapse, sans orbite basse (NTRS 20205008712, Terrain, cycle 4). Des chaînes halo/NRHO → sol non convexes sont publiées, dont une coécrite par S. Lizy-Destrez (Miceli et al., GLEX 2020) (§2.3) ([journal du 13](journal/2026-11-13.md), cycle 3, §1).
- **Recommandation (§5)** : candidat 1 = le papier de bout en bout, **L4 (600–800 kg) en lander principal**, ENCORE (3 t, T/W 1,47) en cas de stress, avec le lemme P18 et une « carte de trivialité » comme contenu théorique. **Pas de MPC + RL** (§7).
- **O9 tranchée (§4bis)** : le SCvx joint n'apporte **aucun gain d'ergols** sur une chaîne séquentielle (ciblage d'un périapse, puis freinage SCvx). Les 4 kg d'écart mesurés par le Théoricien viennent surtout du choix de $t_{\text{lead}}$ et de l'arrêt du code, pas du couplage. **La contribution n° 1 devient une « chaîne séquentielle vérifiable et ses enveloppes, depuis les orbites de Boone, deux landers »**, pas un « optimum joint ».

---

## 1. Tableau comparatif

| | **Candidat 2** — Papier de bout en bout (L4 principal, ENCORE stress) | **Candidat 1** — Le même + lemme P18 + carte de trivialité (**recommandé**) | **Candidat 3** — Second sujet théorique : LCvx en temps discret avec borne de poussée dépendant de la masse (P18 discret) |
|---|---|---|---|
| **Énoncé court** | Chaîne SCvx/LCvx de l'apoapse des 4 orbites de Boone jusqu'au repos au pôle Sud, en CR3BP Saturne–Encelade, pour deux classes de landers, avec sections de robustesse chiffrées | Candidat 2, plus : un lemme LCvx sans perte pour $\lVert T\rVert \le \rho(m)$, $\rho' \ge 0$ ; des propositions « quand la décision de robustesse est scalaire » | Borner le nombre de nœuds où la relaxation $\lVert u_k\rVert \le \sigma_k \le \rho(z_k)/e^{z_k}$ est lâche, en temps discret, quand la borne dépend de l'état ; contre-exemple si $\rho' < 0$ |
| **Preuves** | SCvx convergé sur 4 orbites (mesuré, reproduit à 0,01 kg) ; T/W, blow-down, RTI, coupure mesurés | Idem + `notes/preuve_P18.md` (relue) + mesures de monotonie | Luo, Spada & Açıkmeşe (lu en entier) ; relaxation mesurée à $10^{-8}$–$5\cdot10^{-4}$ près ; comptage de ce cycle : 4 nœuds lâches (≤ 6), tous sur le coast (§4.3) |
| **Déjà fait** | Briques standard ; architecture directe halo → sol (Orbilander 2020) ; chaînes non convexes (Miceli/Lizy-Destrez 2020, Ivanyukhin 2020) | P18 = extension d'une demi-page du Cor. 2 de Blackmore et al. (SCL 2012) ; Kunhippurayil 2021 ne le couvre pas | Cas borne constante (Luo et al.) ; bornes dépendant de l'état : à vérifier |
| **Nouveau** | Chaîne convexe séquentielle vérifiable depuis les 4 orbites de Boone, deux landers, enveloppes (horaire, terminal), et ce qui casse le schéma lunaire | + lemme et résultat structurel honnête | Borne discrète pour $\rho(z)$, ou contre-exemple discret pour $\rho' < 0$ |
| **Première expérience** | O9 fait (§4bis) → nominal séquentiel avec $t_f$ libre et marge à la falaise de $t_{\text{lead}}$ | O9 + vérif. discrète du lemme sur 40 nœuds avec blow-down | Recherche d'un contre-exemple discret à $\rho' < 0$ (double intégrateur, puis notre freinage) |
| **Risque** | Faisabilité faible ; acceptation IAC faible à moyenne ; JGCD élevé (O5) ; contribution 1 abaissée par O9 et Orbilander | Idem ; le lemme ne peut qu'ajouter | **Élevé** : corollaire possible, preuve non planifiable à la nuit, pas de papier IAC seul |
| **10 nuits** | Oui, juste (≈ 6 nuits d'indispensables) | Oui si le lemme discret tient en 1 nuit | Non comme papier seul ; oui comme section si on renonce à la preuve générale |
| **Optimisation** | Fort | Fort | Moyen |
| **Théorie** | Faible | Moyen | **Fort** (si ça marche) |
| **Incertitude** | Moyen (MC, réserve, TCM, coupure) | Moyen à fort (conditions de trivialité) | Nul |
| **MPC + RL** | Nul | Nul, mais **explique pourquoi** | Nul |
| **IAC 2027** | Fort (C1.4/C1.5/C1.10) | **Le plus fort** | Faible (plutôt L-CSS / ACC) |
| **Verdict** | [PISTE SÉRIEUSE] | [PISTE SÉRIEUSE] (**recommandé**) | [À CREUSER] |

Sources du tableau : sections 2–4 ci-dessous ; grille [`scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md`](scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md) §1 ; plan [`scripts/2026-11-13/cycle3/reviewer/plan_papier.md`](scripts/2026-11-13/cycle3/reviewer/plan_papier.md).

---

## 2. Candidat 2 — Papier d'ingénierie de bout en bout, L4 principal, ENCORE cas de stress

### 2.1 Énoncé

Guider un lander depuis l'apoapse des orbites de Boone (NRHO L1, NRHO L2, halo de période 3, butterfly ; `CONSIGNES.md`, « Cadre ») jusqu'au repos au pôle Sud d'Encelade, en CR3BP Saturne–Encelade exact, par une chaîne convexe vérifiable : désorbitation par ciblage d'un périapse, vol balistique de ~6 h, freinage SCvx à poussée bornée (le SCvx joint ne gagne rien, §4bis), suivi d'une RTI pendant le freinage et d'une phase terminale LCvx (divert, coupure + chute libre pour L4). Deux landers : **L4** (600–800 kg, le concept ESA, coupure + chute libre ; rapport du comité L4 §5.1.2, §4.3.2.1, `esaL4report2024` au [registre](LITTERATURE.md)) et **ENCORE** (3 t, 500 N, Isp 370 s, 274 kg d'ergols, T/W 1,47 ; **aucune source publique**, `simulation/descent.py:31-35`, Q16).

### 2.2 Preuves (mesurées ou lues en entier)

| Fait | Chiffre | Source |
|---|---|---|
| SCvx convergé sur 4 orbites | NRHO L2 219,62 kg (124 it.) ; NRHO L1 219,50 kg ; halo P3 216,54 kg ; butterfly 235,68 kg ; désorbitation 3,06–4,58 m/s | journal du 11 (cycles 1–2), repris dans [`plan_papier.md`](scripts/2026-11-13/cycle3/reviewer/plan_papier.md) §A, l. « 4. Nominal » |
| Reproductibilité | 219,622 kg / 124 it. (L2) et 219,505 kg / 113 it. (L1) **reproduits** avec `iters=200 tb=1800 t_lead=900` ; la commande par défaut (`apoapsis_scvx.py:87`) ne converge pas (40 it., 255,4 kg) | [`grille_decision_v3.md`](scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md) §3, logs `run_*.log` du cycle 3 |
| $J_2$ Cassini ($5{,}56\cdot10^{-3}$ au lieu de $2{,}5\cdot10^{-3}$) | −0,37 kg (L2), −0,88 kg (L1) : crédibilité, pas conclusions | idem §3, runs c et e ; Q17 |
| Rôle du T/W | 1,47 → 273 m/s ; 2,95 → 242 m/s ; saturation vers T/W ≈ 3 ; 800 kg → 51,9 kg | journal du 11 (cycle 5), [ROADMAP](ROADMAP.md) « Acquis » |
| Erreur d'horaire | 97,7 % de la dispersion le long du flot ; $t_f$ libre absorbe +20 km pour +0,8 kg ; à $t_f$ fixé, +50 kg | journal du 11 (cycle 3) |
| RTI du freinage | ≤ 0,01 kg du convergé jusqu'à 20 km / 10 m/s, sans trust region étroite | [journal du 13](journal/2026-11-13.md), cycle 1, §1 ; P21 |
| Coupure + chute libre (L4) | cône $(\lVert v_c\rVert+z\sigma_v)^2+2g(h_c+z\sigma_h)\le v_{\max}^2$ ; $\sigma_h \lesssim 1$ m pour 1 m/s ; coupure à 4 m gratuite | P17 ([PROBLEMES.md](PROBLEMES.md)) |
| Enveloppe terminale | $\lvert v_z\rvert_{\max}(h)$ analytique à 0,5 % près ; divert de 60 m ≤ 0,93 kg | [journal du 13](journal/2026-11-13.md), cycle 3, §2 |
| Panne franche d'altimètre | 1 capteur : 0 % sur une panne type IM-1 ; 2 capteurs dissemblables + stationnaire de 20 s : 99–100 % pour ≤ 1,35 kg | P20 ; karlgaard2025 (lu en entier) |
| Manque dans la littérature | seul GNC d'atterrissage publié pour Encelade : 94,1 % de succès sur 1000 MC contre ≥ 99 % requis | konstantinidis2020, §V.D, §VI (lu via WebFetch) |
| Besoin d'agence | ESA 1-13230 « Guidance and Control Design for Enceladus Lander » ; NRHO comme orbite de largage | [journal du 13](journal/2026-11-13.md), cycle 3, §4 (**preuve faible** : agrégateurs ; Bayon IAC-25 : résumé) |

### 2.3 Ce qui est déjà fait (antériorités)

- **Briques standard** : LCvx (Açıkmeşe & Ploen 2007), SCvx (mao2016, lu en entier), dilatation du temps (Szmuk & Açıkmeşe 2018, lu en entier, registre « Nuit du 10 nov. »), RTI (Diehl et al. 2005, [SUPPOSÉ : de mémoire]).
- **Descentes depuis une orbite, par les agences** : Argonaut (capolupo2026julia, §2.1 : départ du périlune à 30 km, désorbitation non simulée) ; Chandrayaan-3 (kumar2025ch3pdt, §III-A : LCvx écarté pour le calcul, collocation de Radau) ; HLS (craig2020, p. 17–18 : NRHO → orbite basse de 100 km, 3 révolutions de poursuite DSN) ; Woffinden 2022 (NRHO → sol lunaire analysé sans TCM). Tous lus en entier ([journal du 13](journal/2026-11-13.md), cycle 3, §1).
- **Précédent direct de notre architecture (séquentiel)** : **Orbilander** (rapport de concept NASA, NTRS 20205008712, lu par le Terrain au cycle 4) : halo L1 de période 3 → désorbitation à l'apoapse → périapse à 5 km → freinage de ~20 min, sans orbite basse, correction à l'allumage du freinage. C'est **exactement la structure séquentielle** que l'O9 désigne comme équivalente au joint. Notre descente directe depuis l'apoapse est donc défendable (Q28), mais elle n'est **pas nouvelle**.
- **Chaînes halo/NRHO → sol non convexes** : **Miceli, Fossà, Beauregard & Lizy-Destrez, GLEX 2020** (programmation non linéaire avec Dymos ; **l'encadrante d'Aug est coautrice**, à citer et à situer avec elle) [SUPPOSÉ : abstract seulement] ; Ivanyukhin 2020 (IOP) [SUPPOSÉ : abstract seulement] ; Mahajan & Condon 2022 (AAS 22-063, NRHO → sol lunaire, lu en entier le 10 nov., registre « Nuit du 10 nov. ») ; Pontani & Caruso 2025 (guidage enchaîné quasi optimal sur la Lune, lu en entier par la Veille A au cycle 4 ; clé à ajouter au registre).
- **Aucune chaîne convexe** désorbitation + vol balistique + freinage trouvée hors arXiv (Veille A, cycle 4).
- **Phase terminale** : divert par atteignabilité (tomita2026), tubes robustes (kamath2025), DDTO / HALO (hayner2023halo, lu en entier).
- **Non fouillés** : JGCD hors arXiv, littérature chinoise ([journal du 13](journal/2026-11-13.md), cycle 3, §1, « Conséquence »).

### 2.4 Ce qui serait nouveau

Une étude de faisabilité **propre à Encelade** : **une chaîne convexe séquentielle vérifiable** (ciblage, puis SCvx/LCvx et RTI du freinage, puis terminal), avec ses **enveloppes** (sensibilité à l'horaire, falaise en $t_{\text{lead}}$, enveloppe terminale), depuis les 4 orbites CR3BP de Boone, pour deux classes de landers, et convexe là où Orbilander et Miceli et al. ne le sont pas, et ce qui casse le schéma lunaire (vitesse circulaire au sol ~169 m/s contre 1,68 km/s au début du freinage de Chandrayaan-3 ; descente directe depuis l'apoapse sans orbite de navigation, Q28). **Pas** « la première chaîne convexe de bout en bout » ; **pas** un « optimum joint » (O9) ; **pas** une architecture nouvelle (Orbilander) ; **pas** une méthode nouvelle.

### 2.5 Première expérience

**O9 / Q30 : faite au cycle 4** (§4bis). Prochaine expérience : la chaîne séquentielle avec $t_f$ libre (O7). Elle doit trancher deux points : (i) le joint et le séquentiel coïncident-ils au même $t_{\text{lead}}$ quand ils sont tous deux convergés ? (ii) quelle marge prendre par rapport à la falaise en $t_{\text{lead}}$ (aujourd'hui −60 s coûtent +24,5 kg) ?

### 2.6 Risque

- **Faisabilité** : faible (toutes les briques tournent).
- **Acceptation** : faible à moyenne à l'IAC (55 % d'acceptation à l'IAC-26 ; « purely planned projects are not suitable », FAQ IAF : [journal du 13](journal/2026-11-13.md), cycle 3, §4) ; élevée en JGCD (O5 : contribution méthodologique mince).
- **Objections chiffrées** (O1–O9) : [`plan_papier.md`](scripts/2026-11-13/cycle3/reviewer/plan_papier.md) §B. Les plus graves : O4 (pas de MC non linéaire ni d'IPOPT), O1 (lander non sourcé), O9 (joint inutile ?), O3 (pas d'excentricité).
- **Concurrence** : un industriel livrera la même chaîne pour 1-13230 ; un contrat attribué en 2027 ne publiera vraisemblablement pas avant l'IAC 2027 [SUPPOSÉ].

### 2.7 Faisabilité en 10 nuits (si Aug décide le 16 nov. ; exécution 16 → 25 nov.)

| Nuit | Date | Travail | Objection traitée |
|---|---|---|---|
| 1 | 16 nov. | O9 bis : séquentiel et joint convergés au même $t_{\text{lead}}$, puis passage du nominal en séquentiel ; $J_2$ Cassini dans une branche d'Aug ; valeurs par défaut reproductibles + test de non-régression | O9, O2, O6 |
| 2 | 17 nov. | $t_f$ libre (dilatation du temps, un facteur par phase) + critère d'arrêt KKT (P4) ; relancer les 4 orbites | O7, O6 |
| 3 | 18 nov. | L4 paramétré (600, 700, 800 kg ; balayage du T/W) ; ENCORE en stress ; figure ergols–T/W | O1 |
| 4 | 19 nov. | Enveloppe terminale refaite avec la masse à la porte issue d'un SCvx arrêté à la porte ; $T_{\min}$ harmonisé ; P20 intégré | — |
| 5–6 | 20–21 nov. | MC non linéaire de 1000 tirages : TCM → RTI du freinage → terminal à $h_c$ fixé, deux landers (~40 SOCP par tirage, pas de SCvx complet) | O4 |
| 7 | 22 nov. | Référence IPOPT (CasADi, même discrétisation) sur NRHO L2 | O4 |
| 8 | 23 nov. | Vérité excentrique ($e$ = 0,0047), guidage CR3BP inchangé | O3 |
| 9 | 24 nov. | Marge (une nuit saute toujours) ; sinon O3 complété | — |
| 10 | 25 nov. | Figures 1–8, tableaux 1–4, ébauche d'abstract (2800 caractères, sans figure) | — |

Pas de marge si O3 doit être complet : c'est O3 qui tombe en « perspective » si une nuit saute ([`grille_decision_v3.md`](scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md) §4).

### 2.8 Intérêt pour Aug et pour l'IAC 2027

- **Optimisation** : fort (SCvx en CR3BP, LCvx, RTI, $t_f$ libre, IPOPT en référence). **Théorie** : faible. **Incertitude** : moyen (MC, réserve $\beta$, TCM, contrainte de chance de coupure, inactive). **MPC + RL** : nul (§7).
- **IAC 2027** (Poznań, 27 sept. – 1er oct. 2027 ; résumé vers fin février 2027 [SUPPOSÉ : par analogie avec 2026]) : fort. Sessions C1.4 / C1.5 / C1.10 ; aucun papier de guidage d'atterrissage sur Encelade dans les sessions IAC-25/26 parcourues ; L4 d'actualité (atelier ESTEC 8–10 déc. 2026) ([journal du 13](journal/2026-11-13.md), cycle 3, §4).

**Verdict** : [PISTE SÉRIEUSE] (socle des candidats 1 et 2). Avis à valider par Aug et Tomohiro.

---

## 3. Candidat 1 — Le même, avec le lemme P18 et la carte de trivialité (recommandé)

### 3.1 Énoncé

Le candidat 2, plus deux contributions affichées :

1. **Lemme P18** : la relaxation LCvx $\lVert T\rVert \le \Gamma \le \rho(m)$ reste sans perte quand la poussée maximale baisse avec la masse consommée ($\rho' \ge 0$, alimentation en blow-down) ; la borne $\sigma \le \rho(e^z)/e^z$ est exactement convexe en $z = \ln m$ si et seulement si $\rho(0) \le 0$ ([`notes/preuve_P18.md`](notes/preuve_P18.md), §4, §6, §8).
2. **Carte de trivialité** : chaque décision de robustesse (instant d'arrivée $t_f$, réserve de poussée $\beta$, instant de commutation multi-tirs, hauteur de coupure $h_c$, ordonnancement HDA, nombre d'itérations embarquées, seuil FDIR) se ramène à un réglage scalaire monotone ou unimodal, **avec la condition qui le garantit** ($t_f$ libre ; monotonie en $\beta$ ; $\Phi_{\text{cov}} \le 1$ ; quasi-affinité du freinage pour la RTI ; seuil programmé $k\sigma_{\text{diff}}(h)$). C'est le tableau 3 du [plan](scripts/2026-11-13/cycle3/reviewer/plan_papier.md).

### 3.2 Preuves

- Tout ce qui est au §2.2.
- **P18** : preuve écrite par le Théoricien et relue juste par le Reviewer (cycle 4 du 12 nov.) ; vérification numérique sans perte à $\le 5\cdot10^{-4}$ (tir unique, $k$ = 0,2 et 0,4) et $10^{-8}$–$10^{-4}$ (2–3 tirs) ([`notes/preuve_P18.md`](notes/preuve_P18.md), §7). Blow-down de bout en bout : $k$ = 0,2 faisable à $t_b$ = 1800 s pour +8 kg, $k$ = 0,4 infaisable avec 500 N (P14) ; plage réaliste $k$ ≈ 0,26–0,74 (degroot1997, lu en entier).
- **Monotonie / unimodalité mesurées** : $\beta$ = 2,2 % protège $\bar\delta$ = 2 % pour +0,62 kg (P11) ; coût unimodal en l'instant de commutation (P14, cycle 3) ; RTI monotone en $\Delta$ (P21) ; seuil FDIR plat pour $k \in [3, 6]$ (P20) ; P19 : $\Phi_{\text{cov}}$ ≈ 0,03–0,4 ≤ 1, gain ≤ 0,9 point dans deux bancs indépendants ([journal du 13](journal/2026-11-13.md), cycle 2, §2).

### 3.3 Ce qui est déjà fait

- **Mise à jour du cycle 4 (Veille B)** : P18 est une **extension d'une demi-page du corollaire 2 de Blackmore et al. (Systems & Control Letters 2012)** [SUPPOSÉ : lu de seconde main via le tutoriel de Malyuta et al. 2021 ; SCL 2012 à lire en entier avant d'écrire « lemme »]. Kunhippurayil (thèse Utah State 2021, ch. 6 ; lue via WebFetch) **ne couvre pas** P18. Le lemme reste donc une **proposition de section qui cite Blackmore 2012**, pas une contribution affichée dans le titre.
- P18 est aussi un **corollaire court** d'Açıkmeşe & Ploen 2007 : le cœur ($p_v \equiv 0 \Rightarrow p_r \equiv 0$) ne dépend pas de la borne ; seule l'étape de non-trivialité utilise $\rho' \ge 0$ ([`notes/preuve_P18.md`](notes/preuve_P18.md), §4). Harris 2014 (harris2014thesis, lue) : bornes constantes seulement. Kunhippurayil : levée (ne couvre pas, cycle 4) ; Blackmore 2012 : à vérifier.
- Conditions de trivialité : publiées nulle part sous cette forme [SUPPOSÉ : recherche par mots-clés seulement]. Briques voisines : AS-DDTO (siahkali2026asddto, lu en entier) pour la décision différée avec perception ; Padmanabhan et al. 2025 (padmanabhan2025, lu en entier) pour l'arbre de contingence.

### 3.4 Ce qui serait nouveau

En plus du §2.4 : un lemme propre (borne dépendant de la masse, convexité exacte en $z$) et un **résultat structurel honnête** : « sur Encelade, toutes les décisions de robustesse du guidage sont scalaires, et voici la condition qui le garantit pour chacune ». C'est la forme positive de trois nuits de résultats négatifs.

### 3.5 Première expérience

O9 (§2.5), puis **vérification discrète du lemme** : sur notre discrétisation (40 nœuds de freinage), compter les nœuds lâches avec blow-down $k$ = 0,2 et 0,4, à comparer à la borne de $n_x - 1 = 6$ nœuds de Luo, Spada & Açıkmeşe (arXiv:2501.06931, lu en entier, registre « Nuit du 10 nov. »). Point de départ mesuré cette nuit sans blow-down : 4 nœuds lâches, tous sur l'arc de coast à ~1 N, gaspillage ~$10^{-7}$ kg (§4.3).

### 3.6 Risque

Celui du candidat 2, plus : si la lecture de Blackmore et al. 2012 confirme que le Cor. 2 couvre presque $\rho(m)$, le lemme devient une « remarque citée » et le contenu théorique se réduit surtout à la carte de trivialité. C'est probable : il faut l'écrire ainsi d'emblée. **Le contenu théorique ne peut pas faire baisser l'acceptabilité du papier du candidat 2** ; il ne peut que l'augmenter ([`grille_decision_v3.md`](scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md) §1, ligne « Risque »).

### 3.7 Faisabilité en 10 nuits

Le calendrier du §2.7, avec la nuit 9 (24 nov.) utilisée pour : (a) vérification discrète du lemme avec blow-down (≈ 0,5 nuit : 2 runs de ~3 min + comptage) ; (b) rédaction des propositions de trivialité (≈ 0,5 nuit : écriture, les chiffres existent). **Conséquence** : plus de marge ; O3 (vérité excentrique) passe en « perspective » si une nuit saute. Lecture de Blackmore et al. SCL 2012 : avant la nuit 9 (Aug peut le télécharger depuis l’ISAE si le proxy le refuse).

### 3.8 Intérêt pour Aug et pour l'IAC 2027

- **Optimisation** : fort. **Théorie** : moyen (un lemme PMP propre et des propositions courtes, pas un théorème de fond). **Incertitude** : moyen à fort (conditions sous lesquelles la robustesse se ramène à une marge scalaire). **MPC + RL** : nul, mais la carte **explique pourquoi**, argument que Tomohiro peut entendre.
- **IAC 2027** : le plus fort des trois (même socle, avec une contribution théorique affichable ; titre proposé dans [`plan_papier.md`](scripts/2026-11-13/cycle3/reviewer/plan_papier.md) §A).

**Verdict** : [PISTE SÉRIEUSE], **recommandé**. Avis à valider par Aug et Tomohiro.

---

## 4. Candidat 3 — Une alternative honnête

### 4.1 Le choix entre trois alternatives

| Alternative | Pourquoi (pas) | Verdict |
|---|---|---|
| **P19 (relevé–engagement) comme papier de méthode** | Gain de la décision conjointe ≤ 0,9 point dans deux bancs indépendants, nul avec une marge de 4σ ; un seul relevé au nadir suffit ($\Phi_{\text{cov}} \le 1$) ; la méthode générique est publiée (siahkali2026asddto, lu en entier) ; ne rouvrirait qu'avec une loi de détection sous Soleil rasant qui rende $\Phi_{\text{cov}} > 1$, que personne ne publie ([journal du 13](journal/2026-11-13.md), cycle 2) | [ÉCARTÉ] (non publiable en l'état ; reste une section du candidat 1) |
| **Garanties d'arrêt KKT / certificats pour le SCvx en CR3BP** | Notre arrêt actuel est l'effondrement de la trust region, déclenché par le bruit d'intégration (P4 ; [`grille_decision_v3.md`](scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md) §3). Mais la stationnarité et la convergence sont déjà traitées par mao2016 (lu en entier), SCvx* (oguri2023) et GuSTO (bonalli2019) ; un critère KKT est de l'ingénierie (P4 : « réglé en pratique », écarts ≤ 0,02 kg) ; une borne d'itérations certifiée serait de la recherche, mais P4 la juge « hors de portée en 10 nuits » | [ÉCARTÉ] comme sujet ; **gardé** comme tâche d'ingénierie du candidat 2 (nuit 2) |
| **LCvx en temps discret avec borne dépendant de la masse (P18 discret)** | Seul angle théorique encore ouvert selon la relecture de P18 ([`notes/preuve_P18.md`](notes/preuve_P18.md), encadré) ; question nette, falsifiable par un contre-exemple, mesurable sur notre code ; dans les goûts d'Aug (LCvx, théorie) | **Retenu comme candidat 3**, [À CREUSER] |

### 4.2 Énoncé (P18 discret)

Notre SOCP discret impose, à chaque nœud $k$ de freinage, $\lVert u_k\rVert \le \sigma_k$ et $\sigma_k \le \rho(e^{z_k})/e^{z_k}$, avec $z_{k+1} = z_k - \alpha\,\sigma_k\,\Delta t_k$ (notations du repo : $\sigma_k$ variable d'écart, $z = \ln m$). En temps discret, l'argument du PMP ne s'applique plus : Luo, Spada & Açıkmeşe montrent qu'avec une borne constante, la relaxation peut être lâche sur au plus $n_x - 1$ nœuds (registre, « Nuit du 10 nov. »). Questions :

- (Q-a) La borne de $n_x - 1$ nœuds lâches survit-elle quand la borne de poussée dépend de l'état ($\rho' \ge 0$) ?
- (Q-b) Pour $\rho' < 0$ (poussée maximale qui croît en consommant), le théorème de relaxation donne l'égalité des **valeurs** en temps continu ([`notes/preuve_P18.md`](notes/preuve_P18.md), encadré du Reviewer) ; mais en temps discret il n'y a pas de « chattering » pour fermer l'écart. **Existe-t-il un contre-exemple discret où la relaxation gagne strictement en gaspillant des ergols ?** C'est le point le plus intéressant : un contre-exemple propre serait un résultat net, en une page.

### 4.3 Preuves

- Luo, Spada & Açıkmeşe (arXiv:2501.06931), lu en entier le 10 nov. : au plus $n_x - 1$ nœuds lâches, correction par projection ; autre classe de contraintes que la nôtre, $t_f$ fixé (registre, colonne « Limites »).
- Relaxation mesurée sur notre code : sans perte à $10^{-8}$–$5\cdot10^{-4}$ près avec blow-down ([`notes/preuve_P18.md`](notes/preuve_P18.md), §7) ; écart au lossless 0,31 % (L2) et 0,79 % (L1) sur le nominal sans blow-down ([`grille_decision_v3.md`](scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md) §3).
- **Mesure de ce cycle (Reviewer)** : comptage nœud par nœud des nœuds lâches du SCvx convergé NRHO L2 (`iters=200 tb=1800 t_lead=900`), script `scratchpad/cycle4/reviewer/loose_nodes.py`, log `loose_nrho_l2.log`. **Résultat : voir l'encadré ci-dessous.**

> **Résultat du comptage (Reviewer, cycle 4, 04:07)** [VÉRIFIÉ : `loose_nrho_l2.log`] : run reproduit (219,622 kg, 124 itérations, $\lvert\nu\rvert$ = 2,9·10⁻⁸). Sur 42 intervalles (désorbitation, vol balistique, 40 de freinage), l'écart relatif $(\sigma_k - \lVert u_k\rVert)/\sigma_k$ vaut 1–9·10⁻⁶ sur les **37 nœuds qui poussent vraiment** (≥ 76 N), 2·10⁻⁵ au nœud de transition (87 N), et **1,7–3,1·10⁻³ sur exactement 4 nœuds** : les nœuds de « coast » $k$ = 9–12, où la poussée relaxée vaut ~1 N (0,2 % de $T_{\max}$) au lieu de 0. Donc : (i) **4 nœuds lâches ≤ $n_x - 1$ = 6**, compatible avec Luo et al. ; (ii) ils tombent tous sur l'arc de coast, pas aux commutations ; (iii) le gaspillage est de l'ordre de $10^{-7}$ kg [calcul : $4 \times 3\cdot10^{-3}\ \text{N} \times 45\ \text{s}/(370 \times 9{,}81)$] ; (iv) **l'« écart au lossless » de 0,31 % publié dans les journaux est entièrement dû à ces nœuds à ~1 N** : sur les nœuds qui poussent, l'écart est ≤ 2·10⁻⁵. À corriger dans la métrique du tableau 2 (mesurer l'écart pondéré par la poussée, ou seuiller à 1 % de $T_{\max}$ ; aujourd'hui le seuil est 1 mN, `apoapsis_scvx.py:185`). Une seule orbite, sans blow-down : la question (Q-a) avec $\rho(z)$ reste à tester.

### 4.4 Ce qui est déjà fait

Borne constante en temps discret (Luo et al.) ; temps continu avec borne dépendant de la masse (notre P18, corollaire d'A&P) ; contraintes mixtes état–commande en temps continu (Kunhippurayil, ch. 6 : ne couvre pas, Veille B, cycle 4) ; Blackmore et al. SCL 2012, Cor. 2 (temps continu, presque notre cas ; à lire) ; relaxation semi-continue (malyuta2019, au registre).

### 4.5 Ce qui serait nouveau

Soit une borne discrète du nombre de nœuds lâches pour une borne de poussée dépendant de l'état, soit un contre-exemple discret pour $\rho' < 0$ qui montre que l'hypothèse $\rho' \ge 0$ n'est pas seulement technique en discret. Note courte (L-CSS, ACC, ou annexe du papier IAC), pas un papier IAC à elle seule.

### 4.6 Première expérience

Chercher le contre-exemple (Q-b) sur un double intégrateur 1-D à masse variable (N = 10–60 nœuds, borne décroissante puis croissante), par balayage des paramètres et mesure de $\max_k(\sigma_k - \lVert u_k\rVert)/\sigma_k$ ; puis compter les nœuds lâches sur notre freinage avec blow-down $k$ = 0,2 / 0,4 (Q-a). Le Reviewer avait déjà essayé un double intégrateur 1-D à 60 nœuds sans trouver d'écart (encadré de `preuve_P18.md`) : **c'est un signal négatif**, qui augmente le risque.

### 4.7 Risque

**Élevé**. (i) Un essai de contre-exemple a déjà échoué ; (ii) la preuve d'une borne discrète n'est pas planifiable nuit par nuit ; (iii) Kunhippurayil peut couvrir le cas ; (iv) aucune incertitude, aucun MPC + RL ; (v) ne donne pas, seul, de papier IAC 2027 (« purely planned projects are not suitable »).

### 4.8 Faisabilité en 10 nuits

| Nuit | Date | Travail |
|---|---|---|
| 1 | 16 nov. | Lire Blackmore et al. SCL 2012 (Cor. 2) en entier ; relire la preuve de Luo et al. et repérer où la borne constante intervient |
| 2 | 17 nov. | Banc de contre-exemple discret (double intégrateur, $\rho' < 0$) |
| 3 | 18 nov. | Comptage des nœuds lâches sur notre freinage avec blow-down ; variation de $N_b$ |
| 4–6 | 19–21 nov. | Tentative de preuve (adapter l'argument de Luo et al. à $\sigma_k \le \rho(z_k)/e^{z_k}$) |
| 7 | 22 nov. | Cas multi-tirs (couplage à $m(\tau_j)$ : non convexe, SCvx) |
| 8 | 23 nov. | Vérification numérique de l'énoncé obtenu |
| 9–10 | 24–25 nov. | Rédaction d'une note ; **sans** socle applicatif pour l'IAC |

Si la preuve n'aboutit pas à la nuit 6, il ne reste qu'une remarque numérique : c'est pourquoi le Reviewer préfère l'intégrer au candidat 1 (nuit 9, §3.7) plutôt que d'en faire un sujet.

### 4.9 Intérêt pour Aug et pour l'IAC 2027

- **Optimisation** : moyen. **Théorie** : fort si ça marche, nul sinon. **Incertitude** : nul. **MPC + RL** : nul.
- **IAC 2027** : faible seul ; meilleur comme annexe du candidat 1.

**Verdict** : [À CREUSER] (Blackmore 2012 à lire en entier ; un essai de contre-exemple déjà négatif). Avis à valider par Aug et Tomohiro.

---

## 4bis. Objection O9 : SCvx joint contre chaîne séquentielle (Théoricien, cycle 4 ; relu par le Reviewer)

**Montage** (Théoricien, `scratchpad/cycle4/theoricien/seq.py`, `scan.py`, `o9.py`, `robust_seq.py`) : la chaîne séquentielle fait trois choses. (1) Un ciblage de Newton du périapse balistique à $h_p$ = 2 km au-dessus du pôle, par une désorbitation à l'apoapse. (2) Le freinage SCvx seul depuis l'état balistique à $t_{\text{ign}} = T_{\text{peri}} - t_{\text{lead}}$, avec $t_b$ = 1800 s et $N_b$ = 40. (3) Une recherche 1-D de $t_{\text{lead}}$ sur une grille de 30 s. Le joint est celui du repo (`apoapsis_scvx.py`, `iters=200 tb=1800 t_lead=900`).

| Orbite | Joint (repo, $t_{\text{lead}}$ = 900 s) | Séquentiel, même $t_{\text{lead}}$ = 900 s | Séquentiel, meilleur $t_{\text{lead}}$ (990 s) | Séquentiel à 960 s (marge) |
|---|---|---|---|---|
| NRHO L2 | 219,62 kg | 219,90 kg | **215,37 kg** | 216,77 kg |
| NRHO L1 | 219,50 kg | 219,87 kg | **215,34 kg** | 216,74 kg |
| Halo P3 L1 | 216,54 kg | 220,41 kg | **215,97 kg** | 217,29 kg (960 s) |

Autres mesures : le joint relancé à $t_{\text{lead}}$ = 940 s donne 218,51 kg (160 it., arrêt sur effondrement de la trust region, $\rho \approx -4\cdot10^{9}$, `joint_L2_tl940.log`). Refaire **seulement le freinage** sur l'arc du joint donne 218,83 kg (L2) et 218,25 kg (L1), soit −0,8 et −1,26 kg : **le joint n'est pas à son propre optimum**. Pour le séquentiel à 990 s, un écart de −60 s sur l'horaire coûte 239,88 kg et 1020 s coûte 220,84 kg : l'optimum est **collé à une falaise**. En boucle ouverte, ±60 s d'erreur d'horaire donnent ~14 km de raté pour les deux chaînes (`robust_seq_L2.jsonl`, `o9_L2_res.jsonl`).

**Jugement du Reviewer** :
- **Chiffres : [VÉRIFIÉ]**. Relus dans `scan_L2.jsonl`, `scan_L1.jsonl`, `scan_P3.jsonl`, `o9_L2_res.jsonl`, `robust_seq_L2.jsonl` et `joint_L2_tl940.log` (04:36).
- **« Le joint perd 4 kg » : [FAUX] comme attribution.** La comparaison n'est pas équitable : $t_{\text{lead}}$ est optimisé pour le séquentiel et fixé à la main pour le joint (O7).
  - **À $t_{\text{lead}}$ égal (900 s), le joint gagne** : −0,28 kg (L2), −0,37 kg (L1), −3,9 kg (P3). Pour la halo P3, $h_p$ = 2 km n'est probablement pas le bon périapse : le joint choisit lui-même son arc.
  - Vers 930–940 s, les deux sont à ~0,2 kg (séquentiel 218,31 kg à 930 s ; joint 218,51 kg à 940 s).
  - Le joint contient le séquentiel comme point admissible au même $t_{\text{lead}}$. Un joint **convergé** à 990 s devrait donc faire ≤ 215,37 kg. Le seul écart réel est l'arrêt du code (P4) : −0,8 à −1,3 kg récupérables en ne refaisant que le freinage.
- **Part due au code non convergé (P4)** : ~0,8–1,3 kg sur les ~4,3 kg. Le reste (~3–3,5 kg) est le choix de $t_{\text{lead}}$, que la dilatation du temps ($t_f$ libre) réglerait dans les deux chaînes.
- **Conclusion « chaîne vérifiable, pas optimum joint » : [VÉRIFIÉ] comme conclusion, pour une autre raison que « le joint perd ».** Le couplage ne rapporte rien en ergols au-delà de ~0,3 kg, et le séquentiel est plus simple, plus rapide (~10–20 itérations contre 124) et plus proche d'Orbilander. Le papier doit donc utiliser **la chaîne séquentielle avec $t_f$ libre**. Le joint ne sert que de **vérification** de l'optimalité (« le couplage ne rapporte rien »), à refaire une fois convergé au même $t_{\text{lead}}$.
- **Ce que le résultat apporte au papier** : la falaise en $t_{\text{lead}}$ (+24,5 kg pour −60 s) et les ~14 km de raté en boucle ouverte pour ±60 s. C'est un argument chiffré pour $t_f$ libre, pour la RTI et pour une marge à la falaise (960 s : +1,4 kg). C'est une **enveloppe**, cœur de la nouvelle contribution n° 1.
- **Limites** : un seul $h_p$ (2 km) ; grille de 30 s ; une seule orbite pour la robustesse ; pas de $J_2$ corrigé ; arrêts encore sur effondrement de la trust region dans le joint.

## 5. Recommandation (Reviewer)

**Candidat 1.** Le papier IAC 2027 « chaîne convexe séquentielle vérifiable et ses enveloppes », des orbites halo/NRHO de Boone au sol du pôle Sud d'Encelade, avec L4 (600–800 kg) en lander principal, ENCORE (T/W 1,47) en cas de stress, le lemme P18 et la carte de trivialité comme contenu théorique, en session C1.4 / C1.5 / C1.10. Arguments :

1. **Même socle et même coût que le candidat 2** ; le contenu théorique ne retire rien à l'acceptabilité, il répond en partie à O5 et ajoute la seule théorie qui ait survécu (§3.6).
2. **La carte de trivialité transforme trois nuits de résultats négatifs en un résultat positif vérifiable** : chaque décision de robustesse est scalaire, avec sa condition. C'est honnête, utile à l'ESA (1-13230) et c'est la réponse à « pourquoi pas MPC + RL » (§7).
3. **L4 en principal** : c'est le concept de l'ESA (NRHO, ~800 kg, chute libre ; rapport du comité L4 ; Bayon IAC-25, résumé) et la cible de 1-13230. ENCORE n'a aucune source publique (O1) : il reste utile comme seul cas où la réserve de poussée et le blow-down coûtent quelque chose.
4. **Le candidat 3 est un pari** (§4.7) ; il vaut mieux en garder la partie mesurable (comptage de nœuds lâches) comme annexe du candidat 1.

**Ce qu'O9 et les antériorités du cycle 4 changent** : (i) la contribution n° 1 descend d'« optimum joint de bout en bout » à « chaîne séquentielle vérifiable et ses enveloppes » (§4bis) ; (ii) l'architecture directe halo → apoapse → périapse → freinage est celle d'Orbilander : on la reprend en la citant, et la nouveauté est le convexe, les orbites de Boone, les deux landers et les enveloppes ; (iii) Miceli et al. (GLEX 2020, coautrice S. Lizy-Destrez) est à situer **avec elle** ; (iv) P18 cite Blackmore 2012 et sort du titre. La recommandation tient, parce que son argument principal (la carte de trivialité) ne dépend d'aucun de ces points. Mais le papier est **plus modeste** qu'au cycle 3.

**Conditions** pour que la recommandation tienne : refaire O9 avec $t_f$ libre (joint et séquentiel convergés, même horaire) ; lire Blackmore et al. SCL 2012 avant d'écrire « lemme » ; paramètres de propulsion de L4 présentés comme une plage (700 kg, 500 N, Isp 320 s sont des **hypothèses** de `theoricien/envelope.py`, [`grille_decision_v3.md`](scripts/2026-11-13/cycle3/reviewer/grille_decision_v3.md) §5).

**Faisabilité 15–16 nov.** (un test rapide par candidat, `CONSIGNES.md`, calendrier) : candidat 2 → séquentiel avec $t_f$ libre sur 2 orbites, et le joint convergé au même $t_{\text{lead}}$ ; candidat 1 → nœuds lâches avec blow-down $k$ = 0,2 ; candidat 3 → banc de contre-exemple discret pour $\rho' < 0$.

**À demander à Tomohiro** : un papier d'ingénierie lui convient-il (Q24) ? L4 principal et lien éventuel de l'ISAE avec un soumissionnaire de 1-13230 (Q29) ; capteurs du lander (Q23) ; $J_2$ (Q17) ; descente directe depuis l'apoapse ou orbite de navigation (Q28).

**À dire franchement à Aug** : ce papier est solide, chiffré, utile et publiable à l'IAC ; il est **pauvre en théorie** et **sans MPC + RL**. Si la théorie ou le RL sont prioritaires pour son 3A, il faut un **second sujet**, pas un habillage de celui-ci.

---

## 6. Ce que trois nuits d'exploration ont appris

### 6.1 Le constat

Une vingtaine de candidats « robustesse / incertitude / commutation / autonomie terminale / calcul embarqué » ont été creusés du 11 au 13 nov. ; **tous** se sont réduits à un réglage scalaire, monotone ou unimodal, qu'une bissection ou une recherche dorée règle ([PROBLEMES.md](PROBLEMES.md), bilans successifs ; Q22) :

| Décision | Pourquoi elle est scalaire | Source |
|---|---|---|
| Instant d'arrivée $t_f$ | 97,7 % de la dispersion est le long du flot ; $t_f$ libre l'absorbe | journal du 11, cycle 3 ; C1 |
| Réserve de poussée $\beta$ | Monotonie : un plan à $(1-\bar\delta)T_{\max}$ reste exécutable à tout instant de panne ; $\beta \approx \bar\delta$ | P11, cycle 2 |
| Commutation multi-tirs | Coût unimodal ; capacité des tampons jamais active | P14, cycle 3 |
| Hauteur de coupure $h_c$ | Un cône du second ordre ; c'est $\sigma_h$ qui décide | P17 |
| Relevé et engagement HDA | Un relevé au nadir résout tous les sites ($\Phi_{\text{cov}} \le 1$) ; viser coûte 0,13 m | P19, cycle 2 |
| Itérations embarquées / RTI | Freinage quasi affine sur quelques km : une résolution vaut un pas de Newton ; monotone en $\Delta$ | P21 |
| Seuil FDIR d'altimètre | Seuil programmé $k\sigma_{\text{diff}}(h)$ plat pour $k \in [3,6]$ | P20, cycle 3 |
| Hauteur de divert $h_d$ | Coût monotone en $h_d$, puis énumération des sites | [journal du 13](journal/2026-11-13.md), cycle 1, §2 |

### 6.2 Pourquoi

1. **L'information est saturée ou indépendante de la trajectoire.** Pendant le freinage, la navigation est donnée ; en phase terminale, le lidar voit tous les sites d'un coup. Dès qu'une information dépend de la trajectoire, la structure change (P19, cycle 1 : paysage multimodal), mais aux échelles sourcées d'Encelade ce régime n'est pas atteint ([journal du 13](journal/2026-11-13.md), cycle 1, « Questions que je me suis posées » ; cycle 2, §2).
2. **La gravité est faible** ($g$ = 0,1135 m/s²) : attendre, viser, stationner, dérouter coûtent peu (stationnaire 14× moins cher que sur la Lune ; divert de 60 m ≤ 0,93 kg). Les marges sont donc bon marché et une marge uniforme suffit.
3. **La dynamique est douce et le calcul suffit** : le vol balistique de 5,7 h laisse le temps d'un SCvx complet ; le solveur ne pèse que ~1 % du temps (P3, P21).
4. **Les vrais modes d'échec sont hors du guidage** : pannes franches de capteurs (IM-1, IM-2, ispace M1/M2), conception du lander (T/W), densité de dangers. Le convexe n'y intervient pas ([journal du 13](journal/2026-11-13.md), cycle 1, §3 ; cycle 2, §3).

**En une phrase** : notre cas est « facile » là où le convexe est fort, et « dur » là où le convexe n'intervient pas ([ROADMAP](ROADMAP.md), « Recommandation »). C'est un constat utile, pas un échec de la recherche.

### 6.3 Où en sont les méthodes convexes (pour l'introduction du papier)

SCvx et LCvx sont mûrs en méthode ; en vol, les agences ne les utilisent pas encore pour la descente (ISRO a écarté le LCvx pour le calcul, kumar2025ch3pdt §III-A ; Argonaut et HLS : guidages analytiques par phase) ; l'ESA commence à acheter du convexe embarqué (1-13409, Mars) et SPLICE vole un SCP à 5 itérations fixes (kamath2025dqg, §VII.B, lu en entier). Ce qui manque est l'enchaînement vérifié depuis une orbite à trois corps et des critères d'arrêt propres : de l'ingénierie ([journal du 13](journal/2026-11-13.md), cycle 3, « Où en sont les méthodes convexes »).

---

## 7. Pourquoi pas MPC + RL

Aug aime MPC + RL pour régler les poids d'un MPC sur des MC (`CONSIGNES.md`, « Pistes qui intéressent Aug »). Nous avons cherché un contexte qui le justifie pendant trois nuits. **Nous n'en avons pas trouvé**, et je préfère le dire franchement plutôt que de construire un contexte artificiel (Q22, Q24).

1. **Le RL ne se justifie que si le réglage est multidimensionnel et non monotone** (sinon une grille ou une bissection gagne). Tous nos réglages sont scalaires (§6.1).
2. **Le seul contexte multidimensionnel envisagé, le MPC sous calcul tronqué, est tombé** : la RTI du freinage est à ≤ 0,01 kg du convergé, son réglage est monotone en $\Delta$, $\lambda$ n'a presque pas d'effet (P21) ; les théories du MPC à calcul tronqué sont LQ à contraintes en boîte et leur réglage est scalaire (vanleeuwen2025, Hyp. 7 ; amiri2025, Rem. 5 ; lus en entier).
3. **Le réglage d'un MPC par BO/RL est déjà publié sous forme générique** (guzman2022, zarrouki2026 ; P16 « déjà résolu ») : sans besoin propre à Encelade, ce serait une application de plus.
4. **Le seul problème non convexe trouvé (P19) n'a besoin que d'une énumération** : avec deux sites, une inspection suffit ($p_h^n(1-p_h)$), rien à apprendre (Q24, cycle 2).
5. **Où le RL pourrait revenir** (perspective, pas ce papier) : une politique en boucle fermée sur la croyance quand l'information dépend de la trajectoire (caméra passive sous Soleil rasant, $\Phi_{\text{cov}} > 1$) ; ou la FDIR (seuils non monotones d'ispace M1 / IM-2), qui est de l'estimation. Ni l'un ni l'autre n'a de modèle sourcé aujourd'hui.

**Conséquence** : si MPC + RL est indispensable au 3A d'Aug, c'est un sujet distinct (direction « nanosats autonomes » de Tomohiro, `CONSIGNES.md`), pas une section du papier IAC.

---

## 8. Ce qui reste à faire pour finaliser ce fichier (nuit du 14 nov.)

- Réordonner : colonne et section du candidat recommandé (n° 1) en premier.
- Ajouter au registre : Orbilander (NTRS 20205008712), Miceli et al. GLEX 2020, Ivanyukhin 2020, Pontani & Caruso 2025, Blackmore et al. SCL 2012 ; garder [SUPPOSÉ : abstract seulement] pour Miceli et Ivanyukhin tant qu'ils ne sont pas lus.
- Relire la figure `o9.png` du Théoricien et l'insérer au §4bis.
- Vérifier que chaque clé citée est bien au [registre](LITTERATURE.md) (clés utilisées : capolupo2026julia, kumar2025ch3pdt, craig2020, woffinden2022, konstantinidis2020, karlgaard2025, hayner2023halo, siahkali2026asddto, padmanabhan2025, degroot1997, harris2014thesis, mao2016, oguri2023, bonalli2019, malyuta2019, vanleeuwen2025, amiri2025, kamath2025dqg, guzman2022, zarrouki2026, tomita2026, kamath2025, esaL4report2024 ; plus Luo, Spada & Açıkmeşe et Szmuk & Açıkmeşe 2018 dans la table « Nuit du 10 nov. »).
- Renommer les collisions de notations avant le papier (ROADMAP : $s$, $\tau$, $k$, $J$, $\rho$ ; ici $\rho(m)$ est la borne de poussée, distincte du $\rho$ de la trust region).

---

## Choix d'Aug

**Aug : écris ton choix dans `CONSIGNES.md`, ligne « Problème choisi »** (idéalement après ta réunion avec Tomohiro, vers le 16 nov.). Tu peux écrire un numéro (1, 2 ou 3), une combinaison (par ex. « 2 + annexe du 3 »), ou un autre sujet. Si rien n'est écrit au run du 17 nov., la nuit prend le n° 1 du dossier, le dit dans le message du matin et passe en exécution (`CONSIGNES.md`, « Calendrier »). **Numérotation** : le candidat recommandé est le **n° 1**. La règle par défaut de `CONSIGNES.md` prend donc bien le recommandé (dans ce brouillon, sa section est encore placée après celle du n° 2 : la nuit du 14 la remettra en premier).
