# Veille ciblée — 26 nov. 2026, cycle 1 (BILAN)

Textes extraits : `dl/*.txt` (pdftotext) ; PDF : `dl/*.pdf`.

## 1. Trois papiers absents de LITTERATURE.md (vérifié par grep id arXiv, titre, auteurs sur docs/recherche/*.md)

### P1. shrivastava2026hsk — Shrivastava & Oguri (Purdue), « Robust Halo Orbit Stationkeeping Under Missed Thrust Events and Maneuver Execution Errors », arXiv:2610.12906v1 [math.OC], 9 oct. 2026
- Lien : https://arxiv.org/pdf/2610.12906 ; éditeur : préprint arXiv (pas de DOI) ; catégorie : `04 Incertitude - robuste, covariance, chance constraints`.
- Lu : intégral (pdftotext), preuves du §IV parcourues.
- Problème : maintien à poste en NRHO malgré pannes de poussée (MTE), erreurs d'exécution (pointage + amplitude) et erreurs de linéarisation.
- Méthode : système à sauts markoviens (modes nominal / panne / secours), erreurs d'exécution en bruit multiplicatif borné (§II, Fig. 2), synthèse LMI d'un gain périodique dépendant du mode, stabilité en moyenne quadratique (Th. 3) et invariance périodique (Lemme 2, Th. 4), contraintes d'état et de commande « avec probabilité un ».
- Chiffres : cas Saturne–Encelade NRHO L1, période 0,499 j (Tab. 1) ; $u_{\max}$ = 15 m/s, erreur d'amplitude 1 % RMS / 2,45 % max (Tab. 3) ; 500 MC, approche minimale 262,9 km du centre = 10,8 km au-dessus de la surface (§V.B, Fig. 12) ; $\Delta v_{99}$ 27,5–54,6 m/s, succès 98,2–99,8 % ; SDP infaisable pour $TTR_{95}$ ≥ 0,2–0,5 orbite (Tab. 4).
- Ce qui bloque (auteurs) : invariance relâchée pour la transition panne→panne (Rem. 1) ; infaisabilité pour les pannes longues, « greater control authority » nécessaire (§V.C) ; hypothèse de moyenne nulle (Hyp. 1). État supposé connu (filtration sur $x$, §II).
- Pour A‴ : pas une menace (maintien à poste, pas d'atterrissage, gain fixe, état connu, pas de réserve libérée). **Mais il cite Boone, Sánchez & Lizy-Destrez, ASR 77(9) 2026 (réf. [9])** et utilise une NRHO L1 Saturne–Encelade : un groupe indépendant (Purdue) confirme l'intérêt de nos orbites de départ. À citer en §1/§2 du papier IAC.

### P2. shrivastava2026masto — Shrivastava & Oguri, « MASTO: Missed-thrust Aware Stochastic Trajectory Optimization », arXiv:2611.30244v1 [math.OC], 23 nov. 2026 (version antérieure : AAS 26-907)
- Lien : https://arxiv.org/pdf/2611.30244 ; préprint arXiv ; catégorie `04`.
- Lu : intégral (pdftotext ; équations mal extraites, prose et tableaux lus).
- Problème : trajectoire bas-poussée en CR3BP robuste à un nombre quelconque de pannes de poussée.
- Méthode : covariance steering pour système à sauts markoviens dans une boucle SCvx* (Alg. 1) ; contrainte de chance sur $\|u\|\le u_{\max}$ (éq. 37–39) ; slacks pénalisés + trust region ; initialisation avec $u_{\max,k}=\rho_k(1)\,u_{\max}$ = poussée réduite par la probabilité d'être en mode nominal (§III.E.1).
- Chiffres : L2 halo → L1 halo, 250 MC : 0 divergence contre 133/250 pour le CS mono-mode ; $\Delta v$ nominal 296,3 contre 292,3 m/s, $\Delta v_{99}$ 347,2 m/s (+18,7 %) (§IV.B, Fig. 4–6). NRHO L2 → L1 halo : 1/250 divergence contre 143/250 ; +17,5 % de $\Delta v$ nominal, $\Delta v_{99}$ +31,9 % (§IV.C, Fig. 9–11). 38 min de calcul.
- Ce qui bloque (auteurs) : linéarisation des MJS non exacte (Rem. 2) ; garanties SCvx* perdues (« inexact linearization », §III.E.2) ; non-gaussianité, 91,6–92 % dans $3\sigma$ (§IV) ; navigation non modélisée (§IV.A).
- Pour A‴ : même idée de fond (une marge de commande dans la trajectoire nominale, consommée par la rétroaction après la panne ; Fig. 2d « introduces some margin in the control profile »), mais en stochastique, hors ligne, en croisière. Ni estimation en ligne du déficit, ni réserve libérée sur virtual control, ni atterrissage. Antériorité de forme à citer en une ligne.

### P3. wijayatunga2026cortex — Wijayatunga, Guinane, Wallace, Wu (MIT / U. Sydney), « An Autonomous, End-to-End, Convex-Based Framework for Close-Range Rendezvous Trajectory Design and Guidance with Hardware Testbed Validation » (CORTEX), arXiv:2602.12421
- Lien : https://arxiv.org/pdf/2602.12421 ; préprint (pas de DOI trouvé) ; catégorie `06 MPC et guidage embarque`. (Téléchargé mais non lu le 15 nov., veilleA : jamais compté.)
- Lu : intégral (pdftotext).
- Problème : rendez-vous rapproché autonome, guidage convexe en boucle fermée avec perception.
- Méthode : référence SCvx avec **poussée réduite de 20 % ($0{,}8\,a_{\max}$)** et KOS gonflée (§3.1) ; suivi SOCP à une itération **à pleine poussée $a_{\max}$** et terminal mou pénalisé ($\epsilon_P$) (§3.2, éq. 25) ; régénération de référence et abort (Tab. 1) ; MC avec erreur d'amplitude, pointage et pannes de poussée (Alg. 3, Tab. 3 : 5–10 %).
- Chiffres : 100 MC ; erreur forte : 12/100 replanifications, 8/100 aborts, médiane 31,26 mm / 0,52 mm/s ; 38,43 ± 12,8 ms par pas (§5.1) ; banc à coussin d'air : 10 nominaux + 8 hors nominaux, 8,09 ± 5,29 mm (§5.2, Tab. 5).
- Ce qui bloque (auteurs) : contraintes non convexes laissées à des marges fixes de la référence (§3.2, §6) ; panache à orientation fixe ; boucle perception non fermée sur le banc (§6). Unités de $\sigma_{\Delta v}$ incohérentes entre Alg. 3 (relatif) et Tab. 3 (m/s) [VÉRIFIÉ : lecture].
- Pour A‴ : troisième antériorité pratique de la « réserve fixe dans la référence, libérée au suivi » (après jung2024rlvmpg et everett2020throttle). Marge fixe (20 %), non dimensionnée, pas d'estimation du déficit, pas de preuve. Renforce que notre nouveauté est la **borne** $\min(1-\beta_j,1-\hat\delta)T_{\max}$ couplée à l'estimé et la libération via `nurel`, pas le principe de la réserve.

## 2. Açıkmeşe, Carson & Bayard 2011 et thèse de Carson 2008

- Thèse (J. M. Carson III, « Robust Model Predictive Control with a Reactive Safety Mode », Caltech 2008) : curl 403 (proxy, hôte non autorisé) ; **lue par WebFetch en 3 passes (0–220 k caractères, tout le PDF 2-sided)** : https://thesis.library.caltech.edu/1664/2/Carson_Thesis_2sided.pdf. Lecture via résumé du modèle d'extraction, pas ligne à ligne.
  - Ch. 3 (R-MPC) : $u=u_o+u_f$, rétroaction hors ligne, tube invariant, $U_o+U_f\subseteq U$ (Cond. 3.6), re-solvabilité (Lemme 3.1) ; incertitude = écart de modèle borné $\|\phi-\psi\|\le\gamma$ ; horizon compressif ; état mesuré.
  - Ch. 5 (SR-MPC discret) : boules **fixes** $\|u_o\|\le U_{\max}$, $\|u_f\|\le V_{\max}$ (éq. 5.9–5.10) ; re-solvabilité par solution décalée (Lemme 5.1), **sans slack ni virtual control** ; mode de sûreté séparé (Th. 5.3).
  - Ch. 6 (atterrissage sur astéroïde) : $U_{\max}$ = 125 N, $V_{\max}$ = 20 N, 400 kg, Isp 300 s ; erreur d'exécution de poussée jusqu'à 10 %, filtre de Kalman dans la simulation ; **une seule trajectoire, pas de MC**.
  - §7.3 : partage de commande fixe, « trading authority » en travail futur ; état complet supposé connu (retour de sortie en travail futur) ; contraintes garanties aux instants discrets seulement.
  - Ce que cela couvre de A‴ : le **principe** d'une réserve de commande pour la rétroaction et la re-solvabilité sous incertitude bornée, sur petit corps — antériorité réelle. Ce que cela ne couvre pas : (a) une borne de poussée qui dépend d'un estimé en ligne du déficit $\hat\delta$ ; (b) une réserve **libérée** dans le temps (le partage est fixe, et c'est explicitement listé comme ouvert §7.3) ; (c) la relaxation par virtual control ; (d) l'estimation (état supposé connu) ; (e) un MC statistique.
- IJRNC 2011 (doi:10.1002/rnc.1613) : **aucune version ouverte** (CaltechAUTHORS sans PDF, DeepDyve/Zendy payants, pas de NTRS trouvé). Abstract (DeepDyve) : feedforward en ligne sur modèle nominal + rétroaction hors ligne par LMI qui crée des tubes invariants ; région d'attraction = états où le problème nominal est faisable [SUPPOSÉ : abstract seulement]. C'est la version journal du ch. 3 de la thèse ; mêmes limites probables.
- Automatica 2013 (Carson, Açıkmeşe, Murray, MacMartin, doi:10.1016/j.automatica.2013.02.025) : CaltechAUTHORS « metadata-only », pas de PDF.

## 3. Actus (preuve faible)

- 4 nov. 2026 (MàJ 9 nov.), NASA Armstrong : charge SPLICE (JSC) volée sur drone Alta-X à Rogers Dry Lake le 27 août ; cartes d'élévation lidar, divert vers site sûr ; essai pleine échelle prévu fin novembre chez Voyager (Mojave) ; logiciel prévu au catalogue NASA. https://www.nasa.gov/armstrong/nasa-navigation-experiment-shows-promise-for-planetary-landings/ [preuve faible].
- ESA, 1er « L4 Community Workshop — The Mission to Enceladus », ESTEC, 8–10 déc. 2026 : point sur le comité d'experts L4, groupe charge utile, études industrielles ; atterrissage seconde moitié des années 2050. Page non datée. https://www.cosmos.esa.int/web/l4/l4-community-workshop-dec-2026 [preuve faible].

## 4. Papiers inaccessibles
- nuccio2026issfd (Nuccio, Oguri, Topputo, ISSFD 2026, « Statistical Trajectory Optimization Under Uncertainty for Icy Moon Exploration with Probability of Impact Constraints ») : **URL ouverte trouvée** dans MASTO réf. [19] : https://re.public.polimi.it/bitstream/11311/1317067/1/NUCCG01-26.pdf ; curl 000 (proxy), WebFetch refusé (permission non accordée à temps). À télécharger par Aug (déjà dans PAPIERS_A_TROUVER.md, l. 72 : mettre à jour le lien).
- Thèse Carson : curl bloqué, lue par WebFetch seulement.
- IJRNC 2011, Automatica 2013 : voir §2.
