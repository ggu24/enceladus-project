# DECISION — les 3 meilleurs problèmes, côte à côte

*Écrit par la nuit du 14 nov. 2026 (cycle 1), mis à jour aux cycles 2 à 4 avec un premier test de faisabilité de chaque candidat et une consolidation du n° 1 (§0bis), à partir du brouillon du Reviewer du 13 (`scripts/2026-11-13/cycle4/reviewer/DECISION_brouillon.md`) et de sa grille v4 de cette nuit (`scripts/2026-11-14/cycle1/reviewer/grille_v4.md`), après critique croisée des 5 agents. Rien ici n'est décidé : chaque verdict est un **avis à valider par Aug et Tomohiro**. Les liens sont relatifs à `docs/recherche/`. Journal : [`journal/2026-11-14.md`](journal/2026-11-14.md).*

**Sigles** : GNC (Guidance, Navigation and Control), LCvx (Lossless Convexification), SCvx (Successive Convexification), RTI (Real-Time Iteration, une résolution convexe par pas), MPC (Model Predictive Control), RL (Reinforcement Learning), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), MC (Monte Carlo), TRN (Terrain-Relative Navigation), RF (radiofréquence : distance et vitesse radiale lander–orbiteur), DOI (manœuvre de désorbitation), CS (covariance steering), CC (contrainte de chance), LinCov (analyse de covariance linéaire), IPOPT (Interior Point OPTimizer), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics), L-CSS (IEEE Control Systems Letters), T/W (rapport poussée/poids à la gravité d'Encelade).

**Légende** : [PISTE SÉRIEUSE] = preuves mesurées sur notre code ou tirées de sources lues en entier ; [À CREUSER] = plausible, une mesure ou une antériorité clé manque ; [ÉCARTÉ] = mort, avec la raison.

---

## 0. En une minute

- **Mise à jour du 15 nov. (§0ter)** : avec un vrai filtre dans la boucle, le succès du n° 1 vaut 100 % avec des capteurs sourcés (mesures toutes les 5 s, altimètre dès l'allumage) mais 50–79 % avec des mesures lentes ; les échecs viennent de la **faisabilité en fin d'horizon** du guidage, pas de la navigation elle-même. Le n° 2 a une antériorité NASA (orphee2023glass) : section du n° 1. Le n° 3 est écarté pour l'IAC 2027. Recommandation inchangée : **n° 1**.
- Quatre nuits d'exploration (11–14 nov.), environ 25 candidats : **aucun problème ouvert de guidage au sens fort n'a survécu**. Tous se ramènent à un réglage scalaire monotone ou unimodal (§5). C'est un constat, pas un échec : notre cas est « facile » là où le convexe est fort, et « dur » là où il n'intervient pas.
- **Cette nuit a changé une chose** : le mode d'échec mesuré de notre chaîne (43 % de succès en scénario « inertiel + RF ») vient de la **navigation**, avec un **effet de seuil** : avec une TRN qui ne converge qu'à 5 km d'altitude, le succès vaut 90 / 75 / 15 % pour 50 / 300 / 1150 m d'erreur par axe à l'allumage ; avec une TRN à 10 km, la connaissance à l'allumage ne compte plus (90 %) (§3.2). Et la connaissance à l'allumage dépend d'un facteur 6 à 7 de la géométrie orbiteur–lander (§3.2). Cela donne un **vrai candidat n° 2 distinct**, côté incertitude, mais qui relève de la **conception de mission / GNC système**, pas du guidage.
- Les trois candidats, vraiment distincts cette fois (le brouillon du 13 en avait deux identiques) :
  1. **Papier d'application** : chaîne convexe séquentielle vérifiable des orbites de Boone au sol du pôle Sud, deux landers, MC honnête, carte de trivialité. [PISTE SÉRIEUSE], **recommandé**.
  2. **Budget de navigation de bout en bout** (P23′/P24) : relier géométrie orbiteur–lander, orbite de départ, coupure du lien RF et altitude de convergence de la TRN au taux de succès, sous contrainte de chance. [À CREUSER] : au minimum la section « navigation et incertitude » du n° 1.
  3. **P18 en temps discret** (LCvx avec borne de poussée dépendant de l'état). [À CREUSER], risque élevé, sujet de théorie pur.
- **Pas de MPC + RL** : aucun contexte ne le justifie (§6).

---

## 0bis. Tests de faisabilité faits dès cette nuit (cycle 2)

Un test rapide par candidat, fait avant la date prévue (15–16 nov.) pour que tu décides sur des chiffres. Scripts : `scripts/2026-11-14/cycle2/`.

| Candidat | Test | Résultat | Ce que ça change |
|---|---|---|---|
| **1** | MC de la chaîne avec **porte à 50 m / 1 m/s** comme cible du freinage, plancher de hauteur de 40 m sur tous les nœuds, critère de surface évalué en continu, phase verticale par loi de retour (Reviewer, `reviewer/mc_term.py`) | **A : 39/40 = 97,5 %** [Wilson 87–100] ; **B + TRN à 5 km : 39/40 = 97,5 %** (19/20 contre 15/20 sans porte sur les mêmes graines) ; phase verticale 4,4 kg (p99 6,3 kg), surcoût net ~3 kg ; aucun passage sous la surface ; recompté avec le critère d'Orbilander (< 2 m/s vertical, < 0,5 m/s horizontal) : identique (Théoricien) | Le risque « MC à 43–85 % » est levé **en point estimé**. Pas encore démontré (il faut 150–300 tirages, un vrai filtre, et la coupure + chute libre de L4 à 10–18 m au lieu d'une phase pilotée jusqu'au sol ; une porte à 250 m avec divert et stationnaire, comme Orbilander et Chandrayaan-3, coûterait plutôt 15–25 kg) |
| **1** (découverte) | Connaissance du pire cas RF (1,27 km / 0,54 m/s par axe) avec porte : RTI par défaut ($\Delta$ = 0,5) contre **trust region large** ($\Delta$ = 5, ≤ 6 résolutions) (Reviewer) | TRN à 5 km : 0/12 → **5/10** ; TRN à 20 km : 1/12 → **9/10** | Le « seuil de navigation » vu au cycle 1 vient **en grande partie de notre RTI** : un saut d'estimé de ~1 km quand la TRN converge viole une trust region étroite (règle $\Delta \gtrsim \lVert\delta x_0/S_x\rVert_\infty$ du journal du 13). Une **trust region adaptée à l'innovation du filtre** est un petit apport propre au n° 1 (lien avec l'appel ESA 1-13392 sur la réinitialisation du filtre, preuve faible) |
| **2** | Filtre RF à 13 états (lander, orbiteur, biais de distance de 10 m) avec bruit de processus, puis MC τ × $h_{\text{TRN}}$ (Théoricien, `theoricien/tau_bias.py`) | Le ×6 de la géométrie survit au biais (≤ 1 %) et au bruit de processus (×3,3–3,7 à $10^{-8}$ km/s²). MC à RTI étroite et sans porte (8 tirages par case) : τ = 0 → 0–1/8, τ = +2 h → 7/8, quel que soit $h_{\text{TRN}}$ ∈ {5, 10, 20} km | **Désaccord** (Q35) : avec la RTI à trust region large et la porte, le Reviewer trouve au contraire une marche en $h_{\text{TRN}}$ (50 % à 5 km, 90 % à 20 km). Dans les deux lectures, c'est séparable : **une spécification à deux seuils** (connaissance à l'allumage, altitude de la TRN), donc une **section du n° 1** |
| **3** | Banc LCvx 1-D discret, $T_{\min}$ = 150 N, $t_f$ fixé, valeur exacte par énumération des signes (Théoricien, `theoricien/p18_*.py`) | Écart relaxé / exact de 0,74 kg pour $\rho' < 0$, **mais aussi jusqu'à 5,3 kg pour $\rho' = 0$**, près de la frontière de faisabilité ; à N = 8, 2 nœuds relâchés = $n_x - 1$ ; banc entaché (l'« exact » utilise une poussée vers le bas, nœuds relâchés au-delà de $n_x - 1$ à N grand) | Pas de contre-exemple propre à $\rho' < 0$ : c'est la perte connue du « sans perte » en temps discret (Luo, Echigo & Açıkmeşe 2025, Th. 20, lu en entier). La question ouverte devient : la borne de $n_x - 1$ nœuds s'étend-elle à $\rho(z)$ ? Sans enjeu pour Encelade |

**Consolidation du candidat 1 (cycle 3, `scripts/2026-11-14/cycle3/`)** :

| Test | Résultat |
|---|---|
| Cas principal (porte à 50 m, scénario B + TRN à 5 km), 100 tirages | **97/100 = 97 %, borne basse de Wilson 91,5 %** ; ergols 221,3 kg médian, 229,6 kg au 99e centile (Reviewer) |
| Variante « missions » : porte de décision à 250 m, divert de 25 m, stationnaire de 30 s, critère d'Orbilander | 40/40 [91–100] ; **+12,6 kg** (phase terminale 17,7 kg en ~190 s) ; saut final d'Orbilander et HDA non modélisés (Veille B) |
| Variante L4 : coupure puis chute libre, altimètre à 0,5 m | coupure à 10 m : 39/40, impact ≤ 1,54 m/s ; coupure à 18 m : impact 2,02 m/s, donc 0/40 au critère de 2 m/s : c'est la règle $h_c \le (v_{\max}^2 - v_c^2)/(2g)$, pas un résultat de guidage ; dynamique d'ENCORE, pas de L4 |
| **Trust region adaptée à l'innovation** $\Delta_j = \max(\Delta_0, \kappa\lVert S_x^{-1}(\hat x_j - \bar x_j)\rVert_\infty)$, $\Delta_0$ = 0,5, $\kappa$ = 1,5 (Théoricien) | pire cas RF (1,27 km par axe) : TRN à 20 km **19/20** (contre 1/12 à $\Delta$ fixe) ; 10 km 17/20 ; 5 km 10/20 (là, c'est l'autorité de poussée qui manque, pas le pas) ; A 19/20, sans régression ; 0,24–0,48 s par replanification |

Lecture : le n° 1 est **[À CONSOLIDER], proche de publiable** (Reviewer). La règle de trust region n'a pas d'antériorité trouvée (recherche sur abstracts seulement, Veille A) ; elle s'appuie sur le Th. 6 de Frey, Nurkanović & Diehl 2024 (l'erreur de la RTI croît comme le carré du saut de l'état initial) et sur la quasi-affinité du freinage (P21) ; le Reviewer la juge une règle d'implémentation à présenter en sous-section, pas une contribution affichée. Reste : un vrai filtre, un MC de 1000 tirages avec la règle, IPOPT, la dynamique de L4, un cas « altimètre perdu » (P20), et les seuils de contact (Q38).

**Dernières vérifications (cycle 4, `scripts/2026-11-14/cycle4/`)** :

- Cas principal **avec** la règle de trust region, mêmes 100 graines : **98/100, Wilson [93,0–99,4]** (contre 97/100) ; 1 tirage gagné (celui de plus forte innovation), aucun perdu ; écart non significatif (McNemar, Théoricien) ; ergols 221,2 kg médian. Les 2 échecs restants ne sont pas des sauts d'estimé (innovation 0,44–0,56) : fin de RTI non diagnostiquée.
- Variante « missions » relancée avec le repère corrigé : **40/40** confirmé, 233,9 kg médian.
- Saut d'estimé de type SLIM (1 km en altitude, 150 m horizontal) : absorbé s'il arrive vers 8 km d'altitude (40/40, avec ou sans la règle) ; **échec s'il arrive vers 2,7 km** (0/13, manque d'autorité à T/W 1,47) : une réinitialisation tardive de la navigation relève de la FDIR (reciblage dans l'ensemble atteignable), à écrire comme règle de conception.
- Coupure L4 : à 99 %, $h_c \le H^* - 2{,}33\,\sigma_h$ avec $H^* = (v_{\max}^2 - v_c^2)/(2g)$ = 17,2 m ; sûre seulement si $\sigma_h \lesssim 3{,}7$ m : il faut un **télémètre direct** (l'étude ESA du lander lunaire européen de 2012 l'exigeait déjà, Terrain), la TRN seule ne suffit pas.
- Antériorité de la règle de trust region : **aucune** dans le texte complet de 7 papiers (kamath2025dqg, kamath2025, leeman2025, mao2016, oguri2023, bonalli2019, frey2024asrti ; Veille A). Elle reste présentée comme un **réglage d'implémentation** fondé (Théoricien et Reviewer d'accord), pas comme une contribution.
- Plan des sections « navigation et phase terminale » du papier, avec les trous qu'un relecteur JGCD verrait : `scripts/2026-11-14/cycle4/veilleB/plan_section_nav.md`.

## 0quater. 17 nov. : le n° 1 est pris par défaut et passe en exécution

« Problème choisi » était vide au run du 17 : la nuit a pris le **n° 1** (calendrier de `CONSIGNES.md`). Premier résultat d'exécution : MC confirmatoire pré-enregistré de la configuration finale (V1 + $\beta^\star$ + EKF à biais de carte + filet), graines neuves : **NRHO L2 230/230 et halo P3 230/230** au critère de la carte, soit une fiabilité ≥ 99,0 % à 90 % de confiance par orbite, 0 crash (journal [`journal/2026-11-17.md`](journal/2026-11-17.md)). Antériorité à lever pour $\beta^\star$ : ridderhof2021throttle (Q55). Cycle 2 : filet forcé 60/60 ; les $\nu_{36}$ résiduels sont un artefact du coût (Prop. 6), donc « $\nu_{36}$ 14 → 2 » ne prouve plus que $\beta^\star$ est nécessaire ; la loi classique reste à rendre loyale. Suite : [`ROADMAP.md`](ROADMAP.md).

## 0ter. Nuit du 15 nov. (faisabilité) : un vrai filtre dans la boucle

*Journal : [`journal/2026-11-15.md`](journal/2026-11-15.md) ; scripts : `scripts/2026-11-15/cycle1/`.* Sigles : EKF (filtre de Kalman étendu), KF (filtre de Kalman linéaire), NEES (test de cohérence d'un filtre), NDL (Navigation Doppler Lidar).

**Le 98/100 du cycle 4 reposait sur une erreur de navigation prescrite.** Avec un filtre dans la boucle (EKF non linéaire du Reviewer, KF du Théoricien, mêmes graines, réconciliés en critique croisée) :

| Capteurs | Succès | Source |
|---|---|---|
| Mesures toutes les 5 s, altimètre dès l'allumage, TRN σ = 5–20 m, accrochée à 5 ou 20 km | **100 %** : 42/42, 41/41, 40/40 (KF, grille $\tau \times h_{\text{TRN}}$) ; 20/20 et 20/20 (EKF) | `theoricien/stats_kf.txt`, `reviewer/s_a.txt`, `s_b.txt` |
| Une mesure toutes les 45 s (non sourcé), altimètre seulement sous 20 km, TRN σ ≥ 20 m | **50–79 %** : 10/20 (TRN < 5 km), 72/91 [69,7–86,2] (TRN dès 30 km) ; 15/20 avec le KF | `reviewer/stats_E_main.txt`, `s_orb.txt`, `theoricien/kf_rev_nobias.jsonl` |

- **Cause des échecs** : une correction de navigation tardive (surtout verticale si l'altimètre s'active tard) rend **infaisables les dernières replanifications** (porte en 6 égalités dures, plancher de 40 m, 2–4 nœuds restants, T/W 1,47). La règle de trust region absorbe bien le saut ; c'est la **faisabilité récursive en fin d'horizon** qui manque. Remèdes à tester : porte en ensemble terminal ou pénalité, repli sur le plan précédent (comme Buerger & Cannon 2025, Alg. 1, et comme le demande l'appel ESA 1-13409), SCvx convergé aux 2 dernières replanifications.
- **Capteurs sourcés** (Veille B, `scripts/2026-11-15/cycle1/veilleB/params_filtre.md`) : TRN à 1 Hz (GLASS, orphee2023glass Tab. 5) ; altimètre lidar de 60 km à 2 m (amzajerdian2026tsl Tab. 1) ; appels ESA sur l'altimètre de L4 à 20–100 km TBC (preuve faible). Les 5 s sont donc défendables ; les 45 s ne l'étaient pas.
- **Q35 tranché** pour $h_{\text{TRN}} \in [5, 20]$ km : pas de marche en $h_{\text{TRN}}$ ni en $\tau$ ; $\tau$ ne coûte que des ergols (−0,39 kg médian). Marche probable **sous 3 km** (GLASS, Fig. 21 : ~87 % à 3 km, ~25 % à 1,8 km), non testée.
- **Antériorité du candidat 2** : orphee2023glass (NASA MSFC, AAS 2023, lu en entier) publie déjà le succès en fonction de l'accrochage de la TRN, avec 2000 tirages et la règle « 99,73 % / 10 % de risque consommateur ». Le n° 2 n'est plus qu'une **section** du n° 1.
- **Trou non couvert** : l'erreur de **carte** (Cassini, 50–300 m) est un biais corrélé que la cadence ne moyenne pas ; elle ne change pas le succès du guidage mais peut rendre la porte de 50 m inatteignable par rapport au site (Veille B, [SUPPOSÉ]).
- **Candidat 3** : le banc 1-D vertical du 14 était dégénéré (comptages à jeter) ; bancs propres : 0 nœud lâche quand $\rho(z)$ est active, aucun contre-exemple.

**Cycle 2 du 15 nov. (P25)** : sur le cas dégradé, une **porte molle** (boîte ±30 m / ±0,5 m/s, plancher dur) passe de 33/40 à **37/40** et supprime tous les passages sous la surface, sans régression sur le cas bon (20/20) ; le **repli** sur le plan précédent est nuisible ; 10 itérations de SCvx ne changent rien (infaisabilité structurelle). **Lemme** (vérifié) : la replanification au nœud $j$ est garantie faisable si $4(\lVert\delta r\rVert_\infty-w_r)_+/T^2+3(\lVert\delta v\rVert_\infty-w_v)_+/T\le\mu_j/\sqrt3$, où $\mu_j$ est la marge de poussée **libérée** depuis la replanification précédente ; d'où la prédiction, confirmée, qu'une réserve constante est nuisible (19/20 → 13/20, p = 0,031). Courbe sous 5 km : 100 → 73 → 53 → 40 % pour $h_{\text{TRN}}$ = 5 → 3 → 2 → 1 km (n = 15). Biais de carte : transmis en entier ; 100 m du site vrai exige $\sigma_{\text{carte}} \lesssim 30$ m. **Ce qui change** : P25 devient la sous-section « théorie » du n° 1 ([PISTE SÉRIEUSE]) ; sa version probabiliste (contrainte de chance sur la faisabilité de la prochaine replanification, pour dimensionner le profil de réserve $\beta(t)$) est la piste la plus proche des goûts d'Aug depuis le 11 [À CREUSER].

**Cycle 3 du 15 nov. (P25, suite)** : porte molle + « atterrir où l'on est » sous la porte : **40/40 sur le cas dégradé** [Wilson 91,2–100] et 20/20 sur le cas bon, ergols inchangés, écart au contact ≤ 46 m. Le lemme, rédigé (`scripts/2026-11-15/cycle3/theoricien/lemme_P25.md`), n'a aucun contre-exemple sur 819 replanifications (porte dure) et prédit la migration de l'infaisabilité quand on change le profil de réserve, confirmée. Le choix du profil $\beta(t)$ sous contrainte de chance est convexe (linéaire nœud par nœud). Antériorité : le **mécanisme** est publié (jung2024rlvmpg §IV.A, d'après Lu & Callan), pas le lemme ni le dimensionnement. Carte : $\sigma_{\text{carte}}$ ≈ 40 m (réseau Cassini, bland2020shape) → critère principal dans le repère de la carte. **Le n° 1 a maintenant une contribution théorique défendable** : lemme de faisabilité + allocation convexe de la réserve de poussée sous contrainte de chance alimentée par le filtre.

**Verdicts mis à jour (15 nov.)** : n° 1 [PISTE SÉRIEUSE], son chiffre de succès [À CONSOLIDER] (conditionnel aux capteurs, fin d'horizon à traiter) ; n° 2 section du n° 1, [ÉCARTÉ] comme papier distinct ; n° 3 [ÉCARTÉ] pour l'IAC 2027. **La recommandation ne change pas : candidat 1, avec le n° 2 en section « navigation » et une sous-section « faisabilité récursive en fin d'horizon ».**

**Premiers pas d'exécution si Aug choisit le n° 1** : (1) faits au cycle 3 : porte molle + « atterrir où l'on est » (40/40) ; à faire : profil $\beta(t)$ optimisé par le programme convexe du lemme, contre V1, et n ≥ 300 ; (2) courbe de succès en fonction de la cadence, de l'altitude d'activation de l'altimètre et de $h_{\text{TRN}} \in \{1, 2, 3, 5\}$ km ; (3) biais de carte $\sigma_{\text{carte}} \in \{0, 50, 300\}$ m avec deux critères (porte par rapport au terrain, 1 km par rapport au site) ; (4) ≥ 300 tirages sur le cas retenu.

**Verdicts après les tests du 14** (avis à valider) : n° 1 [PISTE SÉRIEUSE], renforcé ; n° 2 [À CREUSER] **comme section du n° 1**, pas comme papier distinct ; n° 3 [À CREUSER] comme sujet de théorie pour plus tard, **à écarter pour l'IAC 2027** (Reviewer : [ÉCARTÉ] ; Veille A et Théoricien : utilité 2/5).

**Deux faits de terrain du cycle 2 qui comptent pour la suite** : (i) L4 vise un atterrissage vers mi-2054 (équinoxe), avec un Soleil à 0–3° au pôle et 10–17° vers 75–80°S (calcul du Terrain, `terrain/saison.txt`) : la TRN optique sera difficile, et Orbilander suppose une imagerie de référence **à la même heure locale** que la descente (App. C.2.1) ; une TRN lidar lèverait la contrainte (Q36). (ii) L'ESA a un second appel d'offres sur Encelade en 2026, 1-13392 « Robust Navigation System for Planetary Landers » (réinitialisation du filtre après divergence ; preuve faible, agrégateur).


## 0quater. Nuit du 16 nov. (faisabilité, dernier run avant le choix) : le n° 1 à l'échelle d'un papier

*Journal : [`journal/2026-11-16.md`](journal/2026-11-16.md) ; scripts : `scripts/2026-11-16/cycle1/`.* Sigles : MC (Monte Carlo), TRN (Terrain-Relative Navigation), EKF (filtre de Kalman étendu).

Les candidats 2 et 3 n'ont plus de test à faire (section du n° 1, écarté) ; la nuit a testé le n° 1 et sa sous-section P25 sur de **nouvelles graines**, avec un **biais de carte** et une **deuxième orbite**.

| Test | Résultat | Ce que ça change |
|---|---|---|
| V1 (porte molle + atterrir où l'on est), cas dégradé, NRHO L2, biais de carte 40 m (60 m vertical), graines 40–119 (Reviewer) | **80/80 dans le repère de la carte** [Wilson 95,4–100] ; **73/80 au site vrai** [83,0–95,7] ; les 7 échecs sont posés à 102–129 m du site vrai et 2–43 m du site de la carte | Le guidage tient sur de nouvelles graines. « 95 % au site vrai » est **impossible par construction** avec 40 m de biais (plafond ~93–96 %) : le critère principal doit être dans le repère de la carte (Q44) |
| Contrôle apparié sans biais, graines 40–98 | 59/59 [93,9–100] ; le biais coûte 6 tirages au site vrai, 0 au guidage (p = 0,031) | Biais de carte = question de carte, pas de guidage |
| V1, **NRHO L1**, graines 40–59 | 20/20 (carte), 18/20 (site vrai), mêmes graines en échec que L2 | L1 ≈ miroir de L2 (Δv de désorbitation 6,50 contre 6,58 m/s) : un relecteur ne la comptera pas comme une orbite différente ; **P3 et butterfly restent à faire** (~1 h de mise au point : borne de recherche du périapse, côté du pôle, $t_{\text{lead}}$, $h_p$) |
| Hauteur minimale pendant le freinage | **0,87 m** (avec biais) et 3,25 m (sans), toujours quand $\nu > 10^{-3}$ aux nœuds 36/38 | P25 est aussi un **mode de sûreté** ; il faut un critère $h_{\min} > 10$ m (Q45) |
| Allocation de la réserve $\beta^\star$ (budget 3 %, log-concave) contre V1, graines 0–39 (Théoricien) | succès 40/40 des deux côtés ; $\nu_{36} > 10^{-3}$ : 8 → 2 (p = 0,031) ; +0,98 kg ; sur 3 graines critiques, $h_{\min}$ 3,25 / 4,6 / 15,1 → 20,7 / 43,1 / 32,5 m | Effet réel mais sous le critère actuel invisible ; à rejouer avec $h_{\min} > 10$ m |
| Garantie à 95 % par la seule réserve | infaisable : 37,4 % de poussée à libérer | Résultat négatif utile : à T/W ≈ 1,5, P25 ne se règle pas par une marge de manette ; il faut la porte molle (et supprimer la replanification du nœud 38, Q46) |

**Antériorités nouvelles** : farina2014smpcof (resserrement par la covariance d'estimation, classique), Apollo et Everett & Iyer (réserve libérée pratiquée), mahajan2024vert (saturation finale = optimum). La part nouvelle de P25 se réduit au lemme sur horizon décroissant avec saut d'innovation, au lien avec la hauteur vraie, et à une règle de dimensionnement réserve ↔ altitude de la correction. **Lecture** : le n° 1 reste [PISTE SÉRIEUSE] et **recommandé** ; P25 reste une sous-section, plus mince qu'annoncé le 15. **Sans choix d'Aug au run du 17, la nuit prendra le n° 1.**

**Cycle 2 (même nuit, `scripts/2026-11-16/cycle2/`)** : critère pré-enregistré = succès ET $h_{\min}$ > 10 m.

| Test | Résultat | Lecture |
|---|---|---|
| $\beta^\star$ contre V1, graines 40–119 (hors échantillon), biais 40 m | 72/80 contre 69/80 (+3/−0, p = 0,25) ; repère carte 79/80 (démontre 95 % au sens de Hanson) contre 76/80 ; $\nu_{36}$ 17 → 5 (p = 4,9e-4) ; $h_{\min}$ min 0,87 → 5,93 m ; +1,1 kg | Effet réel et répliqué sur $\nu$ ; sur la sûreté, plausible mais pas démontré (test sans puissance) |
| Plan figé au nœud 36 (sans replanification au nœud 38) | 3 crashs sur 80 | [ÉCARTÉ] : la dernière replanification est un filet de sécurité |
| **Halo P3 L1** (vraie autre orbite), 20 graines | 19/20 (critère pré-enregistré), 20/20 (carte), $h_{\min}$ min 17,9 m ; mais ergols jusqu'à 265 kg pour 274 | Le guidage tient ; le **nominal est sur une mauvaise branche** de désorbitation (28,7 m/s au lieu de ~6,4 m/s le 13 nov.) : à corriger avant tout chiffre d'ergols |

**Recommandation pour le run du 17 (exécution)** : guidage de référence V1 + $\beta^\star$ ; corriger la branche du nominal P3 ; puis un MC confirmatoire pré-enregistré (388 tirages par orbite, L2 et P3, graines ≥ 120) pour démontrer 99 % dans le repère de la carte.

**Cycle 3 (même nuit, `scripts/2026-11-16/cycle3/`), critère pré-enregistré avant tout MC** (succès ET $h_{\min}$ > 10 m ; borne de Clopper-Pearson à 90 % sur $P(h_{\min} < 10$ m$)$ ; $\nu_{36}$ apparié) :

| Test | V1 + $\beta^\star$ | V1 | Apparié |
|---|---|---|---|
| L2, 70 graines neuves (120–189), repère carte | **70/70** (fiabilité démontrée ≥ 96,8 %) | 68/70 | +2/−0, p = 0,5 |
| idem, site vrai | 67/70 | 65/70 | — |
| Crashs | **0** | **2** (double infaisabilité aux nœuds 36 et 38) | p = 0,5 |
| $P(h_{\min} < 10$ m$)$, borne sup. CP 90 % | 3,2 % | 7,4 % | — |
| $\nu_{36} > 10^{-3}$ | 2 | 14 | 12/0, **p = 4,9e-4** |
| **Halo P3**, nominal corrigé, 40 graines : carte / site vrai / marge d'ergols | 40/40 / 37/40 / 43 kg | 40/40 / 37/40 / 44 kg | $\nu_{36}$ 7/0, p = 0,016 |

**Lecture pour le choix d'Aug** : le n° 1 a maintenant un guidage de référence (V1 + $\beta^\star$) testé sur deux orbites distinctes, un mode de crash identifié et supprimé sur graines neuves, et un résultat répliqué trois fois ($\nu_{36}$). Ce qui manque pour [PUBLIABLE] : 230 tirages sans échec par orbite (99 % à 90 % de confiance), la règle de repli si $\nu_{38}$ > 1e-3 (Q49), le biais de carte dans l'EKF (Q50), et la lecture de Leung & Kolmanovsky 2023.

---

## 1. Tableau comparatif

| | **Candidat 1 — Papier d'application** (recommandé) | **Candidat 2 — Budget de navigation de bout en bout** | **Candidat 3 — P18 en temps discret** |
|---|---|---|---|
| **Question** | Une chaîne convexe séquentielle vérifiable suffit-elle, depuis les 4 orbites de Boone, pour L4 et ENCORE, et avec quel taux de succès sous une navigation réaliste ? | Quels choix de mission (orbite, déphasage $\tau$ orbiteur–lander, instant de DOI, coupure du lien RF, altitude $h_{\text{TRN}}$) garantissent $P(\text{succès}) \ge 1-\varepsilon$, et à quel $\Delta v$ ? | La borne de $n_x-1$ nœuds lâches de Luo et al. survit-elle à une borne $\rho(z)$ ? Existe-t-il un contre-exemple discret pour $\rho'<0$ ? |
| **Réel ?** | Oui (tout tourne ; MC du 13 et du 14) | Oui : seuil mesuré (§3.2) ; σ RF ×6–7 selon $\tau$ (trois scripts indépendants) | Oui mathématiquement ; aucun enjeu chiffré à Encelade ($\sim10^{-7}$ kg) |
| **Ouvert ?** | Comme étude : oui (aucune chaîne convexe orbite CR3BP → sol trouvée) ; comme méthode : non | Comme lien chiffré pour une lune glacée : oui (aucun σ à l'allumage publié) ; comme méthode : non (LinCov, CS à retour de sortie, information mutuelle déjà publiés) | Oui, mais étroit (en continu : corollaire de Blackmore et al. 2012) |
| **Pertinence Encelade (1–5)** | 5 | 4 | 1–2 |
| **Faisable en 10 nuits** | Oui, juste (≈ 6 nuits indispensables) | Oui, 3–4 nuits (section ou papier court) | Non planifiable |
| **IAC 2027** | Fort (sessions C1) | Moyen seul ; fort comme section du n° 1 | Faible (plutôt L-CSS / ACC) |
| **Goûts d'Aug** | Optimisation fort ; théorie faible ; incertitude moyen | Incertitude / CC moyen à fort ; théorie faible ; MPC + RL nul | Théorie et LCvx fort ; incertitude nul |
| **Objection qui tue** | « Ingénierie sans méthode nouvelle ; Orbilander a déjà l'architecture » | « Conception de mission par LinCov et balayage de deux scalaires, pas du guidage ; erreur de navigation prescrite » | « Corollaire de Blackmore 2012 ; rien d'observable en discret » |
| **Verdict** | [PISTE SÉRIEUSE] | [À CREUSER] | [À CREUSER] |

---

## 2. Candidat 1 — Papier d'application (recommandé)

### 2.1 Énoncé

Guider un lander depuis l'apoapse des 4 orbites de Boone, Sánchez & Lizy-Destrez (ASR 2026, arXiv:2510.12421 : NRHO L1, NRHO L2, halo de période 3, butterfly) jusqu'au repos au pôle Sud d'Encelade, en CR3BP Saturne–Encelade, par une **chaîne convexe séquentielle vérifiable** : ciblage de Newton d'un périapse au-dessus du pôle par la DOI, vol balistique de ~6 h, freinage SCvx/LCvx suivi en RTI avec $t_f$ libre (recherche 1-D de l'instant d'arrivée), phase terminale verticale (divert LCvx, coupure + chute libre pour L4). Deux landers : **L4** (600–800 kg, concept ESA, lander principal) et **ENCORE** (3 t, 500 N, Isp 370 s, T/W 1,47 ; aucune source publique, `simulation/descent.py:31-35`, cas de stress). Contenu théorique affiché : une **carte de trivialité** (chaque décision de robustesse est scalaire, avec la condition qui le garantit, §5) et P18 en **remarque citée** (corollaire du Cor. 2 de Blackmore et al. 2012 quand $t_f$ est libre, `scripts/2026-11-13/cycle5/fiche_P18_blackmore2012.md`).

### 2.2 Preuves (mesurées ou lues en entier)

| Fait | Chiffre | Source |
|---|---|---|
| SCvx convergé sur 4 orbites | NRHO L2 219,62 kg ; NRHO L1 219,50 ; halo P3 216,54 ; butterfly 235,68 | journal du 11 ; reproduit au cycle 3 du 13 |
| Chaîne séquentielle à arrivée optimale | 215,37 kg (L2), 215,34 kg (L1) ; le joint ne gagne que 0,24 / 0,42 kg | P22 ; journal du 13, cycles 4–5 |
| Falaise | en **instant d'arrivée** (≈ 150 g/s trop tôt), pas en allumage (< 5 g pour ±60 s à arrivée fixe) | journal du 13, cycle 5 |
| Ergols plats en $t_{\text{lead}}$ à arrivée fixe | ±0,03 kg sur 750–2500 s, falaise sous 700 s | `scripts/2026-11-14/cycle1/theoricien/fuel_L2*.jsonl` |
| RTI du freinage | ≤ 0,01 kg du convergé jusqu'à 20 km / 10 m/s | P21 |
| MC de la chaîne (NRHO L2, ENCORE) | A (vision) 85 % ; B (inertiel + RF) 43 % ; **tous les échecs de A sont des passages sous la surface** (arrivée tangente) | journal du 13, cycle 5 ; grille v4 §0 |
| Leviers de guidage contre les échecs B | trust region ×10, cône à 30°, +300 s de freinage : sans effet ; réserve de poussée constante 5 % : **pire** (8 % contre 32 %) | grille v4 §0, R1–R8 |
| Coupure + chute libre (L4), enveloppe terminale, panne d'altimètre | voir P17, P20 et journal du 13, cycle 3 | `PROBLEMES.md` |
| Manque dans la littérature | seul GNC d'atterrissage publié pour Encelade : 94,1 % de succès sur 1000 MC | konstantinidis2020 §V.D, §VI |
| Besoin d'agence | appel d'offres ESA 1-13230 « Guidance and Control Design for Enceladus Lander » (preuve faible : agrégateurs) | journal du 13, cycle 3 |

### 2.3 Déjà fait

LCvx, SCvx (mao2016), dilatation du temps, RTI ; architecture directe halo → apoapse → périapse → freinage d'**Orbilander** (orbilander2020report) ; chaînes non convexes (Miceli et al. GLEX 2020, coécrit par S. Lizy-Destrez, abstract seulement ; Mahajan & Condon 2022 ; caruso2025aerospace optimise déjà allumage et temps de vol pour la Lune) ; descentes d'agence depuis une orbite basse (capolupo2026julia, kumar2025ch3pdt, craig2020). **Aucune chaîne convexe** orbite CR3BP → sol trouvée.

### 2.4 Ce qui serait nouveau

Une étude de faisabilité propre à Encelade, **convexe et vérifiable de bout en bout**, depuis des orbites à trois corps, pour deux classes de landers, avec un **MC non linéaire honnête** (navigation filtrée, phase terminale, critère défendable) et ce qui casse le schéma lunaire. Pas une méthode nouvelle, pas un « optimum joint », pas une architecture nouvelle.

### 2.5 Première expérience

MC avec **phase verticale finale** (porte à ~50 m au-dessus du site, ~1 m/s) et critère de surface évalué sur toute la trajectoire (pas seulement aux nœuds), avec les connaissances R9/R11 (TRN à 5 km). Objectif : ≥ 95 % sans critère artificiel. Puis remplacer le Gauss–Markov prescrit par un filtre (le jouet `p24_terminal.py` du Théoricien donne 0,2–0,5 m et 0,2–1,4 cm/s au contact avec une TRN filtrée sous 30 km).

### 2.6 Risque

- Faisabilité : faible (toutes les briques tournent).
- Acceptation : moyenne à l'IAC (« purely planned projects are not suitable », FAQ IAF), faible en JGCD (contribution méthodologique mince).
- Le risque qui compte : **publier un MC à 43–85 %**. Ni un cône seul, ni une réserve, ni plus de temps ne suffisent ; il faut un filtre, une phase terminale et une connaissance tardive sourcée.

### 2.7 Faisabilité en 10 nuits (si décision le 16 nov.)

| Nuit | Date | Travail |
|---|---|---|
| 1 | 16 nov. | Valeurs par défaut reproductibles, $J_2$ Cassini, nominal séquentiel à $t_f$ libre sur les 4 orbites, test de non-régression |
| 2 | 17 nov. | Phase terminale verticale dans la chaîne ; critère de surface continu ; critère d'arrêt KKT |
| 3 | 18 nov. | Navigation filtrée (RF pendant le vol, TRN à $h_{\text{TRN}}$) à la place du Gauss–Markov |
| 4 | 19 nov. | L4 paramétré (600–800 kg, balayage du T/W) ; ENCORE en stress |
| 5–6 | 20–21 nov. | MC non linéaire ≥ 1000 tirages, deux landers, scénarios ESA A et B |
| 7 | 22 nov. | Référence IPOPT (même discrétisation) sur NRHO L2 |
| 8 | 23 nov. | Section navigation (candidat 2 réduit : seuil, $\tau$, $h_{\text{TRN}}$) |
| 9 | 24 nov. | Marge ; sinon vérité excentrique ($e$ = 0,0047) |
| 10 | 25 nov. | Figures, tableaux, ébauche d'abstract |

### 2.8 Intérêt pour Aug et pour l'IAC 2027

Optimisation : fort. Théorie : faible (carte de trivialité, remarque P18). Incertitude : moyen (MC, seuils, contrainte de chance de coupure). MPC + RL : nul, mais la carte **explique pourquoi**. IAC 2027 (Poznań) : fort, session C1 ; L4 est d'actualité.

**Verdict : [PISTE SÉRIEUSE], recommandé.**

---

## 3. Candidat 2 — Budget de navigation de bout en bout (P23′ + P24)

### 3.1 Énoncé

Pour une descente directe depuis la NRHO ou la halo, relier les choix de **conception de mission** (orbite de départ ; déphasage $\tau$ entre l'orbiteur relais et le lander ; instant de DOI et durée du vol balistique ; instant de perte du lien RF ; altitude de convergence de la TRN $h_{\text{TRN}}$) à la **probabilité de succès** de la chaîne de guidage, puis choisir ces paramètres sous une contrainte de chance $P(\text{succès}) \ge 1-\varepsilon$ et un budget de $\Delta v$. Sortie : une **spécification** du type « si la TRN converge sous 5 km, il faut $\lesssim 300$ m par axe à l'allumage, ce qui impose un lien RF jusqu'à l'allumage ou $\tau$ dans telle plage ».

### 3.2 Preuves (mesurées cette nuit, jouets à consolider)

- **Seuil de connaissance à l'allumage** (Reviewer, `scripts/2026-11-14/cycle1/reviewer/mc_sep9.py`, 20 tirages par cas, mêmes graines, NRHO L2, ENCORE) :

| Connaissance à l'allumage (1σ par axe) | TRN au niveau A à partir de | Succès |
|---|---|---|
| 300 m / 0,3 m/s | 10 km | 90 % |
| 300 m / 0,3 m/s | 5 km | 75 % |
| 50 m / 0,05 m/s | 5 km | 90 % |
| 1150 m / 0,4 m/s | 5 km | **15 %** |
| 1150 m / 0,4 m/s, RTI à trust region large | 5 km | 45 % |

- **La connaissance à l'allumage dépend de la géométrie orbiteur–lander** : 180–1177 m RSS selon $\tau$, orbiteur estimé conjointement (Veille A, `veilleA_obs_out.txt`) ; 181–1147 m avec le lien coupé 1 h avant l'allumage, 149–317 m avec un lien continu, non monotone à cause de l'occultation par Encelade (Terrain, `nav_phase_los_L2.log`) ; reproduit par le Théoricien (×6,4 à ×9,5 sur $\sigma_{h_p}$, `tau_synth.txt`). En RF seul, l'orbite de départ change $\sigma_{h_p}$ d'un facteur ~5–7 (halo P3 contre butterfly, `synth.txt`).
- **Ce qui ne compte pas** : la seule variable de guidage continue, l'instant d'allumage $t_{\text{lead}}$, agit de façon **monotone** (allumer tard = mesurer de près ; gain 12–27 % sur le nominal) ; $h_p$, une TCM et le bruit de processus changent σ de ≤ 2–15 % (Théoricien, `synth.txt`). Raison physique : toutes les descentes suivent le même profil de chute quasi parabolique, fixé par $\mu$ et $q = R + h_p$ (`rho_ign.jsonl`).
- **Interaction** : l'effet de $\tau$ n'existe que si la TRN est tardive (R10 contre R12) ; c'est la seule interaction non séparable de la nuit. Mais, à $h_{\text{TRN}}$ fixé, $\tau$ et $t_{\text{lead}}$ sont presque séparables (résidu non additif 0,09–0,27 contre 0,6–0,9 dans $\log\sigma$, `tau_synth.txt`) et le meilleur $\tau$ (+1 à +3 h) est le même dans les trois scripts.

### 3.3 Déjà fait

- LinCov et calendrier de mesures / TCM : woffindenbarton2023, woffinden2022, anzalone2022 ; Calkins 2023 (inaccessible).
- CS avec détermination d'orbite en boucle fermée : oguri2026 ; CS à retour de sortie : qi2026csof (lu en entier : estimateur et $H_k$ fixés d'avance, Hyp. 2 ; relaxation exacte perdue, Rem. 2) ; Ridderhof, Okamoto & Tsiotras 2020 (arXiv:2001.04544, abstract seulement, ouvert, à lire).
- Information mutuelle dans une SCvx en cislunaire : wolf2026ssat (lu en entier ; gain ~×10 sur la borne de Cramér-Rao, mais avec des arcs de 8–25 jours et des a priori de 10–100 km, §V, Tab. 2).
- Pratique opérationnelle : la géométrie et le calendrier des mesures sont réglés en opérations, personne ne co-optimise (newman2024gateway, leonard2022osirisrex, pritchett2026autongc).
- **Aucun σ à l'allumage publié pour une lune glacée** (les deux rapports Europa du JPL n'ont pas de PDF ouvert).

### 3.4 Ce qui serait nouveau

Le lien quantitatif « géométrie orbiteur–lander → connaissance à l'allumage → succès du guidage convexe », avec son **seuil** et son interaction avec $h_{\text{TRN}}$, pour une lune glacée et le concept L4 (orbiteur relais en NRHO). C'est utile à l'ESA (scénario B de 1-13230 : inertiel + RF, sans vision).

### 3.5 Première expérience (1 nuit)

Remplacer le Gauss–Markov par la covariance du filtre RF (avec biais de distance et bruit de processus, comme le demande la Veille B) propagée jusqu'à l'allumage, puis une TRN filtrée à partir de $h_{\text{TRN}}$ ; MC de la chaîne sur une grille $\tau \times h_{\text{TRN}}$ (≈ 6 × 3 × 20 tirages, ≈ 1 h sur 2 cœurs). **Critère d'arrêt** : si le succès est séparable (marche en $h_{\text{TRN}}$, indépendante de $\tau$ dès $h_{\text{TRN}} \ge 10$ km), le candidat redevient un paragraphe du n° 1.

### 3.6 Risque

- Se réduire à **un balayage de deux scalaires** ($\tau$, $h_{\text{TRN}}$) : très probable.
- Modèles non sourcés : bruit RF 10 m / 1 cm/s, éphéméride de l'orbiteur 300 m / 6 cm/s, convergence TRN idéalisée. Le bruit de processus pourrait réduire le ×6–7 à ×3–5 (Veille B, estimation).
- $\tau$ n'est pas libre pour le lander : si le lander est largué par l'orbiteur relais, $\tau = 0$ est imposé (cas le moins informatif) ; $\tau \ne 0$ demande une manœuvre de phasage de l'orbiteur, non chiffrée, et aucune source L4 ne la prévoit (Terrain).
- Une partie du seuil vient de **notre logique de RTI** (R13 : 15 % → 45 % avec une trust region large) : une RTI mieux réglée peut le déplacer.

### 3.7 Faisabilité en 10 nuits

Oui comme section (2 nuits) ou papier court (3–4 nuits : filtre, grille, figures). Pas comme problème de recherche en guidage.

### 3.8 Intérêt pour Aug et pour l'IAC 2027

Incertitude / CC : moyen à fort (contrainte de chance sur le succès, LinCov, filtre). Théorie : faible. MPC + RL : nul. IAC 2027 : moyen seul (session navigation ou mission), fort comme section du n° 1.

**Verdict : [À CREUSER]** (remonté de [ÉCARTÉ] grâce au seuil mesuré). Forme « guidage conscient de la navigation / CS à information imparfaite » (P23) : **[ÉCARTÉ]**, car la seule variable de guidage est monotone.

---

## 4. Candidat 3 — P18 en temps discret

### 4.1 Énoncé

Notre SOCP discret impose, à chaque nœud $k$ du freinage, $\lVert u_k\rVert \le \sigma_k$ et $\sigma_k \le \rho(e^{z_k})/e^{z_k}$, avec $z = \ln m$ et $\sigma_k$ la variable d'écart. (Q-a) La borne de $n_x - 1$ nœuds lâches de Luo, Spada & Açıkmeşe (arXiv:2501.06931, borne constante) survit-elle à une borne dépendant de l'état ? (Q-b) Pour $\rho' < 0$, existe-t-il un contre-exemple discret où la relaxation gagne strictement ?

### 4.2 Preuves

4 nœuds lâches sur 42 sur le nominal NRHO L2, tous sur le coast à ~1 N, gaspillage ~$10^{-7}$ kg ; relaxation sans perte à $10^{-5}$ près sur les nœuds qui poussent (brouillon du 13, §4.3).

### 4.3 Déjà fait

Borne constante en discret (Luo et al.) ; en continu avec $t_f$ libre, corollaire direct du Cor. 2 de Blackmore et al. 2012 par le changement de temps $d\tau = \rho(m)\,dt$ (journal du 13, cycle 5). En discret, ce changement rend les pas dépendants de l'état : la question reste ouverte, mais étroite.

### 4.4 Première expérience, risque, faisabilité

Recherche d'un contre-exemple sur un double intégrateur 1-D à masse variable (10–60 nœuds), puis comptage sur notre freinage avec blow-down $k$ = 0,2 / 0,4. Un premier essai a déjà échoué (signal négatif). Risque **élevé** : rien de prouvable à la nuit, aucun enjeu pour Encelade, pas de papier IAC seul. Non planifiable en 10 nuits ; un contre-exemple prendrait 1–2 nuits s'il existe. Intérêt pour Aug : théorie et LCvx fort, incertitude nul ; IAC 2027 faible.

**Verdict : [À CREUSER]**, risque élevé. À garder comme sujet de théorie pour plus tard.

---

## 5. La carte de trivialité (ce que quatre nuits ont appris)

| Décision | Pourquoi elle est scalaire | Source |
|---|---|---|
| Instant d'arrivée $t_f$ | 97,7 % de la dispersion le long du flot ; falaise en arrivée | journal du 11, cycle 3 ; journal du 13, cycle 5 |
| Réserve de poussée $\beta$ | monotonie : $\beta \approx \bar\delta$ | P11 |
| Commutation multi-tirs | coût unimodal | P14 |
| Hauteur de coupure $h_c$ | un cône du second ordre ; c'est $\sigma_h$ qui décide | P17 |
| Relevé et engagement HDA | un relevé au nadir résout tous les sites ($\Phi_{\text{cov}} \le 1$) | P19 |
| Itérations embarquées / RTI | freinage quasi affine sur quelques km | P21 |
| Seuil FDIR d'altimètre | plat pour $k \in [3,6]$ | P20 |
| **Instant d'allumage pour la navigation** (nouveau) | allumer tard = mesurer de près ; profil de chute universel en $\mu$, $q$ | journal du 14, cycle 1 |
| **Déphasage orbiteur $\tau$** (nouveau) | fonction 1-D non monotone, presque séparable de $t_{\text{lead}}$ : un balayage | journal du 14, cycle 1 |

**Pourquoi** : (1) l'information est saturée, indépendante de la trajectoire, ou dépend d'elle par un seul scalaire ; (2) la gravité est faible ($g$ = 0,1135 m/s²), donc les marges sont bon marché ; (3) le calcul suffit (vol balistique de 5,7 h) ; (4) les vrais modes d'échec sont hors du guidage : capteurs (TRN, altimètre), conception du lander, densité de dangers.

**Où en sont les méthodes convexes** : SCvx et LCvx sont mûrs en méthode ; en vol, les agences ne les utilisent pas encore pour la descente (kumar2025ch3pdt §III-A), mais l'ESA commence à acheter du convexe embarqué et SPLICE vole un SCP à 5 itérations fixes (kamath2025dqg §VII.B). Le CC et le CS à information imparfaite supposent l'estimateur et la jacobienne de mesure fixés d'avance (qi2026csof, Hyp. 2) ; dès que l'information dépend de la trajectoire, le problème devient non convexe (wolf2026ssat, clees2026iampc), et le gain n'apparaît que sur des arcs longs avec de fortes incertitudes et des degrés de liberté de manœuvre pendant l'arc, ce que notre lander passif pendant 6 h n'a pas.

---

## 6. Pourquoi pas MPC + RL

1. Le RL ne se justifie que si le réglage est multidimensionnel et non monotone ; tous nos réglages sont scalaires (§5).
2. Le MPC sous calcul tronqué est tombé : la RTI est à ≤ 0,01 kg du convergé et son réglage est monotone (P21) ; les théories du MPC tronqué ont un réglage scalaire (vanleeuwen2025, amiri2025).
3. Le réglage d'un MPC par BO/RL est déjà publié sous forme générique (guzman2022, zarrouki2026 ; P16).
4. Le seul objet non monotone de la nuit (le déphasage $\tau$) est un paramètre de mission en une dimension : un balayage le règle.
5. Où le RL pourrait revenir (perspective, pas ce papier) : une politique sur la croyance quand la disponibilité d'un capteur dépend de la géométrie (éclairage de la TRN, incidence rasante), ou la FDIR. Aucun modèle sourcé aujourd'hui.

**Conséquence** : si MPC + RL est indispensable au 3A d'Aug, c'est un sujet distinct (direction « nanosats autonomes » de Tomohiro), pas une section du papier IAC.

---

## 7. Recommandation

**Je recommande le candidat 1, avec le candidat 2 réduit en section « navigation et incertitude ».** Arguments :

1. C'est le seul papier solide et chiffré faisable en 10 nuits ; il répond à un besoin d'agence réel (ESA 1-13230, L4).
2. La section issue du candidat 2 répond au mode d'échec **mesuré** de la chaîne (et non à un problème construit) et donne à Aug sa part d'incertitude / CC : contrainte de chance sur le succès, seuil de connaissance, spécification de capteurs.
3. La carte de trivialité transforme quatre nuits de résultats négatifs en un résultat positif vérifiable, et c'est la réponse honnête à « pourquoi pas MPC + RL ».
4. Le candidat 3 est un pari sans enjeu pour Encelade.

**À dire franchement** : ce papier est utile et publiable à l'IAC, mais **pauvre en théorie** et **sans MPC + RL**. Si la théorie ou le RL sont prioritaires pour le 3A, il faut un second sujet, pas un habillage de celui-ci.

**Conditions** : un MC avec phase terminale et navigation filtrée qui dépasse 95 % ; L4 présenté comme une plage de paramètres ; Blackmore et al. 2012 lu en entier avant d'écrire « remarque » ; Miceli et al. 2020 situé avec S. Lizy-Destrez.

**Faisabilité 15–16 nov. (un test rapide par candidat)** : n° 1 → MC avec phase verticale et critère de surface continu ; n° 2 → grille $\tau \times h_{\text{TRN}}$ avec un filtre RF incluant biais et bruit de processus ; n° 3 → banc de contre-exemple discret pour $\rho' < 0$.

**À demander à Tomohiro** : un papier d'application lui convient-il (Q24) ? L4 en lander principal (Q29) ? Quels capteurs : TRN et à quelle altitude, vélocimètre, lien RF pendant la descente (Q33) ?

---

## Choix d'Aug

**Aug : écris ton choix dans `CONSIGNES.md`, ligne « Problème choisi »** (idéalement après ta réunion avec Tomohiro, vers le 16 nov.). Tu peux écrire un numéro (1, 2 ou 3), une combinaison (par ex. « 1 + section 2 »), ou un autre sujet. Si rien n'est écrit au run du 17 nov., la nuit prend le **n° 1** (le recommandé), le dit dans le message du matin et passe en exécution.
