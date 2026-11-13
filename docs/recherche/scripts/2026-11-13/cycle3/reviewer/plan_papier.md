# Plan détaillé du papier IAC 2027 (candidat n° 1), relu en avocat du diable

Reviewer, cycle 3, nuit du 13 nov. 2026. Tous les chiffres viennent des journaux (`docs/recherche/journal/2026-11-1{1,2,3}.md`), de `PROBLEMES.md`, de `QUESTIONS.md`, ou de mes runs de cette nuit (§C, fichiers `run_*.log` de ce dossier). Statut de chaque chiffre : **[acquis]** = mesuré et documenté ; **[à refaire]** = mesuré mais avec un modèle ou un réglage qu'un relecteur contestera ($J_2$, $t_f$ fixé, itérations plafonnées) ; **[manque]** = pas encore fait.

Sigles : SCvx (Successive Convexification), LCvx (Lossless Convexification), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), RTI (Real-Time Iteration), TCM (Trajectory Correction Maneuver), OD (Orbit Determination), MC (Monte Carlo), HDA (Hazard Detection and Avoidance), FDIR (Fault Detection, Isolation and Recovery), KKT (Karush-Kuhn-Tucker), IPOPT (Interior Point OPTimizer), T/W (rapport poussée/poids, à la gravité d'Encelade au site), ER3BP (CR3BP elliptique), PMP (principe du maximum de Pontryagin).

---

## A. Le papier tel qu'il pourrait être soumis

**Titre (proposition)** : *End-to-End Convex Descent Guidance from Near-Rectilinear Halo Orbits to the South Pole of Enceladus: Two Lander Classes, Lossless Mass-Dependent Thrust Bounds, and When Convex Guidance Is Enough*

(Titre court : *Convex guidance from Enceladus halo orbits to the surface*.)

**Session visée** [SUPPOSÉ : à confirmer par le Terrain, cycle 3, point (4) du critère] : IAC 2027, C1 (Astrodynamics, sessions guidage / conception de mission) en premier choix ; A3 (exploration du système solaire ; IAC-26 A3.5 a accueilli ENCORE, Wittig & Haag) en second. Résumé à déposer vers fin février 2027 [SUPPOSÉ : calendrier habituel de l'IAF, non vérifié].

### Contribution annoncée (3 points)

1. **Une chaîne convexe de bout en bout**, de l'apoapse des orbites halo/NRHO de Boone et al. (ASR 2026) jusqu'au repos au pôle Sud, dans le CR3BP Saturne–Encelade exact : désorbitation, vol balistique de ~6 h, freinage à poussée bornée, phase terminale. Un seul SCvx relie les phases ; le coût est fixé par la constante de Jacobi de l'orbite de départ ; deux classes de landers (ENCORE ~3 t, T/W 1,47 ; lander ESA L4 ~800 kg, T/W ~5,5, coupure + chute libre).
2. **Un lemme LCvx** : la relaxation reste sans perte pour une borne de poussée qui décroît avec la masse consommée ($\lVert T\rVert \le \rho(m)$, $\rho' \ge 0$, alimentation en blow-down), et la borne est exactement convexe en $z = \ln m$ quand $T_{\max}$ extrapolé à $m=0$ est négatif (P18, `notes/preuve_P18.md`).
3. **Une carte de robustesse chiffrée qui dit quand le convexe suffit** : chaque décision de robustesse (instant d'arrivée, réserve de poussée, commutation multi-tirs, hauteur de coupure, ordonnancement HDA, nombre d'itérations embarquées) se ramène à un réglage scalaire monotone ou unimodal, avec la condition qui le garantit ($t_f$ libre ; monotonie en $\beta$ ; $\Phi_{\text{cov}} \le 1$ ; quasi-affinité du freinage pour la RTI). Les marges et les exigences capteurs qui en sortent sont chiffrées ($\sigma_h \lesssim 1$ m ; $\beta \approx \bar\delta$ ; $k \le 0{,}2$ avec 500 N).

**Ce que le papier ne prétend pas** (à écrire dans l'introduction, pour désamorcer O5) : pas de nouvel algorithme ; la nouveauté est le cas complet, la comparaison des deux landers, le lemme et les conditions de trivialité.

### Plan section par section

| § | Contenu | Chiffres déjà acquis (source) | Ce qui manque |
|---|---|---|---|
| 1. Introduction | Encelade, L4 (atterrissage visé mi-2054, rapport du comité L4 §4.2), délai lumière 67–92 min → autonomie ; seul GNC d'atterrissage publié pour Encelade : 94,1 % de succès sur 1000 MC contre ≥ 99 % requis (Konstantinidis & Förstner, JGCD 2020, §V.D, §VI) ; NRHO → sol lunaire analysé sans TCM (Woffinden 2022, NTRS 20210026438, Table 1) | [acquis] | **Antériorité de la chaîne « halo/NRHO → sol par convexe »** : 3 papiers récents lus en entier (critère (1) du cycle 3, Veille A/B) ; sans eux, la phrase « first end-to-end » est indéfendable |
| 2. Modèles | CR3BP Saturne–Encelade (SEMpy), repère du site au pôle Sud, gravité point-masse + $J_2$, marée, Coriolis ; catalogue de Boone (CR3BP pur, §II.E) ; **tableau des deux landers** | ENCORE 3 t / 500 N / 370 s / 274 kg (`simulation/descent.py:31-35`, **aucune source publique**, Q16) ; L4 ~800 kg, chute libre (rapport L4 §5.1.2, §4.3.2.1) ; $J_2$ du code 0,0025 (Boone Table I) | **$J_2$ = 5,56·10⁻³** (Park 2024 via Bagheri, Q17) dans toute la chaîne ; source ou justification de 500 N ; propulsion de L4 (non publiée : prendre 500 N comme hypothèse) ; excentricité (§7) |
| 3. Formulation et méthode | SCvx (trust region, virtual control, pénalité exacte), linéarisation exacte à poussée tenue (`zoh_holdT`), LCvx ($\lVert T\rVert \le \Gamma$), $T_{\min}=0$ (relaxation semi-continue de Malyuta = notre cas), contrainte d'altitude linéarisée | bug de linéarisation corrigé (224,5 → 219,2 kg, journal du 11) ; $T_{\min}$ = 150 N continu sans perte, ≤ 0,4 kg (P10) | **$t_f$ libre** (dilatation du temps) dans le code ; **critère d'arrêt KKT** (P4 : écarts ≤ 0,02 kg) ; renommer les collisions de notations (ROADMAP : $s$, $\tau$, $k$, $J$, $\rho$) |
| 4. Nominal sur 4 orbites | Tableau : NRHO L2 219,62 kg (124 it., 131 s) ; NRHO L1 219,50 kg ; Halo P3 L1 216,54 kg ; Butterfly 235,68 kg ; désorbitation 3,06–4,58 m/s ; coût fixé par la constante de Jacobi | [acquis, mais à refaire] : deux runs au plafond de 200 itérations, écart au lossless 1,7–3,5 % sans TIGHT (journal du 11, cycle 2) | Relancer les 4 avec TIGHT, $J_2$ corrigé, $t_f$ libre et critère KKT ; vérifier le lossless < 0,1 % |
| 5. Profil et rôle du T/W | Profil du freinage NRHO L2 : 7 intervalles à $T_{\max}$, 4 de coast, 28 à $T_{\max}$ jusqu'à $t_f$ ($\bar\eta$ = 87,5 %) ; balayage : T/W 1,47 → 217,3 kg, $\Delta v$ 273 m/s ; 2,95 → 193,7 kg, 242 m/s ; 5,53 (800 kg) → 51,9 kg, 243 m/s ; borne impulsionnelle ~230 m/s ; saturation vers T/W ≈ 3 ; landers publiés 1,8–3,3, Orbilander 2,6 | [acquis] (Q16, cycle 5 du 11) | Refaire avec $J_2$ corrigé ; une figure « ergols et $\Delta v$ en fonction du T/W » sur 4–6 points |
| 6. Lemme P18 et blow-down | Énoncé, preuve (PMP, A&P 2007), convexité exacte en $z$ ; blow-down de bout en bout : $k$ = 0,2 faisable à $t_b$ = 1800 s pour +8 kg ; $k$ = 0,4 infaisable avec 500 N ; de Groot 1997 : $k$ ≈ 0,26–0,74 sur banc | [acquis] (P18, P14) | Version **temps discret** du lemme (seul angle ouvert : jusqu'à $n_x-1$ nœuds lâches, Luo–Spada–Açıkmeşe) ou au moins vérification numérique sur nos 40 nœuds ; architecture réelle d'ENCORE (Q20) |
| 7. Robustesse du vol balistique et du freinage | (a) Erreur d'horaire : 97,7 % de la dispersion le long du flot ; $t_f$ libre absorbe +20 km pour +0,8 kg, transverse ≤ +6,5 kg ; à $t_f$ fixé, 1,5σ horaire = +50 kg. (b) Navigation : sans TCM, 3σ = 17,3 km à $t_c$ (nominal), 3 TCM → 0,75 km, $\Delta V_{99}$ 3,2 m/s. (c) Réserve de poussée : $\beta$ = 2,2 % protège $\bar\delta$ = 2 % pour +0,62 kg ; −1 % non détecté à mi-freinage : +28 kg ; pannes tout-ou-rien irrattrapables à T/W 1,47. (d) Modèle : gravité négligeable une fois $J_2$ corrigé, $J_2$ faux → 1,1 km en boucle ouverte, −0,4 kg à la re-résolution ; excentricité $e$ = 0,0047 → 5–33 km depuis l'apoapse (premier ordre, non validé) | [acquis] mais (a)–(c) avec $J_2$ = 0,0025 ; (b) MC **linéaire** (20 000 tirages) ; (d) excentricité au premier ordre | **MC non linéaire** (O4) ; excentricité par éphéméride (O3) ; refaire (a)–(c) avec $J_2$ corrigé (un sous-ensemble suffit si l'écart reste < 1 kg) |
| 8. Calcul embarqué | Solveur ~1 % du temps du SCvx en Python ; version compilée ×12 (11 s) ; ~20–50 min par SCvx sur RAD750 ; SCvx tronqué : inutilisable avant ~10 itérations (raté 94 km à $K$=1, 113 m à 10), +2,8 kg à 20 ; RTI du freinage (1 résolution par intervalle de 45 s) à ≤ 0,01 kg du convergé jusqu'à 20 km / 10 m/s, **sans** trust region étroite ; −2 % de poussée non estimée → 1,8–2 km de raté | [acquis] (P3, P21) ; une seule direction de dispersion par cas | RTI sur un MC (pas une direction) ; temps mesuré d'un pas RTI |
| 9. Phase terminale, deux landers | ENCORE : ne peut pas suivre 2,5 m/s sous ~100 m ; portée latérale LCvx = 54 % de $aT^2/4$ à 175 m. L4 : coupure + chute libre = cône $(\lVert v_c\rVert+z\sigma_v)^2+2g(h_c+z\sigma_h)\le v_{\max}^2$ ; $h_c$ ≤ 4,4 m pour 1 m/s ; $\sigma_h \lesssim 1$ m ; coupure à 4 m gratuite (54,88 contre 54,91 kg). HDA : $\Phi_{\text{cov}}$ ≈ 0,03–0,4 ≤ 1, gain de la décision conjointe ≤ 0,9 point, succès 92–96 % fixé par la densité de dangers (P19) ; « viser coûte 0,13 m » | [acquis] (P17, P19, `lcvx_check.py`) | **Enveloppe de faisabilité terminale chiffrée** (profil vertical, porte terminale, portée latérale en fonction de l'altitude) pour les deux landers (critère (2) du cycle 3) ; **P20** : panne franche d'altimètre (critère (3) du cycle 3) |
| 10. Bout en bout sous dispersion | MC non linéaire de la chaîne : SCvx nominal → TCM → RTI du freinage → LCvx terminal avec $h_c$ fixé hors ligne ; ≥ 1000 tirages ; référence IPOPT sur le nominal | — | **Tout** (c'est la section que réclamera n'importe quel relecteur, O4) |
| 11. Discussion | « Facile là où le convexe est fort, dur là où il n'intervient pas » ; pourquoi chaque décision est scalaire (information saturée ou indépendante de la trajectoire) ; perspectives : caméra passive sous Soleil rasant, MPC+RL hors de ce papier (Q22, Q24), site hors pôle (P12) | [acquis] | — |

### Figures et tableaux (8 + 4)

| N° | Objet | État |
|---|---|---|
| Fig. 1 | Orbites de Boone (4) dans le repère synodique, apoapse de départ, arc de descente | à tracer (données dans `simulation/boone.py`) |
| Fig. 2 | Profil poussée / altitude / distance au site, NRHO L2 (`plot()` de `apoapsis_scvx.py`) | existe (figure du 10 nov.) ; à refaire avec $J_2$ corrigé |
| Fig. 3 | Ergols et $\Delta v$ en fonction du T/W (1,47 ; 2,95 ; 5,53 ; + 2 points) | 3 points [acquis], à refaire |
| Fig. 4 | Surcoût du blow-down en fonction de $k$ (0 ; 0,1 ; 0,2 ; 0,3 ; 0,4) et $t_b$ | 2 points [acquis] |
| Fig. 5 | Coût de la dispersion : $t_f$ fixé contre $t_f$ libre, le long du flot et transverse | [acquis] (journal du 11, cycle 3) |
| Fig. 6 | Réserve de poussée : déficit tolérable en fonction de l'instant de détection ; coût de $\beta$ | [acquis] (journal du 12, cycle 2) |
| Fig. 7 | Enveloppe terminale : portée latérale et vitesse max en fonction de l'altitude, ENCORE contre L4 | [manque] (`lcvx_check.py` donne 2 points) |
| Fig. 8 | MC de bout en bout : nuage de contact (position, vitesse), histogramme des ergols, deux landers | [manque] |
| Tab. 1 | Paramètres des deux landers avec source (ou « hypothèse ») | à écrire ; **ENCORE sans source** |
| Tab. 2 | Nominal sur les 4 orbites (ergols, itérations, CPU, lossless, désorbitation) | [à refaire] |
| Tab. 3 | Carte des décisions de robustesse : décision, condition de trivialité, coût de la marge | [acquis] (synthèse de P11, P14, P17, P19, P21, C1) |
| Tab. 4 | Budget de calcul par phase (PC, compilé, RAD750 estimé) | [acquis] (P3) |

---

## B. Relecture en relecteur : les 5 objections les plus probables (et 3 de plus)

Classées par probabilité qu'un relecteur IAC/JGCD les écrive, puis par gravité. Effort en nuits de la recherche quotidienne (une nuit ≈ 4 cycles d'agents).

| | Objection (telle qu'un relecteur l'écrirait) | Gravité | Ce qu'il faut faire en 10 nuits | Effort |
|---|---|---|---|---|
| **O1** | « The lander parameters (3 t, 500 N, 370 s, 274 kg) are not referenced; the whole difficulty (T/W = 1.47) may be an artefact. » (Q16) | **Haute** : c'est elle qui décide si les sections 5, 7(c), 6 ont un sens. T/W 1,47 est plus bas que tous les landers publiés (1,8–3,3 ; Orbilander 2,6). | (i) Présenter le T/W comme **paramètre de conception** et 1,47 comme cas de stress, avec le balayage en figure 3 ; (ii) ajouter le lander L4 (cas d'agence) ; (iii) demander à la TUM via Tomohiro la source de 500 N (Q20) ; (iv) si aucune source : écrire « hypothèse de l'étude » dans le tableau 1, jamais « ENCORE » sans réserve. | **1** (balayage refait avec $J_2$ corrigé, 5 points × 2 min) + réponse humaine |
| **O2** | « The $J_2$ value (0.0025) is inconsistent with Cassini gravity solutions ($J_2 \approx 5.5\cdot10^{-3}$). » (Q17) | Moyenne en effet (mesuré cette nuit, §C : voir l'écart), **haute en crédibilité** : un relecteur de dynamique d'Encelade le voit en une ligne, et Boone Table I en est la source. | Passer à $J_2 = 5{,}56\cdot10^{-3}$ (Park 2024) dans une branche d'Aug ; relancer les 4 nominaux et les sections de robustesse qui en dépendent ; citer l'ambiguïté (normalisé contre non normalisé) en note. | **0,5** (runs) ; la décision est à Aug |
| **O3** | « The CR3BP neglects Enceladus' eccentricity ($e$ = 0.0047), Saturn's oblateness and the other moons; the end-to-end results are not validated in an ephemeris model. » | **Haute pour un papier « de bout en bout »** : 5–33 km au site depuis l'apoapse (estimation au premier ordre, non validée contre SPICE), du même ordre que la dispersion de navigation. Note : chaque run affiche « Kernel SPICE absent, ignoré » : l'éphéméride n'est pas installée dans cet environnement. | Rejouer la commande nominale en boucle ouverte, puis re-résoudre (TCM + RTI) dans un modèle de vérité avec excentricité (ER3BP, ou éphéméride via SEMpy si `setup.sh` installe les noyaux) ; montrer que la chaîne en boucle fermée absorbe l'écart pour < X kg. **Ne pas** changer le modèle de guidage (CR3BP), c'est l'argument : le guidage reste en CR3BP, la vérité ne l'est pas. | **1,5–2** (dépend de SEMpy ; il ne faut pas recoder le simulateur, contrainte d'Aug) |
| **O4** | « No nonlinear Monte Carlo of the full chain and no comparison with a direct NLP solver (e.g. IPOPT); optimality and robustness claims rest on single-direction perturbations and linear covariance. » | **Très haute** (certaine en JGCD, probable à l'IAC) : aujourd'hui, MC linéaire (20 000 tirages) pour le vol balistique, une direction par cas pour la RTI, aucun MC terminal. | (i) MC non linéaire de 1000 tirages : TCM → RTI du freinage (une résolution par intervalle, ~40 SOCP par tirage) → terminal (LCvx ou loi de coupure fixée hors ligne) ; ne **pas** refaire un SCvx complet par tirage (2 min × 1000 = 33 h sur 2 cœurs) ; (ii) référence IPOPT (CasADi, même discrétisation, départ sur la solution SCvx et à froid) sur NRHO L2 : écart d'optimum attendu < 0,1 %. | **3** (MC : 2 nuits dont une de calcul ; IPOPT : 1) |
| **O5** | « The methodological contribution is thin: SCvx, LCvx and RTI are standard; the lemma is a short corollary of Açıkmeşe & Ploen (2007); the robustness sections are parametric studies. » | **Haute en JGCD (rejet probable), moyenne à l'IAC** (une étude de cas de mission y est acceptable). | (i) Assumer le statut « étude de mission » dans le titre et l'introduction ; (ii) renforcer le lemme : **version temps discret** (borne du nombre de nœuds lâches pour $\rho(m)$), ou contre-exemple ; (iii) faire de la carte de trivialité (Tab. 3) un résultat structurel énoncé (« si l'information est saturée ou indépendante de la trajectoire, la décision est scalaire »), avec les conditions $\Phi_{\text{cov}}$, $\Pi$ et la monotonie en $\beta$ comme propositions ; (iv) vérifier l'antériorité de la chaîne (critère (1) du cycle 3) ; si elle est déjà faite pour la Lune ou Europe, la contribution 1 tombe à « application ». | **2** (1 pour le lemme discret, 1 pour l'écriture des propositions) |
| O6 | « Results are not reproducible: the published command does not give the reported numbers. » | Moyenne, **vérifiée cette nuit** (§C) : `python -m autonomy.apoapsis_scvx "NRHO L2" apo` avec les valeurs par défaut ($t_{\text{lead}}$ = 600 s, $t_b$ = 1500 s, 40 itérations) s'arrête à 40 itérations sans converger ; le 219,6 kg demande `iters=200 tb=1800 t_lead=900`. | Mettre ces valeurs par défaut dans le code (ou un fichier de cas), un critère d'arrêt KKT, un test de non-régression sur NRHO L2 ; publier le code avec le papier. | **0,5** |
| O7 | « $t_c$ and $t_b$ are fixed by hand; the 'free final time' advocated in Sect. 7 is not in the nominal solver. » | Moyenne : le papier recommande $t_f$ libre mais le code ne l'a pas (ROADMAP, « ce qu'il faut ») ; le nominal est sous-optimal de 0,79 kg (218,83 contre 219,62 kg, journal du 12). | Dilatation du temps dans le SCvx (un facteur par phase), relancer les 4 orbites. | **1** |
| O8 | « 3-DoF only, landing at the exact pole (no $C_{22}$, no libration), no attitude or plume effects. » | Faible à l'IAC (périmètre déclaré), moyenne en JGCD. | Déclarer le périmètre ; une phrase chiffrée sur P12 (566 m en boucle ouverte avec $C_{22}$, rattrapé par re-résolution) ; site hors pôle en perspective. | **0,25** |

**Total pour répondre aux 5 premières** : ~8 nuits (1 + 0,5 + 2 + 3 + 2), plus 1,75 pour O6–O8 : **≈ 10 nuits, sans marge**. Il faut donc trier :

- **Indispensables** (sinon rejet) : O2 (0,5), O6 (0,5), O7 (1), O4 (3), O1 (1) → 6 nuits.
- **À faire si le temps le permet** : O3 en boucle fermée (1,5–2) ; O5 (ii) lemme discret (1).
- **À écrire seulement** : O5 (i, iii), O8.

**L'objection qui peut tuer le papier entier n'est pas dans la liste du Coordinateur** : c'est l'antériorité de la chaîne (O5 (iv)). Si un papier 2025–2026 fait déjà « NRHO lunaire → sol par SCvx/LCvx de bout en bout » (pistes à vérifier par les Veilles : groupe d'Açıkmeşe, Woffinden à la NASA, Oguri), la contribution 1 devient « transposition à Encelade » et seul le volet « deux landers + carte de trivialité » reste. C'est encore un papier IAC, plus un papier JGCD.

---

## C. Deux chiffres de la chaîne vérifiés en relançant le code

Détail : `grille_decision_v3.md` §3 ; logs `run_*.log` de ce dossier ; wrapper `run_j2cassini.py` (remplace le modèle du module sans modifier le repo).

| Chiffre | Journal | Relancé cette nuit | Reproductible ? |
|---|---|---|---|
| Nominal NRHO L2 | 219,62 kg, 124 it. | 219,622 kg, 124 it., 0,6 mm, lossless 0,31 % | **Oui** (avec `iters=200 tb=1800 t_lead=900`) |
| Nominal NRHO L1 | 219,50 kg, 113 it. | 219,505 kg, 113 it., 0,4 mm, lossless 0,79 % | **Oui** |
| $J_2$ Cassini, NRHO L2 | −0,4 kg (Q17) | 219,254 kg (−0,37 kg) | **Oui** |
| $J_2$ Cassini, NRHO L1 | — | 218,629 kg (−0,88 kg) | nouveau |
| Commande par défaut (`"NRHO L2" apo`) | « 219,6 kg, 124 it. » (contexte) | 40 it. (plafond), non convergé, $\lvert\nu\rvert$ = 5,6·10⁻³, 76 % d'écart au lossless | **Non** → O6 |

Conséquences pour le papier : O2 ($J_2$) coûte < 0,5 % d'ergols ; la correction est indispensable pour la crédibilité, pas pour les conclusions. Le critère d'arrêt actuel (effondrement de la trust region) rend les comparaisons < 1 kg bruitées (écart au lossless de 0,3 à 1,4 % selon l'arrêt) : à remplacer par un critère KKT avant les tableaux 2 et 3.
